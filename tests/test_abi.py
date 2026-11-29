"""The generated ctypes layer against what tools/abi measured from the SDK."""

import ctypes
import json
from typing import Any

import pytest

from steamctypes._generated import SDK_VERSION, structs
from steamctypes._generated.functions import PROTOTYPES
from steamctypes._loader import library_folder
from tools.abi.__main__ import PLATFORMS, SNAPSHOT_DIR
from tools.generator.emit import identifier

# ctypes _type_ codes: c_bool, c_char, c_char_p, c_void_p.
_NAMES = {"?": "bool", "c": "char", "z": "ptr:char", "P": "ptr"}


def _snapshot(folder: str) -> dict[str, Any]:
    return json.loads((SNAPSHOT_DIR / f"{folder}.json").read_text(encoding="utf-8"))


def _platform_snapshot() -> dict[str, Any]:
    folder = library_folder()
    if folder not in PLATFORMS:
        pytest.skip(f"no ABI snapshot for {folder}")
    return _snapshot(folder)


def _type_name(ctype: type[Any] | None, opaque: frozenset[str]) -> str:
    """The name tools/abi gives the C type that a ctypes type stands for."""
    if ctype is None:
        return "void"
    size = ctypes.sizeof(ctype)
    if issubclass(ctype, ctypes.Structure | ctypes.Union):
        return f"struct{size}"
    if issubclass(ctype, ctypes.Array):
        return f"array{size}"
    code = ctype._type_
    if isinstance(code, type):  # POINTER(target)
        if code.__name__ in opaque:
            return "ptr"
        target = _type_name(code, opaque)
        return "ptr" if target.startswith("ptr") else f"ptr:{target}"
    if code in _NAMES:
        return _NAMES[code]
    for kinds, prefix in (("bhilq", "i"), ("BHILQ", "u"), ("fd", "f")):
        if code in kinds:
            return f"{prefix}{size * 8}"
    raise ValueError(f"no C type for {ctype.__name__}")


def test_struct_layouts_match_the_sdk_headers() -> None:
    snapshot = _platform_snapshot()
    classes: dict[str, type[ctypes.Structure]] = {
        name: value
        for name, value in vars(structs).items()
        if isinstance(value, type)
        and issubclass(value, ctypes.Structure)
        and value.__module__ == structs.__name__
    }
    measured = [*snapshot["structs"], *snapshot["unmeasured"]]
    assert set(classes) == {identifier(name) for name in measured}

    mismatches: list[str] = []
    for name, layout in snapshot["structs"].items():
        cls = classes[identifier(name)]
        actual = {
            "size": ctypes.sizeof(cls),
            "align": ctypes.alignment(cls),
            "offsets": {
                member: getattr(cls, identifier(member)).offset for member in layout["offsets"]
            },
        }
        if actual != layout:
            mismatches.append(f"{name}: headers {layout}, ctypes {actual}")
    assert mismatches == []


def test_function_signatures_match_the_sdk_headers() -> None:
    snapshot = _platform_snapshot()
    # The headers only declare the unmeasured structs, so pointers to them are opaque there.
    opaque = frozenset(identifier(name) for name in snapshot["unmeasured"])
    assert set(PROTOTYPES) == set(snapshot["functions"])

    mismatches: list[str] = []
    for name, (restype, argtypes) in PROTOTYPES.items():
        actual = [_type_name(ctype, opaque) for ctype in (restype, *argtypes)]
        if actual != snapshot["functions"][name]:
            mismatches.append(f"{name}: headers {snapshot['functions'][name]}, ctypes {actual}")
    assert mismatches == []


@pytest.mark.parametrize("folder", sorted(PLATFORMS))
def test_every_function_is_exported(folder: str) -> None:
    snapshot = _snapshot(folder)
    assert snapshot["sdk"] == SDK_VERSION
    assert sorted(PROTOTYPES.keys() - set(snapshot["exports"])) == []
