# steamctypes

Auto-generated, pure-Python Steamworks bindings, built on `ctypes`: no compiled extension and no
runtime dependencies. The game ships the `steam_api` library from the Steamworks SDK, and
steamctypes calls Steam through it.

```python
from steamctypes import Steam

with Steam() as steam:
    print("Hello,", steam.user.name)
    steam.stats.unlock("ACH_WIN_ONE_GAME")
    steam.stats.store()

    while True:  # your game loop
        steam.run_callbacks()
```

## What it covers

- A Pythonic API for the user and their friends, achievements and stats, leaderboards, Steam
  Cloud files, the overlay, the app and its DLC, and the Steam client.
- Callbacks and asynchronous call results, delivered on your own thread.
- Every Steamworks interface a game can reach, as [raw interfaces](raw.md) with the names of the
  Steamworks API and Python values.

## Requirements

- 64-bit CPython 3.11 or newer
- Windows x64, Linux x64 or ARM64, or macOS
- The `steam_api` library from Steamworks SDK 1.65 (`steamctypes.SDK_VERSION`), which your game
  ships next to it
- A running Steam client

Start with [Getting started](getting-started.md).

## The Steamworks SDK is not included

The SDK is proprietary. steamctypes contains no SDK headers, metadata or native libraries.
Download the SDK from the [Steamworks partner site](https://partner.steamgames.com/downloads/list)
and use it under Valve's terms; your game ships the SDK's redistributable library itself.

steamctypes is an independent project, not affiliated with, endorsed by or sponsored by Valve
Corporation. Steam and Steamworks are trademarks and/or registered trademarks of Valve Corporation
in the U.S. and/or other countries.
