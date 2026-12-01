# Getting started

## Install

```
pip install steamctypes
```

## The steam_api library

steamctypes needs the `steam_api` library from the `redistributable_bin` folder of Steamworks SDK
1.65. Put the one for each platform next to your game:

| Platform | SDK file |
| --- | --- |
| Windows x64 | `redistributable_bin/win64/steam_api64.dll` |
| Linux x64 | `redistributable_bin/linux64/libsteam_api.so` |
| Linux ARM64 | `redistributable_bin/linuxarm64/libsteam_api.so` |
| macOS | `redistributable_bin/osx/libsteam_api.dylib` |

steamctypes looks for it in this order:

1. `lib_path`, if you pass it to `Steam()`: the file or its folder.
2. The `STEAMCTYPES_LIB` environment variable: the file or its folder.
3. The folder of the frozen executable, then the PyInstaller bundle, then the folder of the main
   script.

A path from 1 or 2 is the only place looked, so a wrong path fails instead of loading another
library. The current directory is never searched, so a library planted there is never loaded.

A library that lacks functions of SDK 1.65 raises `IncompatibleLibraryError`. One that has them
all but is not the SDK 1.65 file only warns with `SteamWarning`, since struct layouts may differ
between SDK versions.

## The app id

Steam needs to know which app is running. When Steam launches the game, it knows. During
development, put a `steam_appid.txt` with your app id in the game's working directory, or set the
`SteamAppId` environment variable before starting the session; 480 is Spacewar, Valve's test app.
Do not ship `steam_appid.txt`.

To make sure the game always runs through Steam, call `restart_app_if_necessary()` before
starting the session. When it returns `True`, Steam is relaunching the game, so exit:

```python
import sys

from steamctypes import restart_app_if_necessary

if restart_app_if_necessary(480):
    sys.exit()
```

## The session

`Steam()` starts the Steamworks session of the process; `shutdown()` ends it, and so does leaving
a `with` block. A process gets one session: once it has shut down, Steam cannot be initialized
again. A failed start does not use it up.

```python
from steamctypes import NoSteamClientError, Steam

try:
    steam = Steam()
except NoSteamClientError:
    print("Start Steam and log in first.")
    raise

with steam:
    print(steam.user.name, steam.user.steam_id)
```

Starting raises `NoSteamClientError` when no logged-in Steam client is running,
`VersionMismatchError` when the client is too old for SDK 1.65, and `SteamInitError` for the
other failures, with Steam's message. A session still open when the interpreter exits is shut
down then.

The `steam_api` library may print a few lines of its own to stdout as it starts, including the
user's Steam ID.

## The game loop

Steam queues callbacks and call results until the game asks for them. Call
`run_callbacks()` once a frame:

```python
with Steam() as steam:
    while running:
        steam.run_callbacks()
        update()
        draw()
```

See [Callbacks and call results](callbacks.md) for what it delivers.

## Areas of the API

The session has an attribute for each area of the API:

| Attribute | Guide |
| --- | --- |
| `steam.user`, `steam.friends` | [The user and their friends](friends.md) |
| `steam.stats` | [Achievements and stats](stats.md) |
| `steam.leaderboards` | [Leaderboards](leaderboards.md) |
| `steam.cloud` | [Steam Cloud](cloud.md) |
| `steam.overlay` | [The overlay](overlay.md) |
| `steam.apps` | [The app and its DLC](apps.md) |
| `steam.utils` | [The Steam client](utils.md) |
| `steam.raw` | [Raw interfaces](raw.md) |

Methods raise `SteamError` when Steam refuses a request, and every method raises it after
shutdown.
