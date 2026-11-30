"""Emit the raw ctypes layer in src/steamctypes/_generated from the IR."""

import keyword
import re
import shutil
import subprocess
import sys
from collections import Counter
from collections.abc import Callable, Iterable, Iterator, Mapping, Set
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from tools.generator.ctype import INTEGER_TYPES, named_types
from tools.generator.model import (
    AccessorKind,
    Api,
    Array,
    CType,
    Function,
    FunctionPointer,
    Interface,
    Named,
    NamedKind,
    Pack,
    Param,
    Pointer,
    Primitive,
    Role,
    Union,
)
from tools.sdk import REDIST_DIR, REPO_ROOT, Lock

OUTPUT_DIR = REPO_ROOT / "src" / "steamctypes" / "_generated"

_CTYPES = {
    "bool": "ctypes.c_bool",
    "char": "ctypes.c_char",
    "signed char": "ctypes.c_byte",
    "unsigned char": "ctypes.c_ubyte",
    "short": "ctypes.c_short",
    "unsigned short": "ctypes.c_ushort",
    "int": "ctypes.c_int",
    "unsigned int": "ctypes.c_uint",
    "long long": "ctypes.c_longlong",
    "unsigned long long": "ctypes.c_ulonglong",
    "float": "ctypes.c_float",
    "double": "ctypes.c_double",
    "int8_t": "ctypes.c_int8",
    "uint8_t": "ctypes.c_uint8",
    "int16_t": "ctypes.c_int16",
    "uint16_t": "ctypes.c_uint16",
    "int32_t": "ctypes.c_int32",
    "uint32_t": "ctypes.c_uint32",
    "int64_t": "ctypes.c_int64",
    "uint64_t": "ctypes.c_uint64",
    "intptr_t": "ctypes.c_ssize_t",
    "uintptr_t": "ctypes.c_size_t",
    "size_t": "ctypes.c_size_t",
}
_NOT_IDENTIFIER = re.compile(r"\W")


class EmitError(ValueError):
    pass


def identifier(name: str) -> str:
    """The Python name for an SDK name: scopes joined with "_", keywords get a trailing "_"."""
    result = _NOT_IDENTIFIER.sub("_", name.replace("::", "_"))
    if result[:1].isdigit():
        result = f"_{result}"
    return f"{result}_" if keyword.iskeyword(result) else result


def _check_unique(names: Iterable[str], what: str) -> None:
    duplicates = sorted(name for name, count in Counter(names).items() if count > 1)
    if duplicates:
        raise EmitError(f"{what} would be defined more than once: {', '.join(duplicates)}")


def _dependency_order(names: list[str], depends: Mapping[str, Iterable[str]]) -> list[str]:
    """Names ordered so that each comes after its dependencies, otherwise keeping their order."""
    ordered: list[str] = []
    done: set[str] = set()
    visiting: set[str] = set()

    def visit(name: str) -> None:
        if name in done:
            return
        if name in visiting:
            raise EmitError(f"{name} contains itself")
        visiting.add(name)
        for dependency in depends.get(name, ()):
            visit(dependency)
        visiting.discard(name)
        done.add(name)
        ordered.append(name)

    for name in names:
        visit(name)
    return ordered


@dataclass(frozen=True)
class _Refs:
    """How one generated module refers to typedefs, structs and array-length constants."""

    typedefs: str
    structs: str | None  # None where structs are unavailable
    constants: Mapping[str, int]

    def expression(self, ctype: CType) -> str:
        match ctype:
            case Primitive(name="void"):
                raise EmitError("void is only valid as a return type or pointer target")
            case Primitive(name=name):
                return _CTYPES[name]
            case Named(name=name, kind=NamedKind.TYPEDEF):
                return self.typedefs + identifier(name)
            case Named(kind=NamedKind.ENUM):
                return "ctypes.c_int"
            case Named(name=name, kind=NamedKind.STRUCT) if self.structs is not None:
                return self.structs + identifier(name)
            case Named(name=name, kind=kind):
                raise EmitError(f"{name} ({kind}) cannot be used by value here")
            case Pointer(target=Primitive(name="char")):
                return "ctypes.c_char_p"
            case Pointer(target=Primitive(name="void")):
                return "ctypes.c_void_p"
            case Pointer(target=Named(kind=NamedKind.INTERFACE | NamedKind.OPAQUE)):
                return "ctypes.c_void_p"
            case Pointer(target=target):
                return f"ctypes.POINTER({self.expression(target)})"
            case Array(element=element, length=length):
                return f"{self.expression(element)} * {self.length(length)}"
            case FunctionPointer():
                return "ctypes.c_void_p"
            case Union():
                raise EmitError("unions are only valid as struct fields")

    def returns(self, ctype: CType) -> str:
        return "None" if ctype == Primitive("void") else self.expression(ctype)

    def field(self, ctype: CType) -> str:
        # Pointers in structs point into memory Steam owns. As c_void_p they are read explicitly
        # and losslessly; c_char_p would dereference on every access and stop at a zero byte.
        if isinstance(ctype, Pointer):
            return "ctypes.c_void_p"
        if isinstance(ctype, Array):
            return f"{self.field(ctype.element)} * {self.length(ctype.length)}"
        return self.expression(ctype)

    def length(self, length: int | str) -> int:
        return length if isinstance(length, int) else self.constants[length]


def _by_value_structs(ctype: CType) -> Iterator[str]:
    match ctype:
        case Named(name=name, kind=NamedKind.STRUCT):
            yield identifier(name)
        case Array(element=element):
            yield from _by_value_structs(element)
        case _:
            pass


def _tuple(items: list[str]) -> str:
    return f"({items[0]},)" if len(items) == 1 else f"({', '.join(items)})"


def _exports(names: Iterable[str]) -> list[str]:
    """__all__ in the order ruff expects: SCREAMING_CASE, CamelCase, the rest; numbers by value."""

    def key(name: str) -> tuple[int, list[str | int]]:
        group = 0 if name.isupper() and len(name) > 1 else 1 if name[:1].isupper() else 2
        return group, [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", name)]

    items = ", ".join(f'"{name}"' for name in sorted(names, key=key))
    return ["", f"__all__ = [{items}]"]


def _module(imports: list[str], siblings: list[str], body: list[str]) -> str:
    """A module that imports the sibling modules its body refers to."""
    text = "\n".join(body)
    used = [name for name in siblings if f"{name}." in text]
    local = ["", f"from . import {', '.join(used)}"] if used else []
    # isort puts two blank lines after the imports before a class, one otherwise.
    gap = ["", ""] if text.startswith("class ") else [""]
    return "\n".join([*imports, *local, *gap, text, ""])


def _constants_module(api: Api) -> str:
    # Top-level constants first, then the ones nested in structs.
    constants = sorted(api.constants, key=lambda c: c.scope is not None)
    values: list[tuple[str, int | float | None]] = [
        (identifier(c.qualified_name), c.value) for c in constants
    ]
    values += [(identifier(m.name), m.value) for m in api.macros]
    _check_unique((name for name, _ in values), "constants")
    lines: list[str] = []
    for name, value in values:
        if value is None:
            raise EmitError(f"constant {name} has not been evaluated")
        lines.append(f"{name}: Final[{type(value).__name__}] = {value!r}")
    lines += _exports(name for name, _ in values)
    return _module(["from typing import Final"], [], lines)


def _enums_module(api: Api) -> str:
    _check_unique((identifier(e.qualified_name) for e in api.enums), "enums")
    lines: list[str] = []
    for enum in api.enums:
        members = [identifier(v.name) for v in enum.values]
        _check_unique(members, f"members of {enum.qualified_name}")
        base = "IntFlag" if enum.flags else "IntEnum"
        lines.append(f"class {identifier(enum.qualified_name)}({base}):")
        lines += [
            f"    {member} = {v.value}" for member, v in zip(members, enum.values, strict=True)
        ]
        lines += [] if members else ["    pass"]
        lines += ["", ""]
    lines += _exports(identifier(e.qualified_name) for e in api.enums)
    bases = sorted({"IntFlag" if e.flags else "IntEnum" for e in api.enums})
    return _module([f"from enum import {', '.join(bases)}"] if bases else [], [], lines)


def _typedefs_module(api: Api, constants: Mapping[str, int]) -> str:
    refs = _Refs("", None, constants)
    by_name = {t.name: t for t in api.typedefs}
    depends = {
        t.name: [n.name for n in named_types(t.type) if n.kind is NamedKind.TYPEDEF]
        for t in api.typedefs
    }
    order = _dependency_order(list(by_name), depends)
    _check_unique((identifier(name) for name in order), "typedefs")
    lines = [f"{identifier(name)} = {refs.expression(by_name[name].type)}" for name in order]
    return _module(["import ctypes"], [], lines)


@dataclass(frozen=True)
class _Class:
    name: str
    base: str  # "Structure" or "Union"
    pack: Pack
    fields: tuple[tuple[str, str], ...]
    depends: tuple[str, ...]  # classes this one contains by value
    anonymous: tuple[str, ...] = ()
    callback_id: int | None = None


def _struct_classes(api: Api, refs: _Refs) -> list[_Class]:
    classes: list[_Class] = []
    for struct in api.structs:
        name = identifier(struct.qualified_name)
        fields: list[tuple[str, str]] = []
        depends: list[str] = []
        anonymous: list[str] = []
        for field in struct.fields:
            if isinstance(field.type, Union):
                field_name = "_union" if field.name is None else identifier(field.name)
                union_name = f"{name}_{field_name.lstrip('_')}"
                if any(m.name is None for m in field.type.members):
                    raise EmitError(f"{struct.qualified_name} has an unnamed union member")
                members = tuple(
                    (identifier(m.name or ""), refs.field(m.type)) for m in field.type.members
                )
                member_depends = tuple(
                    d for m in field.type.members for d in _by_value_structs(m.type)
                )
                classes.append(_Class(union_name, "Union", struct.pack, members, member_depends))
                if field.name is None:
                    anonymous.append(field_name)
                fields.append((field_name, union_name))
                depends.append(union_name)
            elif field.name is None:
                raise EmitError(f"{struct.qualified_name} has an unnamed field that is not a union")
            else:
                fields.append((identifier(field.name), refs.field(field.type)))
                depends += _by_value_structs(field.type)
        if struct.is_empty:
            fields = [("_padding", "ctypes.c_ubyte")]  # C++ gives an empty struct size 1
        _check_unique((f for f, _ in fields), f"fields of {struct.qualified_name}")
        classes.append(
            _Class(
                name,
                "Structure",
                struct.pack,
                tuple(fields),
                tuple(depends),
                tuple(anonymous),
                struct.callback_id,
            )
        )
    _check_unique((c.name for c in classes), "structs and unions")
    return classes


def _structs_module(api: Api, constants: Mapping[str, int]) -> str:
    classes = _struct_classes(api, _Refs("typedefs.", "", constants))
    platform = any(c.pack is Pack.PLATFORM for c in classes)
    lines = (
        [
            "# Steam packs most structs to 8 bytes on Windows and 4 elsewhere. _layout_ 'ms' makes",
            "# ctypes honour _pack_ the same way on every OS.",
            '_PLATFORM_PACK = 8 if sys.platform == "win32" else 4',
            "",
            "",
        ]
        if platform
        else []
    )
    for cls in classes:
        body: list[str] = []
        if cls.pack is not Pack.NATURAL:
            body += [
                f"_pack_ = {1 if cls.pack is Pack.ONE else '_PLATFORM_PACK'}",
                '_layout_ = "ms"',
            ]
        if cls.anonymous:
            body.append(f"_anonymous_ = {cls.anonymous!r}")
        if cls.callback_id is not None:
            body.append(f"k_iCallback = {cls.callback_id}")
        lines += [f"class {cls.name}(ctypes.{cls.base}):", *(f"    {b}" for b in body or ["pass"])]
        lines += ["", ""]
    by_name = {c.name: c for c in classes}
    for name in _dependency_order(list(by_name), {c.name: c.depends for c in classes}):
        fields = ", ".join(
            f"({field!r}, {expression})" for field, expression in by_name[name].fields
        )
        lines.append(f"{name}._fields_ = [{fields}]")
    lines += _exports(by_name)
    return _module(["import ctypes", *(["import sys"] if platform else [])], ["typedefs"], lines)


def _callbacks_module(api: Api) -> str:
    by_id: dict[int, list[str]] = {}
    layouts: dict[int, set[tuple[object, ...]]] = {}
    # User structs first: a sorted() key of False puts them before the game server ones.
    callbacks = sorted(api.callbacks, key=lambda s: s.name in api.game_server_callbacks)
    for struct in callbacks:
        assert struct.callback_id is not None
        by_id.setdefault(struct.callback_id, []).append(identifier(struct.qualified_name))
        layouts.setdefault(struct.callback_id, set()).add(
            (struct.pack, *(f.type for f in struct.fields))
        )
    shared = [str(i) for i, variants in sorted(layouts.items()) if len(variants) > 1]
    if shared:
        raise EmitError(
            f"callback ids shared by structs with different layouts: {', '.join(shared)}"
        )
    entries = [
        f"{callback_id}: {_tuple([f'structs.{n}' for n in names])}"
        for callback_id, names in sorted(by_id.items())
    ]
    lines = [
        "# Every id maps to a tuple. An id shared by a user and a game server struct lists the",
        "# user struct first; both have the same layout.",
        "CALLBACKS: Final[Mapping[int, tuple[type[ctypes.Structure], ...]]] = {"
        + ", ".join(entries)
        + "}",
    ]
    return _module(
        ["import ctypes", "from collections.abc import Mapping", "from typing import Final"],
        ["structs"],
        lines,
    )


def _prototype(function: Function, this: str | None, refs: _Refs) -> tuple[str, str, list[str]]:
    args = [*([this] if this else []), *(refs.expression(p.type) for p in function.params)]
    return function.flat_name, refs.returns(function.returns), args


def _functions_module(api: Api, constants: Mapping[str, int]) -> str:
    refs = _Refs("typedefs.", "structs.", constants)
    prototypes = [_prototype(f, None, refs) for f in api.global_functions]
    for interface in api.interfaces:
        prototypes += [(a.flat_name, "ctypes.c_void_p", []) for a in interface.accessors]
        prototypes += [_prototype(m, "ctypes.c_void_p", refs) for m in interface.methods]
    for struct in api.structs:
        this = f"ctypes.POINTER(structs.{identifier(struct.qualified_name)})"
        prototypes += [_prototype(m, this, refs) for m in struct.methods]
    _check_unique((name for name, _, _ in prototypes), "prototypes")

    entries = [f"{name!r}: ({restype}, {_tuple(args)})" for name, restype, args in prototypes]
    accessors = [
        f'"{i.name}": {_mapping((a.kind.value, a.flat_name) for a in i.accessors)}'
        for i in sorted(api.interfaces, key=lambda i: i.name)
        if i.accessors
    ]
    lines = [
        "# restype and argtypes of every global function, flat function and interface accessor.",
        "# Interface and struct methods take the object pointer as their first argument.",
        "Prototype = tuple[type[Any] | None, tuple[type[Any], ...]]",
        "",
        "PROTOTYPES: Final[Mapping[str, Prototype]] = {" + ", ".join(entries) + "}",
        "# The accessor of each interface by kind: user, gameserver or global.",
        "ACCESSORS: Final[Mapping[str, Mapping[str, str]]] = {" + ", ".join(accessors) + "}",
    ]
    return _module(
        ["import ctypes", "from collections.abc import Mapping", "from typing import Any, Final"],
        ["structs", "typedefs"],
        lines,
    )


_STEAM_ID_TYPEDEF = "uint64_steamid"
_STEAM_ID_STRUCT = "CSteamID"
# Names a generated method refers to, which a parameter of the same name would shadow.
_METHOD_NAMES = frozenset(
    {"self", "ctypes", "structs", "typedefs", "SteamID", "Sequence", "CallResult"}
)


@dataclass(frozen=True)
class _Scalar:
    """How a C value looks in Python."""

    annotation: str
    bits: int = 0  # for an integer: the range to check
    signed: bool = False
    steam_id: bool = False  # a uint64_steamid or CSteamID, accepted as SteamID or int
    text: bool = False  # a char pointer or char array, read as str
    struct: bool = False

    @property
    def accepts(self) -> str:
        return "SteamID | int" if self.steam_id else self.annotation


class _MethodWriter:
    """The Python source of one interface or struct method. A struct method takes the struct first,
    as this, annotated with the given type.
    """

    def __init__(
        self,
        api: Api,
        refs: _Refs,
        owner: str,
        function: Function,
        interfaces: Set[str],
        this: str | None = None,
    ) -> None:
        prefix = f"SteamAPI_{owner}_"
        if not function.flat_name.startswith(prefix):
            raise EmitError(f"{function.flat_name} does not start with {prefix}")
        self.typedefs = {t.name: t.type for t in api.typedefs}
        self.structs = {s.qualified_name: s for s in api.structs}
        self.interfaces = interfaces  # the interface classes the module defines
        self.refs = refs
        self.function = function
        self.where = function.flat_name
        # The flat name tells C++ overloads apart, such as GetStatInt32 and GetStatFloat.
        self.name = identifier(function.flat_name.removeprefix(prefix))
        self.params = {p.name: p for p in function.params}
        names = [identifier(p.name) for p in function.params]
        if shadowed := sorted(set(names) & _METHOD_NAMES):
            raise EmitError(f"{self.where}: parameters shadow {', '.join(shadowed)}")
        if this is not None:
            _check_unique([*names, "this"], f"parameters of {self.where}")
        # Each parameter's local is its name after an underscore, so the result takes another
        # name when a parameter is called result, as in GetLocalPingLocation.
        self.result = "_returned" if "result" in names else "_result"
        _check_unique(
            [*(f"_{n}" for n in names), self.result, "_call", "_raw"], f"locals of {self.where}"
        )
        self.signature = [] if this is None else [f"this: {this}"]
        self.prepare: list[str] = []
        self.args = [] if this is None else ["this"]
        self.outputs: list[tuple[str, str]] = []  # expression and annotation
        self.uses: set[str] = set()  # names the module imports when a method uses them

    def resolve(self, ctype: CType) -> CType:
        while isinstance(ctype, Named) and ctype.kind is NamedKind.TYPEDEF:
            ctype = self.typedefs[ctype.name]
        return ctype

    def scalar(self, ctype: CType) -> _Scalar:
        if isinstance(ctype, Named) and ctype.name in (_STEAM_ID_TYPEDEF, _STEAM_ID_STRUCT):
            self.uses.add("SteamID")
            return _Scalar("SteamID", steam_id=True, struct=ctype.name == _STEAM_ID_STRUCT)
        match self.resolve(ctype):
            case Primitive(name="bool"):
                return _Scalar("bool")
            case Primitive(name="float" | "double"):
                return _Scalar("float")
            case Primitive(name=name) if name in INTEGER_TYPES:
                bits, signed = INTEGER_TYPES[name]
                return _Scalar("int", bits, signed)
            case Named(kind=NamedKind.ENUM):
                return _Scalar("int", 32, True)
            case Named(name=name, kind=NamedKind.STRUCT):
                return _Scalar(f"structs.{identifier(name)}", struct=True)
            case Pointer(target=Primitive(name="char")) | Array(element=Primitive(name="char")):
                return _Scalar("str", text=True)
            case Pointer():
                return _Scalar("int | None")  # a handle or an object only Steam reads
            case _:
                raise EmitError(f"{self.where}: no Python form for {ctype}")

    def checked(self, value: str, scalar: _Scalar, name: str) -> str:
        if scalar.steam_id:
            return f'_raw.steam_id({value}, "{name}")'
        if scalar.bits:
            return f'_raw.integer({value}, {scalar.bits}, {scalar.signed}, "{name}")'
        return value

    def read(self, value: str, scalar: _Scalar) -> str:
        """The Python value of a ctypes object that holds a C value."""
        if scalar.steam_id:
            return f"SteamID({value}.m_steamid)" if scalar.struct else f"SteamID({value}.value)"
        if scalar.text:
            return f"_raw.decode({value}.value)"
        return value if scalar.struct else f"{value}.value"

    def target(self, param: Param) -> CType:
        if not isinstance(param.type, Pointer):
            raise EmitError(f"{self.where}({param.name}): a {param.role} must be a pointer")
        return param.type.target

    def capacity(self, param: Param) -> str:
        size = param.size or ""
        sized = self.params.get(size)
        if sized is None:
            return str(self.refs.length(size))
        local = f"_{identifier(size)}"
        return f"{local}.value" if sized.role is Role.IN_OUT_SIZE else local

    def count(self, param: Param) -> str:
        """The argument that limits an output to what Steam reports it wrote."""
        sized = self.params.get(param.size or "")
        if sized is not None and sized.role is Role.IN_OUT_SIZE:
            return f", _{identifier(sized.name)}.value"
        if param.count == "return":
            return f", {self.result}"
        if param.count is not None:
            return f", _{identifier(param.count)}.value"
        return ""

    def size(self, param: Param) -> None:
        name = identifier(param.name)
        local = f"_{name}"
        if param.role is Role.CAPACITY:
            value = self.checked(name, self.scalar(param.type), param.name)
            self.prepare.append(f"{local} = {value}")
        else:
            target = self.target(param)
            value = self.checked(name, self.scalar(target), param.name)
            self.prepare.append(f"{local} = {self.refs.expression(target)}({value})")

    def counted_size(self, param: Param) -> None:
        """The local for a size, from the ctypes arrays it counts once they are converted."""
        counted = [f"_{identifier(p.name)}" for p in self.function.params if p.size == param.name]
        length = f'_raw.length("{param.name}", {", ".join(counted)})'
        # A buffer over 2 or 4 GiB would otherwise reach Steam with a truncated size.
        checked = self.checked(length, self.scalar(param.type), param.name)
        self.prepare.append(f"_{identifier(param.name)} = {checked}")

    def param(self, param: Param) -> None:
        name = identifier(param.name)
        local = f"_{name}"
        match param.role:
            case Role.SIZE:
                self.args.append(local)
            case Role.CAPACITY:
                self.signature.append(f"{name}: int")
                self.args.append(local)
            case Role.IN_OUT_SIZE:
                self.signature.append(f"{name}: int")
                self.args.append(local)
                self.outputs.append((f"{local}.value", "int"))
            case Role.VALUE:
                scalar = self.scalar(param.type)
                self.signature.append(f"{name}: {scalar.accepts}")
                self.args.append(self.checked(name, scalar, param.name))
            case Role.STRING:
                self.signature.append(f"{name}: str")
                self.args.append(f'_raw.string({name}, "{param.name}")')
            case Role.STRUCT:
                scalar = self.scalar(self.target(param))
                reference = isinstance(param.type, Pointer) and param.type.reference
                self.signature.append(
                    f"{name}: {scalar.annotation}{'' if reference else ' | None'}"
                )
                self.args.append(name)
            case Role.RAW:
                self.signature.append(f"{name}: object")
                self.args.append(name)
            case Role.ARRAY:
                target = self.target(param)
                scalar = self.scalar(target)
                element = self.checked("v", scalar, param.name)
                if scalar.steam_id and scalar.struct:
                    element = f"structs.{_STEAM_ID_STRUCT}({element})"
                values = name if element == "v" else f"[{element} for v in {name}]"
                self.uses.add("Sequence")
                self.signature.append(f"{name}: Sequence[{scalar.accepts}]")
                ctype = self.refs.expression(target)
                self.prepare.append(f"{local} = _raw.array({ctype}, {values})")
                self.args.append(local)
            case Role.BUFFER:
                self.signature.append(f"{name}: _raw.Bytes")
                self.prepare.append(f"{local} = _raw.buffer({name})")
                self.args.append(local)
            case Role.OUT:
                target = self.target(param)
                self.prepare.append(f"{local} = {self.refs.expression(target)}()")
                self.args.append(local)
                if param.call_result is not None:
                    self.uses.add("CallResult")
                    struct = f"structs.{identifier(param.call_result)}"
                    self.outputs.append(("_call", f"CallResult[{struct}]"))
                else:
                    scalar = self.scalar(target)
                    self.outputs.append((self.read(local, scalar), scalar.annotation))
            case Role.OUT_STRING:
                self.uses.add("ctypes")
                capacity = self.capacity(param)
                self.prepare.append(f"{local} = _raw.out_array(ctypes.c_char, {capacity})")
                self.args.append(local)
                self.outputs.append((f"_raw.text({local})", "str"))
            case Role.OUT_ARRAY:
                target = self.target(param)
                scalar = self.scalar(target)
                ctype = self.refs.expression(target)
                capacity = self.capacity(param)
                if param.bytes_size:
                    sized = self.params.get(param.size or "")
                    if sized is None or sized.role is not Role.CAPACITY:
                        raise EmitError(f"{self.where}({param.name}): bytes need a capacity")
                    self.uses.add("ctypes")
                    element = f"ctypes.sizeof({ctype})"
                    # Steam may write as many bytes as it is told, so it is told only whole
                    # elements: those are all the array has room for.
                    self.prepare.append(f"{capacity} -= {capacity} % {element}")
                    capacity = f"{capacity} // {element}"
                self.prepare.append(f"{local} = _raw.out_array({ctype}, {capacity})")
                self.args.append(local)
                elements = f"_raw.items({local}{self.count(param)})"
                if scalar.steam_id:
                    if not scalar.struct:
                        raise EmitError(f"{self.where}({param.name}): Steam IDs as integers")
                    elements = f"_raw.steam_ids({elements})"
                self.outputs.append((elements, f"list[{scalar.annotation}]"))
            case Role.OUT_BUFFER:
                self.uses.add("ctypes")
                capacity = self.capacity(param)
                self.prepare.append(f"{local} = _raw.out_array(ctypes.c_ubyte, {capacity})")
                self.args.append(local)
                self.outputs.append((f"_raw.data({local}{self.count(param)})", "bytes"))
            case None:
                raise EmitError(f"{self.where}({param.name}): not classified")

    def returned(self) -> tuple[str, str] | None:
        """The expression and annotation of the return value, None for void."""
        returns = self.function.returns
        if returns == Primitive("void"):
            return None
        resolved = self.resolve(returns)
        if isinstance(resolved, Pointer):
            match self.resolve(resolved.target):
                case Named(name=name, kind=NamedKind.STRUCT):
                    struct = f"structs.{identifier(name)}"
                    return f"_raw.contents({self.result})", f"{struct} | None"
                case Named(name=name, kind=NamedKind.INTERFACE):
                    if name not in self.interfaces:
                        raise EmitError(f"{self.where}: returns {name}, which has no class")
                    cls = identifier(name)
                    # Quoted: the class may come later in the module.
                    return f"self._object({cls}, {self.result})", f'"{cls} | None"'
                case Primitive(name="void" | "char") | Named(kind=NamedKind.OPAQUE):
                    pass  # ctypes returns these as an int or bytes already
                case Primitive():
                    # ctypes returns a typed pointer as a pointer object; keep the address.
                    return f"_raw.address({self.result})", "int | None"
                case target:
                    raise EmitError(f"{self.where}: no Python form for returning a {target}")
        scalar = self.scalar(returns)
        if scalar.steam_id:
            return f"SteamID({self.result})", scalar.annotation
        if scalar.text:
            return f"_raw.decode({self.result})", scalar.annotation
        return self.result, scalar.annotation

    def sysv_layout(self, ctype: CType) -> tuple[int, int, bool]:
        """Size, alignment and whether a field is off its natural alignment, on x86-64 Linux."""
        match self.resolve(ctype):
            case Primitive(name="bool"):
                return 1, 1, False
            case Primitive(name="float"):
                return 4, 4, False
            case Primitive(name="double"):
                return 8, 8, False
            case Primitive(name=name) if name in INTEGER_TYPES:
                size = INTEGER_TYPES[name][0] // 8
                return size, size, False
            case Named(kind=NamedKind.ENUM):
                return 4, 4, False
            case Pointer() | FunctionPointer():
                return 8, 8, False
            case Array(element=element, length=length):
                size, align, misaligned = self.sysv_layout(element)
                return size * self.refs.length(length), align, misaligned
            case Union(members=members):
                layouts = [self.sysv_layout(m.type) for m in members]
                align = max(a for _, a, _ in layouts)
                size = -(-max(s for s, _, _ in layouts) // align) * align
                return size, align, any(m for _, _, m in layouts)
            case Named(name=name, kind=NamedKind.STRUCT):
                struct = self.structs[name]
                pack = {Pack.PLATFORM: 4, Pack.ONE: 1, Pack.NATURAL: None}[struct.pack]
                offset, align, misaligned = 0, 1, False
                for field in struct.fields:
                    size, natural, inner = self.sysv_layout(field.type)
                    packed = min(natural, pack) if pack else natural
                    offset = -(-offset // packed) * packed
                    misaligned |= inner or offset % natural != 0
                    offset += size
                    align = max(align, packed)
                return max(-(-offset // align) * align, 1), align, misaligned
            case resolved:
                raise EmitError(f"{self.where}: no layout for {resolved}")

    def misplaced_structs(self) -> list[str]:
        """Structs passed or returned by value that libffi places differently from GCC and Clang.

        x86-64 Linux and macOS pass a struct of up to 16 bytes in registers, unless a field is off
        its natural alignment: then the compilers pass it on the stack, but libffi still uses
        registers, so the library would read every later argument from the wrong place.
        """
        by_value = [p.type for p in self.function.params if p.role is Role.VALUE]
        names: list[str] = []
        for ctype in [*by_value, self.function.returns]:
            if isinstance(ctype, Named) and ctype.kind is NamedKind.STRUCT:
                size, _, misaligned = self.sysv_layout(ctype)
                if misaligned and size <= 16:
                    names.append(ctype.name)
        return names

    def source(self) -> list[str]:
        function = self.function
        if misplaced := self.misplaced_structs():
            names = ", ".join(misplaced)
            self.prepare.append(f'_raw.check_struct_passing("{function.flat_name}", "{names}")')
        for param in function.params:
            if param.role in (Role.CAPACITY, Role.IN_OUT_SIZE):
                self.size(param)
        for param in function.params:
            self.param(param)
        for param in function.params:
            if param.role is Role.SIZE:
                self.counted_size(param)
        args = "".join(f", {arg}" for arg in self.args)
        if function.call_result is not None:
            if self.outputs:
                raise EmitError(f"{self.where}: a call result with output parameters")
            self.uses.add("CallResult")
            struct = f"structs.{identifier(function.call_result)}"
            annotation = f"CallResult[{struct}]"
            body = [f'return self._call_async("{function.flat_name}", {struct}{args})']
        else:
            call = f'self._call("{function.flat_name}"{args})'
            into = next((p for p in function.params if p.call_result is not None), None)
            if into is not None:
                # The call and the registration of its handle happen under one lock.
                struct = f"structs.{identifier(into.call_result or '')}"
                handle = f"_{identifier(into.name)}"
                call = f'self._call_async_into("{function.flat_name}", {struct}, {handle}{args})'
            returned = self.returned()
            values = ([returned] if returned else []) + self.outputs
            if not values:
                annotation, body = "None", [call]
            else:
                annotation = (
                    values[0][1]
                    if len(values) == 1
                    else (f"tuple[{', '.join(a for _, a in values)}]")
                )
                expressions = ", ".join(e for e, _ in values)
                if into is not None:
                    first = f"{self.result if returned else '_'}, _call = {call}"
                else:
                    first = f"{self.result} = {call}" if returned else call
                body = [first, f"return {expressions}"]
        signature = ", ".join(["self", *self.signature])
        return [
            f"    def {self.name}({signature}) -> {annotation}:",
            *(f"        {line}" for line in [*self.prepare, *body]),
            "",
        ]


def _reachable(api: Api) -> list[Interface]:
    """The supported interfaces a user session reaches: by an accessor, or as a method returns them.

    An interface that a user session cannot reach is an error, so a new SDK cannot drop one
    silently.
    """
    supported = {i.name: i for i in api.interfaces if not i.unsupported}
    user_kinds = (AccessorKind.USER, AccessorKind.GLOBAL)
    reached = {n for n, i in supported.items() if any(a.kind in user_kinds for a in i.accessors)}
    pending = list(reached)
    while pending:
        for method in supported[pending.pop()].methods:
            returns = method.returns
            if isinstance(returns, Pointer) and isinstance(returns.target, Named):
                name = returns.target.name
                if name in supported and name not in reached:
                    reached.add(name)
                    pending.append(name)
    if unreached := sorted(supported.keys() - reached):
        raise EmitError(
            f"a user session cannot reach {', '.join(unreached)}; give a reason in [unsupported]"
        )
    return list(supported.values())


def _interfaces_module(api: Api, constants: Mapping[str, int]) -> str:
    refs = _Refs("typedefs.", "structs.", constants)
    lines: list[str] = []
    uses: set[str] = set()
    supported = _reachable(api)
    names = {i.name for i in supported}
    for interface in supported:
        writers = [_MethodWriter(api, refs, interface.name, m, names) for m in interface.methods]
        _check_unique((w.name for w in writers), f"methods of {interface.name}")
        lines += [f"class {identifier(interface.name)}(_raw.Interface):", "    __slots__ = ()", ""]
        for writer in writers:
            lines += writer.source()
            uses |= writer.uses
        lines.append("")
    with_methods = [s for s in api.structs if s.methods]
    for struct in with_methods:
        name = identifier(struct.qualified_name)
        writers = [
            _MethodWriter(api, refs, name, m, names, f"structs.{name}") for m in struct.methods
        ]
        _check_unique((w.name for w in writers), f"methods of {struct.qualified_name}")
        lines += [f"class {name}Methods(_raw.Functions):", "    __slots__ = ()", ""]
        for writer in writers:
            lines += writer.source()
            uses |= writer.uses
        lines.append("")
    accessors = [
        (identifier(i.name), a.flat_name)
        for i in supported
        for a in i.accessors
        if a.kind in (AccessorKind.USER, AccessorKind.GLOBAL)
    ]
    struct_names = [identifier(s.qualified_name) for s in with_methods]
    classes = [
        *(identifier(i.name) for i in supported),
        *(f"{name}Methods" for name in struct_names),
    ]
    _check_unique(classes, "interface classes")
    _check_unique([*(name for name, _ in accessors), *struct_names], "attributes of UserInterfaces")
    lines += [
        "# The interfaces a user session reaches through their accessors, and the methods of",
        "# structs by the struct's name.",
        "class UserInterfaces(_raw.Interfaces):",
        "    __slots__ = ()",
        "",
        *(f'    {name} = _raw.Accessor({name}, "{flat}")' for name, flat in accessors),
        *(f"    {name} = _raw.StructFunctions({name}Methods)" for name in struct_names),
        "",
    ]
    lines += _exports([*classes, "UserInterfaces"])
    imports = ["import ctypes"] if "ctypes" in uses else []
    imports += ["from collections.abc import Sequence"] if "Sequence" in uses else []
    imports += ["", "from steamctypes import _raw"] if imports else ["from steamctypes import _raw"]
    imports += ["from steamctypes._dispatch import CallResult"] if "CallResult" in uses else []
    imports += ["from steamctypes.types import SteamID"] if "SteamID" in uses else []
    return _module(imports, ["structs", "typedefs"], lines)


def _format(source: str, path: Path) -> str:
    result = subprocess.run(
        [sys.executable, "-m", "ruff", "format", "--stdin-filename", str(path), "-"],
        input=source.encode(),
        capture_output=True,
        cwd=REPO_ROOT,
        check=False,
    )
    if result.returncode != 0:
        raise EmitError(f"ruff format failed on {path.name}:\n{result.stderr.decode()}")
    return result.stdout.decode()


def _mapping(items: Iterable[tuple[str, str]]) -> str:
    return "{" + ", ".join(f'"{key}": "{value}"' for key, value in sorted(items)) + "}"


def _init_module(api: Api, lock: Lock) -> str:
    libraries = [
        (PurePosixPath(path).parent.name, digest)
        for path, digest in lock.sha256.items()
        if path.startswith(f"{REDIST_DIR}/")
    ]
    versions = {i.name: i.version for i in api.interfaces}
    init_versions = [f'"{versions[name]}"' for name in api.init_interfaces]
    lines = [
        f'SDK_VERSION: Final = "{lock.version}"',
        "# sha256 of the SDK's steam_api library, by its redistributable_bin folder.",
        f"LIBRARY_SHA256: Final[Mapping[str, str]] = {_mapping(libraries)}",
        "# The interface versions init asks the Steam client to support, in the SDK's order.",
        f"INIT_INTERFACE_VERSIONS: Final[tuple[str, ...]] = {_tuple(init_versions)}",
    ]
    return _module(["from collections.abc import Mapping", "from typing import Final"], [], lines)


def generate(api: Api, lock: Lock) -> dict[str, str]:
    """Every generated file name with its formatted source."""
    constants = {c.qualified_name: c.value for c in api.constants if isinstance(c.value, int)}
    constants |= {m.name: m.value for m in api.macros}
    emitters: dict[str, Callable[[], str]] = {
        "__init__.py": lambda: _init_module(api, lock),
        "callbacks.py": lambda: _callbacks_module(api),
        "constants.py": lambda: _constants_module(api),
        "enums.py": lambda: _enums_module(api),
        "functions.py": lambda: _functions_module(api, constants),
        "interfaces.py": lambda: _interfaces_module(api, constants),
        "structs.py": lambda: _structs_module(api, constants),
        "typedefs.py": lambda: _typedefs_module(api, constants),
    }
    header = f"# Generated from Steamworks SDK {lock.version} by tools/generator. Do not edit.\n"
    return {name: _format(header + emit(), OUTPUT_DIR / name) for name, emit in emitters.items()}


def write_files(files: Mapping[str, str], directory: Path) -> None:
    if directory.exists():
        shutil.rmtree(directory)
    directory.mkdir(parents=True)
    for name, source in files.items():
        (directory / name).write_text(source, encoding="utf-8", newline="\n")


def compare_files(files: Mapping[str, str], directory: Path) -> list[str]:
    """Describe every difference between the generated files and the directory; empty if none."""
    on_disk: set[str] = set()
    if directory.is_dir():
        on_disk = {p.name for p in directory.iterdir() if p.is_file()}
    problems = [f"{name}: missing" for name in sorted(files.keys() - on_disk)]
    problems += [f"{name}: not generated" for name in sorted(on_disk - files.keys())]
    problems += [
        f"{name}: differs"
        for name in sorted(files.keys() & on_disk)
        if (directory / name).read_bytes() != files[name].encode()
    ]
    return problems
