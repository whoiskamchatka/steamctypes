# steamctypes

[![CI](https://github.com/whoiskamchatka/steamctypes/actions/workflows/ci.yml/badge.svg)](https://github.com/whoiskamchatka/steamctypes/actions/workflows/ci.yml)
[![Docs](https://github.com/whoiskamchatka/steamctypes/actions/workflows/docs.yml/badge.svg)](https://whoiskamchatka.github.io/steamctypes/)

Pure-Python bindings for the Steamworks API, built on `ctypes`: no compiled extension and no
runtime dependencies. Install the package, ship the `steam_api` library with your game, and call
Steam from Python.

**Documentation:** [whoiskamchatka.github.io/steamctypes](https://whoiskamchatka.github.io/steamctypes/)

## How it works

- **Generated from the SDK.** The bindings are generated from the Steamworks SDK's description of
  its API and checked against the SDK headers for every supported platform: struct layouts,
  function signatures and exported symbols.
- **Steam's own library.** At runtime steamctypes loads the `steam_api` library your game ships and
  calls it through `ctypes`. It never replaces or works around it.
- **Two layers.** A Pythonic API covers the user and their friends, achievements and stats,
  leaderboards, Steam Cloud, the overlay, the app and its DLC, and the Steam client. `steam.raw`
  has every Steamworks interface a game can reach, with the SDK's names and Python values.
- **No background threads.** Callbacks and call results are delivered when you call
  `run_callbacks()` or wait for a result, on that thread.

## Requirements

- 64-bit CPython 3.11 or newer
- Windows x64, Linux x64 or ARM64, or macOS
- The `steam_api` library from Steamworks SDK 1.65 (`steamctypes.SDK_VERSION`)
- A running Steam client

## Installation

```
pip install steamctypes
```

Then copy the `steam_api` library for each platform from the SDK's `redistributable_bin` folder
next to your game. [Getting started](https://whoiskamchatka.github.io/steamctypes/getting-started/)
lists the files and where steamctypes looks for them.

## Usage

```python
from steamctypes import Steam
from steamctypes.structs import GameOverlayActivated_t

with Steam() as steam:
    print("Hello,", steam.user.name)

    steam.stats.unlock("ACH_WIN_ONE_GAME")
    steam.stats.store()

    board = steam.leaderboards.find("Feet Traveled").wait(timeout=10)
    print("rank:", board.upload(1234).wait(timeout=10).rank)

    @steam.on(GameOverlayActivated_t)
    def overlay_toggled(event: GameOverlayActivated_t) -> None:
        print("overlay open:", bool(event.m_bActive))

    while True:  # your game loop
        steam.run_callbacks()
```

## Testing your game

Steam must be running, and it must know your app id. When the game is not launched from Steam,
put a `steam_appid.txt` with the id in the game's working directory, or set the `SteamAppId`
environment variable. App 480, Spacewar, is Valve's test app; do not ship `steam_appid.txt`.

## Development

```
uv sync
uv run pytest
```

The unit tests run without Steam, the SDK or the `steam_api` library. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the other checks, regenerating the bindings and testing
against a running Steam client.

## The Steamworks SDK is not included

The SDK is proprietary. This repository and its packages contain no SDK headers, metadata or
native libraries. Download the SDK from the
[Steamworks partner site](https://partner.steamgames.com/downloads/list) and use it under Valve's
terms; your game ships the SDK's redistributable library itself.

## License

steamctypes is released under the [Apache License 2.0](LICENSE). The Steamworks SDK is licensed
separately by Valve.

steamctypes is an independent project, not affiliated with, endorsed by or sponsored by Valve
Corporation. Steam and Steamworks are trademarks and/or registered trademarks of Valve Corporation
in the U.S. and/or other countries.
