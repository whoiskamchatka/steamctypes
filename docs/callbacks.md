# Callbacks and Call Results

Steam reports events and responses from its servers through a queue. steamctypes reads the queue
only when the app calls `steam.run_callbacks()` or waits for a call result, and runs handlers on
that thread; it starts no threads of its own.

## Callbacks

A callback is a struct Steam posts when something happens, such as `PersonaStateChange_t` when a
user's name or status changes. Callback structs are in `steamctypes.structs`, with the names and
fields of the Steamworks API; the
[Steamworks documentation](https://partner.steamgames.com/doc/api) describes each one.

### Subscribing

Subscribe a handler with the `steam.on()` decorator and remove it with `steam.off()`:

```python
from steamctypes.structs import GameOverlayActivated_t


@steam.on(GameOverlayActivated_t)
def overlay_toggled(event: GameOverlayActivated_t) -> None:
    app.paused = bool(event.m_bActive)


# When the handler is no longer needed:
steam.off(GameOverlayActivated_t, overlay_toggled)
```

`on()` raises `TypeError` for a struct that is not a callback. Callbacks without a subscriber are
discarded.

!!! warning
    Pointer fields of a callback struct are valid only while the handler runs. Copy the data the
    app needs before returning.

### Errors in Handlers

`run_callbacks()` returns the number of callbacks delivered to a handler or a call result. If
handlers raise, the rest of the frame is still delivered, and the exceptions are then raised
together as an `ExceptionGroup`.

Handlers cannot shut Steam down or wait for a call result; both raise `SteamError`.

## Call Results

Requests to Steam's servers, such as finding a leaderboard, return a `CallResult` immediately. Its
value arrives in a later frame:

```python
call = steam.leaderboards.find("Feet Traveled")

# Block until the result arrives, running frames meanwhile:
board = call.wait(timeout=10)

# Or poll from the main loop:
if call.done():
    board = call.result()

# Or register a function to run on completion:
call.add_done_callback(lambda done: print(done.result()))
```

| Method | Behavior |
| --- | --- |
| `wait(timeout)` | Runs frames until the result arrives, delivering other callbacks too; raises `TimeoutError` when the timeout expires |
| `done()` | Whether the result has arrived |
| `result()` | Returns the value; raises `SteamError` before completion, or the call's error if it failed |
| `add_done_callback(fn)` | Calls `fn` with the `CallResult` on completion, or immediately if already complete |
| `map(fn)` | Returns a `CallResult` of `fn` applied to the value |

A call that Steam reports as failed raises `CallResultError`, whose `reason` is the
`ESteamAPICallFailure` code. On shutdown, pending calls fail with `SteamError`, and their done
callbacks run after Steam has shut down.

## Threading

Frames run on whichever thread calls `run_callbacks()` or `wait()`. A frame running on another
thread finishes before a new one starts, so handlers never run concurrently. Most apps call
steamctypes from a single thread and need no further consideration.
