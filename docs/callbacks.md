# Callbacks and call results

Steam reports events and answers from its servers through a queue. steamctypes reads the queue
only when you call `steam.run_callbacks()` or wait for a call result, and runs handlers on that
thread; it starts no threads of its own.

## Callbacks

A callback is a struct Steam posts when something happens, such as `PersonaStateChange_t` when a
user's name or status changes. The structs live in `steamctypes.structs`, with the names and
fields of the Steamworks API; the
[Steamworks documentation](https://partner.steamgames.com/doc/api) describes each one.

Subscribe a handler with the `steam.on()` decorator and remove it with `steam.off()`:

```python
from steamctypes.structs import GameOverlayActivated_t


@steam.on(GameOverlayActivated_t)
def overlay_toggled(event: GameOverlayActivated_t) -> None:
    game.paused = bool(event.m_bActive)


# Later, when the handler is no longer needed:
steam.off(GameOverlayActivated_t, overlay_toggled)
```

`on()` raises `TypeError` for a struct that is not a callback. Callbacks without a subscriber are
dropped.

!!! warning
    Pointer fields of a callback struct are valid only while the handler runs. Copy what you need
    before returning.

`run_callbacks()` returns how many callbacks reached a handler or a call result. When handlers
raise, the rest of the frame is still delivered, then their exceptions are raised together as an
`ExceptionGroup`.

A handler cannot shut Steam down or wait for a call result: both raise `SteamError` there.

## Call results

Some requests go to Steam's servers, such as finding a leaderboard. They return a `CallResult`
at once, and its value arrives in a later frame.

```python
call = steam.leaderboards.find("Feet Traveled")

# Block until it arrives, running frames meanwhile:
board = call.wait(timeout=10)

# Or check from the game loop:
if call.done():
    board = call.result()

# Or get called when it arrives:
call.add_done_callback(lambda done: print(done.result()))
```

- `wait()` runs frames until the result arrives, so it delivers other callbacks too. It raises
  `TimeoutError` when the timeout passes first.
- `result()` returns the value, raises `SteamError` before the result has arrived, and raises
  the call's error if it failed.
- A call that Steam reports as failed raises `CallResultError`, whose `reason` is the
  `ESteamAPICallFailure` code.
- `map(fn)` returns a `CallResult` of `fn` applied to the value.

When Steam shuts down, pending calls fail with `SteamError`, and their done callbacks run after
Steam has shut down.

## Threads

Frames run on whichever thread calls `run_callbacks()` or `wait()`. A frame that another thread
is running finishes before a new one starts, so handlers never run at the same time. Most games
call everything from one thread and need not think about this.
