"""The app, its DLC and what the user owns."""

from dataclasses import dataclass
from pathlib import Path

from steamctypes._generated.interfaces import UserInterfaces
from steamctypes.errors import SteamError
from steamctypes.types import SteamID

# Room for the longest beta name, DLC name, folder or command line Steam returns.
_TEXT_CAPACITY = 4096


@dataclass(frozen=True)
class Dlc:
    app_id: int
    name: str
    available: bool  # whether it is on the store


class Apps:
    """The running app and the user's other apps and DLC."""

    __slots__ = ("_apps", "_utils")

    def __init__(self, raw: UserInterfaces) -> None:
        self._apps = raw.ISteamApps
        self._utils = raw.ISteamUtils

    @property
    def app_id(self) -> int:
        return self._utils.GetAppID()

    @property
    def build_id(self) -> int:
        """The build the user has installed, as set on the Steamworks site."""
        return self._apps.GetAppBuildId()

    @property
    def language(self) -> str:
        """The language the user plays the game in, such as "english"."""
        return self._apps.GetCurrentGameLanguage()

    @property
    def languages(self) -> list[str]:
        """The languages the game supports."""
        return [name for name in self._apps.GetAvailableGameLanguages().split(",") if name]

    @property
    def beta(self) -> str | None:
        """The beta branch the user is on, or None for the default branch."""
        on_beta, name = self._apps.GetCurrentBetaName(_TEXT_CAPACITY)
        return name if on_beta else None

    @property
    def owner(self) -> SteamID:
        """Who owns the app: someone else when the user plays it through Family Sharing."""
        return self._apps.GetAppOwner()

    def owns(self, app_id: int) -> bool:
        """Whether the user owns an app or DLC, as a purchase, a free license or a trial."""
        return self._apps.BIsSubscribedApp(app_id)

    def is_installed(self, app_id: int) -> bool:
        return self._apps.BIsAppInstalled(app_id)

    def install_dir(self, app_id: int) -> Path:
        length, folder = self._apps.GetAppInstallDir(app_id, _TEXT_CAPACITY)
        if not length:
            raise SteamError(f"app {app_id} is not installed")
        return Path(folder)

    def dlcs(self) -> list[Dlc]:
        """The app's DLC, whether the user owns it or not."""
        dlcs: list[Dlc] = []
        for index in range(self._apps.GetDLCCount()):
            found, app_id, available, name = self._apps.BGetDLCDataByIndex(index, _TEXT_CAPACITY)
            if found:
                dlcs.append(Dlc(app_id, name, available))
        return dlcs

    def is_dlc_installed(self, app_id: int) -> bool:
        return self._apps.BIsDlcInstalled(app_id)

    def install_dlc(self, app_id: int) -> None:
        """Download an optional DLC; DlcInstalled_t follows when it is ready."""
        self._apps.InstallDLC(app_id)

    def uninstall_dlc(self, app_id: int) -> None:
        self._apps.UninstallDLC(app_id)

    def launch_param(self, key: str) -> str:
        """A parameter of the steam://run link that launched the game, or ""."""
        return self._apps.GetLaunchQueryParam(key)

    def launch_command_line(self) -> str:
        """The command line of the steam://run link that launched the game, or ""."""
        return self._apps.GetLaunchCommandLine(_TEXT_CAPACITY)[1]
