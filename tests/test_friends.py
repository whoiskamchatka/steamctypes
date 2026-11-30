"""steam.friends against the fake library."""

import ctypes
from typing import TYPE_CHECKING

import pytest

from steamctypes import Steam, SteamError, SteamID
from steamctypes._generated.functions import ACCESSORS
from steamctypes.enums import EFriendFlags
from steamctypes.friends import Friend, Image, PersonaState
from steamctypes.structs import FriendGameInfo_t
from tests.fake_steam import FakeSteamLibrary

if TYPE_CHECKING:
    from ctypes import _Pointer  # pyright: ignore[reportPrivateUsage]

PLAYING = 76561197960265729  # in a lobby of app 480
AWAY = 76561197960265730  # has a nickname
SHORTCUT = 76561197960265731  # playing a non-Steam game added to their library
SHORTCUT_GAME = (0x80ABCDEF << 32) | (2 << 24)  # a game id of type shortcut, app id 0
MOD = 76561197960265732  # playing a mod of app 70, in a state newer than this SDK
MOD_GAME = (0x8012345 << 32) | (1 << 24) | 70  # a game id of type mod
NEW_STATE = 9
LOBBY = 109775241058543776


class FakeFriends:
    def __init__(self, fake: FakeSteamLibrary) -> None:
        self.names = {PLAYING: "Gabe", AWAY: "Robin", SHORTCUT: "Sam", MOD: "Max"}
        self.presence: dict[str, str] = {}
        self.strings: list[ctypes.Array[ctypes.c_char]] = []  # what returned char * point to
        fake.define(ACCESSORS["ISteamFriends"]["user"], lambda: 0xF2E1)
        friends = "SteamAPI_ISteamFriends_"
        for name, body in {
            friends + "GetFriendCount": self.count,
            friends + "GetFriendByIndex": self.by_index,
            friends + "GetFriendPersonaName": self.name,
            friends + "GetPlayerNickname": self.nickname,
            friends + "GetFriendPersonaState": self.state,
            friends + "GetFriendSteamLevel": self.level,
            friends + "GetFriendGamePlayed": self.game,
            friends + "SetRichPresence": self.set_presence,
        }.items():
            fake.define(name, body)

    def text(self, value: str | None) -> int:
        if value is None:
            return 0
        self.strings.append(ctypes.create_string_buffer(value.encode()))
        return ctypes.addressof(self.strings[-1])

    def count(self, this: int, flags: int) -> int:
        assert flags == EFriendFlags.k_EFriendFlagImmediate
        return 4

    def by_index(self, this: int, index: int, flags: int) -> int:
        return [PLAYING, AWAY, SHORTCUT, MOD][index]

    def name(self, this: int, user: int) -> int:
        return self.text(self.names[user])

    def nickname(self, this: int, user: int) -> int:
        return self.text("Rob" if user == AWAY else None)

    def state(self, this: int, user: int) -> int:
        states = {AWAY: PersonaState.AWAY, MOD: NEW_STATE}
        return states.get(user, PersonaState.ONLINE)

    def level(self, this: int, user: int) -> int:
        return 30 if user == PLAYING else 0  # Steam has not fetched it yet

    def game(self, this: int, user: int, info: "_Pointer[FriendGameInfo_t]") -> bool:
        if user == AWAY:
            return False
        if user in (SHORTCUT, MOD):
            info.contents.m_gameID.m_ulGameID = SHORTCUT_GAME if user == SHORTCUT else MOD_GAME
            return True
        info.contents.m_gameID.m_ulGameID = 480
        info.contents.m_steamIDLobby.m_steamid = LOBBY
        return True

    def set_presence(self, this: int, key: int, value: int) -> bool:
        if len(ctypes.string_at(value)) > 256:
            return False
        self.presence[ctypes.string_at(key).decode()] = ctypes.string_at(value).decode()
        return True


def test_friends_and_rich_presence(steam: Steam, fake: FakeSteamLibrary) -> None:
    friends = FakeFriends(fake)

    assert steam.friends.all() == [
        Friend(SteamID(PLAYING), "Gabe", None, PersonaState.ONLINE, 30, 480, SteamID(LOBBY)),
        Friend(SteamID(AWAY), "Robin", "Rob", PersonaState.AWAY, 0, None, None),
        Friend(SteamID(SHORTCUT), "Sam", None, PersonaState.ONLINE, 0, None, None),
        Friend(SteamID(MOD), "Max", None, PersonaState(NEW_STATE), 0, 70, None),
    ]
    assert steam.friends.get(MOD).state.name == f"UNKNOWN_{NEW_STATE}"
    steam.friends.set_rich_presence("status", "In the menus")
    assert friends.presence == {"status": "In the menus"}
    with pytest.raises(SteamError, match="refused rich presence 'status'"):
        steam.friends.set_rich_presence("status", "x" * 300)


def test_avatars_arrive_after_steam_fetches_them(steam: Steam, fake: FakeSteamLibrary) -> None:
    FakeFriends(fake)
    images = iter([-1, 5])  # Steam is still fetching, then image 5

    def avatar(this: int, user: int) -> int:
        return next(images)

    def size(
        this: int,
        image: int,
        width: "_Pointer[ctypes.c_uint32]",
        height: "_Pointer[ctypes.c_uint32]",
    ) -> bool:
        width.contents.value, height.contents.value = 2, 1
        return image == 5

    def rgba(this: int, image: int, out: "_Pointer[ctypes.c_ubyte]", capacity: int) -> bool:
        assert capacity == 8
        ctypes.memmove(out, bytes(range(8)), capacity)
        return True

    fake.define("SteamAPI_ISteamFriends_GetLargeFriendAvatar", avatar)
    fake.define("SteamAPI_ISteamUtils_GetImageSize", size)
    fake.define("SteamAPI_ISteamUtils_GetImageRGBA", rgba)

    assert steam.friends.avatar(PLAYING) is None
    assert steam.friends.avatar(PLAYING) == Image(2, 1, bytes(range(8)))
