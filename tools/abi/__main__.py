"""Record the struct layouts and exported functions of the Steamworks SDK on each platform.

clang compiles the SDK headers for each target triple and the LLVM tools next to it read the
exports of each steam_api library, so one machine measures every platform without running code
there. The snapshots hold only names and numbers.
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
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from tools.generator.ctype import UnknownTypesError
from tools.generator.load import ApiError, load_api
from tools.generator.model import Api, Struct, Union
from tools.generator.overrides import OverrideError
from tools.generator.parser import SchemaError
from tools.sdk import (
    LOCK_PATH,
    REDIST_DIR,
    REPO_ROOT,
    SdkError,
    check_sdk,
    locate_sdk,
    read_lock,
)

ABI_DIR = Path(__file__).resolve().parent
SNAPSHOT_DIR = ABI_DIR / "snapshots"
# string.h and stdio.h for targets without a C library here; layouts never depend on them.
STUBS_DIR = ABI_DIR / "include"


@dataclass(frozen=True)
class Platform:
    # Every triple must give the same layouts and exports: the macOS library is universal.
    triples: tuple[str, ...]
    library: str  # in the redistributable_bin folder named like the platform


# Named like the SDK's redistributable_bin folders.
PLATFORMS: Mapping[str, Platform] = {
    "win64": Platform(("x86_64-pc-windows-msvc",), "steam_api64.dll"),
    "linux64": Platform(("x86_64-unknown-linux-gnu",), "libsteam_api.so"),
    "osx": Platform(("x86_64-apple-macos11", "arm64-apple-macos11"), "libsteam_api.dylib"),
}

# Together they define every struct the SDK defines.
HEADERS = ("steam_api_flat.h", "steamnetworkingfakeip.h")
# steam_api.json describes these structs, but the SDK only declares them: they are defined in
# steamdatagram_tickets.h, which it does not ship.
UNMEASURED = frozenset({"SteamDatagramHostedAddress", "SteamDatagramGameCoordinatorServerLogin"})

_PROBE_ARRAY = re.compile(r"^@abi_probe = .*?constant \[(\d+) x i64\] \[(.*)\]", re.MULTILINE)
_COFF_EXPORT = re.compile(r"^\s*Name: (\S+)$", re.MULTILINE)

Layout = dict[str, Any]  # {"size": int, "align": int, "offsets": {field: int}}


class ProbeError(Exception):
    pass


@dataclass(frozen=True)
class Snapshot:
    layouts: dict[str, Layout]
    exports: list[str]


def _run(command: list[str], what: str) -> str:
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise ProbeError(f"{Path(command[0]).name} failed for {what}:\n{result.stderr}")
    return result.stdout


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
    match = _PROBE_ARRAY.search(_run(command, triple))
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


def _llvm_tool(clang: str, name: str) -> str:
    path = Path(clang).with_name(name + Path(clang).suffix)
    if not path.is_file():
        raise ProbeError(f"{path.name} not found next to {clang}")
    return str(path)


def _exports(clang: str, library: Path, triple: str) -> list[str]:
    what = f"{library.name} ({triple})"
    if library.suffix == ".dll":
        output = _run([_llvm_tool(clang, "llvm-readobj"), "--coff-exports", str(library)], what)
        names = _COFF_EXPORT.findall(output)
    else:
        command = [_llvm_tool(clang, "llvm-nm"), "--defined-only", "--extern-only", "-j"]
        if library.suffix == ".dylib":
            command.append(f"--arch={triple.split('-')[0]}")
        else:
            command.append("--dynamic")
        names = _run([*command, str(library)], what).split()
        if library.suffix == ".dylib":
            names = [name.removeprefix("_") for name in names]
    # The Linux library also exports its C++ runtime; every function of the flat API starts
    # with Steam.
    return sorted({name for name in names if name.startswith("Steam")})


def measure(api: Api, sdk: Path, clang: str) -> dict[str, Snapshot]:
    """Snapshots of every platform, with every struct of the API except the unmeasured ones."""
    names = {s.qualified_name for s in api.structs}
    if stale := sorted(UNMEASURED - names):
        raise ProbeError(f"UNMEASURED names structs the API does not have: {', '.join(stale)}")
    structs = [s for s in api.structs if s.qualified_name not in UNMEASURED]
    snapshots: dict[str, Snapshot] = {}
    with tempfile.TemporaryDirectory() as temp:
        source = Path(temp) / "probe.cpp"
        source.write_text(_probe_source(structs), encoding="utf-8")
        for folder, platform in PLATFORMS.items():
            library = sdk / REDIST_DIR / folder / platform.library
            first, *others = (
                Snapshot(
                    _layouts(structs, _compile(clang, triple, source, sdk)),
                    _exports(clang, library, triple),
                )
                for triple in platform.triples
            )
            for triple, other in zip(platform.triples[1:], others, strict=True):
                if other != first:
                    raise ProbeError(f"{platform.triples[0]} and {triple} differ")
            snapshots[folder] = first
    return snapshots


def _snapshot_text(version: str, snapshot: Snapshot) -> str:
    # One struct or export per line keeps the diffs readable.
    structs = ",\n".join(
        f"    {json.dumps(name)}: {json.dumps(layout)}" for name, layout in snapshot.layouts.items()
    )
    exports = ",\n".join(f"    {json.dumps(name)}" for name in snapshot.exports)
    return (
        f'{{\n  "sdk": {json.dumps(version)},\n'
        f'  "unmeasured": {json.dumps(sorted(UNMEASURED))},\n'
        f'  "structs": {{\n{structs}\n  }},\n'
        f'  "exports": [\n{exports}\n  ]\n}}\n'
    )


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
        help="compare the measurements with the snapshots instead of writing them",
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
        snapshots = measure(load_api(sdk), sdk, clang)
    except (SdkError, SchemaError, OverrideError, UnknownTypesError, ApiError, ProbeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    texts = {
        SNAPSHOT_DIR / f"{folder}.json": _snapshot_text(version, snapshot)
        for folder, snapshot in snapshots.items()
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
    print(f"wrote {len(texts)} snapshots to {target} for SDK {version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
