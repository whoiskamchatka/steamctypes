"""steam.leaderboards against the fake library."""

import ctypes
import threading
from collections.abc import Callable
from typing import TYPE_CHECKING, Any

import pytest

from steamctypes import CallResult, Steam, SteamError, SteamID
from steamctypes.constants import k_UGCHandleInvalid
from steamctypes.enums import ELeaderboardDataRequest, ELeaderboardUploadScoreMethod
from steamctypes.leaderboards import Leaderboard, LeaderboardEntry, UploadedScore
from steamctypes.structs import (
    LeaderboardEntry_t,
    LeaderboardFindResult_t,
    LeaderboardScoresDownloaded_t,
    LeaderboardScoreUploaded_t,
)
from tests.fake_steam import FakeSteamLibrary

if TYPE_CHECKING:
    from ctypes import _Pointer  # pyright: ignore[reportPrivateUsage]

PREFIX = "SteamAPI_ISteamUserStats_"
BOARD = 0xB0A2D
FIRST_USER = 76561197960265729


def test_upload_a_score_and_read_the_top_entries(steam: Steam, fake: FakeSteamLibrary) -> None:
    def upload(
        this: int,
        board: int,
        method: int,
        score: int,
        details: "_Pointer[ctypes.c_int32]",
        count: int,
    ) -> int:
        keep_best = ELeaderboardUploadScoreMethod.k_ELeaderboardUploadScoreMethodKeepBest
        assert (board, method, score) == (BOARD, keep_best, 990)
        assert [details[i] for i in range(count)] == [3, 1]
        return 501

    def download(this: int, board: int, request: int, start: int, end: int) -> int:
        global_ranks = ELeaderboardDataRequest.k_ELeaderboardDataRequestGlobal
        assert (board, request, start, end) == (BOARD, global_ranks, 1, 2)
        return 502

    def entry(
        this: int,
        entries: int,
        index: int,
        out: "_Pointer[LeaderboardEntry_t]",
        details: "_Pointer[ctypes.c_int32]",
        capacity: int,
    ) -> bool:
        # Steam keeps the downloaded entries only while it delivers the download.
        if entries != 77 or fake.payload is None:
            return False
        out.contents.m_steamIDUser.m_steamid = FIRST_USER + index
        out.contents.m_nGlobalRank = index + 1
        out.contents.m_nScore = 1000 - index
        out.contents.m_cDetails = 1
        out.contents.m_hUGC = k_UGCHandleInvalid
        details[0], details[1] = 7, 8  # past the entry's one detail
        return True

    fake.define(PREFIX + "UploadLeaderboardScore", upload)
    fake.define(PREFIX + "DownloadLeaderboardEntries", download)
    fake.define(PREFIX + "GetDownloadedLeaderboardEntry", entry)

    handle = fake.next_handle
    found = steam.leaderboards.find("Feet Traveled")
    fake.complete_call(
        handle, LeaderboardFindResult_t(m_hSteamLeaderboard=BOARD, m_bLeaderboardFound=1)
    )
    board = found.wait(timeout=1)
    assert board.name == "Feet Traveled"

    uploaded = board.upload(990, [3, 1])
    fake.complete_call(
        501,
        LeaderboardScoreUploaded_t(
            m_bSuccess=1,
            m_hSteamLeaderboard=BOARD,
            m_nScore=990,
            m_bScoreChanged=1,
            m_nGlobalRankNew=2,
            m_nGlobalRankPrevious=0,
        ),
    )
    top = board.entries(1, 2)
    fake.complete_call(
        502,
        LeaderboardScoresDownloaded_t(
            m_hSteamLeaderboard=BOARD, m_hSteamLeaderboardEntries=77, m_cEntryCount=2
        ),
    )
    steam.run_callbacks()

    assert uploaded.result() == UploadedScore(990, changed=True, rank=2, previous_rank=0)
    assert top.result() == [
        LeaderboardEntry(SteamID(FIRST_USER), 1, 1000, (7,), ugc=None),
        LeaderboardEntry(SteamID(FIRST_USER + 1), 2, 999, (7,), ugc=None),
    ]


def test_a_leaderboard_steam_does_not_know(steam: Steam, fake: FakeSteamLibrary) -> None:
    def sort_method(this: int, board: int) -> int:
        return 0  # what Steam reports for a handle it does not know

    fake.define(PREFIX + "GetLeaderboardSortMethod", sort_method)
    board = Leaderboard(steam.raw.ISteamUserStats, 0xDEAD, "Gone")
    with pytest.raises(SteamError, match=r"does not know Leaderboard\('Gone'\)"):
        _ = board.sort_method


def test_entries_are_read_when_another_thread_runs_the_frame(
    steam: Steam, fake: FakeSteamLibrary, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The game runs frames on another thread, which is waiting as the download starts.
    pump = threading.Thread(target=steam.run_callbacks)

    def download(this: int, board: int, request: int, start: int, end: int) -> int:
        fake.complete_call(
            503,
            LeaderboardScoresDownloaded_t(
                m_hSteamLeaderboard=BOARD, m_hSteamLeaderboardEntries=77, m_cEntryCount=1
            ),
        )
        pump.start()
        return 503

    def entry(
        this: int,
        entries: int,
        index: int,
        out: "_Pointer[LeaderboardEntry_t]",
        details: "_Pointer[ctypes.c_int32]",
        capacity: int,
    ) -> bool:
        if fake.payload is None:  # the download was freed
            return False
        out.contents.m_steamIDUser.m_steamid = FIRST_USER
        out.contents.m_nGlobalRank, out.contents.m_nScore = 1, 1000
        out.contents.m_hUGC = k_UGCHandleInvalid
        return True

    unmapped = CallResult[Any].map

    def map_late(call: CallResult[Any], fn: Callable[[Any], Any]) -> CallResult[Any]:
        pump.join(timeout=0.5)  # the frame would deliver the download here if it could run
        return unmapped(call, fn)

    fake.define(PREFIX + "DownloadLeaderboardEntries", download)
    fake.define(PREFIX + "GetDownloadedLeaderboardEntry", entry)
    monkeypatch.setattr(CallResult, "map", map_late)

    top = Leaderboard(steam.raw.ISteamUserStats, BOARD, "Feet Traveled").entries(1, 1)
    pump.join()
    assert top.result() == [LeaderboardEntry(SteamID(FIRST_USER), 1, 1000, (), ugc=None)]
