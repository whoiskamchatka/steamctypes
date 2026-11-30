"""steam.cloud against a fake library that keeps files like Steam does."""

import ctypes
from typing import TYPE_CHECKING

import pytest

from steamctypes import Steam, SteamError
from steamctypes._generated.functions import ACCESSORS
from steamctypes.cloud import CloudFile
from tests.fake_steam import FakeSteamLibrary

if TYPE_CHECKING:
    from ctypes import _Pointer  # pyright: ignore[reportPrivateUsage]

PREFIX = "SteamAPI_ISteamRemoteStorage_"


class FakeCloud:
    def __init__(self, fake: FakeSteamLibrary) -> None:
        self.files: dict[str, bytes] = {}
        self.batches: list[str] = []
        self.names: list[ctypes.Array[ctypes.c_char]] = []  # what returned char * point to
        fake.define(ACCESSORS["ISteamRemoteStorage"]["user"], lambda: 0xC10D)
        for name, body in {
            "FileWrite": self.write,
            "FileRead": self.read,
            "FileDelete": self.delete,
            "FileExists": self.exists,
            "GetFileSize": self.size,
            "GetFileCount": self.count,
            "GetFileNameAndSize": self.name_and_size,
            "BeginFileWriteBatch": self.begin,
            "EndFileWriteBatch": self.end,
        }.items():
            fake.define(PREFIX + name, body)

    def key(self, name: int) -> str:
        return ctypes.string_at(name).decode()

    def write(self, this: int, name: int, data: int, size: int) -> bool:
        if size > 1024:  # like a full quota
            return False
        self.files[self.key(name)] = ctypes.string_at(data, size)
        return True

    def read(self, this: int, name: int, data: int, size: int) -> int:
        content = self.files[self.key(name)][:size]
        ctypes.memmove(data, content, len(content))
        return len(content)

    def delete(self, this: int, name: int) -> bool:
        return self.files.pop(self.key(name), None) is not None

    def exists(self, this: int, name: int) -> bool:
        return self.key(name) in self.files

    def size(self, this: int, name: int) -> int:
        return len(self.files.get(self.key(name), b""))

    def count(self, this: int) -> int:
        return len(self.files)

    def name_and_size(self, this: int, index: int, size: "_Pointer[ctypes.c_int32]") -> int:
        name, content = list(self.files.items())[index]
        size.contents.value = len(content)
        self.names.append(ctypes.create_string_buffer(name.encode()))
        return ctypes.addressof(self.names[-1])

    def begin(self, this: int) -> bool:
        self.batches.append("begin")
        return True

    def end(self, this: int) -> bool:
        self.batches.append("end")
        return True


def test_save_files_round_trip(steam: Steam, fake: FakeSteamLibrary) -> None:
    cloud = FakeCloud(fake)

    with steam.cloud.batch():
        steam.cloud.write("save1.dat", b"\x00level 3\x00")
        steam.cloud.write("settings.ini", b"")
    assert cloud.batches == ["begin", "end"]
    assert steam.cloud.files() == [CloudFile("save1.dat", 9), CloudFile("settings.ini", 0)]
    assert steam.cloud.read("save1.dat") == b"\x00level 3\x00"
    assert steam.cloud.read("settings.ini") == b""

    steam.cloud.delete("save1.dat")
    with pytest.raises(FileNotFoundError, match=r"no file 'save1.dat'"):
        steam.cloud.read("save1.dat")
    with pytest.raises(SteamError, match=r"could not write 'big.dat'"):
        steam.cloud.write("big.dat", bytes(2048))
    with pytest.raises(TypeError):
        steam.cloud.write("save1.dat", 5)  # pyright: ignore[reportArgumentType]
