"""steam.stats against a fake library that keeps achievements and stats like Steam does."""

import ctypes
from datetime import UTC, datetime
from typing import TYPE_CHECKING

import pytest

from steamctypes import CallResult, Steam, SteamError
from steamctypes.enums import EResult
from steamctypes.stats import Achievement
from steamctypes.structs import GlobalAchievementPercentagesReady_t
from tests.fake_steam import FakeSteamLibrary

if TYPE_CHECKING:
    from ctypes import _Pointer  # pyright: ignore[reportPrivateUsage]

PREFIX = "SteamAPI_ISteamUserStats_"
UNLOCKED_AT = datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC)


class FakeStats:
    """Steam's copy of the user's stats, served through the fake library."""

    def __init__(self, fake: FakeSteamLibrary) -> None:
        self.unlocked = {"ACH_WIN": int(UNLOCKED_AT.timestamp()), "ACH_LOSE": 0}
        self.achieved = {"ACH_WIN"}
        self.stats = {"NumGames": 3}
        self.percentages = [("ACH_WIN", 61.5), ("ACH_LOSE", 12.0)]
        self.stored = 0
        self.strings: list[ctypes.Array[ctypes.c_char]] = []  # what returned char * point to
        for name, body in {
            "GetNumAchievements": self.count,
            "GetAchievementName": self.name,
            "GetAchievementAndUnlockTime": self.unlock_time,
            "GetAchievementDisplayAttribute": self.attribute,
            "SetAchievement": self.set_achievement,
            "StoreStats": self.store,
            "GetStatInt32": self.get_stat,
            "SetStatInt32": self.set_stat,
            "GetMostAchievedAchievementInfo": self.most_achieved,
            "GetNextMostAchievedAchievementInfo": self.next_most_achieved,
        }.items():
            fake.define(PREFIX + name, body)

    def text(self, value: str) -> int:
        buffer = ctypes.create_string_buffer(value.encode())
        self.strings.append(buffer)
        return ctypes.addressof(buffer)

    def count(self, this: int) -> int:
        return len(self.unlocked)

    def name(self, this: int, index: int) -> int:
        return self.text(list(self.unlocked)[index])

    def unlock_time(
        self,
        this: int,
        name: int,
        achieved: "_Pointer[ctypes.c_bool]",
        unlocked: "_Pointer[ctypes.c_uint32]",
    ) -> bool:
        key = ctypes.string_at(name).decode()
        if key not in self.unlocked:
            return False
        achieved.contents.value = key in self.achieved
        unlocked.contents.value = self.unlocked[key]
        return True

    def attribute(self, this: int, name: int, key: int) -> int:
        achievement, attribute = ctypes.string_at(name).decode(), ctypes.string_at(key).decode()
        return self.text({"name": achievement.title(), "desc": "", "hidden": "0"}[attribute])

    def set_achievement(self, this: int, name: int) -> bool:
        key = ctypes.string_at(name).decode()
        self.achieved.add(key)
        return key in self.unlocked

    def store(self, this: int) -> bool:
        self.stored += 1
        return True

    def get_stat(self, this: int, name: int, value: "_Pointer[ctypes.c_int32]") -> bool:
        key = ctypes.string_at(name).decode()
        if key not in self.stats:
            return False
        value.contents.value = self.stats[key]
        return True

    def set_stat(self, this: int, name: int, value: int) -> bool:
        key = ctypes.string_at(name).decode()
        # Like an increment-only stat on the Steamworks site.
        if key not in self.stats or value < self.stats[key]:
            return False
        self.stats[key] = value
        return True

    def most_achieved(
        self,
        this: int,
        name: int,
        size: int,
        percent: "_Pointer[ctypes.c_float]",
        achieved: "_Pointer[ctypes.c_bool]",
    ) -> int:
        return self.next_most_achieved(this, -1, name, size, percent, achieved)

    def next_most_achieved(
        self,
        this: int,
        previous: int,
        name: int,
        size: int,
        percent: "_Pointer[ctypes.c_float]",
        achieved: "_Pointer[ctypes.c_bool]",
    ) -> int:
        index = previous + 1
        if index == len(self.percentages):
            return -1
        key, percent.contents.value = self.percentages[index]
        ctypes.memmove(name, key.encode() + b"\0", len(key) + 1)
        achieved.contents.value = key in self.achieved
        return index


def test_unlocking_an_achievement(steam: Steam, fake: FakeSteamLibrary) -> None:
    stats = FakeStats(fake)

    assert steam.stats.achievements() == [
        Achievement("ACH_WIN", "Ach_Win", "", hidden=False, achieved=True, unlocked_at=UNLOCKED_AT),
        Achievement("ACH_LOSE", "Ach_Lose", "", hidden=False, achieved=False, unlocked_at=None),
    ]
    steam.stats.unlock("ACH_LOSE")
    steam.stats.store()
    assert steam.stats.achievement("ACH_LOSE").achieved
    assert stats.stored == 1
    with pytest.raises(SteamError, match="no achievement 'ACH_TYPO'"):
        steam.stats.unlock("ACH_TYPO")


def test_stats_raise_when_steam_refuses(steam: Steam, fake: FakeSteamLibrary) -> None:
    FakeStats(fake)

    steam.stats.set_int("NumGames", steam.stats.get_int("NumGames") + 1)
    assert steam.stats.get_int("NumGames") == 4
    with pytest.raises(SteamError, match="refused 1 for stat 'NumGames'"):
        steam.stats.set_int("NumGames", 1)
    with pytest.raises(SteamError, match="no integer stat 'NumWins'"):
        steam.stats.get_int("NumWins")


def test_global_percentages_arrive_as_a_dict(steam: Steam, fake: FakeSteamLibrary) -> None:
    FakeStats(fake)
    handles = iter([7, 8])

    def request(this: int) -> int:
        return next(handles)

    fake.define(PREFIX + "RequestGlobalAchievementPercentages", request)
    done: list[CallResult[dict[str, float]]] = []

    call = steam.stats.global_achievement_percentages()
    call.add_done_callback(done.append)
    fake.complete_call(7, GlobalAchievementPercentagesReady_t(m_eResult=EResult.k_EResultOK))
    steam.run_callbacks()
    assert done == [call]
    assert call.result() == {"ACH_WIN": 61.5, "ACH_LOSE": 12.0}

    call = steam.stats.global_achievement_percentages()
    fake.complete_call(8, GlobalAchievementPercentagesReady_t(m_eResult=EResult.k_EResultFail))
    steam.run_callbacks()
    with pytest.raises(SteamError, match="no global achievement percentages"):
        call.result()
