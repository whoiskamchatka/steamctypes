"""Run the high-level API against the running Steam client, as the logged-in user.

By default it only reads. With --write it also changes the account, and puts back what it can:
it unlocks and clears an achievement, bumps a stat, writes and deletes a cloud file, sets and
clears rich presence and uploads a leaderboard score. App 480 is Spacewar, Valve's test app,
which has the stats, achievements and leaderboard used here.

    uv run python -m tools.live_check [--write]
"""

import argparse
import os
import sys
import time
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from typing import TypeVar

from steamctypes import Steam, SteamError, SteamID
from steamctypes._generated.interfaces import UserInterfaces
from steamctypes._loader import library_folder, library_name
from steamctypes._raw import Accessor, StructFunctions
from steamctypes.structs import SteamNetworkingIdentity, UserStatsStored_t
from tools.sdk import REDIST_DIR, locate_sdk

T = TypeVar("T")
SPACEWAR = 480
TIMEOUT = 15.0  # seconds to wait for anything Steam's servers answer


class Report:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, name: str, step: Callable[[], T]) -> T | None:
        """Run step, print its value or error, and return the value (None if it failed)."""
        try:
            value = step()
        except Exception as error:
            self.failures.append(name)
            print(f"FAIL {name}: {type(error).__name__}: {error}")
            return None
        shown = repr(value)
        print(f"ok   {name}: {shown if len(shown) <= 160 else shown[:157] + '...'}")
        return value


def pump(steam: Steam, done: Callable[[], bool], timeout: float = TIMEOUT) -> None:
    deadline = time.monotonic() + timeout
    while not done():
        if time.monotonic() > deadline:
            raise TimeoutError(f"nothing arrived in {timeout} seconds")
        steam.run_callbacks()
        time.sleep(0.05)


def expect(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m tools.live_check", description=__doc__)
    parser.add_argument("--write", action="store_true", help="also change the account")
    parser.add_argument("--app-id", type=int, default=SPACEWAR)
    args = parser.parse_args()
    # Names and languages are often outside the console's code page.
    sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]
    app_id: int = args.app_id
    spacewar = app_id == SPACEWAR

    # Steam reads the app id from this variable, by this exact name, when the game was not
    # launched through it.
    os.environ["SteamAppId"] = str(app_id)  # noqa: SIM112
    library = locate_sdk() / REDIST_DIR / library_folder() / library_name()
    report = Report()

    with Steam(library) as steam:
        stored: list[UserStatsStored_t] = []
        steam.on(UserStatsStored_t)(stored.append)

        print("== user and friends")
        me = steam.user.steam_id
        report.check("user", lambda: (me, steam.user.name, steam.user.state, steam.user.level))
        report.check("logged on", lambda: expect(steam.user.logged_on, "not logged on"))
        friends = report.check("friends", lambda: steam.friends.all()[:3])
        report.check("friend count", lambda: len(steam.friends.all()))
        if friends:
            report.check(
                "is friend", lambda: steam.friends.is_friend(steam.friends.all()[0].steam_id)
            )

        def avatar() -> object:
            steam.friends.request_info(me)
            pump(steam, lambda: steam.friends.avatar(me) is not None)
            image = steam.friends.avatar(me)
            assert image is not None
            expect(len(image.rgba) == image.width * image.height * 4, "wrong pixel count")
            return (image.width, image.height)

        report.check("own large avatar", avatar)

        print("== apps, utils, overlay")
        report.check("app id", lambda: expect(steam.apps.app_id == app_id, str(steam.apps.app_id)))
        report.check(
            "build, language, beta",
            lambda: (steam.apps.build_id, steam.apps.language, steam.apps.beta),
        )
        report.check("languages", lambda: steam.apps.languages)
        report.check("owner", lambda: steam.apps.owner)
        report.check("owns the app", lambda: steam.apps.owns(app_id))
        report.check("dlcs", lambda: steam.apps.dlcs())
        report.check("launch command line", lambda: steam.apps.launch_command_line())

        def server_time() -> object:
            now = steam.utils.server_time
            expect(abs(now - datetime.now(UTC)) < timedelta(minutes=5), f"server time {now}")
            return now

        report.check("server time", server_time)
        report.check(
            "country, ui language", lambda: (steam.utils.ip_country, steam.utils.ui_language)
        )
        report.check(
            "hardware, big picture, vr, battery",
            lambda: (
                steam.utils.hardware,
                steam.utils.big_picture,
                steam.utils.vr,
                steam.utils.battery,
            ),
        )
        # A console process has no window for the overlay, so this is usually False.
        report.check("overlay enabled", lambda: steam.overlay.enabled)

        print("== stats and achievements")
        # Steam may post no UserStatsReceived_t for the stats it loads at startup.
        if spacewar:
            report.check("stats load", lambda: pump(steam, stats_loaded(steam)))
        report.check("achievements", lambda: steam.stats.achievements())
        if spacewar:
            report.check("NumGames", lambda: steam.stats.get_int("NumGames"))
            report.check("FeetTraveled", lambda: steam.stats.get_float("FeetTraveled"))
        report.check(
            "unknown achievement raises",
            lambda: expect_raises(SteamError, lambda: steam.stats.achievement("ACH_NOT_THERE")),
        )
        report.check(
            "global percentages", lambda: steam.stats.global_achievement_percentages().wait(TIMEOUT)
        )

        print("== leaderboards")
        board = None
        if spacewar:
            board = report.check(
                "find", lambda: steam.leaderboards.find("Feet Traveled").wait(TIMEOUT)
            )
        report.check(
            "missing leaderboard raises",
            lambda: expect_raises(
                SteamError, lambda: steam.leaderboards.find("steamctypes none").wait(TIMEOUT)
            ),
        )
        if board is not None:
            report.check(
                "entry count, sort, display",
                lambda: (board.entry_count, board.sort_method, board.display_type),
            )
            report.check("top 5", lambda: board.entries(1, 5).wait(TIMEOUT))
            report.check("friend entries", lambda: board.friend_entries().wait(TIMEOUT))

        print("== cloud")
        report.check("enabled", lambda: (steam.cloud.enabled, steam.cloud.enabled_for_app))
        report.check("quota", lambda: steam.cloud.quota())
        report.check("files", lambda: steam.cloud.files())

        print("== raw struct methods")

        def identity() -> object:
            raw = steam.raw.SteamNetworkingIdentity
            value = SteamNetworkingIdentity()
            raw.SetSteamID(value, me)
            expect(raw.GetSteamID(value) == me, "the Steam ID did not round-trip")
            return raw.ToString(value, 128)

        report.check("SteamNetworkingIdentity", identity)

        def every_attribute() -> object:
            names = [
                name
                for name, value in vars(UserInterfaces).items()
                if isinstance(value, Accessor | StructFunctions)
            ]
            for name in names:
                getattr(steam.raw, name)  # raises SteamError if Steam has no such interface
            return len(names)

        report.check("every steam.raw attribute", every_attribute)

        if args.write:
            write_checks(steam, report, me, spacewar, stored)

    print()
    if report.failures:
        print(f"{len(report.failures)} failed: {', '.join(report.failures)}")
        return 1
    print("all passed")
    return 0


def stats_loaded(steam: Steam) -> Callable[[], bool]:
    """Whether Spacewar's stats have loaded: reading a stat raises until then."""

    def loaded() -> bool:
        try:
            steam.stats.get_int("NumGames")
        except SteamError:
            return False
        return True

    return loaded


def expect_raises(error: type[Exception], step: Callable[[], object]) -> str:
    try:
        step()
    except error as raised:
        return str(raised)
    raise AssertionError(f"no {error.__name__}")


def write_checks(
    steam: Steam,
    report: Report,
    me: SteamID,
    spacewar: bool,
    stored: list[UserStatsStored_t],
) -> None:
    print("== writes")

    def rich_presence() -> object:
        steam.friends.set_rich_presence("status", "steamctypes check")
        value = steam.friends.rich_presence(me, "status")
        steam.friends.clear_rich_presence()
        return value

    report.check("rich presence", rich_presence)

    def cloud() -> object:
        name, data = "steamctypes-check.bin", bytes(range(256)) * 4
        steam.cloud.write(name, data)
        expect(steam.cloud.read(name) == data, "read back other bytes")
        modified = steam.cloud.modified_at(name)
        steam.cloud.delete(name)
        expect(not steam.cloud.exists(name), "still there after delete")
        return modified

    report.check("cloud write, read, delete", cloud)

    if not spacewar:
        return

    def stat() -> object:
        before = steam.stats.get_int("NumGames")
        steam.stats.set_int("NumGames", before + 1)
        stored.clear()
        steam.stats.store()
        pump(steam, lambda: bool(stored))
        return (before, steam.stats.get_int("NumGames"), stored[0].m_eResult)

    report.check("bump NumGames and store", stat)

    def achievement() -> object:
        name = "ACH_WIN_ONE_GAME"
        was = steam.stats.achievement(name).achieved
        steam.stats.unlock(name)
        unlocked = steam.stats.achievement(name)
        if not was:
            steam.stats.clear(name)
        steam.stats.store()
        return (was, unlocked.achieved, unlocked.unlocked_at)

    report.check("unlock an achievement", achievement)

    def upload() -> object:
        board = steam.leaderboards.find("Feet Traveled").wait(TIMEOUT)
        uploaded = board.upload(1).wait(TIMEOUT)
        around = board.entries_around_user(1, 1).wait(TIMEOUT)
        friends = board.friend_entries().wait(TIMEOUT)
        mine = board.user_entries([me]).wait(TIMEOUT)
        expect(any(entry.user == me for entry in mine), "own entry missing")
        return (uploaded, len(around), len(friends), mine[0])

    report.check("upload a score and read entries", upload)


if __name__ == "__main__":
    sys.exit(main())
