# steamctypes

[![CI](https://github.com/whoiskamchatka/steamctypes/actions/workflows/ci.yml/badge.svg)](https://github.com/whoiskamchatka/steamctypes/actions/workflows/ci.yml)
[![Docs](https://github.com/whoiskamchatka/steamctypes/actions/workflows/docs.yml/badge.svg)](https://whoiskamchatka.github.io/steamctypes/)

Pure-Python bindings for the Steamworks API, built on `ctypes`: no compiled extension and no
runtime dependencies. Install the package, ship the `steam_api` library with your app, and call
Steam from Python.

**Documentation:** [whoiskamchatka.github.io/steamctypes](https://whoiskamchatka.github.io/steamctypes/)

## How It Works

- **Generated from the SDK.** A generator turns the SDK's description of its API,
  `steam_api.json`, into Python: structs, enums, constants, `ctypes` prototypes and interface
  classes. The generated code is committed, so neither you nor CI need the SDK, and it is checked
  against the SDK headers for every supported platform: struct layouts, function signatures and
  exported symbols.
- **Steam's own library.** At runtime steamctypes loads the `steam_api` library your app ships and
  calls it through `ctypes`. It never replaces or works around it.
- **Two layers.** A Pythonic API covers users and friends, achievements and stats, leaderboards,
  Steam Cloud, the overlay, apps and DLC, and client utilities. `steam.raw` exposes every
  Steamworks interface available to an app, with the SDK's names and Python values.
- **No background threads.** Callbacks and call results are delivered when you call
  `run_callbacks()` or wait for a result, on that thread.

See [Architecture](https://whoiskamchatka.github.io/steamctypes/architecture/) for details.

## Requirements

- 64-bit CPython 3.11 or newer
- Windows x64, Linux x64 or ARM64, or macOS
- The `steam_api` library from Steamworks SDK 1.65 (`steamctypes.SDK_VERSION`)
- A running Steam client

## Installation

```
pip install steamctypes
```

steamctypes needs two files besides your code, and each must be in the right folder:

```
my_app/
├── main.py            # the script you run: python main.py
├── steam_api64.dll    # the steam_api library, next to the script
└── steam_appid.txt    # your app id, for development only
```

- **The `steam_api` library** from the SDK's `redistributable_bin` folder: `steam_api64.dll` on
  Windows, `libsteam_api.so` on Linux (x64 or ARM64), `libsteam_api.dylib` on macOS. steamctypes
  looks for it next to the main script or the frozen executable, never in the current directory;
  pass `lib_path` to `Steam()` or set `STEAMCTYPES_LIB` to use another place.
- **`steam_appid.txt`**, holding only your app id, while the app is not launched from Steam.
  Steam reads it from the working directory, so run the app from its own folder. Use 480,
  Spacewar, to try things out, and do not ship the file.

Steam itself must be running and logged in.
[Getting Started](https://whoiskamchatka.github.io/steamctypes/getting-started/) covers the
details.

## Usage

Start a session with `Steam()`. It loads the `steam_api` library, connects to the running Steam
client, and shuts down when the `with` block ends:

```python
from steamctypes import Steam

with Steam() as steam:
    print("Hello,", steam.user.name)
```

Each area of the API is an attribute of the session: `user`, `friends`, `stats`, `leaderboards`,
`cloud`, `overlay`, `apps` and `utils`. Calls answered by the local Steam client return at once:

```python
steam.stats.unlock("ACH_WIN_ONE_GAME")
steam.stats.store()
```

Requests that go to Steam's servers return a `CallResult`. `wait()` blocks until the answer
arrives; a main loop can check `done()` each frame instead:

```python
board = steam.leaderboards.find("Feet Traveled").wait(timeout=10)
uploaded = board.upload(1234).wait(timeout=10)
print("new rank:", uploaded.rank)
```

Steam reports events through callbacks. Subscribe a handler with `steam.on()`, and call
`run_callbacks()` once a frame so that Steam can deliver them:

```python
from steamctypes.structs import GameOverlayActivated_t


@steam.on(GameOverlayActivated_t)
def overlay_toggled(event: GameOverlayActivated_t) -> None:
    app.paused = bool(event.m_bActive)


while app.running:
    steam.run_callbacks()
    app.update()
```

Whatever the Pythonic API does not cover yet is in `steam.raw`, under the names of the Steamworks
API:

```python
found, played = steam.raw.ISteamUserStats.GetStatInt32("NumGames")
```

## Development

Set up the environment and run the checks; none of them needs Steam, the SDK or the `steam_api`
library:

```
uv sync
uv run ruff check .
uv run pyright
uv run pytest
```

### Regenerating the Bindings

Maintainers regenerate `src/steamctypes/_generated` from the Steamworks SDK; the generated files
are never edited by hand. Copy the contents of the SDK's `sdk` folder to `vendor/steamworks/`, or
set `STEAMWORKS_SDK_PATH`, then:

```
uv run python -m tools.sdk check       # the SDK matches sdk.lock
uv run python -m tools.generator       # regenerate the bindings
uv run python -m tools.abi --check     # compare with the SDK headers (needs LLVM)
```

To move to a new SDK version, run `uv run python -m tools.sdk lock` first, and
`uv run python -m tools.abi` to record its struct layouts and signatures.
[CONTRIBUTING.md](CONTRIBUTING.md) covers the full workflow, the remaining checks and the project's
rules.

## Steamworks SDK

The Steamworks SDK is proprietary and is not included: this repository and its packages contain
no SDK headers, metadata or native libraries. Download the SDK from the
[Steamworks partner site](https://partner.steamgames.com/downloads/list) and use it under Valve's
terms; your app ships the SDK's redistributable library itself.

## License

steamctypes is released under the [Apache License 2.0](LICENSE). The Steamworks SDK is licensed
separately by Valve.

steamctypes is an independent project, not affiliated with, endorsed by or sponsored by Valve
Corporation. Steam and Steamworks are trademarks and/or registered trademarks of Valve Corporation
in the U.S. and/or other countries.
