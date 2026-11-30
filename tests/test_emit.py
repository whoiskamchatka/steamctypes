import contextlib
import ctypes
import importlib
import os
import subprocess
import sys
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from typing import TYPE_CHECKING, Any

import pytest

from tools.generator.emit import EmitError, compare_files, generate, write_files
from tools.generator.model import (
    Accessor,
    AccessorKind,
    Api,
    Array,
    Constant,
    Enum,
    EnumValue,
    Field,
    Function,
    Interface,
    Named,
    NamedKind,
    Pack,
    Param,
    Pointer,
    Primitive,
    Role,
    Struct,
    Typedef,
    Union,
)
from tools.sdk import REPO_ROOT, Lock

if TYPE_CHECKING:
    from ctypes import _Pointer  # pyright: ignore[reportPrivateUsage]

UINT8 = Named("uint8", NamedKind.TYPEDEF)
UINT32 = Named("uint32", NamedKind.TYPEDEF)
UINT64 = Named("uint64", NamedKind.TYPEDEF)

API = Api(
    interfaces=(
        Interface(
            "ISteamWidgets",
            "SteamWidgets001",
            (Accessor(AccessorKind.USER, "SteamWidgets", "SteamAPI_SteamWidgets_v001"),),
            (
                Function(
                    "Inspect",
                    "SteamAPI_ISteamWidgets_Inspect",
                    (
                        Param("pchName", Pointer(Primitive("char"), const=True), role=Role.STRING),
                        Param(
                            "pWidget",
                            Pointer(Named("Platform_t", NamedKind.STRUCT)),
                            role=Role.OUT,
                        ),
                    ),
                    Primitive("bool"),
                ),
                Function(
                    "GetLabel",
                    "SteamAPI_ISteamWidgets_GetLabel",
                    (
                        Param("pchLabel", Pointer(Primitive("char")), (), Role.OUT_STRING, "cch"),
                        Param("cch", Primitive("int"), role=Role.CAPACITY),
                    ),
                    Primitive("void"),
                ),
                Function(
                    "Sum",
                    "SteamAPI_ISteamWidgets_Sum",
                    (
                        Param("pValues", Pointer(UINT32, const=True), (), Role.ARRAY, "cValues"),
                        Param("cValues", UINT8, role=Role.SIZE),
                    ),
                    UINT64,
                ),
                # An output whose capacity counts bytes, not elements.
                Function(
                    "History",
                    "SteamAPI_ISteamWidgets_History",
                    (
                        Param(
                            "pData",
                            Pointer(UINT64),
                            role=Role.OUT_ARRAY,
                            size="cubData",
                            count="return",
                            bytes_size=True,
                        ),
                        Param("cubData", UINT32, role=Role.CAPACITY),
                    ),
                    Primitive("int"),
                ),
                # A parameter named like the local the result goes into.
                Function(
                    "Locate",
                    "SteamAPI_ISteamWidgets_Locate",
                    (
                        Param(
                            "result", Pointer(Named("Platform_t", NamedKind.STRUCT)), role=Role.OUT
                        ),
                    ),
                    Primitive("float"),
                ),
                # ctypes returns a typed pointer as an object, not the address it holds.
                Function(
                    "Peek",
                    "SteamAPI_ISteamWidgets_Peek",
                    (),
                    Pointer(UINT8, const=True),
                ),
            ),
        ),
    ),
    structs=(
        Struct("Platform_t", None, (Field("a", UINT32), Field("b", UINT64)), callback_id=4201),
        Struct("Packed_t", None, (Field("a", UINT8), Field("b", UINT32)), pack=Pack.ONE),
        Struct("Natural_t", None, (Field("a", UINT32), Field("b", UINT64)), pack=Pack.NATURAL),
        Struct(
            "WithUnion_t",
            None,
            (
                Field(None, Union((Field("x", UINT64), Field("bytes", Array(UINT8, 12))))),
                Field("c", UINT32),
            ),
        ),
        Struct("Empty_t", None, (), callback_id=4202),
    ),
    enums=(
        Enum("EWidgetColor", None, (EnumValue("k_EWidgetColorRed", 1),)),
        Enum(
            "EWidgetFlags",
            None,
            (EnumValue("k_EWidgetFlagShiny", 1), EnumValue("k_EWidgetFlagAll", -1)),
            flags=True,
        ),
    ),
    constants=(Constant("k_cWidgetsMax", None, UINT32, "16", 16),),
    typedefs=(
        Typedef("uint8", Primitive("unsigned char")),
        Typedef("uint32", Primitive("unsigned int")),
        Typedef("uint64", Primitive("unsigned long long")),
    ),
)
LOCK = Lock("9.99", {"redistributable_bin/win64/steam_api64.dll": "0" * 64})


def test_generation_is_deterministic() -> None:
    script = (
        "import sys\n"
        "from tests.test_emit import API, LOCK\n"
        "from tools.generator.emit import generate\n"
        "sys.stdout.write(repr(sorted(generate(API, LOCK).items())))\n"
    )
    outputs = {
        subprocess.run(
            [sys.executable, "-c", script],
            cwd=REPO_ROOT,
            env={**os.environ, "PYTHONHASHSEED": seed},
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        for seed in ("1", "2")
    }
    assert len(outputs) == 1


def test_an_interface_no_session_reaches_stops_generation() -> None:
    # A new SDK may add an interface that only a missing accessor would return.
    hidden = Interface("ISteamHidden", "STEAMHIDDEN_INTERFACE_V001", (), ())
    with pytest.raises(EmitError, match="cannot reach ISteamHidden"):
        generate(replace(API, interfaces=(*API.interfaces, hidden)), LOCK)


def test_structs_have_platform_sizes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    write_files(generate(API, LOCK), tmp_path / "widgets_generated")
    monkeypatch.setattr(sys, "path", [str(tmp_path), *sys.path])
    structs = importlib.import_module("widgets_generated.structs")

    windows = sys.platform == "win32"
    expected = {
        "Platform_t": 16 if windows else 12,  # u32 + u64 under pack 8 or pack 4
        "Packed_t": 5,
        "Natural_t": 16,
        "WithUnion_t": 24 if windows else 16,  # union {u64, u8[12]} + u32
        "Empty_t": 1,
    }
    assert {name: ctypes.sizeof(getattr(structs, name)) for name in expected} == expected


def test_check_fails_after_a_file_is_modified(tmp_path: Path) -> None:
    files = generate(API, LOCK)
    write_files(files, tmp_path)
    assert compare_files(files, tmp_path) == []

    with (tmp_path / "structs.py").open("a", encoding="utf-8") as f:
        f.write("# edited by hand\n")
    assert compare_files(files, tmp_path) == ["structs.py: differs"]


def test_interface_methods_convert_arguments_and_outputs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    write_files(generate(API, LOCK), tmp_path / "widgets_generated")
    monkeypatch.setattr(sys, "path", [str(tmp_path), *sys.path])
    interfaces = importlib.import_module("widgets_generated.interfaces")

    def inspect(this: int, name: bytes, widget: Any) -> bool:
        widget.a = len(name)
        return this == 7

    def get_label(this: int, label: ctypes.Array[ctypes.c_char] | None, cch: int) -> None:
        if label is not None:
            label.value = b"gear"[: cch - 1]

    def total(this: int, values: ctypes.Array[ctypes.c_uint32], count: int) -> int:
        return sum(values[:count])

    def history(this: int, data: ctypes.Array[ctypes.c_uint64], size: int) -> int:
        assert size == ctypes.sizeof(data)
        data[:3] = [7, 8, 9]
        return 3

    def locate(this: int, result: Any) -> float:
        result.a = 9
        return 2.5

    peeked = ctypes.create_string_buffer(b"data")

    def peek(this: int) -> "_Pointer[ctypes.c_uint8]":
        return ctypes.cast(peeked, ctypes.POINTER(ctypes.c_uint8))

    native = {
        "SteamAPI_ISteamWidgets_Inspect": inspect,
        "SteamAPI_ISteamWidgets_GetLabel": get_label,
        "SteamAPI_ISteamWidgets_Sum": total,
        "SteamAPI_ISteamWidgets_History": history,
        "SteamAPI_ISteamWidgets_Locate": locate,
        "SteamAPI_ISteamWidgets_Peek": peek,
    }
    widgets = interfaces.ISteamWidgets(
        SimpleNamespace(native=native, calling=contextlib.nullcontext), 7
    )

    found, widget = widgets.Inspect("cog")
    assert (found, widget.a) == (True, 3)
    assert widgets.GetLabel(3) == "ge"
    assert widgets.GetLabel(0) == ""  # no buffer: Steam would report the size it needs
    assert widgets.Sum([1, 2, 3]) == 6
    with pytest.raises(ValueError, match="pValues must be an unsigned 32-bit integer"):
        widgets.Sum([2**32])

    # The count is a uint8 here, as a 4 GiB buffer would be for a uint32 count.
    with pytest.raises(ValueError, match="cValues must be an unsigned 8-bit integer"):
        widgets.Sum(list(range(256)))
    # 36 bytes hold four elements, and Steam must not be told of the four left over.
    assert widgets.History(36) == (3, [7, 8, 9])
    distance, widget = widgets.Locate()
    assert (distance, widget.a) == (2.5, 9)
    assert widgets.Peek() == ctypes.addressof(peeked)
