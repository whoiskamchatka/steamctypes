# Changelog

Notable changes in each release of steamctypes, with the Steamworks SDK it is built for.

## 0.1.0 (Steamworks SDK 1.65)

The first release.

### Added

- The Steam session: `Steam()` finds the `steam_api` library, checks that it matches SDK 1.65 and
  initializes Steam with the SDK's interface versions. It shuts down with `shutdown()`, at the end
  of a `with` block or when the interpreter exits. `restart_app_if_necessary()` relaunches the app
  through Steam.
- Callbacks with `Steam.on()`, `Steam.off()` and `Steam.run_callbacks()`, and asynchronous call
  results as `CallResult` with `wait()`, `done()`, `result()`, `add_done_callback()` and `map()`.
  Both are delivered on the app's own thread.
- A Pythonic API:
  - `steam.user` and `steam.friends`: the current user, friends, profiles, avatars and rich
    presence.
  - `steam.stats`: achievements, stats and global achievement percentages.
  - `steam.leaderboards`: finding, creating, uploading to and downloading from leaderboards.
  - `steam.cloud`: Steam Cloud files, write batches and the quota.
  - `steam.overlay`: overlay dialogs, profiles, web and store pages, and notification placement.
  - `steam.apps`: the app, its DLC, ownership, installation and launch parameters.
  - `steam.utils`: the Steam client, the device and the on-screen keyboards.
- `steam.raw`: every method of the 26 Steamworks interfaces a user session reaches, and the methods
  of structs such as `SteamNetworkingIdentity`, with Python values in and out.
- The modules `steamctypes.structs`, `steamctypes.enums`, `steamctypes.constants` and
  `steamctypes.interfaces`, the `SteamID` type, and the `SteamError` exceptions and `SteamWarning`.
- Support for 64-bit CPython 3.11 and newer on Windows x64, Linux x64 and ARM64, and macOS.
