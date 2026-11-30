"""The Steam client and the device the game runs on."""

from datetime import UTC, datetime
from enum import IntEnum

from steamctypes._generated.enums import (
    EFloatingGamepadTextInputMode,
    EGamepadTextInputLineMode,
    EGamepadTextInputMode,
    ESteamHardwareType,
)
from steamctypes._generated.interfaces import UserInterfaces
from steamctypes.errors import SteamError
from steamctypes.types import SteamEnum

_ON_AC_POWER = 255  # what Steam reports instead of a battery level


class SteamHardware(SteamEnum):
    NONE = ESteamHardwareType.k_ESteamHardwareTypeNone
    STEAM_DECK = ESteamHardwareType.k_ESteamHardwareTypeSteamDeck
    STEAM_MACHINE = ESteamHardwareType.k_ESteamHardwareTypeSteamMachine
    STEAM_FRAME = ESteamHardwareType.k_ESteamHardwareTypeSteamFrame


class KeyboardMode(IntEnum):
    SINGLE_LINE = EFloatingGamepadTextInputMode.k_EFloatingGamepadTextInputModeModeSingleLine
    MULTIPLE_LINES = EFloatingGamepadTextInputMode.k_EFloatingGamepadTextInputModeModeMultipleLines
    EMAIL = EFloatingGamepadTextInputMode.k_EFloatingGamepadTextInputModeModeEmail
    NUMERIC = EFloatingGamepadTextInputMode.k_EFloatingGamepadTextInputModeModeNumeric


class Utils:
    __slots__ = ("_raw",)

    def __init__(self, raw: UserInterfaces) -> None:
        self._raw = raw.ISteamUtils

    @property
    def ip_country(self) -> str:
        """The two-letter country code of the user's IP address, such as "US"."""
        return self._raw.GetIPCountry()

    @property
    def server_time(self) -> datetime:
        """The time on Steam's servers, in UTC, which the user cannot change."""
        return datetime.fromtimestamp(self._raw.GetServerRealTime(), UTC)

    @property
    def ui_language(self) -> str:
        """The language of the Steam client, such as "english"."""
        return self._raw.GetSteamUILanguage()

    @property
    def hardware(self) -> SteamHardware:
        """The Steam device the game runs on."""
        return SteamHardware(self._raw.IsRunningOnSteamHardware())

    @property
    def big_picture(self) -> bool:
        return self._raw.IsSteamInBigPictureMode()

    @property
    def vr(self) -> bool:
        return self._raw.IsSteamRunningInVR()

    @property
    def battery(self) -> int | None:
        """The battery level in percent, or None on AC power."""
        level = self._raw.GetCurrentBatteryPower()
        return None if level == _ON_AC_POWER else level

    def show_text_input(
        self,
        description: str,
        text: str = "",
        *,
        max_length: int = 256,
        password: bool = False,
        multiline: bool = False,
    ) -> bool:
        """Show the full-screen gamepad keyboard, only available in Big Picture.

        Returns whether it opened. GamepadTextInputDismissed_t follows; read the text with
        entered_text().
        """
        mode = (
            EGamepadTextInputMode.k_EGamepadTextInputModePassword
            if password
            else EGamepadTextInputMode.k_EGamepadTextInputModeNormal
        )
        lines = (
            EGamepadTextInputLineMode.k_EGamepadTextInputLineModeMultipleLines
            if multiline
            else EGamepadTextInputLineMode.k_EGamepadTextInputLineModeSingleLine
        )
        return self._raw.ShowGamepadTextInput(mode, lines, description, max_length, text)

    def entered_text(self) -> str:
        """What the user typed into the keyboard of show_text_input()."""
        length = self._raw.GetEnteredGamepadTextLength()
        entered, text = self._raw.GetEnteredGamepadTextInput(length + 1)  # with its NUL
        if not entered:
            raise SteamError("the user has not entered text")
        return text

    def show_keyboard(self, mode: KeyboardMode, x: int, y: int, width: int, height: int) -> bool:
        """Show the floating keyboard, which types into the game, clear of the field at x, y.

        Returns whether it opened; FloatingGamepadTextInputDismissed_t follows.
        """
        return self._raw.ShowFloatingGamepadTextInput(mode, x, y, width, height)
