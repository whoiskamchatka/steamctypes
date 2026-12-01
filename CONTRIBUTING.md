# Contributing

## Setup

steamctypes uses [uv](https://docs.astral.sh/uv/). Install the development environment with:

```
uv sync
```

Unit tests and the other checks need neither Steam nor the Steamworks SDK:

```
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest
uv run python -m tools.generator --verify
```

`--verify` checks that `src/steamctypes/_generated` matches what the generator made, without the
SDK. To build the documentation site into `site/`, or serve it while you edit:

```
uv run --group docs mkdocs build --strict
uv run --group docs mkdocs serve
```

## Layout

- `src/steamctypes/`: the package. The runtime and the high-level API are written by hand.
- `src/steamctypes/_generated/`: the bindings the generator makes from the SDK. Never edit them by
  hand: change the generator or `tools/generator/overrides.toml`, then regenerate.
- `tools/`: maintainer tooling, not shipped: the SDK lock, the generator, the ABI probe and a check
  against a running Steam client.
- `docs/`: the documentation site.

## The Steamworks SDK

Regenerating and the ABI probe need the SDK. Copy the contents of its `sdk` folder to
`vendor/steamworks/`, which git ignores, or set `STEAMWORKS_SDK_PATH`. `sdk.lock` pins the SDK
version and the hashes of its files:

```
uv run python -m tools.sdk check
```

Regenerate the bindings, or only compare them with the ones on disk:

```
uv run python -m tools.generator
uv run python -m tools.generator --check
```

The ABI probe compiles the SDK headers with clang for each platform and records struct layouts,
function signatures and exports in `tools/abi/snapshots/`, which the tests compare with the
bindings. It needs LLVM; set `CLANG` if clang is not on the `PATH`:

```
uv run python -m tools.abi
uv run python -m tools.abi --check
```

To update the SDK, replace it in `vendor/steamworks/`, run `uv run python -m tools.sdk lock`,
regenerate, and run the ABI probe.

## Against a running Steam client

`tools/live_check.py` runs the high-level API against the Steam client, as the logged-in user and
with the library from the local SDK. By default it only reads; `--write` also changes the account
and puts back what it can, using Spacewar, app 480:

```
uv run python -m tools.live_check
uv run python -m tools.live_check --write
```

## Rules

- Never commit or package Valve's files: SDK headers, `steam_api.json` or the redistributable
  libraries. Test fixtures are written by hand.
- Never copy comments or documentation from the SDK; link to the
  [Steamworks documentation](https://partner.steamgames.com/doc/api) instead.
- Never imply that the project is affiliated with Valve.
- steamctypes always talks to Steam through the user's `steam_api` library, never around it.

## Code and commits

- pyright runs in strict mode, and ruff formats the code.
- Test real use cases. Unit tests run without Steam, the SDK or the `steam_api` library. Struct
  sizes and offsets differ by platform, so tests take them from `ctypes`, not from numbers.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/). Regenerated
  bindings go in their own `chore(generated): ...` commit after the generator change.
- Pull requests are merged with Rebase and merge, so each commit must pass the checks on its own.
