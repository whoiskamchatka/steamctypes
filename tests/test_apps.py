"""steam.apps and steam.utils against the fake library."""

import ctypes
from typing import TYPE_CHECKING

from steamctypes import Steam
from steamctypes._generated.functions import ACCESSORS
from steamctypes.apps import Dlc
from tests.fake_steam import FakeSteamLibrary

if TYPE_CHECKING:
    from ctypes import _Pointer  # pyright: ignore[reportPrivateUsage]


def test_dlc_and_beta_branch(steam: Steam, fake: FakeSteamLibrary) -> None:
    # Steam lost the second one.
    dlcs: list[tuple[int, bool, str] | None] = [
        (1001, True, "Soundtrack"),
        None,
        (1003, False, "Unreleased"),
    ]
    beta: list[str] = []

    def dlc(
        this: int,
        index: int,
        app_id: "_Pointer[ctypes.c_uint32]",
        available: "_Pointer[ctypes.c_bool]",
        name: int,
        size: int,
    ) -> bool:
        entry = dlcs[index]
        if entry is None:
            return False
        app_id.contents.value, available.contents.value, text = entry
        ctypes.memmove(name, text.encode() + b"\0", len(text) + 1)
        return True

    def beta_name(this: int, name: int, size: int) -> bool:
        if not beta:
            return False
        ctypes.memmove(name, beta[0].encode() + b"\0", len(beta[0]) + 1)
        return True

    def dlc_count(this: int) -> int:
        return len(dlcs)

    fake.define(ACCESSORS["ISteamApps"]["user"], lambda: 0xA995)
    fake.define("SteamAPI_ISteamApps_GetDLCCount", dlc_count)
    fake.define("SteamAPI_ISteamApps_BGetDLCDataByIndex", dlc)
    fake.define("SteamAPI_ISteamApps_GetCurrentBetaName", beta_name)

    assert steam.apps.dlcs() == [Dlc(1001, "Soundtrack", True), Dlc(1003, "Unreleased", False)]
    assert steam.apps.beta is None
    beta.append("public-test")
    assert steam.apps.beta == "public-test"


def test_text_typed_on_the_gamepad_keyboard(steam: Steam, fake: FakeSteamLibrary) -> None:
    typed = "héllo".encode()

    def length(this: int) -> int:
        return len(typed)

    def entered(this: int, text: int, size: int) -> bool:
        if size < len(typed) + 1:  # Steam needs room for the NUL too
            return False
        ctypes.memmove(text, typed + b"\0", len(typed) + 1)
        return True

    fake.define("SteamAPI_ISteamUtils_GetEnteredGamepadTextLength", length)
    fake.define("SteamAPI_ISteamUtils_GetEnteredGamepadTextInput", entered)

    assert steam.utils.entered_text() == "héllo"
