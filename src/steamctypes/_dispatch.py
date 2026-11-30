"""Deliver Steam callbacks and asynchronous call results."""

import contextlib
import ctypes
import functools
import threading
import time
import warnings
from collections.abc import Callable, Generator
from typing import Any, Generic, TypeVar, cast

from steamctypes._generated import SDK_VERSION
from steamctypes._generated.callbacks import CALLBACKS
from steamctypes._generated.constants import k_uAPICallInvalid
from steamctypes._generated.enums import ESteamAPICallFailure
from steamctypes._generated.functions import ACCESSORS
from steamctypes._generated.structs import CallbackMsg_t, SteamAPICallCompleted_t
from steamctypes._native import Native
from steamctypes.errors import CallResultError, SteamError, SteamWarning

S = TypeVar("S", bound=ctypes.Structure)
T = TypeVar("T")
U = TypeVar("U")
Handler = Callable[[Any], object]
DoneCallback = Callable[[], object]

# The session is user-side, so an id shared with a game server struct delivers the user struct,
# and only that struct can be subscribed to.
_STRUCTS = {callback_id: structs[0] for callback_id, structs in CALLBACKS.items()}
_IDS = {struct: callback_id for callback_id, struct in _STRUCTS.items()}
_COMPLETED_ID = _IDS[SteamAPICallCompleted_t]
_WAIT_INTERVAL = 0.01  # seconds between attempts to pump a frame in CallResult.wait()
# Warnings point at the code that called Steam.run_callbacks() or CallResult.wait(): both reach
# _run_frame() through the same number of frames. They are delivered like handlers, after what
# precedes them in the frame, so a warning raised as an error joins the frame's other errors.
_DELIVERY_STACKLEVEL = 5


def callback_id_of(struct: type[ctypes.Structure]) -> int:
    try:
        return _IDS[struct]
    except KeyError:
        raise TypeError(f"{struct.__name__} is not a Steam callback struct") from None


class _Pending(Generic[T]):
    """The state a CallResult shares with what completes it."""

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.finished = threading.Event()
        self.value: T | None = None
        self.error: Exception | None = None
        self.callbacks: list[DoneCallback] = []

    def finish(self, value: T | None, error: Exception | None) -> list[DoneCallback]:
        """Record the outcome, then mark it done; return the done callbacks to run."""
        with self.lock:
            self.value, self.error = value, error
            self.finished.set()
            callbacks, self.callbacks = self.callbacks, []
        return callbacks


class CallResult(Generic[T]):
    """The result of an asynchronous Steam API call, delivered by Steam.run_callbacks()."""

    def __init__(self, pending: _Pending[T], dispatcher: "Dispatcher") -> None:
        self._pending = pending
        self._dispatcher = dispatcher

    def done(self) -> bool:
        return self._pending.finished.is_set()

    def result(self) -> T:
        """The result. Raises if the call failed or has not completed yet."""
        pending = self._pending
        if not pending.finished.is_set():
            raise SteamError("the call has not completed yet")
        if pending.error is not None:
            raise pending.error
        return cast(T, pending.value)

    def map(self, fn: Callable[[T], U]) -> "CallResult[U]":
        """The same call with fn applied to its result.

        fn runs when the call completes, on the thread that runs the frame, or right away if it
        already has. A frame on another thread can complete the call before map() is called, so
        if fn reads what Steam keeps only briefly, run the frames on the thread that makes the
        call. The high-level API maps its own calls safely. An exception from fn raises from
        result().
        """
        mapped: _Pending[U] = _Pending()

        def convert(call: CallResult[T]) -> None:
            try:
                value, error = fn(call.result()), None
            except Exception as failure:
                value, error = None, failure
            # finish() hands the callbacks over only once, so each one runs whatever the others do.
            errors: list[Exception] = []
            for callback in mapped.finish(value, error):
                try:
                    callback()
                except Exception as failure:
                    errors.append(failure)
            if errors:
                raise ExceptionGroup("done callbacks raised exceptions", errors)

        self.add_done_callback(convert)
        return CallResult(mapped, self._dispatcher)

    def add_done_callback(self, fn: "Callable[[CallResult[T]], object]") -> None:
        """Call fn(self) when the call completes, or now if it already has."""
        with self._pending.lock:
            if not self._pending.finished.is_set():
                self._pending.callbacks.append(functools.partial(fn, self))
                return
        fn(self)

    def wait(self, timeout: float | None = None) -> T:
        """Pump frames until done, return result(); handler errors raise as in run_callbacks()."""
        dispatcher, finished = self._dispatcher, self._pending.finished
        if dispatcher.in_handler():
            raise SteamError("CallResult.wait() cannot run inside a callback handler")
        deadline = None if timeout is None else time.monotonic() + timeout
        while not finished.is_set():
            remaining = None if deadline is None else deadline - time.monotonic()
            if remaining is not None and remaining <= 0:
                raise TimeoutError("the Steam API call did not complete in time")
            # Pump a frame unless another thread is running one; either way, give the
            # completion a moment to arrive before trying again.
            dispatcher.try_run()
            finished.wait(_WAIT_INTERVAL if remaining is None else min(_WAIT_INTERVAL, remaining))
        return self.result()


class Dispatcher:
    """Drains the manual dispatch queue of one pipe and delivers what it finds."""

    def __init__(self, native: Native, pipe: int) -> None:
        self.native = native
        self._pipe = pipe
        self._subscribers: dict[type[ctypes.Structure], list[Handler]] = {}
        # Each pending call by its handle, with the struct its result arrives in.
        self._pending: dict[int, tuple[type[ctypes.Structure], _Pending[Any]]] = {}
        self._warned_ids: set[int] = set()
        self._warned_results: set[type[ctypes.Structure]] = set()
        # Held while a frame drains the queue and while a call registers its handle, so no frame
        # can consume a completion whose handle is not registered yet. Subscriptions and close()
        # take it too, so nothing is added after close() clears it. Reentrant for
        # holding_frames(), which registers a call while holding it.
        self._frame = threading.RLock()
        self._runner: int | None = None  # the thread running a frame
        self._closed = False
        # Synchronous calls into Steam do not take the frame lock, so calls on several threads
        # run at once. close() waits for them, so none runs into SteamAPI_Shutdown.
        self._calls = threading.Condition()
        self._running_calls = 0

    def subscribe(self, struct: type[ctypes.Structure], handler: Handler) -> None:
        callback_id_of(struct)
        with self._frame_lock():
            if self._closed:
                raise SteamError("Steam has been shut down")
            self._subscribers.setdefault(struct, []).append(handler)

    def unsubscribe(self, struct: type[ctypes.Structure], handler: Handler) -> None:
        with self._frame_lock():
            if self._closed:
                raise SteamError("Steam has been shut down")
            handlers = self._subscribers.get(struct, [])
            if handler not in handlers:
                raise ValueError(f"{handler!r} is not subscribed to {struct.__name__}")
            handlers.remove(handler)

    def async_call(self, function: str, struct: type[S], *args: object) -> CallResult[S]:
        """Make a flat API call that returns a SteamAPICall_t and track its result in struct."""
        return self._track(struct, lambda: (None, self.native[function](*args)))[1]

    def async_call_into(
        self, function: str, struct: type[S], handle: ctypes.c_ulonglong, *args: object
    ) -> tuple[Any, CallResult[S]]:
        """Make a flat API call that writes a SteamAPICall_t into handle; return its result too."""

        def call() -> tuple[Any, int]:
            return self.native[function](*args), handle.value

        return self._track(struct, call)

    def _track(
        self, struct: type[S], call: Callable[[], tuple[Any, int]]
    ) -> tuple[Any, CallResult[S]]:
        callback_id_of(struct)
        # The call and the registration share the frame lock, so no frame can take the
        # completion before the handle is registered.
        with self._frame_lock():
            if self._closed:
                raise SteamError("Steam has been shut down")
            result, handle = call()
            pending: _Pending[S] = _Pending()
            if handle == k_uAPICallInvalid:
                invalid = ESteamAPICallFailure.k_ESteamAPICallFailureInvalidHandle
                pending.finish(None, CallResultError(invalid))
            else:
                self._pending[handle] = struct, pending
        return result, CallResult(pending, self)

    @contextlib.contextmanager
    def holding_frames(self) -> Generator[None]:
        """Keep other threads from running a frame, so a call made inside cannot complete yet."""
        with self._frame_lock():
            yield

    def in_handler(self) -> bool:
        return self._runner == threading.get_ident()

    def run(self) -> int:
        """Dispatch one frame, after any frame running on another thread.

        Returns how many callbacks reached a subscriber or call result.
        """
        if self.in_handler():
            raise SteamError("run_callbacks() cannot run inside a callback handler")
        with self._frame:
            dispatched = self._locked_frame()
        if dispatched is None:
            raise SteamError("Steam has been shut down")
        return dispatched

    def try_run(self) -> int | None:
        """Dispatch one frame, or return None if a frame is running or Steam was shut down."""
        if not self._frame.acquire(blocking=False):
            return None
        try:
            return self._locked_frame()
        finally:
            self._frame.release()

    @contextlib.contextmanager
    def calling(self) -> Generator[None]:
        """Keep the session open while a synchronous call into Steam runs."""
        with self._calls:
            if self._closed:
                raise SteamError("Steam has been shut down")
            self._running_calls += 1
        try:
            yield
        finally:
            with self._calls:
                self._running_calls -= 1
                self._calls.notify_all()

    def close(self) -> list[DoneCallback]:
        """Fail pending call results and drop subscriptions; return the done callbacks to run.

        Waits for a frame, call registration or synchronous call running on another thread.
        """
        with self._frame:
            with self._calls:
                self._closed = True
                self._calls.wait_for(lambda: self._running_calls == 0)
            pending, self._pending = self._pending, {}
            self._subscribers.clear()
            return [
                callback
                for _, call in pending.values()
                for callback in call.finish(
                    None, SteamError("Steam was shut down before the call completed")
                )
            ]

    def _frame_lock(self) -> contextlib.AbstractContextManager[object]:
        """The frame lock, or nothing if this thread's frame already holds it."""
        return contextlib.nullcontext() if self.in_handler() else self._frame

    def _locked_frame(self) -> int | None:
        if self._closed:
            return None
        self._runner = threading.get_ident()
        try:
            return self._run_frame()
        finally:
            self._runner = None

    def _run_frame(self) -> int:
        native, pipe = self.native, self._pipe
        native["SteamAPI_ManualDispatch_RunFrame"](pipe)
        message = CallbackMsg_t()
        dispatched = 0
        errors: list[Exception] = []
        while native["SteamAPI_ManualDispatch_GetNextCallback"](pipe, message):
            # Handlers run before the free: pointer fields point into the message, which
            # FreeLastCallback releases.
            try:
                reached, deliveries = self._read(message)
                dispatched += reached
                for deliver in deliveries:
                    try:
                        deliver()
                    except Exception as error:
                        errors.append(error)
            finally:
                native["SteamAPI_ManualDispatch_FreeLastCallback"](pipe)
        if errors:
            raise ExceptionGroup("callback handlers raised exceptions", errors)
        return dispatched

    def _read(self, message: CallbackMsg_t) -> tuple[bool, list[DoneCallback]]:
        """Copy the message's payload.

        Returns whether it reached a subscriber or a pending call result, and the calls that
        deliver it.
        """
        callback_id, size = message.m_iCallback, message.m_cubParam
        struct = _STRUCTS.get(callback_id)
        if struct is None:
            return False, []
        if size != ctypes.sizeof(struct):
            if callback_id in self._warned_ids:
                return False, []
            self._warned_ids.add(callback_id)
            text = (
                f"skipping callback {callback_id} ({struct.__name__}): Steam sent {size} "
                f"bytes, steamctypes expects {ctypes.sizeof(struct)}. The steam_api library "
                f"may not be from Steamworks SDK {SDK_VERSION}."
            )
            warn = functools.partial(
                warnings.warn, text, SteamWarning, stacklevel=_DELIVERY_STACKLEVEL
            )
            return False, [warn]
        handlers = tuple(self._subscribers.get(struct, ()))
        completes_call = callback_id == _COMPLETED_ID
        if not handlers and not completes_call:
            return False, []
        data = struct.from_buffer_copy(ctypes.string_at(message.m_pubParam, size))
        deliveries: list[DoneCallback] = [functools.partial(h, data) for h in handlers]
        call = self._pending.pop(data.m_hAsyncCall, None) if completes_call else None
        if call is not None:
            deliveries += self._complete(cast(SteamAPICallCompleted_t, data), *call)
        return bool(handlers) or call is not None, deliveries

    def _complete(
        self,
        completed: SteamAPICallCompleted_t,
        struct: type[ctypes.Structure],
        pending: _Pending[Any],
    ) -> list[DoneCallback]:
        """Fetch the result of a completed call and settle it; return its done callbacks."""
        handle = completed.m_hAsyncCall
        expected = (callback_id_of(struct), ctypes.sizeof(struct))
        if (completed.m_iCallback, completed.m_cubParam) != expected:
            message = (
                f"{struct.__name__}: Steam reports call result {completed.m_iCallback} of "
                f"{completed.m_cubParam} bytes, steamctypes expects {expected[0]} of {expected[1]} "
                f"bytes. The steam_api library likely comes from another SDK version than "
                f"{SDK_VERSION}."
            )
            mismatched = ESteamAPICallFailure.k_ESteamAPICallFailureMismatchedCallback
            callbacks = pending.finish(None, CallResultError(mismatched, message))
            if struct not in self._warned_results:
                self._warned_results.add(struct)
                # Delivered after the call is settled: a warning raised as an error then joins
                # the frame's errors instead of leaving the call pending forever.
                warn = functools.partial(
                    warnings.warn, message, SteamWarning, stacklevel=_DELIVERY_STACKLEVEL
                )
                callbacks.append(warn)
            return callbacks
        result = struct()
        failed = ctypes.c_bool()
        fetched = self.native["SteamAPI_ManualDispatch_GetAPICallResult"](
            self._pipe, handle, ctypes.addressof(result), expected[1], expected[0], failed
        )
        if fetched and not failed.value:
            return pending.finish(result, None)
        utils = self.native[ACCESSORS["ISteamUtils"]["user"]]()
        reason = self.native["SteamAPI_ISteamUtils_GetAPICallFailureReason"](utils, handle)
        return pending.finish(None, CallResultError(reason))
