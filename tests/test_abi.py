"""The generated ctypes layer against the layouts and exports measured from the SDK."""

import ctypes
import json
from typing import Any

import pytest

from steamctypes._generated import SDK_VERSION, structs
from steamctypes._generated.functions import PROTOTYPES
from steamctypes._loader import library_folder
from tools.abi.__main__ import PLATFORMS, SNAPSHOT_DIR
from tools.generator.emit import identifier


def _snapshot(folder: str) -> dict[str, Any]:
    return json.loads((SNAPSHOT_DIR / f"{folder}.json").read_text(encoding="utf-8"))


def test_struct_layouts_match_the_sdk_headers() -> None:
    folder = library_folder()
    if folder not in PLATFORMS:
        pytest.skip(f"no ABI snapshot for {folder}")
    snapshot = _snapshot(folder)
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


@pytest.mark.parametrize("folder", sorted(PLATFORMS))
def test_every_function_is_exported(folder: str) -> None:
    snapshot = _snapshot(folder)
    assert snapshot["sdk"] == SDK_VERSION
    assert sorted(PROTOTYPES.keys() - set(snapshot["exports"])) == []
