"""Achievements and stats of the current user."""

import functools
from dataclasses import dataclass
from datetime import UTC, datetime

from steamctypes import _raw
from steamctypes._dispatch import CallResult
from steamctypes._generated.enums import EResult
from steamctypes._generated.interfaces import UserInterfaces
from steamctypes._generated.structs import GlobalAchievementPercentagesReady_t
from steamctypes.errors import SteamError

# The longest API name of a stat or achievement, k_cchStatNameMax in the SDK.
_NAME_CAPACITY = 128
_NOT_READY = "or the stats have not arrived yet"


@dataclass(frozen=True)
class Achievement:
    name: str  # the API name
    display_name: str
    description: str
    hidden: bool
    achieved: bool
    unlocked_at: datetime | None  # in UTC


class Stats:
    """The user's achievements and stats, as the app defines them on the Steamworks site.

    Steam loads them as the session starts. Until it has, achievements() is empty and the other
    methods raise SteamError. It may post no UserStatsReceived_t for that load, so do not wait for
    one. Changes reach Steam's servers only through store().
    """

    __slots__ = ("_raw",)

    def __init__(self, raw: UserInterfaces) -> None:
        self._raw = raw.ISteamUserStats

    def achievements(self) -> list[Achievement]:
        """Every achievement of the app; none until the stats have loaded."""
        raw = self._raw
        return [
            self.achievement(raw.GetAchievementName(i)) for i in range(raw.GetNumAchievements())
        ]

    def achievement(self, name: str) -> Achievement:
        found, achieved, unlocked = self._raw.GetAchievementAndUnlockTime(name)
        _check(found, f"Steam has no achievement {name!r}, {_NOT_READY}")
        attribute = functools.partial(self._raw.GetAchievementDisplayAttribute, name)
        return Achievement(
            name=name,
            display_name=attribute("name"),
            description=attribute("desc"),
            hidden=attribute("hidden") == "1",
            achieved=achieved,
            # Steam reports 0 for an unlock it has no time for.
            unlocked_at=datetime.fromtimestamp(unlocked, UTC) if achieved and unlocked else None,
        )

    def unlock(self, name: str) -> None:
        _check(self._raw.SetAchievement(name), f"Steam has no achievement {name!r}, {_NOT_READY}")

    def clear(self, name: str) -> None:
        _check(self._raw.ClearAchievement(name), f"Steam has no achievement {name!r}, {_NOT_READY}")

    def indicate_progress(self, name: str, current: int, maximum: int) -> None:
        """Show the user a progress notification. It does not unlock the achievement."""
        _check(
            self._raw.IndicateAchievementProgress(name, current, maximum),
            f"Steam refused progress for achievement {name!r}: it does not exist, it is "
            f"already unlocked, {_NOT_READY}",
        )

    def get_int(self, name: str) -> int:
        found, value = self._raw.GetStatInt32(name)
        _check(found, _no_stat(name, "integer"))
        return value

    def get_float(self, name: str) -> float:
        found, value = self._raw.GetStatFloat(name)
        _check(found, _no_stat(name, "float"))
        return value

    def set_int(self, name: str, value: int) -> None:
        _check(self._raw.SetStatInt32(name, value), _refused(name, "an integer", value))

    def set_float(self, name: str, value: float) -> None:
        _check(self._raw.SetStatFloat(name, value), _refused(name, "a float", value))

    def update_avg_rate(self, name: str, count: float, seconds: float) -> None:
        """Add count events over a session of seconds to an average-rate stat."""
        _check(
            self._raw.UpdateAvgRateStat(name, count, seconds),
            f"Steam has no average-rate stat {name!r}, {_NOT_READY}",
        )

    def store(self) -> None:
        """Send the changes to Steam's servers. UserStatsStored_t reports the outcome."""
        _check(self._raw.StoreStats(), "Steam cannot store the stats: they have not arrived yet")

    def reset(self, achievements: bool = False) -> None:
        """Reset every stat, and the achievements if asked, and store that. Meant for testing."""
        _check(
            self._raw.ResetAllStats(achievements),
            "Steam cannot reset the stats: they have not arrived yet",
        )

    def global_achievement_percentages(self) -> CallResult[dict[str, float]]:
        """The percentage of players who unlocked each achievement, by API name."""
        raw = self._raw
        return _raw.mapped(raw, raw.RequestGlobalAchievementPercentages, self._percentages)

    def _percentages(self, ready: GlobalAchievementPercentagesReady_t) -> dict[str, float]:
        _check(
            ready.m_eResult == EResult.k_EResultOK,
            f"Steam has no global achievement percentages: EResult {ready.m_eResult}",
        )
        raw = self._raw
        percentages: dict[str, float] = {}
        index, name, percent, _ = raw.GetMostAchievedAchievementInfo(_NAME_CAPACITY)
        while index != -1:
            percentages[name] = percent
            index, name, percent, _ = raw.GetNextMostAchievedAchievementInfo(index, _NAME_CAPACITY)
        return percentages


def _check(ok: bool, message: str) -> None:
    if not ok:
        raise SteamError(message)


def _no_stat(name: str, kind: str) -> str:
    return f"Steam has no {kind} stat {name!r}, {_NOT_READY}"


def _refused(name: str, kind: str, value: object) -> str:
    return (
        f"Steam refused {value!r} for stat {name!r}: it is not {kind} stat, the value breaks "
        f"the stat's rules, {_NOT_READY}"
    )
