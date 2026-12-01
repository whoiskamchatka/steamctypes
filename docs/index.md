# steamctypes

steamctypes provides pure-Python bindings for the Steamworks API, built on `ctypes`. It has no
compiled extension and no runtime dependencies: an app installs the package, ships the `steam_api`
library from the Steamworks SDK, and calls Steam through it.

```python
from steamctypes import Steam

with Steam() as steam:
    print("Hello,", steam.user.name)
    steam.stats.unlock("ACH_WIN_ONE_GAME")
    steam.stats.store()

    while True:  # the app's main loop
        steam.run_callbacks()
```

## Features

- **Pythonic API.** Users and friends, achievements and stats, leaderboards, Steam Cloud, the
  overlay, apps and DLC, and client utilities, with Python types and exceptions.
- **Complete raw bindings.** Every Steamworks interface available to an app, under the names of
  the Steamworks API, with values converted to and from Python.
- **Callbacks and call results.** Delivered on the app's own thread; steamctypes starts no threads.
- **Verified against the SDK.** Struct layouts, function signatures and exported symbols are
  checked against the SDK headers for every supported platform.

## Requirements

- 64-bit CPython 3.11 or newer
- Windows x64, Linux x64 or ARM64, or macOS
- The `steam_api` library from Steamworks SDK 1.65 (`steamctypes.SDK_VERSION`)
- A running Steam client

## Next Steps

- [Getting Started](getting-started.md): installation, required files and the first session.
- [User Guide](callbacks.md): callbacks and each area of the API.
- [API Reference](reference.md): the session, call results, types and exceptions.
- [Architecture](architecture.md): how the bindings are generated and verified.
- [Versions](versions.md): which SDK each release supports, and the versioning policy.
- [Changelog](changelog.md): what changed in each release.
- [Contributing](contributing.md): development setup and regenerating the bindings.

## Legal

The Steamworks SDK is proprietary and is not included: steamctypes contains no SDK headers,
metadata or native libraries. Download the SDK from the
[Steamworks partner site](https://partner.steamgames.com/downloads/list) and use it under Valve's
terms; each app ships the SDK's redistributable library itself.

steamctypes is released under the Apache License 2.0. It is an independent project, not
affiliated with, endorsed by or sponsored by Valve Corporation. Steam and Steamworks are
trademarks and/or registered trademarks of Valve Corporation in the U.S. and/or other countries.
