"""Files the user's Steam Cloud keeps for the app."""

import contextlib
from collections.abc import Generator
from dataclasses import dataclass
from datetime import UTC, datetime

from steamctypes._generated.interfaces import UserInterfaces
from steamctypes.errors import SteamError


@dataclass(frozen=True)
class CloudFile:
    name: str
    size: int  # in bytes


@dataclass(frozen=True)
class Quota:
    total: int  # in bytes
    available: int


class Cloud:
    """The app's files in the user's Steam Cloud, by name. Steam syncs them when the game exits."""

    __slots__ = ("_raw",)

    def __init__(self, raw: UserInterfaces) -> None:
        self._raw = raw.ISteamRemoteStorage

    @property
    def enabled(self) -> bool:
        """Whether the user has the cloud on for their account and for this app."""
        return self._raw.IsCloudEnabledForAccount() and self._raw.IsCloudEnabledForApp()

    @property
    def enabled_for_app(self) -> bool:
        """Whether the cloud is on for this app. Set it only from a setting the user chooses."""
        return self._raw.IsCloudEnabledForApp()

    @enabled_for_app.setter
    def enabled_for_app(self, enabled: bool) -> None:
        self._raw.SetCloudEnabledForApp(enabled)

    def files(self) -> list[CloudFile]:
        raw = self._raw
        return [CloudFile(*raw.GetFileNameAndSize(i)) for i in range(raw.GetFileCount())]

    def exists(self, name: str) -> bool:
        return self._raw.FileExists(name)

    def read(self, name: str) -> bytes:
        self._require(name)
        size = self._raw.GetFileSize(name)
        read, data = self._raw.FileRead(name, size)
        if read != size:
            raise SteamError(f"Steam read {read} of the {size} bytes of {name!r}")
        return data

    def write(self, name: str, data: bytes | bytearray | memoryview) -> None:
        """Write the whole file, replacing what it held."""
        if not self._raw.FileWrite(name, data):
            raise SteamError(
                f"Steam could not write {name!r}: the name is invalid, the file is over 100 MiB, "
                "or it does not fit in the quota"
            )

    def delete(self, name: str) -> None:
        """Delete the file here and from the cloud."""
        if not self._raw.FileDelete(name):
            raise FileNotFoundError(f"the cloud has no file {name!r}")

    def forget(self, name: str) -> None:
        """Remove the file from the cloud but keep it on this computer."""
        self._require(name)
        if not self._raw.FileForget(name):
            raise SteamError(f"Steam could not remove {name!r} from the cloud")

    def persisted(self, name: str) -> bool:
        """Whether the file is in the cloud, not only on this computer."""
        return self._raw.FilePersisted(name)

    def modified_at(self, name: str) -> datetime:
        """When the file was last written, in UTC."""
        self._require(name)
        return datetime.fromtimestamp(self._raw.GetFileTimestamp(name), UTC)

    def quota(self) -> Quota:
        found, total, available = self._raw.GetQuota()
        if not found:
            raise SteamError("Steam could not report the cloud quota")
        return Quota(total, available)

    @contextlib.contextmanager
    def batch(self) -> Generator[None]:
        """Group the writes and deletes in the block, so Steam syncs them together."""
        if not self._raw.BeginFileWriteBatch():
            raise SteamError("a cloud write batch is already open")
        try:
            yield
        finally:
            self._raw.EndFileWriteBatch()

    def _require(self, name: str) -> None:
        if not self._raw.FileExists(name):
            raise FileNotFoundError(f"the cloud has no file {name!r}")
