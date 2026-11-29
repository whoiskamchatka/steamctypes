"""Record the struct layouts, function signatures and exports of the Steamworks SDK per platform.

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
    # Every triple must give the same snapshot: the macOS library is universal.
    triples: tuple[str, ...]
    library: str  # in the redistributable_bin folder named like the platform


# Named like the SDK's redistributable_bin folders.
PLATFORMS: Mapping[str, Platform] = {
    "win64": Platform(("x86_64-pc-windows-msvc",), "steam_api64.dll"),
    "linux64": Platform(("x86_64-unknown-linux-gnu",), "libsteam_api.so"),
    "linuxarm64": Platform(("aarch64-unknown-linux-gnu",), "libsteam_api.so"),
    "osx": Platform(("x86_64-apple-macos11", "arm64-apple-macos11"), "libsteam_api.dylib"),
}

# Together they declare every function and define every struct the SDK defines.
HEADERS = ("steam/steam_api_flat.h", "steam/steamnetworkingfakeip.h", "signature.h")
# steam_api.json describes these structs, but the SDK only declares them: they are defined in
# steamdatagram_tickets.h, which it does not ship.
UNMEASURED = frozenset({"SteamDatagramHostedAddress", "SteamDatagramGameCoordinatorServerLogin"})

_PROBE_ARRAY = re.compile(r"^@abi_probe = .*?constant \[(\d+) x i64\] \[(.*)\]", re.MULTILINE)
_COFF_EXPORT = re.compile(r"^\s*Name: (\S+)$", re.MULTILINE)
# The kinds of signature.h.
_POINTER = 10_000_000
_KIND = 100_000
_VOID, _BOOL, _CHAR, _INT, _UINT, _FLOAT, _RECORD, _OPAQUE, _ARRAY = range(1, 10)

Layout = dict[str, Any]  # {"size": int, "align": int, "offsets": {field: int}}


class ProbeError(Exception):
    pass


@dataclass(frozen=True)
class Snapshot:
    layouts: dict[str, Layout]
    functions: dict[str, list[str]]  # the result type, then the parameter types
    exports: list[str]


def _run(command: list[str], what: str) -> str:
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise ProbeError(f"{Path(command[0]).name} failed for {what}:\n{result.stderr}")
    return result.stdout


def _evaluate(clang: str, triple: str, sdk: Path, expressions: Sequence[str]) -> list[int]:
    """The values of C++ constant expressions, as the compiler for triple computes them."""
    includes = "".join(f'#include "{header}"\n' for header in HEADERS)
    # A last 1 keeps the array from ending in zeros, which LLVM would print in another form.
    body = "".join(f"    {expression},\n" for expression in [*expressions, "1"])
    source = f'{includes}\nextern "C" const unsigned long long abi_probe[] = {{\n{body}}};\n'
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "probe.cpp"
        path.write_text(source, encoding="utf-8")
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
            "-I",
            str(ABI_DIR),
            # Private members such as CSteamID::m_steamid need offsetof too.
            "-Xclang",
            "-fno-access-control",
            "-w",
            str(path),
        ]
        output = _run(command, triple)
    match = _PROBE_ARRAY.search(output)
    if match is None:
        raise ProbeError(f"no abi_probe array in the LLVM IR for {triple}")
    values = [int(value.removeprefix("i64 ")) for value in match.group(2).split(", ")]
    if len(values) != len(expressions) + 1:
        raise ProbeError(
            f"abi_probe for {triple} has {len(values)} values, expected {len(expressions) + 1}"
        )
    return values[:-1]


def _members(struct: Struct) -> Iterator[str]:
    """The members whose offsets are recorded: fields, and the members of anonymous unions."""
    for field in struct.fields:
        if field.name is not None:
            yield field.name
        elif isinstance(field.type, Union):
            yield from (m.name for m in field.type.members if m.name is not None)


def _layout_expressions(struct: Struct) -> list[str]:
    name = struct.qualified_name
    offsets = [f"__builtin_offsetof({name}, {member})" for member in _members(struct)]
    return [*offsets, f"alignof({name})", f"sizeof({name})"]


def _layouts(structs: Sequence[Struct], values: Iterator[int]) -> dict[str, Layout]:
    layouts: dict[str, Layout] = {}
    for struct in structs:
        offsets = {member: next(values) for member in _members(struct)}
        align, size = next(values), next(values)
        layouts[struct.qualified_name] = {"size": size, "align": align, "offsets": offsets}
    return layouts


def _type_name(code: int) -> str:
    pointer, value = divmod(code, _POINTER)
    kind, size = divmod(value, _KIND)
    if pointer:
        return "ptr" if kind == _OPAQUE else f"ptr:{_type_name(value)}"
    names = {
        _VOID: "void",
        _BOOL: "bool",
        _CHAR: "char",
        _INT: f"i{size * 8}",
        _UINT: f"u{size * 8}",
        _FLOAT: f"f{size * 8}",
        _RECORD: f"struct{size}",
        _ARRAY: f"array{size}",
    }
    if pointer > 1 or kind not in names:
        raise ProbeError(f"signature.h gave the unknown type code {code}")
    return names[kind]


def _function_names(api: Api) -> list[str]:
    names = {function.flat_name for _, function in api.functions()}
    names |= {a.flat_name for interface in api.interfaces for a in interface.accessors}
    names |= {function.flat_name for function in api.global_functions}
    return sorted(names)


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


def _measure_triple(
    api: Api, structs: Sequence[Struct], clang: str, triple: str, sdk: Path, library: Path
) -> Snapshot:
    functions = _function_names(api)
    signatures = [f"abi::signature<decltype({name})>" for name in functions]
    # The parameter types can only be asked for once the number of parameters is known.
    layout_expressions = [e for struct in structs for e in _layout_expressions(struct)]
    values = iter(
        _evaluate(clang, triple, sdk, [*layout_expressions, *(f"{s}::arity" for s in signatures)])
    )
    layouts = _layouts(structs, values)
    arities = list(values)
    type_expressions = [
        f"abi::code<{s}::{t}>()"
        for s, arity in zip(signatures, arities, strict=True)
        for t in ["result", *(f"param<{k}>" for k in range(arity))]
    ]
    codes = iter(_evaluate(clang, triple, sdk, type_expressions))
    types = {
        name: [_type_name(next(codes)) for _ in range(arity + 1)]
        for name, arity in zip(functions, arities, strict=True)
    }
    return Snapshot(layouts, types, _exports(clang, library, triple))


def measure(api: Api, sdk: Path, clang: str) -> dict[str, Snapshot]:
    """Snapshots of every platform, with every struct of the API except the unmeasured ones."""
    names = {s.qualified_name for s in api.structs}
    if stale := sorted(UNMEASURED - names):
        raise ProbeError(f"UNMEASURED names structs the API does not have: {', '.join(stale)}")
    structs = [s for s in api.structs if s.qualified_name not in UNMEASURED]
    snapshots: dict[str, Snapshot] = {}
    for folder, platform in PLATFORMS.items():
        library = sdk / REDIST_DIR / folder / platform.library
        first, *others = (
            _measure_triple(api, structs, clang, triple, sdk, library)
            for triple in platform.triples
        )
        for triple, other in zip(platform.triples[1:], others, strict=True):
            if other != first:
                raise ProbeError(f"{platform.triples[0]} and {triple} differ")
        snapshots[folder] = first
    return snapshots


def _snapshot_text(version: str, snapshot: Snapshot) -> str:
    # One struct, function or export per line keeps the diffs readable.
    def lines(entries: Iterator[str]) -> str:
        return ",\n".join(f"    {entry}" for entry in entries)

    structs = lines(f"{json.dumps(n)}: {json.dumps(v)}" for n, v in snapshot.layouts.items())
    functions = lines(f"{json.dumps(n)}: {json.dumps(v)}" for n, v in snapshot.functions.items())
    exports = lines(json.dumps(name) for name in snapshot.exports)
    return (
        f'{{\n  "sdk": {json.dumps(version)},\n'
        f'  "unmeasured": {json.dumps(sorted(UNMEASURED))},\n'
        f'  "structs": {{\n{structs}\n  }},\n'
        f'  "functions": {{\n{functions}\n  }},\n'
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
