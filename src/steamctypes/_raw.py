"""Conversions between Python values and the flat API for the generated interface classes."""

import ctypes
import operator
import platform
import sys
from collections.abc import Callable, Sequence, Sized
from typing import Any, Generic, Self, TypeVar, cast, overload

from steamctypes._dispatch import CallResult, Dispatcher
from steamctypes.errors import SteamError
from steamctypes.types import SteamID

T = TypeVar("T", bound=ctypes.Structure)
R = TypeVar("R")
U = TypeVar("U")
InterfaceT = TypeVar("InterfaceT", bound="Interface")
FunctionsT = TypeVar("FunctionsT", bound="Functions")
Bytes = bytes | bytearray | memoryview
# Where ctypes and the steam_api library disagree on how some small structs are passed by value.
_SYSV_X86_64 = sys.platform != "win32" and platform.machine().lower() in ("x86_64", "amd64")


class Functions:
    """Flat functions of the session. The generated subclasses for structs add their methods."""

    __slots__ = ("_dispatcher",)

    def __init__(self, dispatcher: Dispatcher) -> None:
        self._dispatcher = dispatcher

    def _call(self, function: str, *args: object) -> Any:
        with self._dispatcher.calling():
            return self._dispatcher.native[function](*args)

    def _object(self, cls: type[InterfaceT], this: int | None) -> InterfaceT | None:
        """The interface object a method returns, or None for NULL."""
        return cls(self._dispatcher, this) if this else None


class Interface(Functions):
    """An interface object of the session. The generated subclasses add its methods."""

    __slots__ = ("_this",)

    def __init__(self, dispatcher: Dispatcher, this: int) -> None:
        super().__init__(dispatcher)
        self._this = this

    def _call(self, function: str, *args: object) -> Any:
        return super()._call(function, self._this, *args)

    def _call_async(self, function: str, struct: type[T], *args: object) -> CallResult[T]:
        return self._dispatcher.async_call(function, struct, self._this, *args)

    def _call_async_into(
        self, function: str, struct: type[T], handle: ctypes.c_ulonglong, *args: object
    ) -> tuple[Any, CallResult[T]]:
        return self._dispatcher.async_call_into(function, struct, handle, self._this, *args)


class Interfaces:
    """The interface objects of a session. The generated subclass names them."""

    __slots__ = ("_dispatcher", "_objects")

    def __init__(self, dispatcher: Dispatcher) -> None:
        self._dispatcher = dispatcher
        self._objects: dict[str, Interface] = {}


class Accessor(Generic[InterfaceT]):
    """An attribute of Interfaces that gets its object from the accessor on first use."""

    def __init__(self, cls: type[InterfaceT], accessor: str) -> None:
        self.cls = cls
        self.accessor = accessor

    @overload
    def __get__(self, interfaces: None, owner: object = None) -> Self: ...
    @overload
    def __get__(self, interfaces: Interfaces, owner: object = None) -> InterfaceT: ...
    def __get__(self, interfaces: Interfaces | None, owner: object = None) -> Self | InterfaceT:
        if interfaces is None:  # read on the class, as help() and inspect do
            return self
        objects = interfaces._objects  # pyright: ignore[reportPrivateUsage]
        if self.accessor not in objects:
            dispatcher = interfaces._dispatcher  # pyright: ignore[reportPrivateUsage]
            with dispatcher.calling():
                this = dispatcher.native[self.accessor]()
            if not this:
                raise SteamError(f"{self.accessor} returned NULL: Steam has no {self.cls.__name__}")
            objects[self.accessor] = self.cls(dispatcher, this)
        return cast(InterfaceT, objects[self.accessor])


class StructFunctions(Generic[FunctionsT]):
    """An attribute of Interfaces with the methods of a struct, which take the struct first."""

    def __init__(self, cls: type[FunctionsT]) -> None:
        self.cls = cls

    @overload
    def __get__(self, interfaces: None, owner: object = None) -> Self: ...
    @overload
    def __get__(self, interfaces: Interfaces, owner: object = None) -> FunctionsT: ...
    def __get__(self, interfaces: Interfaces | None, owner: object = None) -> Self | FunctionsT:
        if interfaces is None:
            return self
        return self.cls(interfaces._dispatcher)  # pyright: ignore[reportPrivateUsage]


def mapped(
    interface: Functions, call: Callable[[], CallResult[R]], fn: Callable[[R], U]
) -> CallResult[U]:
    """Make an asynchronous call and map its result before any frame can complete it.

    Otherwise a frame on another thread could deliver the result between the call and map(), and
    fn would run after Steam freed what it reads.
    """
    with interface._dispatcher.holding_frames():  # pyright: ignore[reportPrivateUsage]
        return call().map(fn)


def check_struct_passing(function: str, structs: str) -> None:
    """Refuse a call whose struct arguments ctypes would put where the library does not look."""
    if _SYSV_X86_64:
        raise SteamError(
            f"{function} cannot be called on x86-64 Linux or macOS: ctypes passes {structs} by "
            "value differently from the steam_api library there"
        )


def integer(value: int, bits: int, signed: bool, name: str) -> int:
    # ctypes would silently keep the low bits and pass another number.
    value = operator.index(value)
    low, high = (-(1 << (bits - 1)), (1 << (bits - 1)) - 1) if signed else (0, (1 << bits) - 1)
    if not low <= value <= high:
        kind = "a signed" if signed else "an unsigned"
        raise ValueError(f"{name} must be {kind} {bits}-bit integer, not {value}")
    return value


def steam_id(value: SteamID | int, name: str) -> int:
    return int(value) if isinstance(value, SteamID) else integer(value, 64, False, name)


def steam_ids(ids: Sequence[Any]) -> list[SteamID]:
    """Steam IDs from CSteamID structs."""
    return [SteamID(i.m_steamid) for i in ids]


def string(value: str, name: str) -> bytes:
    if not isinstance(value, str):  # pyright: ignore[reportUnnecessaryIsInstance]
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    encoded = value.encode()
    if b"\0" in encoded:
        raise ValueError(f"{name} must not contain NUL characters")
    return encoded


def decode(value: bytes | None) -> str:
    return "" if value is None else value.decode("utf-8", errors="replace")


def length(name: str, *values: Sized) -> int:
    """The common length of the converted arrays or buffers that name counts."""
    lengths = {len(value) for value in values}
    if len(lengths) > 1:
        raise ValueError(f"the values counted by {name} differ in length")
    return lengths.pop()


def array(ctype: Any, values: Sequence[Any]) -> ctypes.Array[Any]:
    return (ctype * len(values))(*values)


def buffer(value: Bytes) -> ctypes.Array[ctypes.c_ubyte]:
    # bytes(5) would be five zero bytes; memoryview() refuses anything that is not a buffer.
    data = memoryview(value).tobytes()
    return (ctypes.c_ubyte * len(data)).from_buffer_copy(data)


def out_array(ctype: Any, capacity: int) -> ctypes.Array[Any] | None:
    """Room for capacity elements, or NULL for none: Steam then reports the size it needs."""
    return (ctype * capacity)() if capacity else None


def _written(array: ctypes.Array[Any], count: int | None) -> int:
    """How many elements to read: all unless Steam reported a count. A negative one is an error."""
    return len(array) if count is None else max(0, min(count, len(array)))


def items(array: ctypes.Array[Any] | None, count: int | None = None) -> list[Any]:
    return [] if array is None else list(array[: _written(array, count)])


def text(array: ctypes.Array[ctypes.c_char] | None) -> str:
    return "" if array is None else decode(array.value)


def data(array: ctypes.Array[ctypes.c_ubyte] | None, count: int | None = None) -> bytes:
    return b"" if array is None else bytes(array)[: _written(array, count)]


def address(pointer: Any) -> int | None:
    """The address a typed pointer holds, or None for NULL."""
    return ctypes.cast(pointer, ctypes.c_void_p).value


def contents(pointer: Any) -> Any:
    """The struct a returned pointer points to, or None for NULL."""
    return pointer.contents if pointer else None
