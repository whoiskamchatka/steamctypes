"""Fail if a built wheel or sdist contains files from the Steamworks SDK."""

import argparse
import sys
import tarfile
import zipfile
from collections.abc import Iterable
from pathlib import Path, PurePosixPath

# Valve's API description, its headers and the redistributable libraries.
_FORBIDDEN_NAMES = frozenset({"steam_api.json"})
_FORBIDDEN_SUFFIXES = frozenset({".h", ".dll", ".so", ".dylib", ".lib"})


def members(archive: Path) -> list[str]:
    if archive.name.endswith(".whl"):
        with zipfile.ZipFile(archive) as wheel:
            return wheel.namelist()
    with tarfile.open(archive) as sdist:
        return sdist.getnames()


def forbidden(names: Iterable[str]) -> list[str]:
    found: list[str] = []
    for name in names:
        path = PurePosixPath(name)
        # Shared libraries may carry a version after the suffix, as in libsteam_api.so.1.
        if path.name in _FORBIDDEN_NAMES or _FORBIDDEN_SUFFIXES.intersection(path.suffixes):
            found.append(name)
    return found


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m tools.check_dist", description=__doc__)
    parser.add_argument("folder", type=Path, help="the folder uv build wrote to")
    folder: Path = parser.parse_args().folder
    wheels, sdists = sorted(folder.glob("*.whl")), sorted(folder.glob("*.tar.gz"))
    if not wheels or not sdists:
        print(f"error: {folder} needs a wheel and an sdist", file=sys.stderr)
        return 1
    archives = [*wheels, *sdists]
    failed = False
    for archive in archives:
        if found := forbidden(members(archive)):
            failed = True
            print(f"{archive.name} contains Steamworks SDK files:", file=sys.stderr)
            for name in found:
                print(f"  {name}", file=sys.stderr)
    if not failed:
        print(f"no Steamworks SDK files in {', '.join(a.name for a in archives)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
