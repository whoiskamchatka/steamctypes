"""Leaderboards of the app."""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from enum import IntEnum

from steamctypes import _raw
from steamctypes._dispatch import CallResult
from steamctypes._generated.constants import k_UGCHandleInvalid
from steamctypes._generated.enums import (
    ELeaderboardDataRequest,
    ELeaderboardDisplayType,
    ELeaderboardSortMethod,
    ELeaderboardUploadScoreMethod,
)
from steamctypes._generated.interfaces import ISteamUserStats, UserInterfaces
from steamctypes._generated.structs import (
    LeaderboardFindResult_t,
    LeaderboardScoresDownloaded_t,
    LeaderboardScoreUploaded_t,
)
from steamctypes.errors import SteamError
from steamctypes.types import SteamID

# The most details an entry has, k_cLeaderboardDetailsMax in the SDK.
_DETAILS_MAX = 64


class SortMethod(IntEnum):
    ASCENDING = ELeaderboardSortMethod.k_ELeaderboardSortMethodAscending
    DESCENDING = ELeaderboardSortMethod.k_ELeaderboardSortMethodDescending


class DisplayType(IntEnum):
    NUMERIC = ELeaderboardDisplayType.k_ELeaderboardDisplayTypeNumeric
    SECONDS = ELeaderboardDisplayType.k_ELeaderboardDisplayTypeTimeSeconds
    MILLISECONDS = ELeaderboardDisplayType.k_ELeaderboardDisplayTypeTimeMilliSeconds


@dataclass(frozen=True)
class LeaderboardEntry:
    user: SteamID
    rank: int  # the global rank, from 1
    score: int
    details: tuple[int, ...]
    ugc: int | None  # the handle of attached user-generated content


@dataclass(frozen=True)
class UploadedScore:
    score: int
    changed: bool  # False when the leaderboard kept a better score
    rank: int  # the global rank after the upload
    previous_rank: int  # 0 when the user had no entry


class Leaderboard:
    """A leaderboard found with steam.leaderboards."""

    __slots__ = ("_raw", "handle", "name")

    def __init__(self, raw: ISteamUserStats, handle: int, name: str) -> None:
        self._raw = raw
        self.handle = handle
        self.name = name

    def __repr__(self) -> str:
        return f"Leaderboard({self.name!r})"

    @property
    def entry_count(self) -> int:
        return self._raw.GetLeaderboardEntryCount(self.handle)

    @property
    def sort_method(self) -> SortMethod:
        return SortMethod(self._setting(self._raw.GetLeaderboardSortMethod(self.handle)))

    @property
    def display_type(self) -> DisplayType:
        return DisplayType(self._setting(self._raw.GetLeaderboardDisplayType(self.handle)))

    def upload(
        self, score: int, details: Sequence[int] = (), *, force: bool = False
    ) -> CallResult[UploadedScore]:
        """Upload the user's score. Unless force is set, a worse score than theirs is not kept."""
        method = (
            ELeaderboardUploadScoreMethod.k_ELeaderboardUploadScoreMethodForceUpdate
            if force
            else ELeaderboardUploadScoreMethod.k_ELeaderboardUploadScoreMethodKeepBest
        )
        raw = self._raw
        return _raw.mapped(
            raw,
            lambda: raw.UploadLeaderboardScore(self.handle, method, score, details),
            self._uploaded,
        )

    def entries(self, first: int = 1, last: int = 10) -> CallResult[list[LeaderboardEntry]]:
        """The entries ranked first to last, from 1."""
        return self._download(ELeaderboardDataRequest.k_ELeaderboardDataRequestGlobal, first, last)

    def entries_around_user(
        self, before: int = 4, after: int = 5
    ) -> CallResult[list[LeaderboardEntry]]:
        """The user's entry and the ones ranked just before and after it; none if it has none."""
        request = ELeaderboardDataRequest.k_ELeaderboardDataRequestGlobalAroundUser
        return self._download(request, -before, after)

    def friend_entries(self) -> CallResult[list[LeaderboardEntry]]:
        """The entries of the user and their friends."""
        return self._download(ELeaderboardDataRequest.k_ELeaderboardDataRequestFriends, 0, 0)

    def user_entries(self, users: Sequence[SteamID | int]) -> CallResult[list[LeaderboardEntry]]:
        """The entries of these users, at most 100; users without one are left out."""
        raw = self._raw
        return _raw.mapped(
            raw, lambda: raw.DownloadLeaderboardEntriesForUsers(self.handle, users), self._entries
        )

    def _setting(self, value: int) -> int:
        # Steam reports 0, "none", for a handle it does not know.
        if not value:
            raise SteamError(f"Steam does not know {self!r}")
        return value

    def _download(self, request: int, start: int, end: int) -> CallResult[list[LeaderboardEntry]]:
        raw = self._raw
        return _raw.mapped(
            raw,
            lambda: raw.DownloadLeaderboardEntries(self.handle, request, start, end),
            self._entries,
        )

    def _entries(self, downloaded: LeaderboardScoresDownloaded_t) -> list[LeaderboardEntry]:
        # The entries handle is Steam's, so this runs as the download completes.
        entries: list[LeaderboardEntry] = []
        for index in range(downloaded.m_cEntryCount):
            found, entry, details = self._raw.GetDownloadedLeaderboardEntry(
                downloaded.m_hSteamLeaderboardEntries, index, _DETAILS_MAX
            )
            if not found:
                raise SteamError(f"Steam lost entry {index} of the download from {self!r}")
            entries.append(
                LeaderboardEntry(
                    user=SteamID(entry.m_steamIDUser.m_steamid),
                    rank=entry.m_nGlobalRank,
                    score=entry.m_nScore,
                    details=tuple(details[: entry.m_cDetails]),
                    ugc=None if entry.m_hUGC == k_UGCHandleInvalid else entry.m_hUGC,
                )
            )
        return entries

    def _uploaded(self, uploaded: LeaderboardScoreUploaded_t) -> UploadedScore:
        if not uploaded.m_bSuccess:
            raise SteamError(f"Steam could not upload the score to {self!r}")
        return UploadedScore(
            score=uploaded.m_nScore,
            changed=bool(uploaded.m_bScoreChanged),
            rank=uploaded.m_nGlobalRankNew,
            previous_rank=uploaded.m_nGlobalRankPrevious,
        )


class Leaderboards:
    """Finds the app's leaderboards by name."""

    __slots__ = ("_raw",)

    def __init__(self, raw: UserInterfaces) -> None:
        self._raw = raw.ISteamUserStats

    def find(self, name: str) -> CallResult[Leaderboard]:
        """The leaderboard; its result raises SteamError if the app has none of that name."""
        found = self._found(name, f"Steam has no leaderboard {name!r}")
        return _raw.mapped(self._raw, lambda: self._raw.FindLeaderboard(name), found)

    def find_or_create(
        self, name: str, sort_method: SortMethod, display_type: DisplayType
    ) -> CallResult[Leaderboard]:
        """The leaderboard, created with these settings if the app has none of that name."""
        raw = self._raw
        found = self._found(name, f"Steam could not find or create leaderboard {name!r}")
        return _raw.mapped(
            raw, lambda: raw.FindOrCreateLeaderboard(name, sort_method, display_type), found
        )

    def _found(self, name: str, missing: str) -> Callable[[LeaderboardFindResult_t], Leaderboard]:
        def found(result: LeaderboardFindResult_t) -> Leaderboard:
            if not result.m_bLeaderboardFound:
                raise SteamError(missing)
            return Leaderboard(self._raw, result.m_hSteamLeaderboard, name)

        return found
