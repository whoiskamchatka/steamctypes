# steamctypes

Auto-generated, pure-Python Steamworks bindings, built on `ctypes`: no compiled extension and no
runtime dependencies.

> **Status: early development.** The Steam session, callbacks, call results and the raw interface
> layer work, and so does a Pythonic API for the user and their friends, achievements and stats,
> leaderboards, Steam Cloud files, the overlay, the app and its DLC, and the Steam client. The
> package is not published on PyPI yet.

## Requirements

- 64-bit CPython 3.11 or newer
- Windows x64, Linux x64 or ARM64, or macOS
- The `steam_api` library from Steamworks SDK 1.65 (`steamctypes.SDK_VERSION`), which your game
  ships next to it
- A running Steam client

steamctypes looks for the library in the folder of the frozen executable or PyInstaller bundle,
then next to the main script. Pass `lib_path` to `Steam()` or set `STEAMCTYPES_LIB` to use a
specific file or folder instead. The current directory is never searched.

## Usage

```python
from steamctypes import Steam
from steamctypes.structs import PersonaStateChange_t

with Steam() as steam:
    print(steam.raw.ISteamFriends.GetPersonaName())

    @steam.on(PersonaStateChange_t)
    def persona_changed(event: PersonaStateChange_t) -> None:
        print("persona changed:", event.m_ulSteamID)

    call = steam.raw.ISteamUserStats.FindLeaderboard("Feet Traveled")
    print("leaderboard handle:", call.wait(timeout=10).m_hSteamLeaderboard)

    while True:  # your game loop
        steam.run_callbacks()
```

Outside Steam, put a `steam_appid.txt` with your app id next to the game, or call
`restart_app_if_necessary(app_id)` first and exit if it returns `True`.

Callback handlers run on the thread that calls `run_callbacks()` or `CallResult.wait()`;
steamctypes starts no threads of its own.

## The user and their friends

`steam.user` is the user logged in to Steam: `steam_id`, `name`, `state`, `level` and
`logged_on`. `steam.friends.all()` lists their friends with what Steam knows about each, such as
the game they are playing; `steam.friends.get(steam_id)` does the same for any user.
`steam.friends.avatar(steam_id)` returns an avatar as RGBA pixels, once Steam has fetched it, and
`set_rich_presence(key, value)` shows friends what the user is doing.

## Achievements and stats

`steam.stats` reads and changes the achievements and stats the app defines on the Steamworks site,
by their API names. Steam loads them as the session starts, and sends changes to its servers on
`store()`:

```python
steam.stats.unlock("ACH_WIN_ONE_GAME")
steam.stats.set_int("NumGames", steam.stats.get_int("NumGames") + 1)
steam.stats.store()
```

When Steam refuses a change, for example for an unknown name or before the stats have arrived,
the method raises `SteamError`. `global_achievement_percentages()` returns a `CallResult` of a
`dict` from API name to percentage; `CallResult.map(fn)` converts any call result the same way.

## Leaderboards

`steam.leaderboards` finds leaderboards by name. Finding, uploading and downloading are calls to
Steam's servers, so they return a `CallResult`:

```python
board = steam.leaderboards.find("Feet Traveled").wait(timeout=10)
uploaded = board.upload(1234).wait(timeout=10)
print("rank", uploaded.rank)
for entry in board.entries(1, 10).wait(timeout=10):
    print(entry.rank, entry.user, entry.score)
```

`entries_around_user()`, `friend_entries()` and `user_entries(users)` download other ranges.

## Steam Cloud

`steam.cloud` reads and writes the app's files in the user's Steam Cloud by name. Steam keeps a
copy on the computer and syncs it with the cloud:

```python
if steam.cloud.exists("save1.dat"):
    print("saved:", steam.cloud.read("save1.dat"))
with steam.cloud.batch():  # synced together
    steam.cloud.write("save1.dat", b"level 3")
    steam.cloud.write("settings.ini", b"volume=80\n")
```

Reading or deleting a missing file raises `FileNotFoundError`; a write Steam refuses raises
`SteamError`.

## The overlay, the app and the Steam client

- `steam.overlay` opens the Steam overlay on a dialog, a user's profile, a web page or the store
  page of an app, and places Steam's notifications.
- `steam.apps` has the app id, build, language and beta branch, the app's DLC, and the apps and
  DLC the user owns or has installed.
- `steam.utils` has the user's country and the server time, tells whether the game runs in Big
  Picture, in VR or on a Steam Deck, and shows the gamepad keyboards.

## Raw interfaces

`steam.raw` has an attribute for every Steamworks interface a user session can reach, such as
`ISteamFriends` or `ISteamUserStats`. Methods and parameters keep the names of the Steamworks API,
so the [Steamworks documentation](https://partner.steamgames.com/doc/api) applies to them. Values
are converted both ways:

- A method returns its result, then everything Steam writes through pointers, as a tuple.
- Strings are `str`, Steam IDs `SteamID` (or `int` going in), arrays and buffers Python sequences
  and `bytes`. Their counts are filled in, and outputs stop at the length Steam reports through a
  parameter or the return value.
- Integers are checked against their C type instead of being truncated.
- Methods that return a call result return a `CallResult`.
- Methods that return an interface, such as `CreateFakeUDPPort`, return its interface object.

The methods of structs are under the struct's name and take the struct first, for example
`steam.raw.SteamNetworkingMessage_t.Release(message)`.

Structs, enums, constants and the interface classes live in `steamctypes.structs`,
`steamctypes.enums`, `steamctypes.constants` and `steamctypes.interfaces`.

Memory stays Steam's or yours, as in C: pointer fields of a callback struct are valid only while its
handler runs, a struct a method returns by pointer may point into memory Steam frees later, and
whatever you pass Steam a pointer to must stay alive as long as Steam uses it.

## The Steamworks SDK is not included

The SDK is proprietary. This repository and its packages contain no SDK headers, metadata or
native libraries. Download the SDK from the
[Steamworks partner site](https://partner.steamgames.com/downloads/list) and use it under Valve's
terms; your game ships the SDK's redistributable library itself.

## License

steamctypes's own source code is released under the [Apache License 2.0](LICENSE). The
Steamworks SDK is licensed separately by Valve.

steamctypes is an independent project, not affiliated with, endorsed by or sponsored by Valve
Corporation. Steam and Steamworks are trademarks and/or registered trademarks of Valve Corporation
in the U.S. and/or other countries.
