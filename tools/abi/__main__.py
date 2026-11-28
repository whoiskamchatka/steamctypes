"""Measure the struct layouts the Steamworks headers give on each platform and record them.

clang compiles the SDK headers for each target triple, so one machine measures every platform
without running code there. The snapshots hold only names and numbers.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Iterator, Mapping, Sequence
from pathlib import Path
from typing import Any

from tools.generator.ctype import UnknownTypesError
from tools.generator.load import ApiError, load_api
from tools.generator.model import Api, Struct, Union
from tools.generator.overrides import OverrideError
from tools.generator.parser import SchemaError
from tools.sdk import LOCK_PATH, REPO_ROOT, SdkError, check_sdk, locate_sdk, read_lock

ABI_DIR = Path(__file__).resolve().parent
SNAPSHOT_DIR = ABI_DIR / "snapshots"
# string.h and stdio.h for targets without a C library here; layouts never depend on them.
STUBS_DIR = ABI_DIR / "include"

# Every triple of a platform must give the same layouts: the macOS library is universal.
PLATFORMS: Mapping[str, tuple[str, ...]] = {
    "win64": ("x86_64-pc-windows-msvc",),
    "linux64": ("x86_64-unknown-linux-gnu",),
    "macos": ("x86_64-apple-macos11", "arm64-apple-macos11"),
}

# Together they define every struct the SDK defines.
HEADERS = ("steam_api_flat.h", "steamnetworkingfakeip.h")
# steam_api.json describes these structs, but the SDK only declares them: they are defined in
# steamdatagram_tickets.h, which it does not ship.
UNMEASURED = frozenset({"SteamDatagramHostedAddress", "SteamDatagramGameCoordinatorServerLogin"})

_PROBE_ARRAY = re.compile(r"^@abi_probe = .*?constant \[(\d+) x i64\] \[(.*)\]", re.MULTILINE)

Layout = dict[str, Any]  # {"size": int, "align": int, "offsets": {field: int}}


class ProbeError(Exception):
    pass


def _members(struct: Struct) -> Iterator[str]:
    """The members whose offsets are recorded: fields, and the members of anonymous unions."""
    for field in struct.fields:
        if field.name is not None:
            yield field.name
        elif isinstance(field.type, Union):
            yield from (m.name for m in field.type.members if m.name is not None)


def _probe_source(structs: Sequence[Struct]) -> str:
    # Offsets come before the size of each struct, so the array never ends in zeros, which LLVM
    # would print in a different form.
    values: list[str] = []
    for struct in structs:
        name = struct.qualified_name
        values += [f"__builtin_offsetof({name}, {member})" for member in _members(struct)]
        values += [f"alignof({name})", f"sizeof({name})"]
    includes = "".join(f'#include "steam/{header}"\n' for header in HEADERS)
    body = "".join(f"    {value},\n" for value in values)
    return f'{includes}\nextern "C" const unsigned long long abi_probe[] = {{\n{body}}};\n'


def _compile(clang: str, triple: str, source: Path, sdk: Path) -> list[int]:
    command = [
        clang,
        f"--target={triple}",
        "-x",
        "c++",
        "-std=c++17",
        "-S",
        "-emit-llvm",
        "-o",
        "-",
        "-ffreestanding",
        "-nostdlibinc",
        "-isystem",
        str(STUBS_DIR),
        "-I",
        str(sdk / "public"),
        # Private members such as CSteamID::m_steamid need offsetof too.
        "-Xclang",
        "-fno-access-control",
        "-w",
        str(source),
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise ProbeError(f"clang failed for {triple}:\n{result.stderr}")
    match = _PROBE_ARRAY.search(result.stdout)
    if match is None:
        raise ProbeError(f"no abi_probe array in the LLVM IR for {triple}")
    values = [int(value.removeprefix("i64 ")) for value in match.group(2).split(", ")]
    if len(values) != int(match.group(1)):
        raise ProbeError(
            f"abi_probe for {triple} has {len(values)} values, expected {match.group(1)}"
        )
    return values


def _layouts(structs: Sequence[Struct], values: list[int]) -> dict[str, Layout]:
    layouts: dict[str, Layout] = {}
    position = iter(values)
    for struct in structs:
        offsets = {member: next(position) for member in _members(struct)}
        align, size = next(position), next(position)
        layouts[struct.qualified_name] = {"size": size, "align": align, "offsets": offsets}
    return layouts


def measure(api: Api, sdk: Path, clang: str) -> dict[str, dict[str, Layout]]:
    """Layouts of every struct in the API for each platform, except the unmeasured ones."""
    names = {s.qualified_name for s in api.structs}
    if stale := sorted(UNMEASURED - names):
        raise ProbeError(f"UNMEASURED names structs the API does not have: {', '.join(stale)}")
    structs = [s for s in api.structs if s.qualified_name not in UNMEASURED]
    with tempfile.TemporaryDirectory() as temp:
        source = Path(temp) / "probe.cpp"
        source.write_text(_probe_source(structs), encoding="utf-8")
        measured = {
            triple: _layouts(structs, _compile(clang, triple, source, sdk))
            for triples in PLATFORMS.values()
            for triple in triples
        }
    platforms: dict[str, dict[str, Layout]] = {}
    for platform, (first, *others) in PLATFORMS.items():
        for other in others:
            differ = [
                name for name, layout in measured[first].items() if measured[other][name] != layout
            ]
            if differ:
                raise ProbeError(f"{first} and {other} lay out differently: {', '.join(differ)}")
        platforms[platform] = measured[first]
    return platforms


def _snapshot_text(version: str, layouts: Mapping[str, Layout]) -> str:
    # One struct per line keeps the files short and their diffs readable.
    entries = [f"    {json.dumps(name)}: {json.dumps(layout)}" for name, layout in layouts.items()]
    body = ",\n".join(entries)
    return f'{{\n  "sdk": {json.dumps(version)},\n  "structs": {{\n{body}\n  }}\n}}\n'


def _find_clang() -> str:
    clang = os.environ.get("CLANG") or shutil.which("clang")
    if clang is None:
        raise ProbeError("clang not found; install LLVM or set CLANG to the clang executable")
    return clang


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m tools.abi", description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare the measured layouts with the snapshots instead of writing them",
    )
    args = parser.parse_args()

    try:
        clang = _find_clang()
        sdk = locate_sdk()
        if problems := check_sdk(sdk, LOCK_PATH):
            print(f"Steamworks SDK at {sdk} does not match {LOCK_PATH.name}:", file=sys.stderr)
            for problem in problems:
                print(f"  {problem}", file=sys.stderr)
            return 1
        version = read_lock(LOCK_PATH).version
        platforms = measure(load_api(sdk), sdk, clang)
    except (SdkError, SchemaError, OverrideError, UnknownTypesError, ApiError, ProbeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    texts = {
        SNAPSHOT_DIR / f"{platform}.json": _snapshot_text(version, layouts)
        for platform, layouts in platforms.items()
    }
    target = SNAPSHOT_DIR.relative_to(REPO_ROOT).as_posix()
    if args.check:
        differ = [
            path.name
            for path, text in texts.items()
            if not path.is_file() or path.read_text(encoding="utf-8") != text
        ]
        if differ:
            print(f"{target} does not match SDK {version}: {', '.join(differ)}", file=sys.stderr)
            print("Run `uv run python -m tools.abi` to update the snapshots.", file=sys.stderr)
            return 1
        print(f"{target} matches SDK {version}")
        return 0
    SNAPSHOT_DIR.mkdir(exist_ok=True)
    for path, text in texts.items():
        path.write_text(text, encoding="utf-8", newline="\n")
    count = len(platforms["win64"])
    print(f"wrote {len(texts)} snapshots of {count} structs to {target} for SDK {version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
