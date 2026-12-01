# Raw Interfaces

`steam.raw` exposes every Steamworks interface available to an app, such as `ISteamFriends` or
`ISteamUserStats`, including those the User Guide does not cover yet. Methods and parameters keep
the names of the Steamworks API, so the
[Steamworks documentation](https://partner.steamgames.com/doc/api) applies to them:

```python
name = steam.raw.ISteamFriends.GetPersonaName()
found, played = steam.raw.ISteamUserStats.GetStatInt32("NumGames")
on_beta, branch = steam.raw.ISteamApps.GetCurrentBetaName(256)
```

## Coverage

The tables below list every interface and global API of the Steamworks SDK and what steamctypes
covers. "Not yet" marks what steamctypes is meant to cover; "No" marks what lies outside the
`steam_api` flat API, which steamctypes does not plan to cover. Interfaces with a Pythonic API are also documented in the User Guide; the wrappers handle
the common tasks, and the remaining methods of the same interface are available through
`steam.raw`.

### Interfaces

| Interface | `steam.raw` | Pythonic API |
| --- | --- | --- |
| `ISteamUser` | Yes | Partial: [`steam.user`](friends.md) |
| `ISteamFriends` | Yes | Partial: [`steam.friends`](friends.md), [`steam.overlay`](overlay.md) |
| `ISteamUtils` | Yes | Partial: [`steam.utils`](utils.md), [`steam.overlay`](overlay.md) |
| `ISteamApps` | Yes | Partial: [`steam.apps`](apps.md) |
| `ISteamUserStats` | Yes | Partial: [`steam.stats`](stats.md), [`steam.leaderboards`](leaderboards.md) |
| `ISteamRemoteStorage` | Yes | Partial: [`steam.cloud`](cloud.md) |
| `ISteamInventory` | Yes | Not yet |
| `ISteamUGC` | Yes | Not yet |
| `ISteamScreenshots` | Yes | Not yet |
| `ISteamInput` | Yes | Not yet |
| `ISteamController` | Yes | Not yet |
| `ISteamMusic` | Yes | Not yet |
| `ISteamVideo` | Yes | Not yet |
| `ISteamHTMLSurface` | Yes | Not yet |
| `ISteamHTTP` | Yes | Not yet |
| `ISteamParentalSettings` | Yes | Not yet |
| `ISteamRemotePlay` | Yes | Not yet |
| `ISteamTimeline` | Yes | Not yet |
| `ISteamParties` | Yes | Not yet |
| `ISteamNetworking` | Yes | Not yet |
| `ISteamNetworkingSockets` | Yes, except [custom signaling](#caller-implemented-interfaces) | Not yet |
| `ISteamNetworkingMessages` | Yes | Not yet |
| `ISteamNetworkingUtils` | Yes | Not yet |
| `ISteamNetworkingFakeUDPPort` | Yes | Not yet |
| `ISteamMatchmaking` | Yes | Not yet |
| `ISteamMatchmakingServers` | Partial: [server queries](#caller-implemented-interfaces) are not usable | Not yet |
| `ISteamMatchmakingServerListResponse` | [Not yet](#caller-implemented-interfaces) | Not yet |
| `ISteamMatchmakingPingResponse` | [Not yet](#caller-implemented-interfaces) | Not yet |
| `ISteamMatchmakingPlayersResponse` | [Not yet](#caller-implemented-interfaces) | Not yet |
| `ISteamMatchmakingRulesResponse` | [Not yet](#caller-implemented-interfaces) | Not yet |
| `ISteamMatchmakingServerFriendsResponse` | [Not yet](#caller-implemented-interfaces) | Not yet |
| `ISteamNetworkingConnectionSignaling` | [Not yet](#caller-implemented-interfaces) | Not yet |
| `ISteamNetworkingSignalingRecvContext` | [Not yet](#caller-implemented-interfaces) | Not yet |
| `ISteamGameServer` | [Not yet](#game-server-interfaces) | Not yet |
| `ISteamGameServerStats` | [Not yet](#game-server-interfaces) | Not yet |
| `ISteamClient` | [Not yet](#isteamclient) | Not yet |
| `ISteamAppTicket` | [No](#interfaces-outside-the-flat-api) | No |
| `ISteamGameCoordinator` | [No](#interfaces-outside-the-flat-api) | No |

Valve marks `ISteamController` and `ISteamNetworking` as deprecated, in favor of `ISteamInput`
and `ISteamNetworkingSockets`. Both still work and are covered like the others.

### Global APIs

| API | Coverage |
| --- | --- |
| `steam_api.h`: initialization, shutdown, callbacks | Yes: `Steam()`, `run_callbacks()`, `restart_app_if_necessary()` |
| `SteamNetworkingIdentity`, `SteamNetworkingIPAddr` | Yes, as [struct methods](#struct-methods) in `steam.raw` |
| `steamnetworkingtypes.h` | Yes, in `steamctypes.structs` and `steamctypes.enums` |
| `steam_gameserver.h`: game server initialization | [Not yet](#game-server-interfaces) |
| `SteamEncryptedAppTicket` | [No](#interfaces-outside-the-flat-api) |

### Caller-Implemented Interfaces

Some interfaces are implemented by the app rather than by Steam: the app passes Steam a C++ object,
and Steam calls its virtual methods to report results. Server queries in
`ISteamMatchmakingServers` report through the `*Response` interfaces, and custom signaling in
`ISteamNetworkingSockets` works the same way. The methods that take such objects are bound, but
they accept only a raw pointer, and steamctypes does not yet build these objects from Python.

### Game Server Interfaces

`ISteamGameServer`, `ISteamGameServerStats` and the game server accessors of the other interfaces
belong to a game server session, started with `steam_gameserver.h`. steamctypes runs a user
session only and does not start a game server session yet.

### ISteamClient

`steam_api.json` describes `ISteamClient`, but the flat API offers no accessor for it, so
`steam.raw` does not bind it yet.

### Interfaces Outside the Flat API

`ISteamAppTicket` and `ISteamGameCoordinator` exist only as C++ interfaces, with no functions in
the flat API and no description in `steam_api.json`, so the bindings cannot be generated for them.
`SteamEncryptedAppTicket` is a separate library rather than part of `steam_api`.

## Value Conversion

| C API | Python |
| --- | --- |
| Return value and output pointers | The return value, followed by each output, as a tuple; the return value alone when there are no outputs |
| Strings | `str` |
| Steam IDs | `SteamID`, or `int` as input |
| Arrays and buffers | Sequences and `bytes`, with counts filled in; outputs are trimmed to the length Steam reports through a parameter or the return value |
| Output buffers | A capacity argument, such as `256` above |
| Integers | Checked against the C type; out-of-range values raise `ValueError` instead of being truncated |
| Asynchronous calls | A [`CallResult`](callbacks.md#call-results) of the result struct |
| Interface pointers | The interface object, such as the one `CreateFakeUDPPort` returns |

## Struct Methods

Methods of structs are grouped under the struct's name and take the struct as the first argument,
for example `steam.raw.SteamNetworkingMessage_t.Release(message)`.

## Platform Limitations

On x86-64 Linux and Intel macOS, `ISteamParties.GetBeaconLocationData` raises `SteamError`:
`ctypes` cannot pass its struct argument the way the library expects on those platforms.

## Modules

| Module | Contents |
| --- | --- |
| `steamctypes.structs` | Structs and callback structs, as `ctypes.Structure` classes |
| `steamctypes.enums` | Enums, as `IntEnum` and `IntFlag` classes |
| `steamctypes.constants` | Constants |
| `steamctypes.interfaces` | Interface classes |

## Memory Management

Memory is owned by Steam or by the app, as in C:

- Pointer fields of a callback struct are valid only while its handler runs.
- A struct returned by pointer may refer to memory Steam frees later.
- Anything passed to Steam by pointer must stay alive for as long as Steam uses it.

Every call after shutdown raises `SteamError`.
