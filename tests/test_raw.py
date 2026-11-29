"""steam.raw against the fake library, with one real method for each parameter pattern."""

import array
import ctypes
import threading
from typing import TYPE_CHECKING

import pytest

from steamctypes import CallResult, Steam, SteamError, SteamID
from steamctypes._generated.functions import ACCESSORS
from steamctypes.interfaces import UserInterfaces
from steamctypes.structs import (
    CSteamID,
    HTTPRequestCompleted_t,
    SteamItemDetails_t,
    SteamNetworkingMessage_t,
    SteamPartyBeaconLocation_t,
)
from tests.fake_steam import FakeSteamLibrary

if TYPE_CHECKING:
    from ctypes import _Pointer  # pyright: ignore[reportPrivateUsage]


def accessor(interface: str) -> str:
    return ACCESSORS[interface]["user"]


def test_interfaces_come_from_their_accessors_once(steam: Steam, fake: FakeSteamLibrary) -> None:
    name = ctypes.create_string_buffer("Gabé".encode())

    def persona_name(this: int) -> int:
        return ctypes.addressof(name)

    fake.define(accessor("ISteamFriends"), lambda: 0xF00D)
    fake.define("SteamAPI_ISteamFriends_GetPersonaName", persona_name)
    fake.define(accessor("ISteamApps"), lambda: 0)

    friends = steam.raw.ISteamFriends
    assert friends.GetPersonaName() == "Gabé"
    assert steam.raw.ISteamFriends.GetPersonaName() == "Gabé"
    assert fake.calls.count(accessor("ISteamFriends")) == 1
    assert UserInterfaces.ISteamFriends.accessor == accessor("ISteamFriends")  # as help() reads it
    with pytest.raises(SteamError, match="returned NULL"):
        _ = steam.raw.ISteamApps

    steam.shutdown()
    with pytest.raises(SteamError, match="shut down"):
        friends.GetPersonaName()
    with pytest.raises(SteamError, match="shut down"):
        _ = steam.raw


def test_outputs_come_back_as_python_values(steam: Steam, fake: FakeSteamLibrary) -> None:
    capacities: list[int] = []

    def achievement(
        this: int,
        name: int,
        achieved: "_Pointer[ctypes.c_bool]",
        unlocked: "_Pointer[ctypes.c_uint32]",
    ) -> bool:
        achieved.contents.value = ctypes.string_at(name) == b"ACH_WIN"
        unlocked.contents.value = 1_700_000_000
        return True

    def data_folder(this: int, buffer: int, size: int) -> bool:
        folder = b"C:\\Steam\0"
        if size < len(folder):
            return False
        ctypes.memmove(buffer, folder, len(folder))
        return True

    def result_items(
        this: int,
        result: int,
        items: "_Pointer[SteamItemDetails_t]",
        count: "_Pointer[ctypes.c_uint32]",
    ) -> bool:
        capacities.append(count.contents.value)
        for i in range(2):
            items[i].m_itemId = 10 + i
        count.contents.value = 2
        return True

    for interface in ("ISteamUserStats", "ISteamUser", "ISteamInventory"):
        fake.define(accessor(interface), lambda: 0xF00D)
    fake.define("SteamAPI_ISteamUserStats_GetAchievementAndUnlockTime", achievement)
    fake.define("SteamAPI_ISteamUser_GetUserDataFolder", data_folder)
    fake.define("SteamAPI_ISteamInventory_GetResultItems", result_items)

    raw = steam.raw
    assert raw.ISteamUserStats.GetAchievementAndUnlockTime("ACH_WIN") == (True, True, 1_700_000_000)
    assert raw.ISteamUser.GetUserDataFolder(260) == (True, "C:\\Steam")
    found, items, count = raw.ISteamInventory.GetResultItems(3, 5)
    assert (found, [item.m_itemId for item in items], count, capacities) == (True, [10, 11], 2, [5])


def test_inputs_are_converted_and_checked(steam: Steam, fake: FakeSteamLibrary) -> None:
    packets: list[tuple[int, bytes]] = []
    clans: list[list[int]] = []

    def send(this: int, remote: int, data: int, size: int, kind: int, channel: int) -> bool:
        packets.append((remote, ctypes.string_at(data, size)))
        return True

    def download_counts(this: int, ids: "_Pointer[CSteamID]", count: int) -> int:
        clans.append([ids[i].m_steamid for i in range(count)])
        return 42

    for interface in ("ISteamNetworking", "ISteamFriends"):
        fake.define(accessor(interface), lambda: 0xF00D)
    fake.define("SteamAPI_ISteamNetworking_SendP2PPacket", send)
    fake.define("SteamAPI_ISteamFriends_DownloadClanActivityCounts", download_counts)

    networking = steam.raw.ISteamNetworking
    assert networking.SendP2PPacket(SteamID(76561197960287930), b"hi", 0, 1)
    # ctypes would silently pass the low 64 bits.
    with pytest.raises(ValueError, match="steamIDRemote must be an unsigned 64-bit integer"):
        networking.SendP2PPacket(2**64, b"hi", 0, 1)
    # A memoryview of 4-byte items still sends every byte.
    assert networking.SendP2PPacket(5, memoryview(array.array("i", [1, 2, 3, 4])), 0, 1)
    assert [(remote, len(data)) for remote, data in packets] == [(76561197960287930, 2), (5, 16)]

    call = steam.raw.ISteamFriends.DownloadClanActivityCounts([SteamID(5), 6])
    assert isinstance(call, CallResult)
    assert clans == [[5, 6]]


def test_outputs_stop_at_the_length_steam_reports(steam: Steam, fake: FakeSteamLibrary) -> None:
    ticket = bytes(range(234))

    def auth_ticket(
        this: int, buffer: int, size: int, written: "_Pointer[ctypes.c_uint32]", identity: int
    ) -> int:
        ctypes.memmove(buffer, ticket, len(ticket))
        written.contents.value = len(ticket)
        return 77

    fake.define(accessor("ISteamUser"), lambda: 0xF00D)
    fake.define("SteamAPI_ISteamUser_GetAuthSessionTicket", auth_ticket)

    # BeginAuthSession needs the ticket alone, not the rest of the buffer.
    assert steam.raw.ISteamUser.GetAuthSessionTicket(1024, None) == (77, ticket, 234)


def test_shutdown_waits_for_calls_on_other_threads(steam: Steam, fake: FakeSteamLibrary) -> None:
    inside, release = threading.Event(), threading.Event()
    name = ctypes.create_string_buffer(b"Gabe")

    def persona_name(this: int) -> int:
        inside.set()
        release.wait()
        return ctypes.addressof(name)

    fake.define(accessor("ISteamFriends"), lambda: 0xF00D)
    fake.define("SteamAPI_ISteamFriends_GetPersonaName", persona_name)
    friends = steam.raw.ISteamFriends
    names: list[str] = []
    caller = threading.Thread(target=lambda: names.append(friends.GetPersonaName()))
    caller.start()
    inside.wait()

    stopper = threading.Thread(target=steam.shutdown)
    stopper.start()
    stopper.join(0.1)
    # Shutting down now would destroy the interface the call is running in.
    assert stopper.is_alive() and "SteamAPI_Shutdown" not in fake.calls
    release.set()
    caller.join()
    stopper.join()
    assert names == ["Gabe"] and "SteamAPI_Shutdown" in fake.calls


def test_struct_arguments_libffi_misplaces_are_refused(
    steam: Steam, fake: FakeSteamLibrary, monkeypatch: pytest.MonkeyPatch
) -> None:
    def location_data(
        this: int, location: SteamPartyBeaconLocation_t, kind: int, out: int, size: int
    ) -> bool:
        return True

    fake.define(accessor("ISteamParties"), lambda: 0xF00D)
    fake.define("SteamAPI_ISteamParties_GetBeaconLocationData", location_data)
    parties = steam.raw.ISteamParties

    # On x86-64 Linux and macOS the library would read every argument after the struct from the
    # wrong place, and write the string through whatever pointer it found there.
    monkeypatch.setattr("steamctypes._raw._SYSV_X86_64", True)
    with pytest.raises(SteamError, match="cannot be called on x86-64 Linux or macOS"):
        parties.GetBeaconLocationData(SteamPartyBeaconLocation_t(), 0, 64)
    assert "SteamAPI_ISteamParties_GetBeaconLocationData" not in fake.calls


def test_call_handles_written_through_a_pointer_become_call_results(
    steam: Steam, fake: FakeSteamLibrary
) -> None:
    def send(this: int, request: int, handle: "_Pointer[ctypes.c_uint64]") -> bool:
        handle.contents.value = 99
        return True

    fake.define(accessor("ISteamHTTP"), lambda: 0xF00D)
    fake.define("SteamAPI_ISteamHTTP_SendHTTPRequest", send)

    sent, call = steam.raw.ISteamHTTP.SendHTTPRequest(5)
    fake.complete_call(99, HTTPRequestCompleted_t(m_hRequest=5, m_bRequestSuccessful=True))
    steam.run_callbacks()
    assert sent and call.result().m_hRequest == 5


def test_messages_from_a_returned_interface_can_be_released(
    steam: Steam, fake: FakeSteamLibrary
) -> None:
    message = SteamNetworkingMessage_t()
    released: list[int] = []

    def receive(
        this: int, out: "_Pointer[_Pointer[SteamNetworkingMessage_t]]", capacity: int
    ) -> int:
        assert this == 0xFA4E
        out[0] = ctypes.pointer(message)
        return 1

    def create_port(this: int, index: int) -> int:
        return 0xFA4E if index == 0 else 0

    def release(this: "_Pointer[SteamNetworkingMessage_t]") -> None:
        released.append(ctypes.addressof(this.contents))

    fake.define(accessor("ISteamNetworkingSockets"), lambda: 0xF00D)
    fake.define("SteamAPI_ISteamNetworkingSockets_CreateFakeUDPPort", create_port)
    fake.define("SteamAPI_ISteamNetworkingFakeUDPPort_ReceiveMessages", receive)
    fake.define("SteamAPI_SteamNetworkingMessage_t_Release", release)

    sockets = steam.raw.ISteamNetworkingSockets
    assert sockets.CreateFakeUDPPort(1) is None
    port = sockets.CreateFakeUDPPort(0)
    assert port is not None
    messages = (ctypes.POINTER(SteamNetworkingMessage_t) * 4)()
    assert port.ReceiveMessages(messages, len(messages)) == 1
    steam.raw.SteamNetworkingMessage_t.Release(messages[0].contents)
    assert released == [ctypes.addressof(message)]
