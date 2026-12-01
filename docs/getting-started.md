# Getting Started

## Installation

```
pip install steamctypes
```

## Project Layout

Besides the app's code, steamctypes needs two files, and each must be in the right folder for the
session to start:

```
my_app/
├── main.py            # the script you run: python main.py
├── steam_api64.dll    # the steam_api library, next to the script
└── steam_appid.txt    # the app id, for development only
```

!!! warning "Run the app from its own folder"
    steamctypes looks for the library next to the main script, and Steam reads `steam_appid.txt`
    from the working directory. Running `python main.py` inside `my_app/` puts both where they
    belong; running it from another folder, or from an IDE that starts elsewhere, does not.

### The steam_api Library

Copy the library for each platform from the `redistributable_bin` folder of Steamworks SDK 1.65:

| Platform | SDK file |
| --- | --- |
| Windows x64 | `redistributable_bin/win64/steam_api64.dll` |
| Linux x64 | `redistributable_bin/linux64/libsteam_api.so` |
| Linux ARM64 | `redistributable_bin/linuxarm64/libsteam_api.so` |
| macOS | `redistributable_bin/osx/libsteam_api.dylib` |

steamctypes searches for it in this order:

1. The `lib_path` argument of `Steam()`: the file or its folder.
2. The `STEAMCTYPES_LIB` environment variable: the file or its folder.
3. The folder of the frozen executable, then the PyInstaller bundle, then the folder of the main
   script.

A path given by 1 or 2 is the only location searched, so a wrong path fails instead of loading
another library. The current directory is never searched, which keeps a library planted there
from being loaded. When freezing the app with PyInstaller, include the library in the bundle, for
example with `--add-binary steam_api64.dll:.`.

A library missing any function of SDK 1.65 raises `IncompatibleLibraryError`. A library that has
every function but differs from the SDK 1.65 file issues a `SteamWarning`, since struct layouts
may differ between SDK versions.

### steam_appid.txt

Steam must know which app is running. When Steam launches the app, it does. During development,
place a `steam_appid.txt` containing only the app id in the working directory, or set the
`SteamAppId` environment variable before starting the session. App 480, Spacewar, is Valve's test
app. Do not ship `steam_appid.txt`.

## Launching Through Steam

To ensure the app always runs through Steam, call `restart_app_if_necessary()` before starting the
session. When it returns `True`, Steam is relaunching the app and the current process must exit:

```python
import sys

from steamctypes import restart_app_if_necessary

if restart_app_if_necessary(480):
    sys.exit()
```

## Starting a Session

`Steam()` starts the Steamworks session of the process. `shutdown()` ends it, as does leaving a
`with` block; a session still open when the interpreter exits is shut down then.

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

Each process has a single session: after shutdown, Steam cannot be initialized again. A failed
start does not count.

| Exception | Cause |
| --- | --- |
| `NoSteamClientError` | No running, logged-in Steam client |
| `VersionMismatchError` | The Steam client does not support the interface versions of SDK 1.65 |
| `SteamInitError` | Any other initialization failure, with Steam's message |

The `steam_api` library may print a few lines to stdout as it starts, including the user's Steam
ID.

## The Main Loop

Steam queues callbacks and call results until the app requests them. Call `run_callbacks()` once
per frame:

```python
with Steam() as steam:
    while running:
        steam.run_callbacks()
        update()
        draw()
```

[Callbacks and Call Results](callbacks.md) describes what it delivers.

## API Areas

The session exposes each area of the API as an attribute:

| Attribute | Guide |
| --- | --- |
| `steam.user`, `steam.friends` | [Users and Friends](friends.md) |
| `steam.stats` | [Achievements and Stats](stats.md) |
| `steam.leaderboards` | [Leaderboards](leaderboards.md) |
| `steam.cloud` | [Steam Cloud](cloud.md) |
| `steam.overlay` | [Overlay](overlay.md) |
| `steam.apps` | [Apps and DLC](apps.md) |
| `steam.utils` | [Utilities](utils.md) |
| `steam.raw` | [Raw Interfaces](raw.md) |

Methods raise `SteamError` when Steam rejects a request, and every method raises it after
shutdown.
