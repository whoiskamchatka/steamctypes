# Contributing

## Development Setup

steamctypes uses [uv](https://docs.astral.sh/uv/). Install the development environment with:

```
uv sync
```

The checks below need neither Steam nor the Steamworks SDK, and CI runs all of them:

```
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest
uv run python -m tools.generator --verify
```

`--verify` confirms that `src/steamctypes/_generated` matches the generator's manifest, without
the SDK. CI also builds the package and checks that it contains no SDK files:

```
uv build
uv run python -m tools.check_dist dist
```

## Repository Layout

| Path | Contents |
| --- | --- |
| `src/steamctypes/` | The package: the hand-written runtime and high-level API |
| `src/steamctypes/_generated/` | Bindings generated from the SDK; never edited by hand |
| `tools/` | Maintainer tooling, not shipped: SDK lock, generator, ABI probe, live check |
| `tests/` | Unit tests, which run without Steam, the SDK or the `steam_api` library |
| `docs/` | The documentation site |

## Regenerating the Bindings

Regeneration requires the Steamworks SDK. Copy the contents of its `sdk` folder to
`vendor/steamworks/`, which git ignores, or set `STEAMWORKS_SDK_PATH`. `sdk.lock` pins the SDK
version and the hashes of its files:

```
uv run python -m tools.sdk check
```

Then regenerate the bindings, or compare them with the files on disk:

```
uv run python -m tools.generator
uv run python -m tools.generator --check
```

To change the generated code, edit the generator or `tools/generator/overrides.toml` and
regenerate. [Architecture](https://whoiskamchatka.github.io/steamctypes/architecture/) describes
how the generator works.

## ABI Verification

The ABI probe compiles the SDK headers with clang for each platform and records struct layouts,
function signatures and exports in `tools/abi/snapshots/`, which the tests compare with the
bindings. It requires LLVM; set `CLANG` if clang is not on the `PATH`:

```
uv run python -m tools.abi
uv run python -m tools.abi --check
```

## Updating the SDK

1. Replace the SDK in `vendor/steamworks/`.
2. Update the lock: `uv run python -m tools.sdk lock`.
3. Regenerate the bindings: `uv run python -m tools.generator`.
4. Record new snapshots: `uv run python -m tools.abi`.
5. Run the checks above, fix the Pythonic API where they fail, and release a new minor version.

## Releasing

Each release is built for one SDK version. The version follows Semantic Versioning: a new SDK or
new features raise the minor version, bug fixes the patch version.

1. Set `__version__` in `src/steamctypes/__init__.py`, add the release to the compatibility
   table in `docs/versions.md`, and describe it in a new section of `CHANGELOG.md`.
2. Tag the release with the SDK version in the tag message, and push the tag:
   `git tag -a v0.1.0 -m "Steamworks SDK 1.65"`, then `git push origin v0.1.0`. The release
   workflow builds the package, checks it for SDK files and publishes it to TestPyPI, then PyPI.
3. Title the GitHub release with both versions, such as "steamctypes 0.1.0 (Steamworks SDK
   1.65)", and use the release's section of `CHANGELOG.md` as its notes.

## Live Testing

`tools/live_check.py` runs the high-level API against the running Steam client, as the logged-in
user, with the library from the local SDK. By default it only reads; `--write` also modifies the
account and restores what it can, using Spacewar, app 480:

```
uv run python -m tools.live_check
uv run python -m tools.live_check --write
```

## Documentation

Build the documentation site into `site/`, or serve it with live reload while editing:

```
uv run --group docs mkdocs build --strict
uv run --group docs mkdocs serve
```

## Legal Requirements

- Never commit or package Valve's files: SDK headers, `steam_api.json` or the redistributable
  libraries. Test fixtures are written by hand.
- Never copy comments or documentation from the SDK; link to the
  [Steamworks documentation](https://partner.steamgames.com/doc/api) instead.
- Never imply that the project is affiliated with Valve.
- steamctypes always communicates with Steam through the app's `steam_api` library, never around
  it.

## Code Style and Commits

- pyright runs in strict mode, and ruff formats the code.
- Tests cover real use cases. Struct sizes and offsets differ by platform, so tests take them from
  `ctypes`, never from literal numbers.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/). Regenerated
  bindings go in a separate `chore(generated): ...` commit after the generator change.
- Pull requests are merged with Rebase and merge, so each commit must pass the checks on its own.
