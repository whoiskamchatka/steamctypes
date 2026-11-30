# Generated from Steamworks SDK 1.65 by tools/generator. Do not edit.
import ctypes
from collections.abc import Sequence

from steamctypes import _raw
from steamctypes._dispatch import CallResult
from steamctypes.types import SteamID

from . import structs, typedefs


class ISteamClient(_raw.Interface):
    __slots__ = ()

    def CreateSteamPipe(self) -> int:
        _result = self._call("SteamAPI_ISteamClient_CreateSteamPipe")
        return _result

    def BReleaseSteamPipe(self, hSteamPipe: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamClient_BReleaseSteamPipe",
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
        )
        return _result

    def ConnectToGlobalUser(self, hSteamPipe: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamClient_ConnectToGlobalUser",
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
        )
        return _result

    def CreateLocalUser(self, eAccountType: int) -> tuple[int, int]:
        _phSteamPipe = typedefs.HSteamPipe()
        _result = self._call(
            "SteamAPI_ISteamClient_CreateLocalUser",
            _phSteamPipe,
            _raw.integer(eAccountType, 32, True, "eAccountType"),
        )
        return _result, _phSteamPipe.value

    def ReleaseUser(self, hSteamPipe: int, hUser: int) -> None:
        self._call(
            "SteamAPI_ISteamClient_ReleaseUser",
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.integer(hUser, 32, True, "hUser"),
        )

    def GetISteamUser(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamUser | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamUser",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamUser, _result)

    def GetISteamGameServer(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamGameServer | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamGameServer",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamGameServer, _result)

    def SetLocalIPBinding(self, unIP: structs.SteamIPAddress_t, usPort: int) -> None:
        self._call(
            "SteamAPI_ISteamClient_SetLocalIPBinding",
            unIP,
            _raw.integer(usPort, 16, False, "usPort"),
        )

    def GetISteamFriends(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamFriends | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamFriends",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamFriends, _result)

    def GetISteamUtils(self, hSteamPipe: int, pchVersion: str) -> "ISteamUtils | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamUtils",
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamUtils, _result)

    def GetISteamMatchmaking(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamMatchmaking | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamMatchmaking",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamMatchmaking, _result)

    def GetISteamMatchmakingServers(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamMatchmakingServers | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamMatchmakingServers",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamMatchmakingServers, _result)

    def GetISteamGenericInterface(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> int | None:
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamGenericInterface",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return _result

    def GetISteamUserStats(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamUserStats | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamUserStats",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamUserStats, _result)

    def GetISteamGameServerStats(
        self, hSteamuser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamGameServerStats | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamGameServerStats",
            _raw.integer(hSteamuser, 32, True, "hSteamuser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamGameServerStats, _result)

    def GetISteamApps(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamApps | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamApps",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamApps, _result)

    def GetISteamNetworking(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamNetworking | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamNetworking",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamNetworking, _result)

    def GetISteamRemoteStorage(
        self, hSteamuser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamRemoteStorage | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamRemoteStorage",
            _raw.integer(hSteamuser, 32, True, "hSteamuser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamRemoteStorage, _result)

    def GetISteamScreenshots(
        self, hSteamuser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamScreenshots | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamScreenshots",
            _raw.integer(hSteamuser, 32, True, "hSteamuser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamScreenshots, _result)

    def GetIPCCallCount(self) -> int:
        _result = self._call("SteamAPI_ISteamClient_GetIPCCallCount")
        return _result

    def SetWarningMessageHook(self, pFunction: object) -> None:
        self._call("SteamAPI_ISteamClient_SetWarningMessageHook", pFunction)

    def BShutdownIfAllPipesClosed(self) -> bool:
        _result = self._call("SteamAPI_ISteamClient_BShutdownIfAllPipesClosed")
        return _result

    def GetISteamHTTP(
        self, hSteamuser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamHTTP | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamHTTP",
            _raw.integer(hSteamuser, 32, True, "hSteamuser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamHTTP, _result)

    def GetISteamController(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamController | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamController",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamController, _result)

    def GetISteamUGC(self, hSteamUser: int, hSteamPipe: int, pchVersion: str) -> "ISteamUGC | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamUGC",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamUGC, _result)

    def GetISteamMusic(
        self, hSteamuser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamMusic | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamMusic",
            _raw.integer(hSteamuser, 32, True, "hSteamuser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamMusic, _result)

    def GetISteamHTMLSurface(
        self, hSteamuser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamHTMLSurface | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamHTMLSurface",
            _raw.integer(hSteamuser, 32, True, "hSteamuser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamHTMLSurface, _result)

    def GetISteamInventory(
        self, hSteamuser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamInventory | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamInventory",
            _raw.integer(hSteamuser, 32, True, "hSteamuser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamInventory, _result)

    def GetISteamVideo(
        self, hSteamuser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamVideo | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamVideo",
            _raw.integer(hSteamuser, 32, True, "hSteamuser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamVideo, _result)

    def GetISteamParentalSettings(
        self, hSteamuser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamParentalSettings | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamParentalSettings",
            _raw.integer(hSteamuser, 32, True, "hSteamuser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamParentalSettings, _result)

    def GetISteamInput(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamInput | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamInput",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamInput, _result)

    def GetISteamParties(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamParties | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamParties",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamParties, _result)

    def GetISteamRemotePlay(
        self, hSteamUser: int, hSteamPipe: int, pchVersion: str
    ) -> "ISteamRemotePlay | None":
        _result = self._call(
            "SteamAPI_ISteamClient_GetISteamRemotePlay",
            _raw.integer(hSteamUser, 32, True, "hSteamUser"),
            _raw.integer(hSteamPipe, 32, True, "hSteamPipe"),
            _raw.string(pchVersion, "pchVersion"),
        )
        return self._object(ISteamRemotePlay, _result)


class ISteamUser(_raw.Interface):
    __slots__ = ()

    def GetHSteamUser(self) -> int:
        _result = self._call("SteamAPI_ISteamUser_GetHSteamUser")
        return _result

    def BLoggedOn(self) -> bool:
        _result = self._call("SteamAPI_ISteamUser_BLoggedOn")
        return _result

    def GetSteamID(self) -> SteamID:
        _result = self._call("SteamAPI_ISteamUser_GetSteamID")
        return SteamID(_result)

    def InitiateGameConnection_DEPRECATED(
        self,
        cbMaxAuthBlob: int,
        steamIDGameServer: SteamID | int,
        unIPServer: int,
        usPortServer: int,
        bSecure: bool,
    ) -> tuple[int, bytes]:
        _cbMaxAuthBlob = _raw.integer(cbMaxAuthBlob, 32, True, "cbMaxAuthBlob")
        _pAuthBlob = _raw.out_array(ctypes.c_ubyte, _cbMaxAuthBlob)
        _result = self._call(
            "SteamAPI_ISteamUser_InitiateGameConnection_DEPRECATED",
            _pAuthBlob,
            _cbMaxAuthBlob,
            _raw.steam_id(steamIDGameServer, "steamIDGameServer"),
            _raw.integer(unIPServer, 32, False, "unIPServer"),
            _raw.integer(usPortServer, 16, False, "usPortServer"),
            bSecure,
        )
        return _result, _raw.data(_pAuthBlob, _result)

    def TerminateGameConnection_DEPRECATED(self, unIPServer: int, usPortServer: int) -> None:
        self._call(
            "SteamAPI_ISteamUser_TerminateGameConnection_DEPRECATED",
            _raw.integer(unIPServer, 32, False, "unIPServer"),
            _raw.integer(usPortServer, 16, False, "usPortServer"),
        )

    def TrackAppUsageEvent(self, gameID: int, eAppUsageEvent: int, pchExtraInfo: str) -> None:
        self._call(
            "SteamAPI_ISteamUser_TrackAppUsageEvent",
            _raw.integer(gameID, 64, False, "gameID"),
            _raw.integer(eAppUsageEvent, 32, True, "eAppUsageEvent"),
            _raw.string(pchExtraInfo, "pchExtraInfo"),
        )

    def GetUserDataFolder(self, cubBuffer: int) -> tuple[bool, str]:
        _cubBuffer = _raw.integer(cubBuffer, 32, True, "cubBuffer")
        _pchBuffer = _raw.out_array(ctypes.c_char, _cubBuffer)
        _result = self._call("SteamAPI_ISteamUser_GetUserDataFolder", _pchBuffer, _cubBuffer)
        return _result, _raw.text(_pchBuffer)

    def StartVoiceRecording(self) -> None:
        self._call("SteamAPI_ISteamUser_StartVoiceRecording")

    def StopVoiceRecording(self) -> None:
        self._call("SteamAPI_ISteamUser_StopVoiceRecording")

    def GetAvailableVoice(
        self, nUncompressedVoiceDesiredSampleRate_Deprecated: int
    ) -> tuple[int, int, int]:
        _pcbCompressed = typedefs.uint32()
        _pcbUncompressed_Deprecated = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamUser_GetAvailableVoice",
            _pcbCompressed,
            _pcbUncompressed_Deprecated,
            _raw.integer(
                nUncompressedVoiceDesiredSampleRate_Deprecated,
                32,
                False,
                "nUncompressedVoiceDesiredSampleRate_Deprecated",
            ),
        )
        return _result, _pcbCompressed.value, _pcbUncompressed_Deprecated.value

    def GetVoice(
        self,
        bWantCompressed: bool,
        cbDestBufferSize: int,
        bWantUncompressed_Deprecated: bool,
        cbUncompressedDestBufferSize_Deprecated: int,
        nUncompressedVoiceDesiredSampleRate_Deprecated: int,
    ) -> tuple[int, bytes, int, bytes, int]:
        _cbDestBufferSize = _raw.integer(cbDestBufferSize, 32, False, "cbDestBufferSize")
        _cbUncompressedDestBufferSize_Deprecated = _raw.integer(
            cbUncompressedDestBufferSize_Deprecated,
            32,
            False,
            "cbUncompressedDestBufferSize_Deprecated",
        )
        _pDestBuffer = _raw.out_array(ctypes.c_ubyte, _cbDestBufferSize)
        _nBytesWritten = typedefs.uint32()
        _pUncompressedDestBuffer_Deprecated = _raw.out_array(
            ctypes.c_ubyte, _cbUncompressedDestBufferSize_Deprecated
        )
        _nUncompressBytesWritten_Deprecated = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamUser_GetVoice",
            bWantCompressed,
            _pDestBuffer,
            _cbDestBufferSize,
            _nBytesWritten,
            bWantUncompressed_Deprecated,
            _pUncompressedDestBuffer_Deprecated,
            _cbUncompressedDestBufferSize_Deprecated,
            _nUncompressBytesWritten_Deprecated,
            _raw.integer(
                nUncompressedVoiceDesiredSampleRate_Deprecated,
                32,
                False,
                "nUncompressedVoiceDesiredSampleRate_Deprecated",
            ),
        )
        return (
            _result,
            _raw.data(_pDestBuffer, _nBytesWritten.value),
            _nBytesWritten.value,
            _raw.data(
                _pUncompressedDestBuffer_Deprecated, _nUncompressBytesWritten_Deprecated.value
            ),
            _nUncompressBytesWritten_Deprecated.value,
        )

    def DecompressVoice(
        self, pCompressed: _raw.Bytes, cbDestBufferSize: int, nDesiredSampleRate: int
    ) -> tuple[int, bytes, int]:
        _cbDestBufferSize = _raw.integer(cbDestBufferSize, 32, False, "cbDestBufferSize")
        _pCompressed = _raw.buffer(pCompressed)
        _pDestBuffer = _raw.out_array(ctypes.c_ubyte, _cbDestBufferSize)
        _nBytesWritten = typedefs.uint32()
        _cbCompressed = _raw.integer(
            _raw.length("cbCompressed", _pCompressed), 32, False, "cbCompressed"
        )
        _result = self._call(
            "SteamAPI_ISteamUser_DecompressVoice",
            _pCompressed,
            _cbCompressed,
            _pDestBuffer,
            _cbDestBufferSize,
            _nBytesWritten,
            _raw.integer(nDesiredSampleRate, 32, False, "nDesiredSampleRate"),
        )
        return _result, _raw.data(_pDestBuffer, _nBytesWritten.value), _nBytesWritten.value

    def GetVoiceOptimalSampleRate(self) -> int:
        _result = self._call("SteamAPI_ISteamUser_GetVoiceOptimalSampleRate")
        return _result

    def GetAuthSessionTicket(
        self, cbMaxTicket: int, pSteamNetworkingIdentity: structs.SteamNetworkingIdentity | None
    ) -> tuple[int, bytes, int]:
        _cbMaxTicket = _raw.integer(cbMaxTicket, 32, True, "cbMaxTicket")
        _pTicket = _raw.out_array(ctypes.c_ubyte, _cbMaxTicket)
        _pcbTicket = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamUser_GetAuthSessionTicket",
            _pTicket,
            _cbMaxTicket,
            _pcbTicket,
            pSteamNetworkingIdentity,
        )
        return _result, _raw.data(_pTicket, _pcbTicket.value), _pcbTicket.value

    def GetAuthTicketForWebApi(self, pchIdentity: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamUser_GetAuthTicketForWebApi", _raw.string(pchIdentity, "pchIdentity")
        )
        return _result

    def BeginAuthSession(self, pAuthTicket: _raw.Bytes, steamID: SteamID | int) -> int:
        _pAuthTicket = _raw.buffer(pAuthTicket)
        _cbAuthTicket = _raw.integer(
            _raw.length("cbAuthTicket", _pAuthTicket), 32, True, "cbAuthTicket"
        )
        _result = self._call(
            "SteamAPI_ISteamUser_BeginAuthSession",
            _pAuthTicket,
            _cbAuthTicket,
            _raw.steam_id(steamID, "steamID"),
        )
        return _result

    def EndAuthSession(self, steamID: SteamID | int) -> None:
        self._call("SteamAPI_ISteamUser_EndAuthSession", _raw.steam_id(steamID, "steamID"))

    def CancelAuthTicket(self, hAuthTicket: int) -> None:
        self._call(
            "SteamAPI_ISteamUser_CancelAuthTicket",
            _raw.integer(hAuthTicket, 32, False, "hAuthTicket"),
        )

    def UserHasLicenseForApp(self, steamID: SteamID | int, appID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUser_UserHasLicenseForApp",
            _raw.steam_id(steamID, "steamID"),
            _raw.integer(appID, 32, False, "appID"),
        )
        return _result

    def BIsBehindNAT(self) -> bool:
        _result = self._call("SteamAPI_ISteamUser_BIsBehindNAT")
        return _result

    def AdvertiseGame(
        self, steamIDGameServer: SteamID | int, unIPServer: int, usPortServer: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamUser_AdvertiseGame",
            _raw.steam_id(steamIDGameServer, "steamIDGameServer"),
            _raw.integer(unIPServer, 32, False, "unIPServer"),
            _raw.integer(usPortServer, 16, False, "usPortServer"),
        )

    def RequestEncryptedAppTicket(
        self, pDataToInclude: _raw.Bytes
    ) -> CallResult[structs.EncryptedAppTicketResponse_t]:
        _pDataToInclude = _raw.buffer(pDataToInclude)
        _cbDataToInclude = _raw.integer(
            _raw.length("cbDataToInclude", _pDataToInclude), 32, True, "cbDataToInclude"
        )
        return self._call_async(
            "SteamAPI_ISteamUser_RequestEncryptedAppTicket",
            structs.EncryptedAppTicketResponse_t,
            _pDataToInclude,
            _cbDataToInclude,
        )

    def GetEncryptedAppTicket(self, cbMaxTicket: int) -> tuple[bool, bytes, int]:
        _cbMaxTicket = _raw.integer(cbMaxTicket, 32, True, "cbMaxTicket")
        _pTicket = _raw.out_array(ctypes.c_ubyte, _cbMaxTicket)
        _pcbTicket = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamUser_GetEncryptedAppTicket", _pTicket, _cbMaxTicket, _pcbTicket
        )
        return _result, _raw.data(_pTicket, _pcbTicket.value), _pcbTicket.value

    def GetGameBadgeLevel(self, nSeries: int, bFoil: bool) -> int:
        _result = self._call(
            "SteamAPI_ISteamUser_GetGameBadgeLevel",
            _raw.integer(nSeries, 32, True, "nSeries"),
            bFoil,
        )
        return _result

    def GetPlayerSteamLevel(self) -> int:
        _result = self._call("SteamAPI_ISteamUser_GetPlayerSteamLevel")
        return _result

    def RequestStoreAuthURL(
        self, pchRedirectURL: str
    ) -> CallResult[structs.StoreAuthURLResponse_t]:
        return self._call_async(
            "SteamAPI_ISteamUser_RequestStoreAuthURL",
            structs.StoreAuthURLResponse_t,
            _raw.string(pchRedirectURL, "pchRedirectURL"),
        )

    def BIsPhoneVerified(self) -> bool:
        _result = self._call("SteamAPI_ISteamUser_BIsPhoneVerified")
        return _result

    def BIsTwoFactorEnabled(self) -> bool:
        _result = self._call("SteamAPI_ISteamUser_BIsTwoFactorEnabled")
        return _result

    def BIsPhoneIdentifying(self) -> bool:
        _result = self._call("SteamAPI_ISteamUser_BIsPhoneIdentifying")
        return _result

    def BIsPhoneRequiringVerification(self) -> bool:
        _result = self._call("SteamAPI_ISteamUser_BIsPhoneRequiringVerification")
        return _result

    def GetMarketEligibility(self) -> CallResult[structs.MarketEligibilityResponse_t]:
        return self._call_async(
            "SteamAPI_ISteamUser_GetMarketEligibility", structs.MarketEligibilityResponse_t
        )

    def GetDurationControl(self) -> CallResult[structs.DurationControl_t]:
        return self._call_async("SteamAPI_ISteamUser_GetDurationControl", structs.DurationControl_t)

    def BSetDurationControlOnlineState(self, eNewState: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUser_BSetDurationControlOnlineState",
            _raw.integer(eNewState, 32, True, "eNewState"),
        )
        return _result


class ISteamFriends(_raw.Interface):
    __slots__ = ()

    def GetPersonaName(self) -> str:
        _result = self._call("SteamAPI_ISteamFriends_GetPersonaName")
        return _raw.decode(_result)

    def GetPersonaState(self) -> int:
        _result = self._call("SteamAPI_ISteamFriends_GetPersonaState")
        return _result

    def GetFriendCount(self, iFriendFlags: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendCount",
            _raw.integer(iFriendFlags, 32, True, "iFriendFlags"),
        )
        return _result

    def GetFriendByIndex(self, iFriend: int, iFriendFlags: int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendByIndex",
            _raw.integer(iFriend, 32, True, "iFriend"),
            _raw.integer(iFriendFlags, 32, True, "iFriendFlags"),
        )
        return SteamID(_result)

    def GetFriendRelationship(self, steamIDFriend: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendRelationship",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def GetFriendPersonaState(self, steamIDFriend: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendPersonaState",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def GetFriendPersonaName(self, steamIDFriend: SteamID | int) -> str:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendPersonaName",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _raw.decode(_result)

    def GetFriendGamePlayed(
        self, steamIDFriend: SteamID | int
    ) -> tuple[bool, structs.FriendGameInfo_t]:
        _pFriendGameInfo = structs.FriendGameInfo_t()
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendGamePlayed",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
            _pFriendGameInfo,
        )
        return _result, _pFriendGameInfo

    def GetFriendPersonaNameHistory(self, steamIDFriend: SteamID | int, iPersonaName: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendPersonaNameHistory",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
            _raw.integer(iPersonaName, 32, True, "iPersonaName"),
        )
        return _raw.decode(_result)

    def GetFriendSteamLevel(self, steamIDFriend: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendSteamLevel",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def GetPlayerNickname(self, steamIDPlayer: SteamID | int) -> str:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetPlayerNickname",
            _raw.steam_id(steamIDPlayer, "steamIDPlayer"),
        )
        return _raw.decode(_result)

    def GetFriendsGroupCount(self) -> int:
        _result = self._call("SteamAPI_ISteamFriends_GetFriendsGroupCount")
        return _result

    def GetFriendsGroupIDByIndex(self, iFG: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendsGroupIDByIndex", _raw.integer(iFG, 32, True, "iFG")
        )
        return _result

    def GetFriendsGroupName(self, friendsGroupID: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendsGroupName",
            _raw.integer(friendsGroupID, 16, True, "friendsGroupID"),
        )
        return _raw.decode(_result)

    def GetFriendsGroupMembersCount(self, friendsGroupID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendsGroupMembersCount",
            _raw.integer(friendsGroupID, 16, True, "friendsGroupID"),
        )
        return _result

    def GetFriendsGroupMembersList(self, friendsGroupID: int, nMembersCount: int) -> list[SteamID]:
        _nMembersCount = _raw.integer(nMembersCount, 32, True, "nMembersCount")
        _pOutSteamIDMembers = _raw.out_array(structs.CSteamID, _nMembersCount)
        self._call(
            "SteamAPI_ISteamFriends_GetFriendsGroupMembersList",
            _raw.integer(friendsGroupID, 16, True, "friendsGroupID"),
            _pOutSteamIDMembers,
            _nMembersCount,
        )
        return _raw.steam_ids(_raw.items(_pOutSteamIDMembers))

    def HasFriend(self, steamIDFriend: SteamID | int, iFriendFlags: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_HasFriend",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
            _raw.integer(iFriendFlags, 32, True, "iFriendFlags"),
        )
        return _result

    def GetClanCount(self) -> int:
        _result = self._call("SteamAPI_ISteamFriends_GetClanCount")
        return _result

    def GetClanByIndex(self, iClan: int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetClanByIndex", _raw.integer(iClan, 32, True, "iClan")
        )
        return SteamID(_result)

    def GetClanName(self, steamIDClan: SteamID | int) -> str:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetClanName", _raw.steam_id(steamIDClan, "steamIDClan")
        )
        return _raw.decode(_result)

    def GetClanTag(self, steamIDClan: SteamID | int) -> str:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetClanTag", _raw.steam_id(steamIDClan, "steamIDClan")
        )
        return _raw.decode(_result)

    def GetClanActivityCounts(self, steamIDClan: SteamID | int) -> tuple[bool, int, int, int]:
        _pnOnline = ctypes.c_int()
        _pnInGame = ctypes.c_int()
        _pnChatting = ctypes.c_int()
        _result = self._call(
            "SteamAPI_ISteamFriends_GetClanActivityCounts",
            _raw.steam_id(steamIDClan, "steamIDClan"),
            _pnOnline,
            _pnInGame,
            _pnChatting,
        )
        return _result, _pnOnline.value, _pnInGame.value, _pnChatting.value

    def DownloadClanActivityCounts(
        self, psteamIDClans: Sequence[SteamID | int]
    ) -> CallResult[structs.DownloadClanActivityCountsResult_t]:
        _psteamIDClans = _raw.array(
            structs.CSteamID,
            [structs.CSteamID(_raw.steam_id(v, "psteamIDClans")) for v in psteamIDClans],
        )
        _cClansToRequest = _raw.integer(
            _raw.length("cClansToRequest", _psteamIDClans), 32, True, "cClansToRequest"
        )
        return self._call_async(
            "SteamAPI_ISteamFriends_DownloadClanActivityCounts",
            structs.DownloadClanActivityCountsResult_t,
            _psteamIDClans,
            _cClansToRequest,
        )

    def GetFriendCountFromSource(self, steamIDSource: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendCountFromSource",
            _raw.steam_id(steamIDSource, "steamIDSource"),
        )
        return _result

    def GetFriendFromSourceByIndex(self, steamIDSource: SteamID | int, iFriend: int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendFromSourceByIndex",
            _raw.steam_id(steamIDSource, "steamIDSource"),
            _raw.integer(iFriend, 32, True, "iFriend"),
        )
        return SteamID(_result)

    def IsUserInSource(self, steamIDUser: SteamID | int, steamIDSource: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_IsUserInSource",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.steam_id(steamIDSource, "steamIDSource"),
        )
        return _result

    def SetInGameVoiceSpeaking(self, steamIDUser: SteamID | int, bSpeaking: bool) -> None:
        self._call(
            "SteamAPI_ISteamFriends_SetInGameVoiceSpeaking",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            bSpeaking,
        )

    def ActivateGameOverlay(self, pchDialog: str) -> None:
        self._call(
            "SteamAPI_ISteamFriends_ActivateGameOverlay", _raw.string(pchDialog, "pchDialog")
        )

    def ActivateGameOverlayToUser(self, pchDialog: str, steamID: SteamID | int) -> None:
        self._call(
            "SteamAPI_ISteamFriends_ActivateGameOverlayToUser",
            _raw.string(pchDialog, "pchDialog"),
            _raw.steam_id(steamID, "steamID"),
        )

    def ActivateGameOverlayToWebPage(self, pchURL: str, eMode: int) -> None:
        self._call(
            "SteamAPI_ISteamFriends_ActivateGameOverlayToWebPage",
            _raw.string(pchURL, "pchURL"),
            _raw.integer(eMode, 32, True, "eMode"),
        )

    def ActivateGameOverlayToStore(self, nAppID: int, eFlag: int) -> None:
        self._call(
            "SteamAPI_ISteamFriends_ActivateGameOverlayToStore",
            _raw.integer(nAppID, 32, False, "nAppID"),
            _raw.integer(eFlag, 32, True, "eFlag"),
        )

    def SetPlayedWith(self, steamIDUserPlayedWith: SteamID | int) -> None:
        self._call(
            "SteamAPI_ISteamFriends_SetPlayedWith",
            _raw.steam_id(steamIDUserPlayedWith, "steamIDUserPlayedWith"),
        )

    def ActivateGameOverlayInviteDialog(self, steamIDLobby: SteamID | int) -> None:
        self._call(
            "SteamAPI_ISteamFriends_ActivateGameOverlayInviteDialog",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
        )

    def GetSmallFriendAvatar(self, steamIDFriend: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetSmallFriendAvatar",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def GetMediumFriendAvatar(self, steamIDFriend: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetMediumFriendAvatar",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def GetLargeFriendAvatar(self, steamIDFriend: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetLargeFriendAvatar",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def RequestUserInformation(self, steamIDUser: SteamID | int, bRequireNameOnly: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_RequestUserInformation",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            bRequireNameOnly,
        )
        return _result

    def RequestClanOfficerList(
        self, steamIDClan: SteamID | int
    ) -> CallResult[structs.ClanOfficerListResponse_t]:
        return self._call_async(
            "SteamAPI_ISteamFriends_RequestClanOfficerList",
            structs.ClanOfficerListResponse_t,
            _raw.steam_id(steamIDClan, "steamIDClan"),
        )

    def GetClanOwner(self, steamIDClan: SteamID | int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetClanOwner", _raw.steam_id(steamIDClan, "steamIDClan")
        )
        return SteamID(_result)

    def GetClanOfficerCount(self, steamIDClan: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetClanOfficerCount", _raw.steam_id(steamIDClan, "steamIDClan")
        )
        return _result

    def GetClanOfficerByIndex(self, steamIDClan: SteamID | int, iOfficer: int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetClanOfficerByIndex",
            _raw.steam_id(steamIDClan, "steamIDClan"),
            _raw.integer(iOfficer, 32, True, "iOfficer"),
        )
        return SteamID(_result)

    def SetRichPresence(self, pchKey: str, pchValue: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_SetRichPresence",
            _raw.string(pchKey, "pchKey"),
            _raw.string(pchValue, "pchValue"),
        )
        return _result

    def ClearRichPresence(self) -> None:
        self._call("SteamAPI_ISteamFriends_ClearRichPresence")

    def GetFriendRichPresence(self, steamIDFriend: SteamID | int, pchKey: str) -> str:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendRichPresence",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
            _raw.string(pchKey, "pchKey"),
        )
        return _raw.decode(_result)

    def GetFriendRichPresenceKeyCount(self, steamIDFriend: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendRichPresenceKeyCount",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def GetFriendRichPresenceKeyByIndex(self, steamIDFriend: SteamID | int, iKey: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendRichPresenceKeyByIndex",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
            _raw.integer(iKey, 32, True, "iKey"),
        )
        return _raw.decode(_result)

    def RequestFriendRichPresence(self, steamIDFriend: SteamID | int) -> None:
        self._call(
            "SteamAPI_ISteamFriends_RequestFriendRichPresence",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )

    def InviteUserToGame(self, steamIDFriend: SteamID | int, pchConnectString: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_InviteUserToGame",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
            _raw.string(pchConnectString, "pchConnectString"),
        )
        return _result

    def GetCoplayFriendCount(self) -> int:
        _result = self._call("SteamAPI_ISteamFriends_GetCoplayFriendCount")
        return _result

    def GetCoplayFriend(self, iCoplayFriend: int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetCoplayFriend",
            _raw.integer(iCoplayFriend, 32, True, "iCoplayFriend"),
        )
        return SteamID(_result)

    def GetFriendCoplayTime(self, steamIDFriend: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendCoplayTime",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def GetFriendCoplayGame(self, steamIDFriend: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendCoplayGame",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def JoinClanChatRoom(
        self, steamIDClan: SteamID | int
    ) -> CallResult[structs.JoinClanChatRoomCompletionResult_t]:
        return self._call_async(
            "SteamAPI_ISteamFriends_JoinClanChatRoom",
            structs.JoinClanChatRoomCompletionResult_t,
            _raw.steam_id(steamIDClan, "steamIDClan"),
        )

    def LeaveClanChatRoom(self, steamIDClan: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_LeaveClanChatRoom", _raw.steam_id(steamIDClan, "steamIDClan")
        )
        return _result

    def GetClanChatMemberCount(self, steamIDClan: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetClanChatMemberCount",
            _raw.steam_id(steamIDClan, "steamIDClan"),
        )
        return _result

    def GetChatMemberByIndex(self, steamIDClan: SteamID | int, iUser: int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetChatMemberByIndex",
            _raw.steam_id(steamIDClan, "steamIDClan"),
            _raw.integer(iUser, 32, True, "iUser"),
        )
        return SteamID(_result)

    def SendClanChatMessage(self, steamIDClanChat: SteamID | int, pchText: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_SendClanChatMessage",
            _raw.steam_id(steamIDClanChat, "steamIDClanChat"),
            _raw.string(pchText, "pchText"),
        )
        return _result

    def GetClanChatMessage(
        self, steamIDClanChat: SteamID | int, iMessage: int, cchTextMax: int
    ) -> tuple[int, bytes, int, SteamID]:
        _cchTextMax = _raw.integer(cchTextMax, 32, True, "cchTextMax")
        _prgchText = _raw.out_array(ctypes.c_ubyte, _cchTextMax)
        _peChatEntryType = ctypes.c_int()
        _psteamidChatter = structs.CSteamID()
        _result = self._call(
            "SteamAPI_ISteamFriends_GetClanChatMessage",
            _raw.steam_id(steamIDClanChat, "steamIDClanChat"),
            _raw.integer(iMessage, 32, True, "iMessage"),
            _prgchText,
            _cchTextMax,
            _peChatEntryType,
            _psteamidChatter,
        )
        return (
            _result,
            _raw.data(_prgchText, _result),
            _peChatEntryType.value,
            SteamID(_psteamidChatter.m_steamid),
        )

    def IsClanChatAdmin(self, steamIDClanChat: SteamID | int, steamIDUser: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_IsClanChatAdmin",
            _raw.steam_id(steamIDClanChat, "steamIDClanChat"),
            _raw.steam_id(steamIDUser, "steamIDUser"),
        )
        return _result

    def IsClanChatWindowOpenInSteam(self, steamIDClanChat: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_IsClanChatWindowOpenInSteam",
            _raw.steam_id(steamIDClanChat, "steamIDClanChat"),
        )
        return _result

    def OpenClanChatWindowInSteam(self, steamIDClanChat: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_OpenClanChatWindowInSteam",
            _raw.steam_id(steamIDClanChat, "steamIDClanChat"),
        )
        return _result

    def CloseClanChatWindowInSteam(self, steamIDClanChat: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_CloseClanChatWindowInSteam",
            _raw.steam_id(steamIDClanChat, "steamIDClanChat"),
        )
        return _result

    def SetListenForFriendsMessages(self, bInterceptEnabled: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_SetListenForFriendsMessages", bInterceptEnabled
        )
        return _result

    def ReplyToFriendMessage(self, steamIDFriend: SteamID | int, pchMsgToSend: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_ReplyToFriendMessage",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
            _raw.string(pchMsgToSend, "pchMsgToSend"),
        )
        return _result

    def GetFriendMessage(
        self, steamIDFriend: SteamID | int, iMessageID: int, cubData: int
    ) -> tuple[int, bytes, int]:
        _cubData = _raw.integer(cubData, 32, True, "cubData")
        _pvData = _raw.out_array(ctypes.c_ubyte, _cubData)
        _peChatEntryType = ctypes.c_int()
        _result = self._call(
            "SteamAPI_ISteamFriends_GetFriendMessage",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
            _raw.integer(iMessageID, 32, True, "iMessageID"),
            _pvData,
            _cubData,
            _peChatEntryType,
        )
        return _result, _raw.data(_pvData, _result), _peChatEntryType.value

    def GetFollowerCount(
        self, steamID: SteamID | int
    ) -> CallResult[structs.FriendsGetFollowerCount_t]:
        return self._call_async(
            "SteamAPI_ISteamFriends_GetFollowerCount",
            structs.FriendsGetFollowerCount_t,
            _raw.steam_id(steamID, "steamID"),
        )

    def IsFollowing(self, steamID: SteamID | int) -> CallResult[structs.FriendsIsFollowing_t]:
        return self._call_async(
            "SteamAPI_ISteamFriends_IsFollowing",
            structs.FriendsIsFollowing_t,
            _raw.steam_id(steamID, "steamID"),
        )

    def EnumerateFollowingList(
        self, unStartIndex: int
    ) -> CallResult[structs.FriendsEnumerateFollowingList_t]:
        return self._call_async(
            "SteamAPI_ISteamFriends_EnumerateFollowingList",
            structs.FriendsEnumerateFollowingList_t,
            _raw.integer(unStartIndex, 32, False, "unStartIndex"),
        )

    def IsClanPublic(self, steamIDClan: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_IsClanPublic", _raw.steam_id(steamIDClan, "steamIDClan")
        )
        return _result

    def IsClanOfficialGameGroup(self, steamIDClan: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_IsClanOfficialGameGroup",
            _raw.steam_id(steamIDClan, "steamIDClan"),
        )
        return _result

    def GetNumChatsWithUnreadPriorityMessages(self) -> int:
        _result = self._call("SteamAPI_ISteamFriends_GetNumChatsWithUnreadPriorityMessages")
        return _result

    def ActivateGameOverlayRemotePlayTogetherInviteDialog(
        self, steamIDLobby: SteamID | int
    ) -> None:
        self._call(
            "SteamAPI_ISteamFriends_ActivateGameOverlayRemotePlayTogetherInviteDialog",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
        )

    def RegisterProtocolInOverlayBrowser(self, pchProtocol: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_RegisterProtocolInOverlayBrowser",
            _raw.string(pchProtocol, "pchProtocol"),
        )
        return _result

    def ActivateGameOverlayInviteDialogConnectString(self, pchConnectString: str) -> None:
        self._call(
            "SteamAPI_ISteamFriends_ActivateGameOverlayInviteDialogConnectString",
            _raw.string(pchConnectString, "pchConnectString"),
        )

    def RequestEquippedProfileItems(
        self, steamID: SteamID | int
    ) -> CallResult[structs.EquippedProfileItems_t]:
        return self._call_async(
            "SteamAPI_ISteamFriends_RequestEquippedProfileItems",
            structs.EquippedProfileItems_t,
            _raw.steam_id(steamID, "steamID"),
        )

    def BHasEquippedProfileItem(self, steamID: SteamID | int, itemType: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamFriends_BHasEquippedProfileItem",
            _raw.steam_id(steamID, "steamID"),
            _raw.integer(itemType, 32, True, "itemType"),
        )
        return _result

    def GetProfileItemPropertyString(self, steamID: SteamID | int, itemType: int, prop: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetProfileItemPropertyString",
            _raw.steam_id(steamID, "steamID"),
            _raw.integer(itemType, 32, True, "itemType"),
            _raw.integer(prop, 32, True, "prop"),
        )
        return _raw.decode(_result)

    def GetProfileItemPropertyUint(self, steamID: SteamID | int, itemType: int, prop: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamFriends_GetProfileItemPropertyUint",
            _raw.steam_id(steamID, "steamID"),
            _raw.integer(itemType, 32, True, "itemType"),
            _raw.integer(prop, 32, True, "prop"),
        )
        return _result


class ISteamUtils(_raw.Interface):
    __slots__ = ()

    def GetSecondsSinceAppActive(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_GetSecondsSinceAppActive")
        return _result

    def GetSecondsSinceComputerActive(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_GetSecondsSinceComputerActive")
        return _result

    def GetConnectedUniverse(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_GetConnectedUniverse")
        return _result

    def GetServerRealTime(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_GetServerRealTime")
        return _result

    def GetIPCountry(self) -> str:
        _result = self._call("SteamAPI_ISteamUtils_GetIPCountry")
        return _raw.decode(_result)

    def GetImageSize(self, iImage: int) -> tuple[bool, int, int]:
        _pnWidth = typedefs.uint32()
        _pnHeight = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamUtils_GetImageSize",
            _raw.integer(iImage, 32, True, "iImage"),
            _pnWidth,
            _pnHeight,
        )
        return _result, _pnWidth.value, _pnHeight.value

    def GetImageRGBA(self, iImage: int, nDestBufferSize: int) -> tuple[bool, bytes]:
        _nDestBufferSize = _raw.integer(nDestBufferSize, 32, True, "nDestBufferSize")
        _pubDest = _raw.out_array(ctypes.c_ubyte, _nDestBufferSize)
        _result = self._call(
            "SteamAPI_ISteamUtils_GetImageRGBA",
            _raw.integer(iImage, 32, True, "iImage"),
            _pubDest,
            _nDestBufferSize,
        )
        return _result, _raw.data(_pubDest)

    def GetCurrentBatteryPower(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_GetCurrentBatteryPower")
        return _result

    def GetAppID(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_GetAppID")
        return _result

    def SetOverlayNotificationPosition(self, eNotificationPosition: int) -> None:
        self._call(
            "SteamAPI_ISteamUtils_SetOverlayNotificationPosition",
            _raw.integer(eNotificationPosition, 32, True, "eNotificationPosition"),
        )

    def IsAPICallCompleted(self, hSteamAPICall: int) -> tuple[bool, bool]:
        _pbFailed = ctypes.c_bool()
        _result = self._call(
            "SteamAPI_ISteamUtils_IsAPICallCompleted",
            _raw.integer(hSteamAPICall, 64, False, "hSteamAPICall"),
            _pbFailed,
        )
        return _result, _pbFailed.value

    def GetAPICallFailureReason(self, hSteamAPICall: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUtils_GetAPICallFailureReason",
            _raw.integer(hSteamAPICall, 64, False, "hSteamAPICall"),
        )
        return _result

    def GetAPICallResult(
        self, hSteamAPICall: int, cubCallback: int, iCallbackExpected: int
    ) -> tuple[bool, bytes, bool]:
        _cubCallback = _raw.integer(cubCallback, 32, True, "cubCallback")
        _pCallback = _raw.out_array(ctypes.c_ubyte, _cubCallback)
        _pbFailed = ctypes.c_bool()
        _result = self._call(
            "SteamAPI_ISteamUtils_GetAPICallResult",
            _raw.integer(hSteamAPICall, 64, False, "hSteamAPICall"),
            _pCallback,
            _cubCallback,
            _raw.integer(iCallbackExpected, 32, True, "iCallbackExpected"),
            _pbFailed,
        )
        return _result, _raw.data(_pCallback), _pbFailed.value

    def GetIPCCallCount(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_GetIPCCallCount")
        return _result

    def SetWarningMessageHook(self, pFunction: object) -> None:
        self._call("SteamAPI_ISteamUtils_SetWarningMessageHook", pFunction)

    def IsOverlayEnabled(self) -> bool:
        _result = self._call("SteamAPI_ISteamUtils_IsOverlayEnabled")
        return _result

    def BOverlayNeedsPresent(self) -> bool:
        _result = self._call("SteamAPI_ISteamUtils_BOverlayNeedsPresent")
        return _result

    def CheckFileSignature(self, szFileName: str) -> CallResult[structs.CheckFileSignature_t]:
        return self._call_async(
            "SteamAPI_ISteamUtils_CheckFileSignature",
            structs.CheckFileSignature_t,
            _raw.string(szFileName, "szFileName"),
        )

    def ShowGamepadTextInput(
        self,
        eInputMode: int,
        eLineInputMode: int,
        pchDescription: str,
        unCharMax: int,
        pchExistingText: str,
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUtils_ShowGamepadTextInput",
            _raw.integer(eInputMode, 32, True, "eInputMode"),
            _raw.integer(eLineInputMode, 32, True, "eLineInputMode"),
            _raw.string(pchDescription, "pchDescription"),
            _raw.integer(unCharMax, 32, False, "unCharMax"),
            _raw.string(pchExistingText, "pchExistingText"),
        )
        return _result

    def GetEnteredGamepadTextLength(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_GetEnteredGamepadTextLength")
        return _result

    def GetEnteredGamepadTextInput(self, cchText: int) -> tuple[bool, str]:
        _cchText = _raw.integer(cchText, 32, False, "cchText")
        _pchText = _raw.out_array(ctypes.c_char, _cchText)
        _result = self._call("SteamAPI_ISteamUtils_GetEnteredGamepadTextInput", _pchText, _cchText)
        return _result, _raw.text(_pchText)

    def GetSteamUILanguage(self) -> str:
        _result = self._call("SteamAPI_ISteamUtils_GetSteamUILanguage")
        return _raw.decode(_result)

    def IsSteamRunningInVR(self) -> bool:
        _result = self._call("SteamAPI_ISteamUtils_IsSteamRunningInVR")
        return _result

    def SetOverlayNotificationInset(self, nHorizontalInset: int, nVerticalInset: int) -> None:
        self._call(
            "SteamAPI_ISteamUtils_SetOverlayNotificationInset",
            _raw.integer(nHorizontalInset, 32, True, "nHorizontalInset"),
            _raw.integer(nVerticalInset, 32, True, "nVerticalInset"),
        )

    def IsSteamInBigPictureMode(self) -> bool:
        _result = self._call("SteamAPI_ISteamUtils_IsSteamInBigPictureMode")
        return _result

    def StartVRDashboard(self) -> None:
        self._call("SteamAPI_ISteamUtils_StartVRDashboard")

    def IsVRHeadsetStreamingEnabled(self) -> bool:
        _result = self._call("SteamAPI_ISteamUtils_IsVRHeadsetStreamingEnabled")
        return _result

    def SetVRHeadsetStreamingEnabled(self, bEnabled: bool) -> None:
        self._call("SteamAPI_ISteamUtils_SetVRHeadsetStreamingEnabled", bEnabled)

    def IsSteamChinaLauncher(self) -> bool:
        _result = self._call("SteamAPI_ISteamUtils_IsSteamChinaLauncher")
        return _result

    def InitFilterText(self, unFilterOptions: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUtils_InitFilterText",
            _raw.integer(unFilterOptions, 32, False, "unFilterOptions"),
        )
        return _result

    def FilterText(
        self,
        eContext: int,
        sourceSteamID: SteamID | int,
        pchInputMessage: str,
        nByteSizeOutFilteredText: int,
    ) -> tuple[int, str]:
        _nByteSizeOutFilteredText = _raw.integer(
            nByteSizeOutFilteredText, 32, False, "nByteSizeOutFilteredText"
        )
        _pchOutFilteredText = _raw.out_array(ctypes.c_char, _nByteSizeOutFilteredText)
        _result = self._call(
            "SteamAPI_ISteamUtils_FilterText",
            _raw.integer(eContext, 32, True, "eContext"),
            _raw.steam_id(sourceSteamID, "sourceSteamID"),
            _raw.string(pchInputMessage, "pchInputMessage"),
            _pchOutFilteredText,
            _nByteSizeOutFilteredText,
        )
        return _result, _raw.text(_pchOutFilteredText)

    def GetIPv6ConnectivityState(self, eProtocol: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUtils_GetIPv6ConnectivityState",
            _raw.integer(eProtocol, 32, True, "eProtocol"),
        )
        return _result

    def ShowFloatingGamepadTextInput(
        self,
        eKeyboardMode: int,
        nTextFieldXPosition: int,
        nTextFieldYPosition: int,
        nTextFieldWidth: int,
        nTextFieldHeight: int,
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUtils_ShowFloatingGamepadTextInput",
            _raw.integer(eKeyboardMode, 32, True, "eKeyboardMode"),
            _raw.integer(nTextFieldXPosition, 32, True, "nTextFieldXPosition"),
            _raw.integer(nTextFieldYPosition, 32, True, "nTextFieldYPosition"),
            _raw.integer(nTextFieldWidth, 32, True, "nTextFieldWidth"),
            _raw.integer(nTextFieldHeight, 32, True, "nTextFieldHeight"),
        )
        return _result

    def SetGameLauncherMode(self, bLauncherMode: bool) -> None:
        self._call("SteamAPI_ISteamUtils_SetGameLauncherMode", bLauncherMode)

    def DismissFloatingGamepadTextInput(self) -> bool:
        _result = self._call("SteamAPI_ISteamUtils_DismissFloatingGamepadTextInput")
        return _result

    def DismissGamepadTextInput(self) -> bool:
        _result = self._call("SteamAPI_ISteamUtils_DismissGamepadTextInput")
        return _result

    def IsRunningOnSteamHardware(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_IsRunningOnSteamHardware")
        return _result

    def GetSteamHardwareDefaultConfig(self) -> int:
        _result = self._call("SteamAPI_ISteamUtils_GetSteamHardwareDefaultConfig")
        return _result

    def IsRunningUnderProton(self) -> bool:
        _result = self._call("SteamAPI_ISteamUtils_IsRunningUnderProton")
        return _result


class ISteamMatchmaking(_raw.Interface):
    __slots__ = ()

    def GetFavoriteGameCount(self) -> int:
        _result = self._call("SteamAPI_ISteamMatchmaking_GetFavoriteGameCount")
        return _result

    def GetFavoriteGame(self, iGame: int) -> tuple[bool, int, int, int, int, int, int]:
        _pnAppID = typedefs.AppId_t()
        _pnIP = typedefs.uint32()
        _pnConnPort = typedefs.uint16()
        _pnQueryPort = typedefs.uint16()
        _punFlags = typedefs.uint32()
        _pRTime32LastPlayedOnServer = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetFavoriteGame",
            _raw.integer(iGame, 32, True, "iGame"),
            _pnAppID,
            _pnIP,
            _pnConnPort,
            _pnQueryPort,
            _punFlags,
            _pRTime32LastPlayedOnServer,
        )
        return (
            _result,
            _pnAppID.value,
            _pnIP.value,
            _pnConnPort.value,
            _pnQueryPort.value,
            _punFlags.value,
            _pRTime32LastPlayedOnServer.value,
        )

    def AddFavoriteGame(
        self,
        nAppID: int,
        nIP: int,
        nConnPort: int,
        nQueryPort: int,
        unFlags: int,
        rTime32LastPlayedOnServer: int,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_AddFavoriteGame",
            _raw.integer(nAppID, 32, False, "nAppID"),
            _raw.integer(nIP, 32, False, "nIP"),
            _raw.integer(nConnPort, 16, False, "nConnPort"),
            _raw.integer(nQueryPort, 16, False, "nQueryPort"),
            _raw.integer(unFlags, 32, False, "unFlags"),
            _raw.integer(rTime32LastPlayedOnServer, 32, False, "rTime32LastPlayedOnServer"),
        )
        return _result

    def RemoveFavoriteGame(
        self, nAppID: int, nIP: int, nConnPort: int, nQueryPort: int, unFlags: int
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_RemoveFavoriteGame",
            _raw.integer(nAppID, 32, False, "nAppID"),
            _raw.integer(nIP, 32, False, "nIP"),
            _raw.integer(nConnPort, 16, False, "nConnPort"),
            _raw.integer(nQueryPort, 16, False, "nQueryPort"),
            _raw.integer(unFlags, 32, False, "unFlags"),
        )
        return _result

    def RequestLobbyList(self) -> CallResult[structs.LobbyMatchList_t]:
        return self._call_async(
            "SteamAPI_ISteamMatchmaking_RequestLobbyList", structs.LobbyMatchList_t
        )

    def AddRequestLobbyListStringFilter(
        self, pchKeyToMatch: str, pchValueToMatch: str, eComparisonType: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_AddRequestLobbyListStringFilter",
            _raw.string(pchKeyToMatch, "pchKeyToMatch"),
            _raw.string(pchValueToMatch, "pchValueToMatch"),
            _raw.integer(eComparisonType, 32, True, "eComparisonType"),
        )

    def AddRequestLobbyListNumericalFilter(
        self, pchKeyToMatch: str, nValueToMatch: int, eComparisonType: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_AddRequestLobbyListNumericalFilter",
            _raw.string(pchKeyToMatch, "pchKeyToMatch"),
            _raw.integer(nValueToMatch, 32, True, "nValueToMatch"),
            _raw.integer(eComparisonType, 32, True, "eComparisonType"),
        )

    def AddRequestLobbyListNearValueFilter(
        self, pchKeyToMatch: str, nValueToBeCloseTo: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_AddRequestLobbyListNearValueFilter",
            _raw.string(pchKeyToMatch, "pchKeyToMatch"),
            _raw.integer(nValueToBeCloseTo, 32, True, "nValueToBeCloseTo"),
        )

    def AddRequestLobbyListFilterSlotsAvailable(self, nSlotsAvailable: int) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_AddRequestLobbyListFilterSlotsAvailable",
            _raw.integer(nSlotsAvailable, 32, True, "nSlotsAvailable"),
        )

    def AddRequestLobbyListDistanceFilter(self, eLobbyDistanceFilter: int) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_AddRequestLobbyListDistanceFilter",
            _raw.integer(eLobbyDistanceFilter, 32, True, "eLobbyDistanceFilter"),
        )

    def AddRequestLobbyListResultCountFilter(self, cMaxResults: int) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_AddRequestLobbyListResultCountFilter",
            _raw.integer(cMaxResults, 32, True, "cMaxResults"),
        )

    def AddRequestLobbyListCompatibleMembersFilter(self, steamIDLobby: SteamID | int) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_AddRequestLobbyListCompatibleMembersFilter",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
        )

    def GetLobbyByIndex(self, iLobby: int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyByIndex", _raw.integer(iLobby, 32, True, "iLobby")
        )
        return SteamID(_result)

    def CreateLobby(self, eLobbyType: int, cMaxMembers: int) -> CallResult[structs.LobbyCreated_t]:
        return self._call_async(
            "SteamAPI_ISteamMatchmaking_CreateLobby",
            structs.LobbyCreated_t,
            _raw.integer(eLobbyType, 32, True, "eLobbyType"),
            _raw.integer(cMaxMembers, 32, True, "cMaxMembers"),
        )

    def JoinLobby(self, steamIDLobby: SteamID | int) -> CallResult[structs.LobbyEnter_t]:
        return self._call_async(
            "SteamAPI_ISteamMatchmaking_JoinLobby",
            structs.LobbyEnter_t,
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
        )

    def LeaveLobby(self, steamIDLobby: SteamID | int) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_LeaveLobby", _raw.steam_id(steamIDLobby, "steamIDLobby")
        )

    def InviteUserToLobby(self, steamIDLobby: SteamID | int, steamIDInvitee: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_InviteUserToLobby",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.steam_id(steamIDInvitee, "steamIDInvitee"),
        )
        return _result

    def GetNumLobbyMembers(self, steamIDLobby: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetNumLobbyMembers",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
        )
        return _result

    def GetLobbyMemberByIndex(self, steamIDLobby: SteamID | int, iMember: int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyMemberByIndex",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.integer(iMember, 32, True, "iMember"),
        )
        return SteamID(_result)

    def GetLobbyData(self, steamIDLobby: SteamID | int, pchKey: str) -> str:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyData",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.string(pchKey, "pchKey"),
        )
        return _raw.decode(_result)

    def SetLobbyData(self, steamIDLobby: SteamID | int, pchKey: str, pchValue: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_SetLobbyData",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.string(pchKey, "pchKey"),
            _raw.string(pchValue, "pchValue"),
        )
        return _result

    def GetLobbyDataCount(self, steamIDLobby: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyDataCount",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
        )
        return _result

    def GetLobbyDataByIndex(
        self,
        steamIDLobby: SteamID | int,
        iLobbyData: int,
        cchKeyBufferSize: int,
        cchValueBufferSize: int,
    ) -> tuple[bool, str, str]:
        _cchKeyBufferSize = _raw.integer(cchKeyBufferSize, 32, True, "cchKeyBufferSize")
        _cchValueBufferSize = _raw.integer(cchValueBufferSize, 32, True, "cchValueBufferSize")
        _pchKey = _raw.out_array(ctypes.c_char, _cchKeyBufferSize)
        _pchValue = _raw.out_array(ctypes.c_char, _cchValueBufferSize)
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyDataByIndex",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.integer(iLobbyData, 32, True, "iLobbyData"),
            _pchKey,
            _cchKeyBufferSize,
            _pchValue,
            _cchValueBufferSize,
        )
        return _result, _raw.text(_pchKey), _raw.text(_pchValue)

    def DeleteLobbyData(self, steamIDLobby: SteamID | int, pchKey: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_DeleteLobbyData",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.string(pchKey, "pchKey"),
        )
        return _result

    def GetLobbyMemberData(
        self, steamIDLobby: SteamID | int, steamIDUser: SteamID | int, pchKey: str
    ) -> str:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyMemberData",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchKey, "pchKey"),
        )
        return _raw.decode(_result)

    def SetLobbyMemberData(self, steamIDLobby: SteamID | int, pchKey: str, pchValue: str) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_SetLobbyMemberData",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.string(pchKey, "pchKey"),
            _raw.string(pchValue, "pchValue"),
        )

    def SendLobbyChatMsg(self, steamIDLobby: SteamID | int, pvMsgBody: _raw.Bytes) -> bool:
        _pvMsgBody = _raw.buffer(pvMsgBody)
        _cubMsgBody = _raw.integer(_raw.length("cubMsgBody", _pvMsgBody), 32, True, "cubMsgBody")
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_SendLobbyChatMsg",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _pvMsgBody,
            _cubMsgBody,
        )
        return _result

    def GetLobbyChatEntry(
        self, steamIDLobby: SteamID | int, iChatID: int, cubData: int
    ) -> tuple[int, SteamID, bytes, int]:
        _cubData = _raw.integer(cubData, 32, True, "cubData")
        _pSteamIDUser = structs.CSteamID()
        _pvData = _raw.out_array(ctypes.c_ubyte, _cubData)
        _peChatEntryType = ctypes.c_int()
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyChatEntry",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.integer(iChatID, 32, True, "iChatID"),
            _pSteamIDUser,
            _pvData,
            _cubData,
            _peChatEntryType,
        )
        return (
            _result,
            SteamID(_pSteamIDUser.m_steamid),
            _raw.data(_pvData, _result),
            _peChatEntryType.value,
        )

    def RequestLobbyData(self, steamIDLobby: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_RequestLobbyData",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
        )
        return _result

    def SetLobbyGameServer(
        self,
        steamIDLobby: SteamID | int,
        unGameServerIP: int,
        unGameServerPort: int,
        steamIDGameServer: SteamID | int,
    ) -> None:
        self._call(
            "SteamAPI_ISteamMatchmaking_SetLobbyGameServer",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.integer(unGameServerIP, 32, False, "unGameServerIP"),
            _raw.integer(unGameServerPort, 16, False, "unGameServerPort"),
            _raw.steam_id(steamIDGameServer, "steamIDGameServer"),
        )

    def GetLobbyGameServer(self, steamIDLobby: SteamID | int) -> tuple[bool, int, int, SteamID]:
        _punGameServerIP = typedefs.uint32()
        _punGameServerPort = typedefs.uint16()
        _psteamIDGameServer = structs.CSteamID()
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyGameServer",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _punGameServerIP,
            _punGameServerPort,
            _psteamIDGameServer,
        )
        return (
            _result,
            _punGameServerIP.value,
            _punGameServerPort.value,
            SteamID(_psteamIDGameServer.m_steamid),
        )

    def SetLobbyMemberLimit(self, steamIDLobby: SteamID | int, cMaxMembers: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_SetLobbyMemberLimit",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.integer(cMaxMembers, 32, True, "cMaxMembers"),
        )
        return _result

    def GetLobbyMemberLimit(self, steamIDLobby: SteamID | int) -> int:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyMemberLimit",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
        )
        return _result

    def SetLobbyType(self, steamIDLobby: SteamID | int, eLobbyType: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_SetLobbyType",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.integer(eLobbyType, 32, True, "eLobbyType"),
        )
        return _result

    def SetLobbyJoinable(self, steamIDLobby: SteamID | int, bLobbyJoinable: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_SetLobbyJoinable",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            bLobbyJoinable,
        )
        return _result

    def GetLobbyOwner(self, steamIDLobby: SteamID | int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_GetLobbyOwner", _raw.steam_id(steamIDLobby, "steamIDLobby")
        )
        return SteamID(_result)

    def SetLobbyOwner(self, steamIDLobby: SteamID | int, steamIDNewOwner: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_SetLobbyOwner",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.steam_id(steamIDNewOwner, "steamIDNewOwner"),
        )
        return _result

    def SetLinkedLobby(
        self, steamIDLobby: SteamID | int, steamIDLobbyDependent: SteamID | int
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamMatchmaking_SetLinkedLobby",
            _raw.steam_id(steamIDLobby, "steamIDLobby"),
            _raw.steam_id(steamIDLobbyDependent, "steamIDLobbyDependent"),
        )
        return _result


class ISteamMatchmakingServers(_raw.Interface):
    __slots__ = ()

    def RequestInternetServerList(
        self, iApp: int, ppchFilters: object, nFilters: int, pRequestServersResponse: object
    ) -> int | None:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_RequestInternetServerList",
            _raw.integer(iApp, 32, False, "iApp"),
            ppchFilters,
            _raw.integer(nFilters, 32, False, "nFilters"),
            pRequestServersResponse,
        )
        return _result

    def RequestLANServerList(self, iApp: int, pRequestServersResponse: object) -> int | None:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_RequestLANServerList",
            _raw.integer(iApp, 32, False, "iApp"),
            pRequestServersResponse,
        )
        return _result

    def RequestFriendsServerList(
        self, iApp: int, ppchFilters: object, nFilters: int, pRequestServersResponse: object
    ) -> int | None:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_RequestFriendsServerList",
            _raw.integer(iApp, 32, False, "iApp"),
            ppchFilters,
            _raw.integer(nFilters, 32, False, "nFilters"),
            pRequestServersResponse,
        )
        return _result

    def RequestFavoritesServerList(
        self, iApp: int, ppchFilters: object, nFilters: int, pRequestServersResponse: object
    ) -> int | None:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_RequestFavoritesServerList",
            _raw.integer(iApp, 32, False, "iApp"),
            ppchFilters,
            _raw.integer(nFilters, 32, False, "nFilters"),
            pRequestServersResponse,
        )
        return _result

    def RequestHistoryServerList(
        self, iApp: int, ppchFilters: object, nFilters: int, pRequestServersResponse: object
    ) -> int | None:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_RequestHistoryServerList",
            _raw.integer(iApp, 32, False, "iApp"),
            ppchFilters,
            _raw.integer(nFilters, 32, False, "nFilters"),
            pRequestServersResponse,
        )
        return _result

    def RequestSpectatorServerList(
        self, iApp: int, ppchFilters: object, nFilters: int, pRequestServersResponse: object
    ) -> int | None:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_RequestSpectatorServerList",
            _raw.integer(iApp, 32, False, "iApp"),
            ppchFilters,
            _raw.integer(nFilters, 32, False, "nFilters"),
            pRequestServersResponse,
        )
        return _result

    def ReleaseRequest(self, hServerListRequest: int | None) -> None:
        self._call("SteamAPI_ISteamMatchmakingServers_ReleaseRequest", hServerListRequest)

    def GetServerDetails(
        self, hRequest: int | None, iServer: int
    ) -> structs.gameserveritem_t | None:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_GetServerDetails",
            hRequest,
            _raw.integer(iServer, 32, True, "iServer"),
        )
        return _raw.contents(_result)

    def CancelQuery(self, hRequest: int | None) -> None:
        self._call("SteamAPI_ISteamMatchmakingServers_CancelQuery", hRequest)

    def RefreshQuery(self, hRequest: int | None) -> None:
        self._call("SteamAPI_ISteamMatchmakingServers_RefreshQuery", hRequest)

    def IsRefreshing(self, hRequest: int | None) -> bool:
        _result = self._call("SteamAPI_ISteamMatchmakingServers_IsRefreshing", hRequest)
        return _result

    def GetServerCount(self, hRequest: int | None) -> int:
        _result = self._call("SteamAPI_ISteamMatchmakingServers_GetServerCount", hRequest)
        return _result

    def RefreshServer(self, hRequest: int | None, iServer: int) -> None:
        self._call(
            "SteamAPI_ISteamMatchmakingServers_RefreshServer",
            hRequest,
            _raw.integer(iServer, 32, True, "iServer"),
        )

    def PingServer(self, unIP: int, usPort: int, pRequestServersResponse: object) -> int:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_PingServer",
            _raw.integer(unIP, 32, False, "unIP"),
            _raw.integer(usPort, 16, False, "usPort"),
            pRequestServersResponse,
        )
        return _result

    def PlayerDetails(self, unIP: int, usPort: int, pRequestServersResponse: object) -> int:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_PlayerDetails",
            _raw.integer(unIP, 32, False, "unIP"),
            _raw.integer(usPort, 16, False, "usPort"),
            pRequestServersResponse,
        )
        return _result

    def ServerRules(self, unIP: int, usPort: int, pRequestServersResponse: object) -> int:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_ServerRules",
            _raw.integer(unIP, 32, False, "unIP"),
            _raw.integer(usPort, 16, False, "usPort"),
            pRequestServersResponse,
        )
        return _result

    def ServerFriends(self, unIP: int, usPort: int, pRequestServersResponse: object) -> int:
        _result = self._call(
            "SteamAPI_ISteamMatchmakingServers_ServerFriends",
            _raw.integer(unIP, 32, False, "unIP"),
            _raw.integer(usPort, 16, False, "usPort"),
            pRequestServersResponse,
        )
        return _result

    def CancelServerQuery(self, hServerQuery: int) -> None:
        self._call(
            "SteamAPI_ISteamMatchmakingServers_CancelServerQuery",
            _raw.integer(hServerQuery, 32, True, "hServerQuery"),
        )


class ISteamParties(_raw.Interface):
    __slots__ = ()

    def GetNumActiveBeacons(self) -> int:
        _result = self._call("SteamAPI_ISteamParties_GetNumActiveBeacons")
        return _result

    def GetBeaconByIndex(self, unIndex: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamParties_GetBeaconByIndex", _raw.integer(unIndex, 32, False, "unIndex")
        )
        return _result

    def GetBeaconDetails(
        self, ulBeaconID: int, cchMetadata: int
    ) -> tuple[bool, SteamID, structs.SteamPartyBeaconLocation_t, str]:
        _cchMetadata = _raw.integer(cchMetadata, 32, True, "cchMetadata")
        _pSteamIDBeaconOwner = structs.CSteamID()
        _pLocation = structs.SteamPartyBeaconLocation_t()
        _pchMetadata = _raw.out_array(ctypes.c_char, _cchMetadata)
        _result = self._call(
            "SteamAPI_ISteamParties_GetBeaconDetails",
            _raw.integer(ulBeaconID, 64, False, "ulBeaconID"),
            _pSteamIDBeaconOwner,
            _pLocation,
            _pchMetadata,
            _cchMetadata,
        )
        return _result, SteamID(_pSteamIDBeaconOwner.m_steamid), _pLocation, _raw.text(_pchMetadata)

    def JoinParty(self, ulBeaconID: int) -> CallResult[structs.JoinPartyCallback_t]:
        return self._call_async(
            "SteamAPI_ISteamParties_JoinParty",
            structs.JoinPartyCallback_t,
            _raw.integer(ulBeaconID, 64, False, "ulBeaconID"),
        )

    def GetNumAvailableBeaconLocations(self) -> tuple[bool, int]:
        _puNumLocations = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamParties_GetNumAvailableBeaconLocations", _puNumLocations
        )
        return _result, _puNumLocations.value

    def GetAvailableBeaconLocations(
        self, uMaxNumLocations: int
    ) -> tuple[bool, list[structs.SteamPartyBeaconLocation_t]]:
        _uMaxNumLocations = _raw.integer(uMaxNumLocations, 32, False, "uMaxNumLocations")
        _pLocationList = _raw.out_array(structs.SteamPartyBeaconLocation_t, _uMaxNumLocations)
        _result = self._call(
            "SteamAPI_ISteamParties_GetAvailableBeaconLocations", _pLocationList, _uMaxNumLocations
        )
        return _result, _raw.items(_pLocationList)

    def CreateBeacon(
        self,
        unOpenSlots: int,
        pBeaconLocation: structs.SteamPartyBeaconLocation_t | None,
        pchConnectString: str,
        pchMetadata: str,
    ) -> CallResult[structs.CreateBeaconCallback_t]:
        return self._call_async(
            "SteamAPI_ISteamParties_CreateBeacon",
            structs.CreateBeaconCallback_t,
            _raw.integer(unOpenSlots, 32, False, "unOpenSlots"),
            pBeaconLocation,
            _raw.string(pchConnectString, "pchConnectString"),
            _raw.string(pchMetadata, "pchMetadata"),
        )

    def OnReservationCompleted(self, ulBeacon: int, steamIDUser: SteamID | int) -> None:
        self._call(
            "SteamAPI_ISteamParties_OnReservationCompleted",
            _raw.integer(ulBeacon, 64, False, "ulBeacon"),
            _raw.steam_id(steamIDUser, "steamIDUser"),
        )

    def CancelReservation(self, ulBeacon: int, steamIDUser: SteamID | int) -> None:
        self._call(
            "SteamAPI_ISteamParties_CancelReservation",
            _raw.integer(ulBeacon, 64, False, "ulBeacon"),
            _raw.steam_id(steamIDUser, "steamIDUser"),
        )

    def ChangeNumOpenSlots(
        self, ulBeacon: int, unOpenSlots: int
    ) -> CallResult[structs.ChangeNumOpenSlotsCallback_t]:
        return self._call_async(
            "SteamAPI_ISteamParties_ChangeNumOpenSlots",
            structs.ChangeNumOpenSlotsCallback_t,
            _raw.integer(ulBeacon, 64, False, "ulBeacon"),
            _raw.integer(unOpenSlots, 32, False, "unOpenSlots"),
        )

    def DestroyBeacon(self, ulBeacon: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamParties_DestroyBeacon", _raw.integer(ulBeacon, 64, False, "ulBeacon")
        )
        return _result

    def GetBeaconLocationData(
        self, BeaconLocation: structs.SteamPartyBeaconLocation_t, eData: int, cchDataStringOut: int
    ) -> tuple[bool, str]:
        _raw.check_struct_passing(
            "SteamAPI_ISteamParties_GetBeaconLocationData", "SteamPartyBeaconLocation_t"
        )
        _cchDataStringOut = _raw.integer(cchDataStringOut, 32, True, "cchDataStringOut")
        _pchDataStringOut = _raw.out_array(ctypes.c_char, _cchDataStringOut)
        _result = self._call(
            "SteamAPI_ISteamParties_GetBeaconLocationData",
            BeaconLocation,
            _raw.integer(eData, 32, True, "eData"),
            _pchDataStringOut,
            _cchDataStringOut,
        )
        return _result, _raw.text(_pchDataStringOut)


class ISteamRemoteStorage(_raw.Interface):
    __slots__ = ()

    def FileWrite(self, pchFile: str, pvData: _raw.Bytes) -> bool:
        _pvData = _raw.buffer(pvData)
        _cubData = _raw.integer(_raw.length("cubData", _pvData), 32, True, "cubData")
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileWrite",
            _raw.string(pchFile, "pchFile"),
            _pvData,
            _cubData,
        )
        return _result

    def FileRead(self, pchFile: str, cubDataToRead: int) -> tuple[int, bytes]:
        _cubDataToRead = _raw.integer(cubDataToRead, 32, True, "cubDataToRead")
        _pvData = _raw.out_array(ctypes.c_ubyte, _cubDataToRead)
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileRead",
            _raw.string(pchFile, "pchFile"),
            _pvData,
            _cubDataToRead,
        )
        return _result, _raw.data(_pvData, _result)

    def FileWriteAsync(
        self, pchFile: str, pvData: _raw.Bytes
    ) -> CallResult[structs.RemoteStorageFileWriteAsyncComplete_t]:
        _pvData = _raw.buffer(pvData)
        _cubData = _raw.integer(_raw.length("cubData", _pvData), 32, False, "cubData")
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_FileWriteAsync",
            structs.RemoteStorageFileWriteAsyncComplete_t,
            _raw.string(pchFile, "pchFile"),
            _pvData,
            _cubData,
        )

    def FileReadAsync(
        self, pchFile: str, nOffset: int, cubToRead: int
    ) -> CallResult[structs.RemoteStorageFileReadAsyncComplete_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_FileReadAsync",
            structs.RemoteStorageFileReadAsyncComplete_t,
            _raw.string(pchFile, "pchFile"),
            _raw.integer(nOffset, 32, False, "nOffset"),
            _raw.integer(cubToRead, 32, False, "cubToRead"),
        )

    def FileReadAsyncComplete(self, hReadCall: int, cubToRead: int) -> tuple[bool, bytes]:
        _cubToRead = _raw.integer(cubToRead, 32, False, "cubToRead")
        _pvBuffer = _raw.out_array(ctypes.c_ubyte, _cubToRead)
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileReadAsyncComplete",
            _raw.integer(hReadCall, 64, False, "hReadCall"),
            _pvBuffer,
            _cubToRead,
        )
        return _result, _raw.data(_pvBuffer)

    def FileForget(self, pchFile: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileForget", _raw.string(pchFile, "pchFile")
        )
        return _result

    def FileDelete(self, pchFile: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileDelete", _raw.string(pchFile, "pchFile")
        )
        return _result

    def FileShare(self, pchFile: str) -> CallResult[structs.RemoteStorageFileShareResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_FileShare",
            structs.RemoteStorageFileShareResult_t,
            _raw.string(pchFile, "pchFile"),
        )

    def SetSyncPlatforms(self, pchFile: str, eRemoteStoragePlatform: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_SetSyncPlatforms",
            _raw.string(pchFile, "pchFile"),
            _raw.integer(eRemoteStoragePlatform, 32, True, "eRemoteStoragePlatform"),
        )
        return _result

    def FileWriteStreamOpen(self, pchFile: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileWriteStreamOpen", _raw.string(pchFile, "pchFile")
        )
        return _result

    def FileWriteStreamWriteChunk(self, writeHandle: int, pvData: _raw.Bytes) -> bool:
        _pvData = _raw.buffer(pvData)
        _cubData = _raw.integer(_raw.length("cubData", _pvData), 32, True, "cubData")
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileWriteStreamWriteChunk",
            _raw.integer(writeHandle, 64, False, "writeHandle"),
            _pvData,
            _cubData,
        )
        return _result

    def FileWriteStreamClose(self, writeHandle: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileWriteStreamClose",
            _raw.integer(writeHandle, 64, False, "writeHandle"),
        )
        return _result

    def FileWriteStreamCancel(self, writeHandle: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileWriteStreamCancel",
            _raw.integer(writeHandle, 64, False, "writeHandle"),
        )
        return _result

    def FileExists(self, pchFile: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FileExists", _raw.string(pchFile, "pchFile")
        )
        return _result

    def FilePersisted(self, pchFile: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_FilePersisted", _raw.string(pchFile, "pchFile")
        )
        return _result

    def GetFileSize(self, pchFile: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_GetFileSize", _raw.string(pchFile, "pchFile")
        )
        return _result

    def GetFileTimestamp(self, pchFile: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_GetFileTimestamp", _raw.string(pchFile, "pchFile")
        )
        return _result

    def GetSyncPlatforms(self, pchFile: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_GetSyncPlatforms", _raw.string(pchFile, "pchFile")
        )
        return _result

    def GetFileCount(self) -> int:
        _result = self._call("SteamAPI_ISteamRemoteStorage_GetFileCount")
        return _result

    def GetFileNameAndSize(self, iFile: int) -> tuple[str, int]:
        _pnFileSizeInBytes = typedefs.int32()
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_GetFileNameAndSize",
            _raw.integer(iFile, 32, True, "iFile"),
            _pnFileSizeInBytes,
        )
        return _raw.decode(_result), _pnFileSizeInBytes.value

    def GetQuota(self) -> tuple[bool, int, int]:
        _pnTotalBytes = typedefs.uint64()
        _puAvailableBytes = typedefs.uint64()
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_GetQuota", _pnTotalBytes, _puAvailableBytes
        )
        return _result, _pnTotalBytes.value, _puAvailableBytes.value

    def IsCloudEnabledForAccount(self) -> bool:
        _result = self._call("SteamAPI_ISteamRemoteStorage_IsCloudEnabledForAccount")
        return _result

    def IsCloudEnabledForApp(self) -> bool:
        _result = self._call("SteamAPI_ISteamRemoteStorage_IsCloudEnabledForApp")
        return _result

    def SetCloudEnabledForApp(self, bEnabled: bool) -> None:
        self._call("SteamAPI_ISteamRemoteStorage_SetCloudEnabledForApp", bEnabled)

    def UGCDownload(
        self, hContent: int, unPriority: int
    ) -> CallResult[structs.RemoteStorageDownloadUGCResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_UGCDownload",
            structs.RemoteStorageDownloadUGCResult_t,
            _raw.integer(hContent, 64, False, "hContent"),
            _raw.integer(unPriority, 32, False, "unPriority"),
        )

    def GetUGCDownloadProgress(self, hContent: int) -> tuple[bool, int, int]:
        _pnBytesDownloaded = typedefs.int32()
        _pnBytesExpected = typedefs.int32()
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_GetUGCDownloadProgress",
            _raw.integer(hContent, 64, False, "hContent"),
            _pnBytesDownloaded,
            _pnBytesExpected,
        )
        return _result, _pnBytesDownloaded.value, _pnBytesExpected.value

    def GetUGCDetails(self, hContent: int) -> tuple[bool, int, str, int, SteamID]:
        _pnAppID = typedefs.AppId_t()
        _ppchName = ctypes.c_char_p()
        _pnFileSizeInBytes = typedefs.int32()
        _pSteamIDOwner = structs.CSteamID()
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_GetUGCDetails",
            _raw.integer(hContent, 64, False, "hContent"),
            _pnAppID,
            _ppchName,
            _pnFileSizeInBytes,
            _pSteamIDOwner,
        )
        return (
            _result,
            _pnAppID.value,
            _raw.decode(_ppchName.value),
            _pnFileSizeInBytes.value,
            SteamID(_pSteamIDOwner.m_steamid),
        )

    def UGCRead(
        self, hContent: int, cubDataToRead: int, cOffset: int, eAction: int
    ) -> tuple[int, bytes]:
        _cubDataToRead = _raw.integer(cubDataToRead, 32, True, "cubDataToRead")
        _pvData = _raw.out_array(ctypes.c_ubyte, _cubDataToRead)
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_UGCRead",
            _raw.integer(hContent, 64, False, "hContent"),
            _pvData,
            _cubDataToRead,
            _raw.integer(cOffset, 32, False, "cOffset"),
            _raw.integer(eAction, 32, True, "eAction"),
        )
        return _result, _raw.data(_pvData, _result)

    def GetCachedUGCCount(self) -> int:
        _result = self._call("SteamAPI_ISteamRemoteStorage_GetCachedUGCCount")
        return _result

    def GetCachedUGCHandle(self, iCachedContent: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_GetCachedUGCHandle",
            _raw.integer(iCachedContent, 32, True, "iCachedContent"),
        )
        return _result

    def PublishWorkshopFile(
        self,
        pchFile: str,
        pchPreviewFile: str,
        nConsumerAppId: int,
        pchTitle: str,
        pchDescription: str,
        eVisibility: int,
        pTags: structs.SteamParamStringArray_t | None,
        eWorkshopFileType: int,
    ) -> CallResult[structs.RemoteStoragePublishFileProgress_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_PublishWorkshopFile",
            structs.RemoteStoragePublishFileProgress_t,
            _raw.string(pchFile, "pchFile"),
            _raw.string(pchPreviewFile, "pchPreviewFile"),
            _raw.integer(nConsumerAppId, 32, False, "nConsumerAppId"),
            _raw.string(pchTitle, "pchTitle"),
            _raw.string(pchDescription, "pchDescription"),
            _raw.integer(eVisibility, 32, True, "eVisibility"),
            pTags,
            _raw.integer(eWorkshopFileType, 32, True, "eWorkshopFileType"),
        )

    def CreatePublishedFileUpdateRequest(self, unPublishedFileId: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_CreatePublishedFileUpdateRequest",
            _raw.integer(unPublishedFileId, 64, False, "unPublishedFileId"),
        )
        return _result

    def UpdatePublishedFileFile(self, updateHandle: int, pchFile: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_UpdatePublishedFileFile",
            _raw.integer(updateHandle, 64, False, "updateHandle"),
            _raw.string(pchFile, "pchFile"),
        )
        return _result

    def UpdatePublishedFilePreviewFile(self, updateHandle: int, pchPreviewFile: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_UpdatePublishedFilePreviewFile",
            _raw.integer(updateHandle, 64, False, "updateHandle"),
            _raw.string(pchPreviewFile, "pchPreviewFile"),
        )
        return _result

    def UpdatePublishedFileTitle(self, updateHandle: int, pchTitle: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_UpdatePublishedFileTitle",
            _raw.integer(updateHandle, 64, False, "updateHandle"),
            _raw.string(pchTitle, "pchTitle"),
        )
        return _result

    def UpdatePublishedFileDescription(self, updateHandle: int, pchDescription: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_UpdatePublishedFileDescription",
            _raw.integer(updateHandle, 64, False, "updateHandle"),
            _raw.string(pchDescription, "pchDescription"),
        )
        return _result

    def UpdatePublishedFileVisibility(self, updateHandle: int, eVisibility: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_UpdatePublishedFileVisibility",
            _raw.integer(updateHandle, 64, False, "updateHandle"),
            _raw.integer(eVisibility, 32, True, "eVisibility"),
        )
        return _result

    def UpdatePublishedFileTags(
        self, updateHandle: int, pTags: structs.SteamParamStringArray_t | None
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_UpdatePublishedFileTags",
            _raw.integer(updateHandle, 64, False, "updateHandle"),
            pTags,
        )
        return _result

    def CommitPublishedFileUpdate(
        self, updateHandle: int
    ) -> CallResult[structs.RemoteStorageUpdatePublishedFileResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_CommitPublishedFileUpdate",
            structs.RemoteStorageUpdatePublishedFileResult_t,
            _raw.integer(updateHandle, 64, False, "updateHandle"),
        )

    def GetPublishedFileDetails(
        self, unPublishedFileId: int, unMaxSecondsOld: int
    ) -> CallResult[structs.RemoteStorageGetPublishedFileDetailsResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_GetPublishedFileDetails",
            structs.RemoteStorageGetPublishedFileDetailsResult_t,
            _raw.integer(unPublishedFileId, 64, False, "unPublishedFileId"),
            _raw.integer(unMaxSecondsOld, 32, False, "unMaxSecondsOld"),
        )

    def DeletePublishedFile(
        self, unPublishedFileId: int
    ) -> CallResult[structs.RemoteStorageDeletePublishedFileResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_DeletePublishedFile",
            structs.RemoteStorageDeletePublishedFileResult_t,
            _raw.integer(unPublishedFileId, 64, False, "unPublishedFileId"),
        )

    def EnumerateUserPublishedFiles(
        self, unStartIndex: int
    ) -> CallResult[structs.RemoteStorageEnumerateUserPublishedFilesResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_EnumerateUserPublishedFiles",
            structs.RemoteStorageEnumerateUserPublishedFilesResult_t,
            _raw.integer(unStartIndex, 32, False, "unStartIndex"),
        )

    def SubscribePublishedFile(
        self, unPublishedFileId: int
    ) -> CallResult[structs.RemoteStorageSubscribePublishedFileResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_SubscribePublishedFile",
            structs.RemoteStorageSubscribePublishedFileResult_t,
            _raw.integer(unPublishedFileId, 64, False, "unPublishedFileId"),
        )

    def EnumerateUserSubscribedFiles(
        self, unStartIndex: int
    ) -> CallResult[structs.RemoteStorageEnumerateUserSubscribedFilesResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_EnumerateUserSubscribedFiles",
            structs.RemoteStorageEnumerateUserSubscribedFilesResult_t,
            _raw.integer(unStartIndex, 32, False, "unStartIndex"),
        )

    def UnsubscribePublishedFile(
        self, unPublishedFileId: int
    ) -> CallResult[structs.RemoteStorageUnsubscribePublishedFileResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_UnsubscribePublishedFile",
            structs.RemoteStorageUnsubscribePublishedFileResult_t,
            _raw.integer(unPublishedFileId, 64, False, "unPublishedFileId"),
        )

    def UpdatePublishedFileSetChangeDescription(
        self, updateHandle: int, pchChangeDescription: str
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_UpdatePublishedFileSetChangeDescription",
            _raw.integer(updateHandle, 64, False, "updateHandle"),
            _raw.string(pchChangeDescription, "pchChangeDescription"),
        )
        return _result

    def GetPublishedItemVoteDetails(
        self, unPublishedFileId: int
    ) -> CallResult[structs.RemoteStorageGetPublishedItemVoteDetailsResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_GetPublishedItemVoteDetails",
            structs.RemoteStorageGetPublishedItemVoteDetailsResult_t,
            _raw.integer(unPublishedFileId, 64, False, "unPublishedFileId"),
        )

    def UpdateUserPublishedItemVote(
        self, unPublishedFileId: int, bVoteUp: bool
    ) -> CallResult[structs.RemoteStorageUpdateUserPublishedItemVoteResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_UpdateUserPublishedItemVote",
            structs.RemoteStorageUpdateUserPublishedItemVoteResult_t,
            _raw.integer(unPublishedFileId, 64, False, "unPublishedFileId"),
            bVoteUp,
        )

    def GetUserPublishedItemVoteDetails(
        self, unPublishedFileId: int
    ) -> CallResult[structs.RemoteStorageGetPublishedItemVoteDetailsResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_GetUserPublishedItemVoteDetails",
            structs.RemoteStorageGetPublishedItemVoteDetailsResult_t,
            _raw.integer(unPublishedFileId, 64, False, "unPublishedFileId"),
        )

    def EnumerateUserSharedWorkshopFiles(
        self,
        steamId: SteamID | int,
        unStartIndex: int,
        pRequiredTags: structs.SteamParamStringArray_t | None,
        pExcludedTags: structs.SteamParamStringArray_t | None,
    ) -> CallResult[structs.RemoteStorageEnumerateUserPublishedFilesResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_EnumerateUserSharedWorkshopFiles",
            structs.RemoteStorageEnumerateUserPublishedFilesResult_t,
            _raw.steam_id(steamId, "steamId"),
            _raw.integer(unStartIndex, 32, False, "unStartIndex"),
            pRequiredTags,
            pExcludedTags,
        )

    def PublishVideo(
        self,
        eVideoProvider: int,
        pchVideoAccount: str,
        pchVideoIdentifier: str,
        pchPreviewFile: str,
        nConsumerAppId: int,
        pchTitle: str,
        pchDescription: str,
        eVisibility: int,
        pTags: structs.SteamParamStringArray_t | None,
    ) -> CallResult[structs.RemoteStoragePublishFileProgress_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_PublishVideo",
            structs.RemoteStoragePublishFileProgress_t,
            _raw.integer(eVideoProvider, 32, True, "eVideoProvider"),
            _raw.string(pchVideoAccount, "pchVideoAccount"),
            _raw.string(pchVideoIdentifier, "pchVideoIdentifier"),
            _raw.string(pchPreviewFile, "pchPreviewFile"),
            _raw.integer(nConsumerAppId, 32, False, "nConsumerAppId"),
            _raw.string(pchTitle, "pchTitle"),
            _raw.string(pchDescription, "pchDescription"),
            _raw.integer(eVisibility, 32, True, "eVisibility"),
            pTags,
        )

    def SetUserPublishedFileAction(
        self, unPublishedFileId: int, eAction: int
    ) -> CallResult[structs.RemoteStorageSetUserPublishedFileActionResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_SetUserPublishedFileAction",
            structs.RemoteStorageSetUserPublishedFileActionResult_t,
            _raw.integer(unPublishedFileId, 64, False, "unPublishedFileId"),
            _raw.integer(eAction, 32, True, "eAction"),
        )

    def EnumeratePublishedFilesByUserAction(
        self, eAction: int, unStartIndex: int
    ) -> CallResult[structs.RemoteStorageEnumeratePublishedFilesByUserActionResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_EnumeratePublishedFilesByUserAction",
            structs.RemoteStorageEnumeratePublishedFilesByUserActionResult_t,
            _raw.integer(eAction, 32, True, "eAction"),
            _raw.integer(unStartIndex, 32, False, "unStartIndex"),
        )

    def EnumeratePublishedWorkshopFiles(
        self,
        eEnumerationType: int,
        unStartIndex: int,
        unCount: int,
        unDays: int,
        pTags: structs.SteamParamStringArray_t | None,
        pUserTags: structs.SteamParamStringArray_t | None,
    ) -> CallResult[structs.RemoteStorageEnumerateWorkshopFilesResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_EnumeratePublishedWorkshopFiles",
            structs.RemoteStorageEnumerateWorkshopFilesResult_t,
            _raw.integer(eEnumerationType, 32, True, "eEnumerationType"),
            _raw.integer(unStartIndex, 32, False, "unStartIndex"),
            _raw.integer(unCount, 32, False, "unCount"),
            _raw.integer(unDays, 32, False, "unDays"),
            pTags,
            pUserTags,
        )

    def UGCDownloadToLocation(
        self, hContent: int, pchLocation: str, unPriority: int
    ) -> CallResult[structs.RemoteStorageDownloadUGCResult_t]:
        return self._call_async(
            "SteamAPI_ISteamRemoteStorage_UGCDownloadToLocation",
            structs.RemoteStorageDownloadUGCResult_t,
            _raw.integer(hContent, 64, False, "hContent"),
            _raw.string(pchLocation, "pchLocation"),
            _raw.integer(unPriority, 32, False, "unPriority"),
        )

    def GetLocalFileChangeCount(self) -> int:
        _result = self._call("SteamAPI_ISteamRemoteStorage_GetLocalFileChangeCount")
        return _result

    def GetLocalFileChange(self, iFile: int) -> tuple[str, int, int]:
        _pEChangeType = ctypes.c_int()
        _pEFilePathType = ctypes.c_int()
        _result = self._call(
            "SteamAPI_ISteamRemoteStorage_GetLocalFileChange",
            _raw.integer(iFile, 32, True, "iFile"),
            _pEChangeType,
            _pEFilePathType,
        )
        return _raw.decode(_result), _pEChangeType.value, _pEFilePathType.value

    def BeginFileWriteBatch(self) -> bool:
        _result = self._call("SteamAPI_ISteamRemoteStorage_BeginFileWriteBatch")
        return _result

    def EndFileWriteBatch(self) -> bool:
        _result = self._call("SteamAPI_ISteamRemoteStorage_EndFileWriteBatch")
        return _result


class ISteamUserStats(_raw.Interface):
    __slots__ = ()

    def GetStatInt32(self, pchName: str) -> tuple[bool, int]:
        _pData = typedefs.int32()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetStatInt32", _raw.string(pchName, "pchName"), _pData
        )
        return _result, _pData.value

    def GetStatFloat(self, pchName: str) -> tuple[bool, float]:
        _pData = ctypes.c_float()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetStatFloat", _raw.string(pchName, "pchName"), _pData
        )
        return _result, _pData.value

    def SetStatInt32(self, pchName: str, nData: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUserStats_SetStatInt32",
            _raw.string(pchName, "pchName"),
            _raw.integer(nData, 32, True, "nData"),
        )
        return _result

    def SetStatFloat(self, pchName: str, fData: float) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUserStats_SetStatFloat", _raw.string(pchName, "pchName"), fData
        )
        return _result

    def UpdateAvgRateStat(
        self, pchName: str, flCountThisSession: float, dSessionLength: float
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUserStats_UpdateAvgRateStat",
            _raw.string(pchName, "pchName"),
            flCountThisSession,
            dSessionLength,
        )
        return _result

    def GetAchievement(self, pchName: str) -> tuple[bool, bool]:
        _pbAchieved = ctypes.c_bool()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetAchievement", _raw.string(pchName, "pchName"), _pbAchieved
        )
        return _result, _pbAchieved.value

    def SetAchievement(self, pchName: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUserStats_SetAchievement", _raw.string(pchName, "pchName")
        )
        return _result

    def ClearAchievement(self, pchName: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUserStats_ClearAchievement", _raw.string(pchName, "pchName")
        )
        return _result

    def GetAchievementAndUnlockTime(self, pchName: str) -> tuple[bool, bool, int]:
        _pbAchieved = ctypes.c_bool()
        _punUnlockTime = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetAchievementAndUnlockTime",
            _raw.string(pchName, "pchName"),
            _pbAchieved,
            _punUnlockTime,
        )
        return _result, _pbAchieved.value, _punUnlockTime.value

    def StoreStats(self) -> bool:
        _result = self._call("SteamAPI_ISteamUserStats_StoreStats")
        return _result

    def GetAchievementIcon(self, pchName: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetAchievementIcon", _raw.string(pchName, "pchName")
        )
        return _result

    def GetAchievementDisplayAttribute(self, pchName: str, pchKey: str) -> str:
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetAchievementDisplayAttribute",
            _raw.string(pchName, "pchName"),
            _raw.string(pchKey, "pchKey"),
        )
        return _raw.decode(_result)

    def IndicateAchievementProgress(
        self, pchName: str, nCurProgress: int, nMaxProgress: int
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUserStats_IndicateAchievementProgress",
            _raw.string(pchName, "pchName"),
            _raw.integer(nCurProgress, 32, False, "nCurProgress"),
            _raw.integer(nMaxProgress, 32, False, "nMaxProgress"),
        )
        return _result

    def GetNumAchievements(self) -> int:
        _result = self._call("SteamAPI_ISteamUserStats_GetNumAchievements")
        return _result

    def GetAchievementName(self, iAchievement: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetAchievementName",
            _raw.integer(iAchievement, 32, False, "iAchievement"),
        )
        return _raw.decode(_result)

    def RequestUserStats(
        self, steamIDUser: SteamID | int
    ) -> CallResult[structs.UserStatsReceived_t]:
        return self._call_async(
            "SteamAPI_ISteamUserStats_RequestUserStats",
            structs.UserStatsReceived_t,
            _raw.steam_id(steamIDUser, "steamIDUser"),
        )

    def GetUserStatInt32(self, steamIDUser: SteamID | int, pchName: str) -> tuple[bool, int]:
        _pData = typedefs.int32()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetUserStatInt32",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            _pData,
        )
        return _result, _pData.value

    def GetUserStatFloat(self, steamIDUser: SteamID | int, pchName: str) -> tuple[bool, float]:
        _pData = ctypes.c_float()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetUserStatFloat",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            _pData,
        )
        return _result, _pData.value

    def GetUserAchievement(self, steamIDUser: SteamID | int, pchName: str) -> tuple[bool, bool]:
        _pbAchieved = ctypes.c_bool()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetUserAchievement",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            _pbAchieved,
        )
        return _result, _pbAchieved.value

    def GetUserAchievementAndUnlockTime(
        self, steamIDUser: SteamID | int, pchName: str
    ) -> tuple[bool, bool, int]:
        _pbAchieved = ctypes.c_bool()
        _punUnlockTime = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetUserAchievementAndUnlockTime",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            _pbAchieved,
            _punUnlockTime,
        )
        return _result, _pbAchieved.value, _punUnlockTime.value

    def ResetAllStats(self, bAchievementsToo: bool) -> bool:
        _result = self._call("SteamAPI_ISteamUserStats_ResetAllStats", bAchievementsToo)
        return _result

    def FindOrCreateLeaderboard(
        self, pchLeaderboardName: str, eLeaderboardSortMethod: int, eLeaderboardDisplayType: int
    ) -> CallResult[structs.LeaderboardFindResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUserStats_FindOrCreateLeaderboard",
            structs.LeaderboardFindResult_t,
            _raw.string(pchLeaderboardName, "pchLeaderboardName"),
            _raw.integer(eLeaderboardSortMethod, 32, True, "eLeaderboardSortMethod"),
            _raw.integer(eLeaderboardDisplayType, 32, True, "eLeaderboardDisplayType"),
        )

    def FindLeaderboard(
        self, pchLeaderboardName: str
    ) -> CallResult[structs.LeaderboardFindResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUserStats_FindLeaderboard",
            structs.LeaderboardFindResult_t,
            _raw.string(pchLeaderboardName, "pchLeaderboardName"),
        )

    def GetLeaderboardName(self, hSteamLeaderboard: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetLeaderboardName",
            _raw.integer(hSteamLeaderboard, 64, False, "hSteamLeaderboard"),
        )
        return _raw.decode(_result)

    def GetLeaderboardEntryCount(self, hSteamLeaderboard: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetLeaderboardEntryCount",
            _raw.integer(hSteamLeaderboard, 64, False, "hSteamLeaderboard"),
        )
        return _result

    def GetLeaderboardSortMethod(self, hSteamLeaderboard: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetLeaderboardSortMethod",
            _raw.integer(hSteamLeaderboard, 64, False, "hSteamLeaderboard"),
        )
        return _result

    def GetLeaderboardDisplayType(self, hSteamLeaderboard: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetLeaderboardDisplayType",
            _raw.integer(hSteamLeaderboard, 64, False, "hSteamLeaderboard"),
        )
        return _result

    def DownloadLeaderboardEntries(
        self, hSteamLeaderboard: int, eLeaderboardDataRequest: int, nRangeStart: int, nRangeEnd: int
    ) -> CallResult[structs.LeaderboardScoresDownloaded_t]:
        return self._call_async(
            "SteamAPI_ISteamUserStats_DownloadLeaderboardEntries",
            structs.LeaderboardScoresDownloaded_t,
            _raw.integer(hSteamLeaderboard, 64, False, "hSteamLeaderboard"),
            _raw.integer(eLeaderboardDataRequest, 32, True, "eLeaderboardDataRequest"),
            _raw.integer(nRangeStart, 32, True, "nRangeStart"),
            _raw.integer(nRangeEnd, 32, True, "nRangeEnd"),
        )

    def DownloadLeaderboardEntriesForUsers(
        self, hSteamLeaderboard: int, prgUsers: Sequence[SteamID | int]
    ) -> CallResult[structs.LeaderboardScoresDownloaded_t]:
        _prgUsers = _raw.array(
            structs.CSteamID, [structs.CSteamID(_raw.steam_id(v, "prgUsers")) for v in prgUsers]
        )
        _cUsers = _raw.integer(_raw.length("cUsers", _prgUsers), 32, True, "cUsers")
        return self._call_async(
            "SteamAPI_ISteamUserStats_DownloadLeaderboardEntriesForUsers",
            structs.LeaderboardScoresDownloaded_t,
            _raw.integer(hSteamLeaderboard, 64, False, "hSteamLeaderboard"),
            _prgUsers,
            _cUsers,
        )

    def GetDownloadedLeaderboardEntry(
        self, hSteamLeaderboardEntries: int, index: int, cDetailsMax: int
    ) -> tuple[bool, structs.LeaderboardEntry_t, list[int]]:
        _cDetailsMax = _raw.integer(cDetailsMax, 32, True, "cDetailsMax")
        _pLeaderboardEntry = structs.LeaderboardEntry_t()
        _pDetails = _raw.out_array(typedefs.int32, _cDetailsMax)
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetDownloadedLeaderboardEntry",
            _raw.integer(hSteamLeaderboardEntries, 64, False, "hSteamLeaderboardEntries"),
            _raw.integer(index, 32, True, "index"),
            _pLeaderboardEntry,
            _pDetails,
            _cDetailsMax,
        )
        return _result, _pLeaderboardEntry, _raw.items(_pDetails)

    def UploadLeaderboardScore(
        self,
        hSteamLeaderboard: int,
        eLeaderboardUploadScoreMethod: int,
        nScore: int,
        pScoreDetails: Sequence[int],
    ) -> CallResult[structs.LeaderboardScoreUploaded_t]:
        _pScoreDetails = _raw.array(
            typedefs.int32, [_raw.integer(v, 32, True, "pScoreDetails") for v in pScoreDetails]
        )
        _cScoreDetailsCount = _raw.integer(
            _raw.length("cScoreDetailsCount", _pScoreDetails), 32, True, "cScoreDetailsCount"
        )
        return self._call_async(
            "SteamAPI_ISteamUserStats_UploadLeaderboardScore",
            structs.LeaderboardScoreUploaded_t,
            _raw.integer(hSteamLeaderboard, 64, False, "hSteamLeaderboard"),
            _raw.integer(eLeaderboardUploadScoreMethod, 32, True, "eLeaderboardUploadScoreMethod"),
            _raw.integer(nScore, 32, True, "nScore"),
            _pScoreDetails,
            _cScoreDetailsCount,
        )

    def AttachLeaderboardUGC(
        self, hSteamLeaderboard: int, hUGC: int
    ) -> CallResult[structs.LeaderboardUGCSet_t]:
        return self._call_async(
            "SteamAPI_ISteamUserStats_AttachLeaderboardUGC",
            structs.LeaderboardUGCSet_t,
            _raw.integer(hSteamLeaderboard, 64, False, "hSteamLeaderboard"),
            _raw.integer(hUGC, 64, False, "hUGC"),
        )

    def GetNumberOfCurrentPlayers(self) -> CallResult[structs.NumberOfCurrentPlayers_t]:
        return self._call_async(
            "SteamAPI_ISteamUserStats_GetNumberOfCurrentPlayers", structs.NumberOfCurrentPlayers_t
        )

    def RequestGlobalAchievementPercentages(
        self,
    ) -> CallResult[structs.GlobalAchievementPercentagesReady_t]:
        return self._call_async(
            "SteamAPI_ISteamUserStats_RequestGlobalAchievementPercentages",
            structs.GlobalAchievementPercentagesReady_t,
        )

    def GetMostAchievedAchievementInfo(self, unNameBufLen: int) -> tuple[int, str, float, bool]:
        _unNameBufLen = _raw.integer(unNameBufLen, 32, False, "unNameBufLen")
        _pchName = _raw.out_array(ctypes.c_char, _unNameBufLen)
        _pflPercent = ctypes.c_float()
        _pbAchieved = ctypes.c_bool()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetMostAchievedAchievementInfo",
            _pchName,
            _unNameBufLen,
            _pflPercent,
            _pbAchieved,
        )
        return _result, _raw.text(_pchName), _pflPercent.value, _pbAchieved.value

    def GetNextMostAchievedAchievementInfo(
        self, iIteratorPrevious: int, unNameBufLen: int
    ) -> tuple[int, str, float, bool]:
        _unNameBufLen = _raw.integer(unNameBufLen, 32, False, "unNameBufLen")
        _pchName = _raw.out_array(ctypes.c_char, _unNameBufLen)
        _pflPercent = ctypes.c_float()
        _pbAchieved = ctypes.c_bool()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetNextMostAchievedAchievementInfo",
            _raw.integer(iIteratorPrevious, 32, True, "iIteratorPrevious"),
            _pchName,
            _unNameBufLen,
            _pflPercent,
            _pbAchieved,
        )
        return _result, _raw.text(_pchName), _pflPercent.value, _pbAchieved.value

    def GetAchievementAchievedPercent(self, pchName: str) -> tuple[bool, float]:
        _pflPercent = ctypes.c_float()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetAchievementAchievedPercent",
            _raw.string(pchName, "pchName"),
            _pflPercent,
        )
        return _result, _pflPercent.value

    def RequestGlobalStats(self, nHistoryDays: int) -> CallResult[structs.GlobalStatsReceived_t]:
        return self._call_async(
            "SteamAPI_ISteamUserStats_RequestGlobalStats",
            structs.GlobalStatsReceived_t,
            _raw.integer(nHistoryDays, 32, True, "nHistoryDays"),
        )

    def GetGlobalStatInt64(self, pchStatName: str) -> tuple[bool, int]:
        _pData = typedefs.int64()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetGlobalStatInt64",
            _raw.string(pchStatName, "pchStatName"),
            _pData,
        )
        return _result, _pData.value

    def GetGlobalStatDouble(self, pchStatName: str) -> tuple[bool, float]:
        _pData = ctypes.c_double()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetGlobalStatDouble",
            _raw.string(pchStatName, "pchStatName"),
            _pData,
        )
        return _result, _pData.value

    def GetGlobalStatHistoryInt64(self, pchStatName: str, cubData: int) -> tuple[int, list[int]]:
        _cubData = _raw.integer(cubData, 32, False, "cubData")
        _cubData -= _cubData % ctypes.sizeof(typedefs.int64)
        _pData = _raw.out_array(typedefs.int64, _cubData // ctypes.sizeof(typedefs.int64))
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetGlobalStatHistoryInt64",
            _raw.string(pchStatName, "pchStatName"),
            _pData,
            _cubData,
        )
        return _result, _raw.items(_pData, _result)

    def GetGlobalStatHistoryDouble(self, pchStatName: str, cubData: int) -> tuple[int, list[float]]:
        _cubData = _raw.integer(cubData, 32, False, "cubData")
        _cubData -= _cubData % ctypes.sizeof(ctypes.c_double)
        _pData = _raw.out_array(ctypes.c_double, _cubData // ctypes.sizeof(ctypes.c_double))
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetGlobalStatHistoryDouble",
            _raw.string(pchStatName, "pchStatName"),
            _pData,
            _cubData,
        )
        return _result, _raw.items(_pData, _result)

    def GetAchievementProgressLimitsInt32(self, pchName: str) -> tuple[bool, int, int]:
        _pnMinProgress = typedefs.int32()
        _pnMaxProgress = typedefs.int32()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetAchievementProgressLimitsInt32",
            _raw.string(pchName, "pchName"),
            _pnMinProgress,
            _pnMaxProgress,
        )
        return _result, _pnMinProgress.value, _pnMaxProgress.value

    def GetAchievementProgressLimitsFloat(self, pchName: str) -> tuple[bool, float, float]:
        _pfMinProgress = ctypes.c_float()
        _pfMaxProgress = ctypes.c_float()
        _result = self._call(
            "SteamAPI_ISteamUserStats_GetAchievementProgressLimitsFloat",
            _raw.string(pchName, "pchName"),
            _pfMinProgress,
            _pfMaxProgress,
        )
        return _result, _pfMinProgress.value, _pfMaxProgress.value


class ISteamApps(_raw.Interface):
    __slots__ = ()

    def BIsSubscribed(self) -> bool:
        _result = self._call("SteamAPI_ISteamApps_BIsSubscribed")
        return _result

    def BIsLowViolence(self) -> bool:
        _result = self._call("SteamAPI_ISteamApps_BIsLowViolence")
        return _result

    def BIsCybercafe(self) -> bool:
        _result = self._call("SteamAPI_ISteamApps_BIsCybercafe")
        return _result

    def BIsVACBanned(self) -> bool:
        _result = self._call("SteamAPI_ISteamApps_BIsVACBanned")
        return _result

    def GetCurrentGameLanguage(self) -> str:
        _result = self._call("SteamAPI_ISteamApps_GetCurrentGameLanguage")
        return _raw.decode(_result)

    def GetAvailableGameLanguages(self) -> str:
        _result = self._call("SteamAPI_ISteamApps_GetAvailableGameLanguages")
        return _raw.decode(_result)

    def BIsSubscribedApp(self, appID: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamApps_BIsSubscribedApp", _raw.integer(appID, 32, False, "appID")
        )
        return _result

    def BIsDlcInstalled(self, appID: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamApps_BIsDlcInstalled", _raw.integer(appID, 32, False, "appID")
        )
        return _result

    def GetEarliestPurchaseUnixTime(self, nAppID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamApps_GetEarliestPurchaseUnixTime",
            _raw.integer(nAppID, 32, False, "nAppID"),
        )
        return _result

    def BIsSubscribedFromFreeWeekend(self) -> bool:
        _result = self._call("SteamAPI_ISteamApps_BIsSubscribedFromFreeWeekend")
        return _result

    def GetDLCCount(self) -> int:
        _result = self._call("SteamAPI_ISteamApps_GetDLCCount")
        return _result

    def BGetDLCDataByIndex(self, iDLC: int, cchNameBufferSize: int) -> tuple[bool, int, bool, str]:
        _cchNameBufferSize = _raw.integer(cchNameBufferSize, 32, True, "cchNameBufferSize")
        _pAppID = typedefs.AppId_t()
        _pbAvailable = ctypes.c_bool()
        _pchName = _raw.out_array(ctypes.c_char, _cchNameBufferSize)
        _result = self._call(
            "SteamAPI_ISteamApps_BGetDLCDataByIndex",
            _raw.integer(iDLC, 32, True, "iDLC"),
            _pAppID,
            _pbAvailable,
            _pchName,
            _cchNameBufferSize,
        )
        return _result, _pAppID.value, _pbAvailable.value, _raw.text(_pchName)

    def InstallDLC(self, nAppID: int) -> None:
        self._call("SteamAPI_ISteamApps_InstallDLC", _raw.integer(nAppID, 32, False, "nAppID"))

    def UninstallDLC(self, nAppID: int) -> None:
        self._call("SteamAPI_ISteamApps_UninstallDLC", _raw.integer(nAppID, 32, False, "nAppID"))

    def RequestAppProofOfPurchaseKey(self, nAppID: int) -> None:
        self._call(
            "SteamAPI_ISteamApps_RequestAppProofOfPurchaseKey",
            _raw.integer(nAppID, 32, False, "nAppID"),
        )

    def GetCurrentBetaName(self, cchNameBufferSize: int) -> tuple[bool, str]:
        _cchNameBufferSize = _raw.integer(cchNameBufferSize, 32, True, "cchNameBufferSize")
        _pchName = _raw.out_array(ctypes.c_char, _cchNameBufferSize)
        _result = self._call("SteamAPI_ISteamApps_GetCurrentBetaName", _pchName, _cchNameBufferSize)
        return _result, _raw.text(_pchName)

    def MarkContentCorrupt(self, bMissingFilesOnly: bool) -> bool:
        _result = self._call("SteamAPI_ISteamApps_MarkContentCorrupt", bMissingFilesOnly)
        return _result

    def GetInstalledDepots(self, appID: int, cMaxDepots: int) -> tuple[int, list[int]]:
        _cMaxDepots = _raw.integer(cMaxDepots, 32, False, "cMaxDepots")
        _pvecDepots = _raw.out_array(typedefs.DepotId_t, _cMaxDepots)
        _result = self._call(
            "SteamAPI_ISteamApps_GetInstalledDepots",
            _raw.integer(appID, 32, False, "appID"),
            _pvecDepots,
            _cMaxDepots,
        )
        return _result, _raw.items(_pvecDepots, _result)

    def GetAppInstallDir(self, appID: int, cchFolderBufferSize: int) -> tuple[int, str]:
        _cchFolderBufferSize = _raw.integer(cchFolderBufferSize, 32, False, "cchFolderBufferSize")
        _pchFolder = _raw.out_array(ctypes.c_char, _cchFolderBufferSize)
        _result = self._call(
            "SteamAPI_ISteamApps_GetAppInstallDir",
            _raw.integer(appID, 32, False, "appID"),
            _pchFolder,
            _cchFolderBufferSize,
        )
        return _result, _raw.text(_pchFolder)

    def BIsAppInstalled(self, appID: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamApps_BIsAppInstalled", _raw.integer(appID, 32, False, "appID")
        )
        return _result

    def GetAppOwner(self) -> SteamID:
        _result = self._call("SteamAPI_ISteamApps_GetAppOwner")
        return SteamID(_result)

    def GetLaunchQueryParam(self, pchKey: str) -> str:
        _result = self._call(
            "SteamAPI_ISteamApps_GetLaunchQueryParam", _raw.string(pchKey, "pchKey")
        )
        return _raw.decode(_result)

    def GetDlcDownloadProgress(self, nAppID: int) -> tuple[bool, int, int]:
        _punBytesDownloaded = typedefs.uint64()
        _punBytesTotal = typedefs.uint64()
        _result = self._call(
            "SteamAPI_ISteamApps_GetDlcDownloadProgress",
            _raw.integer(nAppID, 32, False, "nAppID"),
            _punBytesDownloaded,
            _punBytesTotal,
        )
        return _result, _punBytesDownloaded.value, _punBytesTotal.value

    def GetAppBuildId(self) -> int:
        _result = self._call("SteamAPI_ISteamApps_GetAppBuildId")
        return _result

    def RequestAllProofOfPurchaseKeys(self) -> None:
        self._call("SteamAPI_ISteamApps_RequestAllProofOfPurchaseKeys")

    def GetFileDetails(self, pszFileName: str) -> CallResult[structs.FileDetailsResult_t]:
        return self._call_async(
            "SteamAPI_ISteamApps_GetFileDetails",
            structs.FileDetailsResult_t,
            _raw.string(pszFileName, "pszFileName"),
        )

    def GetLaunchCommandLine(self, cubCommandLine: int) -> tuple[int, str]:
        _cubCommandLine = _raw.integer(cubCommandLine, 32, True, "cubCommandLine")
        _pszCommandLine = _raw.out_array(ctypes.c_char, _cubCommandLine)
        _result = self._call(
            "SteamAPI_ISteamApps_GetLaunchCommandLine", _pszCommandLine, _cubCommandLine
        )
        return _result, _raw.text(_pszCommandLine)

    def BIsSubscribedFromFamilySharing(self) -> bool:
        _result = self._call("SteamAPI_ISteamApps_BIsSubscribedFromFamilySharing")
        return _result

    def BIsTimedTrial(self) -> tuple[bool, int, int]:
        _punSecondsAllowed = typedefs.uint32()
        _punSecondsPlayed = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamApps_BIsTimedTrial", _punSecondsAllowed, _punSecondsPlayed
        )
        return _result, _punSecondsAllowed.value, _punSecondsPlayed.value

    def SetDlcContext(self, nAppID: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamApps_SetDlcContext", _raw.integer(nAppID, 32, False, "nAppID")
        )
        return _result

    def GetNumBetas(self) -> tuple[int, int, int]:
        _pnAvailable = ctypes.c_int()
        _pnPrivate = ctypes.c_int()
        _result = self._call("SteamAPI_ISteamApps_GetNumBetas", _pnAvailable, _pnPrivate)
        return _result, _pnAvailable.value, _pnPrivate.value

    def GetBetaInfo(
        self, iBetaIndex: int, cchBetaName: int, cchDescription: int
    ) -> tuple[bool, int, int, str, str, int]:
        _cchBetaName = _raw.integer(cchBetaName, 32, True, "cchBetaName")
        _cchDescription = _raw.integer(cchDescription, 32, True, "cchDescription")
        _punFlags = typedefs.uint32()
        _punBuildID = typedefs.uint32()
        _pchBetaName = _raw.out_array(ctypes.c_char, _cchBetaName)
        _pchDescription = _raw.out_array(ctypes.c_char, _cchDescription)
        _punLastUpdated = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamApps_GetBetaInfo",
            _raw.integer(iBetaIndex, 32, True, "iBetaIndex"),
            _punFlags,
            _punBuildID,
            _pchBetaName,
            _cchBetaName,
            _pchDescription,
            _cchDescription,
            _punLastUpdated,
        )
        return (
            _result,
            _punFlags.value,
            _punBuildID.value,
            _raw.text(_pchBetaName),
            _raw.text(_pchDescription),
            _punLastUpdated.value,
        )

    def SetActiveBeta(self, pchBetaName: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamApps_SetActiveBeta", _raw.string(pchBetaName, "pchBetaName")
        )
        return _result

    def SetGamePerformanceSetting(self, setting: int) -> None:
        self._call(
            "SteamAPI_ISteamApps_SetGamePerformanceSetting",
            _raw.integer(setting, 32, True, "setting"),
        )

    def SetGameRenderResolution(self, unWidth: int, unHeight: int) -> None:
        self._call(
            "SteamAPI_ISteamApps_SetGameRenderResolution",
            _raw.integer(unWidth, 32, False, "unWidth"),
            _raw.integer(unHeight, 32, False, "unHeight"),
        )


class ISteamNetworking(_raw.Interface):
    __slots__ = ()

    def SendP2PPacket(
        self, steamIDRemote: SteamID | int, pubData: _raw.Bytes, eP2PSendType: int, nChannel: int
    ) -> bool:
        _pubData = _raw.buffer(pubData)
        _cubData = _raw.integer(_raw.length("cubData", _pubData), 32, False, "cubData")
        _result = self._call(
            "SteamAPI_ISteamNetworking_SendP2PPacket",
            _raw.steam_id(steamIDRemote, "steamIDRemote"),
            _pubData,
            _cubData,
            _raw.integer(eP2PSendType, 32, True, "eP2PSendType"),
            _raw.integer(nChannel, 32, True, "nChannel"),
        )
        return _result

    def IsP2PPacketAvailable(self, nChannel: int) -> tuple[bool, int]:
        _pcubMsgSize = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamNetworking_IsP2PPacketAvailable",
            _pcubMsgSize,
            _raw.integer(nChannel, 32, True, "nChannel"),
        )
        return _result, _pcubMsgSize.value

    def ReadP2PPacket(self, cubDest: int, nChannel: int) -> tuple[bool, bytes, int, SteamID]:
        _cubDest = _raw.integer(cubDest, 32, False, "cubDest")
        _pubDest = _raw.out_array(ctypes.c_ubyte, _cubDest)
        _pcubMsgSize = typedefs.uint32()
        _psteamIDRemote = structs.CSteamID()
        _result = self._call(
            "SteamAPI_ISteamNetworking_ReadP2PPacket",
            _pubDest,
            _cubDest,
            _pcubMsgSize,
            _psteamIDRemote,
            _raw.integer(nChannel, 32, True, "nChannel"),
        )
        return (
            _result,
            _raw.data(_pubDest, _pcubMsgSize.value),
            _pcubMsgSize.value,
            SteamID(_psteamIDRemote.m_steamid),
        )

    def AcceptP2PSessionWithUser(self, steamIDRemote: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworking_AcceptP2PSessionWithUser",
            _raw.steam_id(steamIDRemote, "steamIDRemote"),
        )
        return _result

    def CloseP2PSessionWithUser(self, steamIDRemote: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworking_CloseP2PSessionWithUser",
            _raw.steam_id(steamIDRemote, "steamIDRemote"),
        )
        return _result

    def CloseP2PChannelWithUser(self, steamIDRemote: SteamID | int, nChannel: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworking_CloseP2PChannelWithUser",
            _raw.steam_id(steamIDRemote, "steamIDRemote"),
            _raw.integer(nChannel, 32, True, "nChannel"),
        )
        return _result

    def GetP2PSessionState(
        self, steamIDRemote: SteamID | int
    ) -> tuple[bool, structs.P2PSessionState_t]:
        _pConnectionState = structs.P2PSessionState_t()
        _result = self._call(
            "SteamAPI_ISteamNetworking_GetP2PSessionState",
            _raw.steam_id(steamIDRemote, "steamIDRemote"),
            _pConnectionState,
        )
        return _result, _pConnectionState

    def AllowP2PPacketRelay(self, bAllow: bool) -> bool:
        _result = self._call("SteamAPI_ISteamNetworking_AllowP2PPacketRelay", bAllow)
        return _result

    def CreateListenSocket(
        self,
        nVirtualP2PPort: int,
        nIP: structs.SteamIPAddress_t,
        nPort: int,
        bAllowUseOfPacketRelay: bool,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworking_CreateListenSocket",
            _raw.integer(nVirtualP2PPort, 32, True, "nVirtualP2PPort"),
            nIP,
            _raw.integer(nPort, 16, False, "nPort"),
            bAllowUseOfPacketRelay,
        )
        return _result

    def CreateP2PConnectionSocket(
        self,
        steamIDTarget: SteamID | int,
        nVirtualPort: int,
        nTimeoutSec: int,
        bAllowUseOfPacketRelay: bool,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworking_CreateP2PConnectionSocket",
            _raw.steam_id(steamIDTarget, "steamIDTarget"),
            _raw.integer(nVirtualPort, 32, True, "nVirtualPort"),
            _raw.integer(nTimeoutSec, 32, True, "nTimeoutSec"),
            bAllowUseOfPacketRelay,
        )
        return _result

    def CreateConnectionSocket(
        self, nIP: structs.SteamIPAddress_t, nPort: int, nTimeoutSec: int
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworking_CreateConnectionSocket",
            nIP,
            _raw.integer(nPort, 16, False, "nPort"),
            _raw.integer(nTimeoutSec, 32, True, "nTimeoutSec"),
        )
        return _result

    def DestroySocket(self, hSocket: int, bNotifyRemoteEnd: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworking_DestroySocket",
            _raw.integer(hSocket, 32, False, "hSocket"),
            bNotifyRemoteEnd,
        )
        return _result

    def DestroyListenSocket(self, hSocket: int, bNotifyRemoteEnd: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworking_DestroyListenSocket",
            _raw.integer(hSocket, 32, False, "hSocket"),
            bNotifyRemoteEnd,
        )
        return _result

    def SendDataOnSocket(self, hSocket: int, pubData: _raw.Bytes, bReliable: bool) -> bool:
        _pubData = _raw.buffer(pubData)
        _cubData = _raw.integer(_raw.length("cubData", _pubData), 32, False, "cubData")
        _result = self._call(
            "SteamAPI_ISteamNetworking_SendDataOnSocket",
            _raw.integer(hSocket, 32, False, "hSocket"),
            _pubData,
            _cubData,
            bReliable,
        )
        return _result

    def IsDataAvailableOnSocket(self, hSocket: int) -> tuple[bool, int]:
        _pcubMsgSize = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamNetworking_IsDataAvailableOnSocket",
            _raw.integer(hSocket, 32, False, "hSocket"),
            _pcubMsgSize,
        )
        return _result, _pcubMsgSize.value

    def RetrieveDataFromSocket(self, hSocket: int, cubDest: int) -> tuple[bool, bytes, int]:
        _cubDest = _raw.integer(cubDest, 32, False, "cubDest")
        _pubDest = _raw.out_array(ctypes.c_ubyte, _cubDest)
        _pcubMsgSize = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamNetworking_RetrieveDataFromSocket",
            _raw.integer(hSocket, 32, False, "hSocket"),
            _pubDest,
            _cubDest,
            _pcubMsgSize,
        )
        return _result, _raw.data(_pubDest, _pcubMsgSize.value), _pcubMsgSize.value

    def IsDataAvailable(self, hListenSocket: int) -> tuple[bool, int, int]:
        _pcubMsgSize = typedefs.uint32()
        _phSocket = typedefs.SNetSocket_t()
        _result = self._call(
            "SteamAPI_ISteamNetworking_IsDataAvailable",
            _raw.integer(hListenSocket, 32, False, "hListenSocket"),
            _pcubMsgSize,
            _phSocket,
        )
        return _result, _pcubMsgSize.value, _phSocket.value

    def RetrieveData(self, hListenSocket: int, cubDest: int) -> tuple[bool, bytes, int, int]:
        _cubDest = _raw.integer(cubDest, 32, False, "cubDest")
        _pubDest = _raw.out_array(ctypes.c_ubyte, _cubDest)
        _pcubMsgSize = typedefs.uint32()
        _phSocket = typedefs.SNetSocket_t()
        _result = self._call(
            "SteamAPI_ISteamNetworking_RetrieveData",
            _raw.integer(hListenSocket, 32, False, "hListenSocket"),
            _pubDest,
            _cubDest,
            _pcubMsgSize,
            _phSocket,
        )
        return _result, _raw.data(_pubDest, _pcubMsgSize.value), _pcubMsgSize.value, _phSocket.value

    def GetSocketInfo(
        self, hSocket: int
    ) -> tuple[bool, SteamID, int, structs.SteamIPAddress_t, int]:
        _pSteamIDRemote = structs.CSteamID()
        _peSocketStatus = ctypes.c_int()
        _punIPRemote = structs.SteamIPAddress_t()
        _punPortRemote = typedefs.uint16()
        _result = self._call(
            "SteamAPI_ISteamNetworking_GetSocketInfo",
            _raw.integer(hSocket, 32, False, "hSocket"),
            _pSteamIDRemote,
            _peSocketStatus,
            _punIPRemote,
            _punPortRemote,
        )
        return (
            _result,
            SteamID(_pSteamIDRemote.m_steamid),
            _peSocketStatus.value,
            _punIPRemote,
            _punPortRemote.value,
        )

    def GetListenSocketInfo(self, hListenSocket: int) -> tuple[bool, structs.SteamIPAddress_t, int]:
        _pnIP = structs.SteamIPAddress_t()
        _pnPort = typedefs.uint16()
        _result = self._call(
            "SteamAPI_ISteamNetworking_GetListenSocketInfo",
            _raw.integer(hListenSocket, 32, False, "hListenSocket"),
            _pnIP,
            _pnPort,
        )
        return _result, _pnIP, _pnPort.value

    def GetSocketConnectionType(self, hSocket: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworking_GetSocketConnectionType",
            _raw.integer(hSocket, 32, False, "hSocket"),
        )
        return _result

    def GetMaxPacketSize(self, hSocket: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworking_GetMaxPacketSize",
            _raw.integer(hSocket, 32, False, "hSocket"),
        )
        return _result


class ISteamScreenshots(_raw.Interface):
    __slots__ = ()

    def WriteScreenshot(self, pubRGB: _raw.Bytes, nWidth: int, nHeight: int) -> int:
        _pubRGB = _raw.buffer(pubRGB)
        _cubRGB = _raw.integer(_raw.length("cubRGB", _pubRGB), 32, False, "cubRGB")
        _result = self._call(
            "SteamAPI_ISteamScreenshots_WriteScreenshot",
            _pubRGB,
            _cubRGB,
            _raw.integer(nWidth, 32, True, "nWidth"),
            _raw.integer(nHeight, 32, True, "nHeight"),
        )
        return _result

    def AddScreenshotToLibrary(
        self, pchFilename: str, pchThumbnailFilename: str, nWidth: int, nHeight: int
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamScreenshots_AddScreenshotToLibrary",
            _raw.string(pchFilename, "pchFilename"),
            _raw.string(pchThumbnailFilename, "pchThumbnailFilename"),
            _raw.integer(nWidth, 32, True, "nWidth"),
            _raw.integer(nHeight, 32, True, "nHeight"),
        )
        return _result

    def TriggerScreenshot(self) -> None:
        self._call("SteamAPI_ISteamScreenshots_TriggerScreenshot")

    def HookScreenshots(self, bHook: bool) -> None:
        self._call("SteamAPI_ISteamScreenshots_HookScreenshots", bHook)

    def SetLocation(self, hScreenshot: int, pchLocation: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamScreenshots_SetLocation",
            _raw.integer(hScreenshot, 32, False, "hScreenshot"),
            _raw.string(pchLocation, "pchLocation"),
        )
        return _result

    def TagUser(self, hScreenshot: int, steamID: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamScreenshots_TagUser",
            _raw.integer(hScreenshot, 32, False, "hScreenshot"),
            _raw.steam_id(steamID, "steamID"),
        )
        return _result

    def TagPublishedFile(self, hScreenshot: int, unPublishedFileID: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamScreenshots_TagPublishedFile",
            _raw.integer(hScreenshot, 32, False, "hScreenshot"),
            _raw.integer(unPublishedFileID, 64, False, "unPublishedFileID"),
        )
        return _result

    def IsScreenshotsHooked(self) -> bool:
        _result = self._call("SteamAPI_ISteamScreenshots_IsScreenshotsHooked")
        return _result

    def AddVRScreenshotToLibrary(self, eType: int, pchFilename: str, pchVRFilename: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamScreenshots_AddVRScreenshotToLibrary",
            _raw.integer(eType, 32, True, "eType"),
            _raw.string(pchFilename, "pchFilename"),
            _raw.string(pchVRFilename, "pchVRFilename"),
        )
        return _result


class ISteamMusic(_raw.Interface):
    __slots__ = ()

    def BIsEnabled(self) -> bool:
        _result = self._call("SteamAPI_ISteamMusic_BIsEnabled")
        return _result

    def BIsPlaying(self) -> bool:
        _result = self._call("SteamAPI_ISteamMusic_BIsPlaying")
        return _result

    def GetPlaybackStatus(self) -> int:
        _result = self._call("SteamAPI_ISteamMusic_GetPlaybackStatus")
        return _result

    def Play(self) -> None:
        self._call("SteamAPI_ISteamMusic_Play")

    def Pause(self) -> None:
        self._call("SteamAPI_ISteamMusic_Pause")

    def PlayPrevious(self) -> None:
        self._call("SteamAPI_ISteamMusic_PlayPrevious")

    def PlayNext(self) -> None:
        self._call("SteamAPI_ISteamMusic_PlayNext")

    def SetVolume(self, flVolume: float) -> None:
        self._call("SteamAPI_ISteamMusic_SetVolume", flVolume)

    def GetVolume(self) -> float:
        _result = self._call("SteamAPI_ISteamMusic_GetVolume")
        return _result


class ISteamHTTP(_raw.Interface):
    __slots__ = ()

    def CreateHTTPRequest(self, eHTTPRequestMethod: int, pchAbsoluteURL: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamHTTP_CreateHTTPRequest",
            _raw.integer(eHTTPRequestMethod, 32, True, "eHTTPRequestMethod"),
            _raw.string(pchAbsoluteURL, "pchAbsoluteURL"),
        )
        return _result

    def SetHTTPRequestContextValue(self, hRequest: int, ulContextValue: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetHTTPRequestContextValue",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.integer(ulContextValue, 64, False, "ulContextValue"),
        )
        return _result

    def SetHTTPRequestNetworkActivityTimeout(self, hRequest: int, unTimeoutSeconds: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetHTTPRequestNetworkActivityTimeout",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.integer(unTimeoutSeconds, 32, False, "unTimeoutSeconds"),
        )
        return _result

    def SetHTTPRequestHeaderValue(
        self, hRequest: int, pchHeaderName: str, pchHeaderValue: str
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetHTTPRequestHeaderValue",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.string(pchHeaderName, "pchHeaderName"),
            _raw.string(pchHeaderValue, "pchHeaderValue"),
        )
        return _result

    def SetHTTPRequestGetOrPostParameter(
        self, hRequest: int, pchParamName: str, pchParamValue: str
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetHTTPRequestGetOrPostParameter",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.string(pchParamName, "pchParamName"),
            _raw.string(pchParamValue, "pchParamValue"),
        )
        return _result

    def SendHTTPRequest(
        self, hRequest: int
    ) -> tuple[bool, CallResult[structs.HTTPRequestCompleted_t]]:
        _pCallHandle = typedefs.SteamAPICall_t()
        _result, _call = self._call_async_into(
            "SteamAPI_ISteamHTTP_SendHTTPRequest",
            structs.HTTPRequestCompleted_t,
            _pCallHandle,
            _raw.integer(hRequest, 32, False, "hRequest"),
            _pCallHandle,
        )
        return _result, _call

    def SendHTTPRequestAndStreamResponse(
        self, hRequest: int
    ) -> tuple[bool, CallResult[structs.HTTPRequestCompleted_t]]:
        _pCallHandle = typedefs.SteamAPICall_t()
        _result, _call = self._call_async_into(
            "SteamAPI_ISteamHTTP_SendHTTPRequestAndStreamResponse",
            structs.HTTPRequestCompleted_t,
            _pCallHandle,
            _raw.integer(hRequest, 32, False, "hRequest"),
            _pCallHandle,
        )
        return _result, _call

    def DeferHTTPRequest(self, hRequest: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_DeferHTTPRequest", _raw.integer(hRequest, 32, False, "hRequest")
        )
        return _result

    def PrioritizeHTTPRequest(self, hRequest: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_PrioritizeHTTPRequest",
            _raw.integer(hRequest, 32, False, "hRequest"),
        )
        return _result

    def GetHTTPResponseHeaderSize(self, hRequest: int, pchHeaderName: str) -> tuple[bool, int]:
        _unResponseHeaderSize = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamHTTP_GetHTTPResponseHeaderSize",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.string(pchHeaderName, "pchHeaderName"),
            _unResponseHeaderSize,
        )
        return _result, _unResponseHeaderSize.value

    def GetHTTPResponseHeaderValue(
        self, hRequest: int, pchHeaderName: str, unBufferSize: int
    ) -> tuple[bool, bytes]:
        _unBufferSize = _raw.integer(unBufferSize, 32, False, "unBufferSize")
        _pHeaderValueBuffer = _raw.out_array(ctypes.c_ubyte, _unBufferSize)
        _result = self._call(
            "SteamAPI_ISteamHTTP_GetHTTPResponseHeaderValue",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.string(pchHeaderName, "pchHeaderName"),
            _pHeaderValueBuffer,
            _unBufferSize,
        )
        return _result, _raw.data(_pHeaderValueBuffer)

    def GetHTTPResponseBodySize(self, hRequest: int) -> tuple[bool, int]:
        _unBodySize = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamHTTP_GetHTTPResponseBodySize",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _unBodySize,
        )
        return _result, _unBodySize.value

    def GetHTTPResponseBodyData(self, hRequest: int, unBufferSize: int) -> tuple[bool, bytes]:
        _unBufferSize = _raw.integer(unBufferSize, 32, False, "unBufferSize")
        _pBodyDataBuffer = _raw.out_array(ctypes.c_ubyte, _unBufferSize)
        _result = self._call(
            "SteamAPI_ISteamHTTP_GetHTTPResponseBodyData",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _pBodyDataBuffer,
            _unBufferSize,
        )
        return _result, _raw.data(_pBodyDataBuffer)

    def GetHTTPStreamingResponseBodyData(
        self, hRequest: int, cOffset: int, unBufferSize: int
    ) -> tuple[bool, bytes]:
        _unBufferSize = _raw.integer(unBufferSize, 32, False, "unBufferSize")
        _pBodyDataBuffer = _raw.out_array(ctypes.c_ubyte, _unBufferSize)
        _result = self._call(
            "SteamAPI_ISteamHTTP_GetHTTPStreamingResponseBodyData",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.integer(cOffset, 32, False, "cOffset"),
            _pBodyDataBuffer,
            _unBufferSize,
        )
        return _result, _raw.data(_pBodyDataBuffer)

    def ReleaseHTTPRequest(self, hRequest: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_ReleaseHTTPRequest", _raw.integer(hRequest, 32, False, "hRequest")
        )
        return _result

    def GetHTTPDownloadProgressPct(self, hRequest: int) -> tuple[bool, float]:
        _pflPercentOut = ctypes.c_float()
        _result = self._call(
            "SteamAPI_ISteamHTTP_GetHTTPDownloadProgressPct",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _pflPercentOut,
        )
        return _result, _pflPercentOut.value

    def SetHTTPRequestRawPostBody(
        self, hRequest: int, pchContentType: str, pubBody: _raw.Bytes
    ) -> bool:
        _pubBody = _raw.buffer(pubBody)
        _unBodyLen = _raw.integer(_raw.length("unBodyLen", _pubBody), 32, False, "unBodyLen")
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetHTTPRequestRawPostBody",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.string(pchContentType, "pchContentType"),
            _pubBody,
            _unBodyLen,
        )
        return _result

    def CreateCookieContainer(self, bAllowResponsesToModify: bool) -> int:
        _result = self._call("SteamAPI_ISteamHTTP_CreateCookieContainer", bAllowResponsesToModify)
        return _result

    def ReleaseCookieContainer(self, hCookieContainer: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_ReleaseCookieContainer",
            _raw.integer(hCookieContainer, 32, False, "hCookieContainer"),
        )
        return _result

    def SetCookie(self, hCookieContainer: int, pchHost: str, pchUrl: str, pchCookie: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetCookie",
            _raw.integer(hCookieContainer, 32, False, "hCookieContainer"),
            _raw.string(pchHost, "pchHost"),
            _raw.string(pchUrl, "pchUrl"),
            _raw.string(pchCookie, "pchCookie"),
        )
        return _result

    def SetHTTPRequestCookieContainer(self, hRequest: int, hCookieContainer: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetHTTPRequestCookieContainer",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.integer(hCookieContainer, 32, False, "hCookieContainer"),
        )
        return _result

    def SetHTTPRequestUserAgentInfo(self, hRequest: int, pchUserAgentInfo: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetHTTPRequestUserAgentInfo",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.string(pchUserAgentInfo, "pchUserAgentInfo"),
        )
        return _result

    def SetHTTPRequestRequiresVerifiedCertificate(
        self, hRequest: int, bRequireVerifiedCertificate: bool
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetHTTPRequestRequiresVerifiedCertificate",
            _raw.integer(hRequest, 32, False, "hRequest"),
            bRequireVerifiedCertificate,
        )
        return _result

    def SetHTTPRequestAbsoluteTimeoutMS(self, hRequest: int, unMilliseconds: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamHTTP_SetHTTPRequestAbsoluteTimeoutMS",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _raw.integer(unMilliseconds, 32, False, "unMilliseconds"),
        )
        return _result

    def GetHTTPRequestWasTimedOut(self, hRequest: int) -> tuple[bool, bool]:
        _pbWasTimedOut = ctypes.c_bool()
        _result = self._call(
            "SteamAPI_ISteamHTTP_GetHTTPRequestWasTimedOut",
            _raw.integer(hRequest, 32, False, "hRequest"),
            _pbWasTimedOut,
        )
        return _result, _pbWasTimedOut.value


class ISteamInput(_raw.Interface):
    __slots__ = ()

    def Init(self, bExplicitlyCallRunFrame: bool) -> bool:
        _result = self._call("SteamAPI_ISteamInput_Init", bExplicitlyCallRunFrame)
        return _result

    def Shutdown(self) -> bool:
        _result = self._call("SteamAPI_ISteamInput_Shutdown")
        return _result

    def SetInputActionManifestFilePath(self, pchInputActionManifestAbsolutePath: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamInput_SetInputActionManifestFilePath",
            _raw.string(pchInputActionManifestAbsolutePath, "pchInputActionManifestAbsolutePath"),
        )
        return _result

    def RunFrame(self, bReservedValue: bool) -> None:
        self._call("SteamAPI_ISteamInput_RunFrame", bReservedValue)

    def BWaitForData(self, bWaitForever: bool, unTimeout: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamInput_BWaitForData",
            bWaitForever,
            _raw.integer(unTimeout, 32, False, "unTimeout"),
        )
        return _result

    def BNewDataAvailable(self) -> bool:
        _result = self._call("SteamAPI_ISteamInput_BNewDataAvailable")
        return _result

    def GetConnectedControllers(self) -> tuple[int, list[int]]:
        _handlesOut = _raw.out_array(typedefs.InputHandle_t, 16)
        _result = self._call("SteamAPI_ISteamInput_GetConnectedControllers", _handlesOut)
        return _result, _raw.items(_handlesOut, _result)

    def EnableDeviceCallbacks(self) -> None:
        self._call("SteamAPI_ISteamInput_EnableDeviceCallbacks")

    def EnableActionEventCallbacks(self, pCallback: object) -> None:
        self._call("SteamAPI_ISteamInput_EnableActionEventCallbacks", pCallback)

    def GetActionSetHandle(self, pszActionSetName: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_GetActionSetHandle",
            _raw.string(pszActionSetName, "pszActionSetName"),
        )
        return _result

    def ActivateActionSet(self, inputHandle: int, actionSetHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamInput_ActivateActionSet",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(actionSetHandle, 64, False, "actionSetHandle"),
        )

    def GetCurrentActionSet(self, inputHandle: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_GetCurrentActionSet",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
        )
        return _result

    def ActivateActionSetLayer(self, inputHandle: int, actionSetLayerHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamInput_ActivateActionSetLayer",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(actionSetLayerHandle, 64, False, "actionSetLayerHandle"),
        )

    def DeactivateActionSetLayer(self, inputHandle: int, actionSetLayerHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamInput_DeactivateActionSetLayer",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(actionSetLayerHandle, 64, False, "actionSetLayerHandle"),
        )

    def DeactivateAllActionSetLayers(self, inputHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamInput_DeactivateAllActionSetLayers",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
        )

    def GetActiveActionSetLayers(self, inputHandle: int) -> tuple[int, list[int]]:
        _handlesOut = _raw.out_array(typedefs.InputActionSetHandle_t, 16)
        _result = self._call(
            "SteamAPI_ISteamInput_GetActiveActionSetLayers",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _handlesOut,
        )
        return _result, _raw.items(_handlesOut, _result)

    def GetDigitalActionHandle(self, pszActionName: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_GetDigitalActionHandle",
            _raw.string(pszActionName, "pszActionName"),
        )
        return _result

    def GetDigitalActionData(
        self, inputHandle: int, digitalActionHandle: int
    ) -> structs.InputDigitalActionData_t:
        _result = self._call(
            "SteamAPI_ISteamInput_GetDigitalActionData",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(digitalActionHandle, 64, False, "digitalActionHandle"),
        )
        return _result

    def GetDigitalActionOrigins(
        self, inputHandle: int, actionSetHandle: int, digitalActionHandle: int
    ) -> tuple[int, list[int]]:
        _originsOut = _raw.out_array(ctypes.c_int, 8)
        _result = self._call(
            "SteamAPI_ISteamInput_GetDigitalActionOrigins",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(actionSetHandle, 64, False, "actionSetHandle"),
            _raw.integer(digitalActionHandle, 64, False, "digitalActionHandle"),
            _originsOut,
        )
        return _result, _raw.items(_originsOut, _result)

    def GetStringForDigitalActionName(self, eActionHandle: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamInput_GetStringForDigitalActionName",
            _raw.integer(eActionHandle, 64, False, "eActionHandle"),
        )
        return _raw.decode(_result)

    def GetAnalogActionHandle(self, pszActionName: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_GetAnalogActionHandle",
            _raw.string(pszActionName, "pszActionName"),
        )
        return _result

    def GetAnalogActionData(
        self, inputHandle: int, analogActionHandle: int
    ) -> structs.InputAnalogActionData_t:
        _result = self._call(
            "SteamAPI_ISteamInput_GetAnalogActionData",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(analogActionHandle, 64, False, "analogActionHandle"),
        )
        return _result

    def GetAnalogActionOrigins(
        self, inputHandle: int, actionSetHandle: int, analogActionHandle: int
    ) -> tuple[int, list[int]]:
        _originsOut = _raw.out_array(ctypes.c_int, 8)
        _result = self._call(
            "SteamAPI_ISteamInput_GetAnalogActionOrigins",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(actionSetHandle, 64, False, "actionSetHandle"),
            _raw.integer(analogActionHandle, 64, False, "analogActionHandle"),
            _originsOut,
        )
        return _result, _raw.items(_originsOut, _result)

    def GetGlyphPNGForActionOrigin(self, eOrigin: int, eSize: int, unFlags: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamInput_GetGlyphPNGForActionOrigin",
            _raw.integer(eOrigin, 32, True, "eOrigin"),
            _raw.integer(eSize, 32, True, "eSize"),
            _raw.integer(unFlags, 32, False, "unFlags"),
        )
        return _raw.decode(_result)

    def GetGlyphSVGForActionOrigin(self, eOrigin: int, unFlags: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamInput_GetGlyphSVGForActionOrigin",
            _raw.integer(eOrigin, 32, True, "eOrigin"),
            _raw.integer(unFlags, 32, False, "unFlags"),
        )
        return _raw.decode(_result)

    def GetGlyphForActionOrigin_Legacy(self, eOrigin: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamInput_GetGlyphForActionOrigin_Legacy",
            _raw.integer(eOrigin, 32, True, "eOrigin"),
        )
        return _raw.decode(_result)

    def GetStringForActionOrigin(self, eOrigin: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamInput_GetStringForActionOrigin",
            _raw.integer(eOrigin, 32, True, "eOrigin"),
        )
        return _raw.decode(_result)

    def GetStringForAnalogActionName(self, eActionHandle: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamInput_GetStringForAnalogActionName",
            _raw.integer(eActionHandle, 64, False, "eActionHandle"),
        )
        return _raw.decode(_result)

    def StopAnalogActionMomentum(self, inputHandle: int, eAction: int) -> None:
        self._call(
            "SteamAPI_ISteamInput_StopAnalogActionMomentum",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(eAction, 64, False, "eAction"),
        )

    def GetMotionData(self, inputHandle: int) -> structs.InputMotionData_t:
        _result = self._call(
            "SteamAPI_ISteamInput_GetMotionData",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
        )
        return _result

    def TriggerVibration(self, inputHandle: int, usLeftSpeed: int, usRightSpeed: int) -> None:
        self._call(
            "SteamAPI_ISteamInput_TriggerVibration",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(usLeftSpeed, 16, False, "usLeftSpeed"),
            _raw.integer(usRightSpeed, 16, False, "usRightSpeed"),
        )

    def TriggerVibrationExtended(
        self,
        inputHandle: int,
        usLeftSpeed: int,
        usRightSpeed: int,
        usLeftTriggerSpeed: int,
        usRightTriggerSpeed: int,
    ) -> None:
        self._call(
            "SteamAPI_ISteamInput_TriggerVibrationExtended",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(usLeftSpeed, 16, False, "usLeftSpeed"),
            _raw.integer(usRightSpeed, 16, False, "usRightSpeed"),
            _raw.integer(usLeftTriggerSpeed, 16, False, "usLeftTriggerSpeed"),
            _raw.integer(usRightTriggerSpeed, 16, False, "usRightTriggerSpeed"),
        )

    def TriggerSimpleHapticEvent(
        self,
        inputHandle: int,
        eHapticLocation: int,
        nIntensity: int,
        nGainDB: int,
        nOtherIntensity: int,
        nOtherGainDB: int,
    ) -> None:
        self._call(
            "SteamAPI_ISteamInput_TriggerSimpleHapticEvent",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(eHapticLocation, 32, True, "eHapticLocation"),
            _raw.integer(nIntensity, 8, False, "nIntensity"),
            _raw.integer(nGainDB, 8, True, "nGainDB"),
            _raw.integer(nOtherIntensity, 8, False, "nOtherIntensity"),
            _raw.integer(nOtherGainDB, 8, True, "nOtherGainDB"),
        )

    def SetLEDColor(
        self, inputHandle: int, nColorR: int, nColorG: int, nColorB: int, nFlags: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamInput_SetLEDColor",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(nColorR, 8, False, "nColorR"),
            _raw.integer(nColorG, 8, False, "nColorG"),
            _raw.integer(nColorB, 8, False, "nColorB"),
            _raw.integer(nFlags, 32, False, "nFlags"),
        )

    def Legacy_TriggerHapticPulse(
        self, inputHandle: int, eTargetPad: int, usDurationMicroSec: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamInput_Legacy_TriggerHapticPulse",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(eTargetPad, 32, True, "eTargetPad"),
            _raw.integer(usDurationMicroSec, 16, False, "usDurationMicroSec"),
        )

    def Legacy_TriggerRepeatedHapticPulse(
        self,
        inputHandle: int,
        eTargetPad: int,
        usDurationMicroSec: int,
        usOffMicroSec: int,
        unRepeat: int,
        nFlags: int,
    ) -> None:
        self._call(
            "SteamAPI_ISteamInput_Legacy_TriggerRepeatedHapticPulse",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(eTargetPad, 32, True, "eTargetPad"),
            _raw.integer(usDurationMicroSec, 16, False, "usDurationMicroSec"),
            _raw.integer(usOffMicroSec, 16, False, "usOffMicroSec"),
            _raw.integer(unRepeat, 16, False, "unRepeat"),
            _raw.integer(nFlags, 32, False, "nFlags"),
        )

    def ShowBindingPanel(self, inputHandle: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamInput_ShowBindingPanel",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
        )
        return _result

    def GetInputTypeForHandle(self, inputHandle: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_GetInputTypeForHandle",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
        )
        return _result

    def GetControllerForGamepadIndex(self, nIndex: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_GetControllerForGamepadIndex",
            _raw.integer(nIndex, 32, True, "nIndex"),
        )
        return _result

    def GetGamepadIndexForController(self, ulinputHandle: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_GetGamepadIndexForController",
            _raw.integer(ulinputHandle, 64, False, "ulinputHandle"),
        )
        return _result

    def GetStringForXboxOrigin(self, eOrigin: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamInput_GetStringForXboxOrigin",
            _raw.integer(eOrigin, 32, True, "eOrigin"),
        )
        return _raw.decode(_result)

    def GetGlyphForXboxOrigin(self, eOrigin: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamInput_GetGlyphForXboxOrigin", _raw.integer(eOrigin, 32, True, "eOrigin")
        )
        return _raw.decode(_result)

    def GetActionOriginFromXboxOrigin(self, inputHandle: int, eOrigin: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_GetActionOriginFromXboxOrigin",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _raw.integer(eOrigin, 32, True, "eOrigin"),
        )
        return _result

    def TranslateActionOrigin(self, eDestinationInputType: int, eSourceOrigin: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_TranslateActionOrigin",
            _raw.integer(eDestinationInputType, 32, True, "eDestinationInputType"),
            _raw.integer(eSourceOrigin, 32, True, "eSourceOrigin"),
        )
        return _result

    def GetDeviceBindingRevision(self, inputHandle: int) -> tuple[bool, int, int]:
        _pMajor = ctypes.c_int()
        _pMinor = ctypes.c_int()
        _result = self._call(
            "SteamAPI_ISteamInput_GetDeviceBindingRevision",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            _pMajor,
            _pMinor,
        )
        return _result, _pMajor.value, _pMinor.value

    def GetRemotePlaySessionID(self, inputHandle: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamInput_GetRemotePlaySessionID",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
        )
        return _result

    def GetSessionInputConfigurationSettings(self) -> int:
        _result = self._call("SteamAPI_ISteamInput_GetSessionInputConfigurationSettings")
        return _result

    def SetDualSenseTriggerEffect(self, inputHandle: int, pParam: object) -> None:
        self._call(
            "SteamAPI_ISteamInput_SetDualSenseTriggerEffect",
            _raw.integer(inputHandle, 64, False, "inputHandle"),
            pParam,
        )


class ISteamController(_raw.Interface):
    __slots__ = ()

    def Init(self) -> bool:
        _result = self._call("SteamAPI_ISteamController_Init")
        return _result

    def Shutdown(self) -> bool:
        _result = self._call("SteamAPI_ISteamController_Shutdown")
        return _result

    def RunFrame(self) -> None:
        self._call("SteamAPI_ISteamController_RunFrame")

    def GetConnectedControllers(self) -> tuple[int, list[int]]:
        _handlesOut = _raw.out_array(typedefs.ControllerHandle_t, 16)
        _result = self._call("SteamAPI_ISteamController_GetConnectedControllers", _handlesOut)
        return _result, _raw.items(_handlesOut, _result)

    def GetActionSetHandle(self, pszActionSetName: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamController_GetActionSetHandle",
            _raw.string(pszActionSetName, "pszActionSetName"),
        )
        return _result

    def ActivateActionSet(self, controllerHandle: int, actionSetHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamController_ActivateActionSet",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(actionSetHandle, 64, False, "actionSetHandle"),
        )

    def GetCurrentActionSet(self, controllerHandle: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamController_GetCurrentActionSet",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
        )
        return _result

    def ActivateActionSetLayer(self, controllerHandle: int, actionSetLayerHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamController_ActivateActionSetLayer",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(actionSetLayerHandle, 64, False, "actionSetLayerHandle"),
        )

    def DeactivateActionSetLayer(self, controllerHandle: int, actionSetLayerHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamController_DeactivateActionSetLayer",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(actionSetLayerHandle, 64, False, "actionSetLayerHandle"),
        )

    def DeactivateAllActionSetLayers(self, controllerHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamController_DeactivateAllActionSetLayers",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
        )

    def GetActiveActionSetLayers(self, controllerHandle: int) -> tuple[int, list[int]]:
        _handlesOut = _raw.out_array(typedefs.ControllerActionSetHandle_t, 16)
        _result = self._call(
            "SteamAPI_ISteamController_GetActiveActionSetLayers",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _handlesOut,
        )
        return _result, _raw.items(_handlesOut, _result)

    def GetDigitalActionHandle(self, pszActionName: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamController_GetDigitalActionHandle",
            _raw.string(pszActionName, "pszActionName"),
        )
        return _result

    def GetDigitalActionData(
        self, controllerHandle: int, digitalActionHandle: int
    ) -> structs.InputDigitalActionData_t:
        _result = self._call(
            "SteamAPI_ISteamController_GetDigitalActionData",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(digitalActionHandle, 64, False, "digitalActionHandle"),
        )
        return _result

    def GetDigitalActionOrigins(
        self, controllerHandle: int, actionSetHandle: int, digitalActionHandle: int
    ) -> tuple[int, list[int]]:
        _originsOut = _raw.out_array(ctypes.c_int, 8)
        _result = self._call(
            "SteamAPI_ISteamController_GetDigitalActionOrigins",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(actionSetHandle, 64, False, "actionSetHandle"),
            _raw.integer(digitalActionHandle, 64, False, "digitalActionHandle"),
            _originsOut,
        )
        return _result, _raw.items(_originsOut, _result)

    def GetAnalogActionHandle(self, pszActionName: str) -> int:
        _result = self._call(
            "SteamAPI_ISteamController_GetAnalogActionHandle",
            _raw.string(pszActionName, "pszActionName"),
        )
        return _result

    def GetAnalogActionData(
        self, controllerHandle: int, analogActionHandle: int
    ) -> structs.InputAnalogActionData_t:
        _result = self._call(
            "SteamAPI_ISteamController_GetAnalogActionData",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(analogActionHandle, 64, False, "analogActionHandle"),
        )
        return _result

    def GetAnalogActionOrigins(
        self, controllerHandle: int, actionSetHandle: int, analogActionHandle: int
    ) -> tuple[int, list[int]]:
        _originsOut = _raw.out_array(ctypes.c_int, 8)
        _result = self._call(
            "SteamAPI_ISteamController_GetAnalogActionOrigins",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(actionSetHandle, 64, False, "actionSetHandle"),
            _raw.integer(analogActionHandle, 64, False, "analogActionHandle"),
            _originsOut,
        )
        return _result, _raw.items(_originsOut, _result)

    def GetGlyphForActionOrigin(self, eOrigin: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamController_GetGlyphForActionOrigin",
            _raw.integer(eOrigin, 32, True, "eOrigin"),
        )
        return _raw.decode(_result)

    def GetStringForActionOrigin(self, eOrigin: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamController_GetStringForActionOrigin",
            _raw.integer(eOrigin, 32, True, "eOrigin"),
        )
        return _raw.decode(_result)

    def StopAnalogActionMomentum(self, controllerHandle: int, eAction: int) -> None:
        self._call(
            "SteamAPI_ISteamController_StopAnalogActionMomentum",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(eAction, 64, False, "eAction"),
        )

    def GetMotionData(self, controllerHandle: int) -> structs.InputMotionData_t:
        _result = self._call(
            "SteamAPI_ISteamController_GetMotionData",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
        )
        return _result

    def TriggerHapticPulse(
        self, controllerHandle: int, eTargetPad: int, usDurationMicroSec: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamController_TriggerHapticPulse",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(eTargetPad, 32, True, "eTargetPad"),
            _raw.integer(usDurationMicroSec, 16, False, "usDurationMicroSec"),
        )

    def TriggerRepeatedHapticPulse(
        self,
        controllerHandle: int,
        eTargetPad: int,
        usDurationMicroSec: int,
        usOffMicroSec: int,
        unRepeat: int,
        nFlags: int,
    ) -> None:
        self._call(
            "SteamAPI_ISteamController_TriggerRepeatedHapticPulse",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(eTargetPad, 32, True, "eTargetPad"),
            _raw.integer(usDurationMicroSec, 16, False, "usDurationMicroSec"),
            _raw.integer(usOffMicroSec, 16, False, "usOffMicroSec"),
            _raw.integer(unRepeat, 16, False, "unRepeat"),
            _raw.integer(nFlags, 32, False, "nFlags"),
        )

    def TriggerVibration(self, controllerHandle: int, usLeftSpeed: int, usRightSpeed: int) -> None:
        self._call(
            "SteamAPI_ISteamController_TriggerVibration",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(usLeftSpeed, 16, False, "usLeftSpeed"),
            _raw.integer(usRightSpeed, 16, False, "usRightSpeed"),
        )

    def SetLEDColor(
        self, controllerHandle: int, nColorR: int, nColorG: int, nColorB: int, nFlags: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamController_SetLEDColor",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(nColorR, 8, False, "nColorR"),
            _raw.integer(nColorG, 8, False, "nColorG"),
            _raw.integer(nColorB, 8, False, "nColorB"),
            _raw.integer(nFlags, 32, False, "nFlags"),
        )

    def ShowBindingPanel(self, controllerHandle: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamController_ShowBindingPanel",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
        )
        return _result

    def GetInputTypeForHandle(self, controllerHandle: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamController_GetInputTypeForHandle",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
        )
        return _result

    def GetControllerForGamepadIndex(self, nIndex: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamController_GetControllerForGamepadIndex",
            _raw.integer(nIndex, 32, True, "nIndex"),
        )
        return _result

    def GetGamepadIndexForController(self, ulControllerHandle: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamController_GetGamepadIndexForController",
            _raw.integer(ulControllerHandle, 64, False, "ulControllerHandle"),
        )
        return _result

    def GetStringForXboxOrigin(self, eOrigin: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamController_GetStringForXboxOrigin",
            _raw.integer(eOrigin, 32, True, "eOrigin"),
        )
        return _raw.decode(_result)

    def GetGlyphForXboxOrigin(self, eOrigin: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamController_GetGlyphForXboxOrigin",
            _raw.integer(eOrigin, 32, True, "eOrigin"),
        )
        return _raw.decode(_result)

    def GetActionOriginFromXboxOrigin(self, controllerHandle: int, eOrigin: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamController_GetActionOriginFromXboxOrigin",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _raw.integer(eOrigin, 32, True, "eOrigin"),
        )
        return _result

    def TranslateActionOrigin(self, eDestinationInputType: int, eSourceOrigin: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamController_TranslateActionOrigin",
            _raw.integer(eDestinationInputType, 32, True, "eDestinationInputType"),
            _raw.integer(eSourceOrigin, 32, True, "eSourceOrigin"),
        )
        return _result

    def GetControllerBindingRevision(self, controllerHandle: int) -> tuple[bool, int, int]:
        _pMajor = ctypes.c_int()
        _pMinor = ctypes.c_int()
        _result = self._call(
            "SteamAPI_ISteamController_GetControllerBindingRevision",
            _raw.integer(controllerHandle, 64, False, "controllerHandle"),
            _pMajor,
            _pMinor,
        )
        return _result, _pMajor.value, _pMinor.value


class ISteamUGC(_raw.Interface):
    __slots__ = ()

    def CreateQueryUserUGCRequest(
        self,
        unAccountID: int,
        eListType: int,
        eMatchingUGCType: int,
        eSortOrder: int,
        nCreatorAppID: int,
        nConsumerAppID: int,
        unPage: int,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamUGC_CreateQueryUserUGCRequest",
            _raw.integer(unAccountID, 32, False, "unAccountID"),
            _raw.integer(eListType, 32, True, "eListType"),
            _raw.integer(eMatchingUGCType, 32, True, "eMatchingUGCType"),
            _raw.integer(eSortOrder, 32, True, "eSortOrder"),
            _raw.integer(nCreatorAppID, 32, False, "nCreatorAppID"),
            _raw.integer(nConsumerAppID, 32, False, "nConsumerAppID"),
            _raw.integer(unPage, 32, False, "unPage"),
        )
        return _result

    def CreateQueryAllUGCRequestPage(
        self,
        eQueryType: int,
        eMatchingeMatchingUGCTypeFileType: int,
        nCreatorAppID: int,
        nConsumerAppID: int,
        unPage: int,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamUGC_CreateQueryAllUGCRequestPage",
            _raw.integer(eQueryType, 32, True, "eQueryType"),
            _raw.integer(
                eMatchingeMatchingUGCTypeFileType, 32, True, "eMatchingeMatchingUGCTypeFileType"
            ),
            _raw.integer(nCreatorAppID, 32, False, "nCreatorAppID"),
            _raw.integer(nConsumerAppID, 32, False, "nConsumerAppID"),
            _raw.integer(unPage, 32, False, "unPage"),
        )
        return _result

    def CreateQueryAllUGCRequestCursor(
        self,
        eQueryType: int,
        eMatchingeMatchingUGCTypeFileType: int,
        nCreatorAppID: int,
        nConsumerAppID: int,
        pchCursor: str,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamUGC_CreateQueryAllUGCRequestCursor",
            _raw.integer(eQueryType, 32, True, "eQueryType"),
            _raw.integer(
                eMatchingeMatchingUGCTypeFileType, 32, True, "eMatchingeMatchingUGCTypeFileType"
            ),
            _raw.integer(nCreatorAppID, 32, False, "nCreatorAppID"),
            _raw.integer(nConsumerAppID, 32, False, "nConsumerAppID"),
            _raw.string(pchCursor, "pchCursor"),
        )
        return _result

    def CreateQueryUGCDetailsRequest(self, pvecPublishedFileID: Sequence[int]) -> int:
        _pvecPublishedFileID = _raw.array(
            typedefs.PublishedFileId_t,
            [_raw.integer(v, 64, False, "pvecPublishedFileID") for v in pvecPublishedFileID],
        )
        _unNumPublishedFileIDs = _raw.integer(
            _raw.length("unNumPublishedFileIDs", _pvecPublishedFileID),
            32,
            False,
            "unNumPublishedFileIDs",
        )
        _result = self._call(
            "SteamAPI_ISteamUGC_CreateQueryUGCDetailsRequest",
            _pvecPublishedFileID,
            _unNumPublishedFileIDs,
        )
        return _result

    def SendQueryUGCRequest(self, handle: int) -> CallResult[structs.SteamUGCQueryCompleted_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_SendQueryUGCRequest",
            structs.SteamUGCQueryCompleted_t,
            _raw.integer(handle, 64, False, "handle"),
        )

    def GetQueryUGCResult(self, handle: int, index: int) -> tuple[bool, structs.SteamUGCDetails_t]:
        _pDetails = structs.SteamUGCDetails_t()
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCResult",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _pDetails,
        )
        return _result, _pDetails

    def GetQueryUGCNumTags(self, handle: int, index: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCNumTags",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
        )
        return _result

    def GetQueryUGCTag(
        self, handle: int, index: int, indexTag: int, cchValueSize: int
    ) -> tuple[bool, str]:
        _cchValueSize = _raw.integer(cchValueSize, 32, False, "cchValueSize")
        _pchValue = _raw.out_array(ctypes.c_char, _cchValueSize)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCTag",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _raw.integer(indexTag, 32, False, "indexTag"),
            _pchValue,
            _cchValueSize,
        )
        return _result, _raw.text(_pchValue)

    def GetQueryUGCTagDisplayName(
        self, handle: int, index: int, indexTag: int, cchValueSize: int
    ) -> tuple[bool, str]:
        _cchValueSize = _raw.integer(cchValueSize, 32, False, "cchValueSize")
        _pchValue = _raw.out_array(ctypes.c_char, _cchValueSize)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCTagDisplayName",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _raw.integer(indexTag, 32, False, "indexTag"),
            _pchValue,
            _cchValueSize,
        )
        return _result, _raw.text(_pchValue)

    def GetQueryUGCPreviewURL(self, handle: int, index: int, cchURLSize: int) -> tuple[bool, str]:
        _cchURLSize = _raw.integer(cchURLSize, 32, False, "cchURLSize")
        _pchURL = _raw.out_array(ctypes.c_char, _cchURLSize)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCPreviewURL",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _pchURL,
            _cchURLSize,
        )
        return _result, _raw.text(_pchURL)

    def GetQueryUGCMetadata(
        self, handle: int, index: int, cchMetadatasize: int
    ) -> tuple[bool, str]:
        _cchMetadatasize = _raw.integer(cchMetadatasize, 32, False, "cchMetadatasize")
        _pchMetadata = _raw.out_array(ctypes.c_char, _cchMetadatasize)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCMetadata",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _pchMetadata,
            _cchMetadatasize,
        )
        return _result, _raw.text(_pchMetadata)

    def GetQueryUGCChildren(
        self, handle: int, index: int, cMaxEntries: int
    ) -> tuple[bool, list[int]]:
        _cMaxEntries = _raw.integer(cMaxEntries, 32, False, "cMaxEntries")
        _pvecPublishedFileID = _raw.out_array(typedefs.PublishedFileId_t, _cMaxEntries)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCChildren",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _pvecPublishedFileID,
            _cMaxEntries,
        )
        return _result, _raw.items(_pvecPublishedFileID)

    def GetQueryUGCStatistic(self, handle: int, index: int, eStatType: int) -> tuple[bool, int]:
        _pStatValue = typedefs.uint64()
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCStatistic",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _raw.integer(eStatType, 32, True, "eStatType"),
            _pStatValue,
        )
        return _result, _pStatValue.value

    def GetQueryUGCNumAdditionalPreviews(self, handle: int, index: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCNumAdditionalPreviews",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
        )
        return _result

    def GetQueryUGCAdditionalPreview(
        self,
        handle: int,
        index: int,
        previewIndex: int,
        cchURLSize: int,
        cchOriginalFileNameSize: int,
    ) -> tuple[bool, str, str, int]:
        _cchURLSize = _raw.integer(cchURLSize, 32, False, "cchURLSize")
        _cchOriginalFileNameSize = _raw.integer(
            cchOriginalFileNameSize, 32, False, "cchOriginalFileNameSize"
        )
        _pchURLOrVideoID = _raw.out_array(ctypes.c_char, _cchURLSize)
        _pchOriginalFileName = _raw.out_array(ctypes.c_char, _cchOriginalFileNameSize)
        _pPreviewType = ctypes.c_int()
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCAdditionalPreview",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _raw.integer(previewIndex, 32, False, "previewIndex"),
            _pchURLOrVideoID,
            _cchURLSize,
            _pchOriginalFileName,
            _cchOriginalFileNameSize,
            _pPreviewType,
        )
        return (
            _result,
            _raw.text(_pchURLOrVideoID),
            _raw.text(_pchOriginalFileName),
            _pPreviewType.value,
        )

    def GetQueryUGCNumKeyValueTags(self, handle: int, index: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCNumKeyValueTags",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
        )
        return _result

    def GetQueryUGCKeyValueTag(
        self, handle: int, index: int, keyValueTagIndex: int, cchKeySize: int, cchValueSize: int
    ) -> tuple[bool, str, str]:
        _cchKeySize = _raw.integer(cchKeySize, 32, False, "cchKeySize")
        _cchValueSize = _raw.integer(cchValueSize, 32, False, "cchValueSize")
        _pchKey = _raw.out_array(ctypes.c_char, _cchKeySize)
        _pchValue = _raw.out_array(ctypes.c_char, _cchValueSize)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCKeyValueTag",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _raw.integer(keyValueTagIndex, 32, False, "keyValueTagIndex"),
            _pchKey,
            _cchKeySize,
            _pchValue,
            _cchValueSize,
        )
        return _result, _raw.text(_pchKey), _raw.text(_pchValue)

    def GetQueryFirstUGCKeyValueTag(
        self, handle: int, index: int, pchKey: str, cchValueSize: int
    ) -> tuple[bool, str]:
        _cchValueSize = _raw.integer(cchValueSize, 32, False, "cchValueSize")
        _pchValue = _raw.out_array(ctypes.c_char, _cchValueSize)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryFirstUGCKeyValueTag",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _raw.string(pchKey, "pchKey"),
            _pchValue,
            _cchValueSize,
        )
        return _result, _raw.text(_pchValue)

    def GetNumSupportedGameVersions(self, handle: int, index: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUGC_GetNumSupportedGameVersions",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
        )
        return _result

    def GetSupportedGameVersionData(
        self, handle: int, index: int, versionIndex: int, cchGameBranchSize: int
    ) -> tuple[bool, str, str]:
        _cchGameBranchSize = _raw.integer(cchGameBranchSize, 32, False, "cchGameBranchSize")
        _pchGameBranchMin = _raw.out_array(ctypes.c_char, _cchGameBranchSize)
        _pchGameBranchMax = _raw.out_array(ctypes.c_char, _cchGameBranchSize)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetSupportedGameVersionData",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _raw.integer(versionIndex, 32, False, "versionIndex"),
            _pchGameBranchMin,
            _pchGameBranchMax,
            _cchGameBranchSize,
        )
        return _result, _raw.text(_pchGameBranchMin), _raw.text(_pchGameBranchMax)

    def GetQueryUGCContentDescriptors(
        self, handle: int, index: int, cMaxEntries: int
    ) -> tuple[int, list[int]]:
        _cMaxEntries = _raw.integer(cMaxEntries, 32, False, "cMaxEntries")
        _pvecDescriptors = _raw.out_array(ctypes.c_int, _cMaxEntries)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetQueryUGCContentDescriptors",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _pvecDescriptors,
            _cMaxEntries,
        )
        return _result, _raw.items(_pvecDescriptors, _result)

    def ReleaseQueryUGCRequest(self, handle: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_ReleaseQueryUGCRequest", _raw.integer(handle, 64, False, "handle")
        )
        return _result

    def AddRequiredTag(self, handle: int, pTagName: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_AddRequiredTag",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pTagName, "pTagName"),
        )
        return _result

    def AddRequiredTagGroup(
        self, handle: int, pTagGroups: structs.SteamParamStringArray_t | None
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_AddRequiredTagGroup",
            _raw.integer(handle, 64, False, "handle"),
            pTagGroups,
        )
        return _result

    def AddExcludedTag(self, handle: int, pTagName: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_AddExcludedTag",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pTagName, "pTagName"),
        )
        return _result

    def SetReturnOnlyIDs(self, handle: int, bReturnOnlyIDs: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetReturnOnlyIDs",
            _raw.integer(handle, 64, False, "handle"),
            bReturnOnlyIDs,
        )
        return _result

    def SetReturnKeyValueTags(self, handle: int, bReturnKeyValueTags: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetReturnKeyValueTags",
            _raw.integer(handle, 64, False, "handle"),
            bReturnKeyValueTags,
        )
        return _result

    def SetReturnLongDescription(self, handle: int, bReturnLongDescription: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetReturnLongDescription",
            _raw.integer(handle, 64, False, "handle"),
            bReturnLongDescription,
        )
        return _result

    def SetReturnMetadata(self, handle: int, bReturnMetadata: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetReturnMetadata",
            _raw.integer(handle, 64, False, "handle"),
            bReturnMetadata,
        )
        return _result

    def SetReturnChildren(self, handle: int, bReturnChildren: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetReturnChildren",
            _raw.integer(handle, 64, False, "handle"),
            bReturnChildren,
        )
        return _result

    def SetReturnAdditionalPreviews(self, handle: int, bReturnAdditionalPreviews: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetReturnAdditionalPreviews",
            _raw.integer(handle, 64, False, "handle"),
            bReturnAdditionalPreviews,
        )
        return _result

    def SetReturnTotalOnly(self, handle: int, bReturnTotalOnly: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetReturnTotalOnly",
            _raw.integer(handle, 64, False, "handle"),
            bReturnTotalOnly,
        )
        return _result

    def SetReturnPlaytimeStats(self, handle: int, unDays: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetReturnPlaytimeStats",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(unDays, 32, False, "unDays"),
        )
        return _result

    def SetLanguage(self, handle: int, pchLanguage: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetLanguage",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pchLanguage, "pchLanguage"),
        )
        return _result

    def SetAllowCachedResponse(self, handle: int, unMaxAgeSeconds: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetAllowCachedResponse",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(unMaxAgeSeconds, 32, False, "unMaxAgeSeconds"),
        )
        return _result

    def SetAdminQuery(self, handle: int, bAdminQuery: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetAdminQuery",
            _raw.integer(handle, 64, False, "handle"),
            bAdminQuery,
        )
        return _result

    def SetCloudFileNameFilter(self, handle: int, pMatchCloudFileName: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetCloudFileNameFilter",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pMatchCloudFileName, "pMatchCloudFileName"),
        )
        return _result

    def SetMatchAnyTag(self, handle: int, bMatchAnyTag: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetMatchAnyTag",
            _raw.integer(handle, 64, False, "handle"),
            bMatchAnyTag,
        )
        return _result

    def SetSearchText(self, handle: int, pSearchText: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetSearchText",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pSearchText, "pSearchText"),
        )
        return _result

    def SetRankedByTrendDays(self, handle: int, unDays: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetRankedByTrendDays",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(unDays, 32, False, "unDays"),
        )
        return _result

    def SetTimeCreatedDateRange(self, handle: int, rtStart: int, rtEnd: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetTimeCreatedDateRange",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(rtStart, 32, False, "rtStart"),
            _raw.integer(rtEnd, 32, False, "rtEnd"),
        )
        return _result

    def SetTimeUpdatedDateRange(self, handle: int, rtStart: int, rtEnd: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetTimeUpdatedDateRange",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(rtStart, 32, False, "rtStart"),
            _raw.integer(rtEnd, 32, False, "rtEnd"),
        )
        return _result

    def AddRequiredKeyValueTag(self, handle: int, pKey: str, pValue: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_AddRequiredKeyValueTag",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pKey, "pKey"),
            _raw.string(pValue, "pValue"),
        )
        return _result

    def RequestUGCDetails(
        self, nPublishedFileID: int, unMaxAgeSeconds: int
    ) -> CallResult[structs.SteamUGCRequestUGCDetailsResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_RequestUGCDetails",
            structs.SteamUGCRequestUGCDetailsResult_t,
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
            _raw.integer(unMaxAgeSeconds, 32, False, "unMaxAgeSeconds"),
        )

    def CreateItem(
        self, nConsumerAppId: int, eFileType: int
    ) -> CallResult[structs.CreateItemResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_CreateItem",
            structs.CreateItemResult_t,
            _raw.integer(nConsumerAppId, 32, False, "nConsumerAppId"),
            _raw.integer(eFileType, 32, True, "eFileType"),
        )

    def StartItemUpdate(self, nConsumerAppId: int, nPublishedFileID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUGC_StartItemUpdate",
            _raw.integer(nConsumerAppId, 32, False, "nConsumerAppId"),
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )
        return _result

    def SetItemTitle(self, handle: int, pchTitle: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetItemTitle",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pchTitle, "pchTitle"),
        )
        return _result

    def SetItemDescription(self, handle: int, pchDescription: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetItemDescription",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pchDescription, "pchDescription"),
        )
        return _result

    def SetItemUpdateLanguage(self, handle: int, pchLanguage: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetItemUpdateLanguage",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pchLanguage, "pchLanguage"),
        )
        return _result

    def SetItemMetadata(self, handle: int, pchMetaData: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetItemMetadata",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pchMetaData, "pchMetaData"),
        )
        return _result

    def SetItemVisibility(self, handle: int, eVisibility: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetItemVisibility",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(eVisibility, 32, True, "eVisibility"),
        )
        return _result

    def SetItemTags(
        self,
        updateHandle: int,
        pTags: structs.SteamParamStringArray_t | None,
        bAllowAdminTags: bool,
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetItemTags",
            _raw.integer(updateHandle, 64, False, "updateHandle"),
            pTags,
            bAllowAdminTags,
        )
        return _result

    def SetItemContent(self, handle: int, pszContentFolder: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetItemContent",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pszContentFolder, "pszContentFolder"),
        )
        return _result

    def SetItemPreview(self, handle: int, pszPreviewFile: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetItemPreview",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pszPreviewFile, "pszPreviewFile"),
        )
        return _result

    def SetAllowLegacyUpload(self, handle: int, bAllowLegacyUpload: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetAllowLegacyUpload",
            _raw.integer(handle, 64, False, "handle"),
            bAllowLegacyUpload,
        )
        return _result

    def RemoveAllItemKeyValueTags(self, handle: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_RemoveAllItemKeyValueTags",
            _raw.integer(handle, 64, False, "handle"),
        )
        return _result

    def RemoveItemKeyValueTags(self, handle: int, pchKey: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_RemoveItemKeyValueTags",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pchKey, "pchKey"),
        )
        return _result

    def AddItemKeyValueTag(self, handle: int, pchKey: str, pchValue: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_AddItemKeyValueTag",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pchKey, "pchKey"),
            _raw.string(pchValue, "pchValue"),
        )
        return _result

    def AddItemPreviewFile(self, handle: int, pszPreviewFile: str, type: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_AddItemPreviewFile",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pszPreviewFile, "pszPreviewFile"),
            _raw.integer(type, 32, True, "type"),
        )
        return _result

    def AddItemPreviewVideo(self, handle: int, pszVideoID: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_AddItemPreviewVideo",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pszVideoID, "pszVideoID"),
        )
        return _result

    def UpdateItemPreviewFile(self, handle: int, index: int, pszPreviewFile: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_UpdateItemPreviewFile",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _raw.string(pszPreviewFile, "pszPreviewFile"),
        )
        return _result

    def UpdateItemPreviewVideo(self, handle: int, index: int, pszVideoID: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_UpdateItemPreviewVideo",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
            _raw.string(pszVideoID, "pszVideoID"),
        )
        return _result

    def RemoveItemPreview(self, handle: int, index: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_RemoveItemPreview",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(index, 32, False, "index"),
        )
        return _result

    def AddContentDescriptor(self, handle: int, descid: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_AddContentDescriptor",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(descid, 32, True, "descid"),
        )
        return _result

    def RemoveContentDescriptor(self, handle: int, descid: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_RemoveContentDescriptor",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(descid, 32, True, "descid"),
        )
        return _result

    def SetRequiredGameVersions(
        self, handle: int, pszGameBranchMin: str, pszGameBranchMax: str
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_SetRequiredGameVersions",
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pszGameBranchMin, "pszGameBranchMin"),
            _raw.string(pszGameBranchMax, "pszGameBranchMax"),
        )
        return _result

    def SubmitItemUpdate(
        self, handle: int, pchChangeNote: str
    ) -> CallResult[structs.SubmitItemUpdateResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_SubmitItemUpdate",
            structs.SubmitItemUpdateResult_t,
            _raw.integer(handle, 64, False, "handle"),
            _raw.string(pchChangeNote, "pchChangeNote"),
        )

    def GetItemUpdateProgress(self, handle: int) -> tuple[int, int, int]:
        _punBytesProcessed = typedefs.uint64()
        _punBytesTotal = typedefs.uint64()
        _result = self._call(
            "SteamAPI_ISteamUGC_GetItemUpdateProgress",
            _raw.integer(handle, 64, False, "handle"),
            _punBytesProcessed,
            _punBytesTotal,
        )
        return _result, _punBytesProcessed.value, _punBytesTotal.value

    def SetUserItemVote(
        self, nPublishedFileID: int, bVoteUp: bool
    ) -> CallResult[structs.SetUserItemVoteResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_SetUserItemVote",
            structs.SetUserItemVoteResult_t,
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
            bVoteUp,
        )

    def GetUserItemVote(self, nPublishedFileID: int) -> CallResult[structs.GetUserItemVoteResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_GetUserItemVote",
            structs.GetUserItemVoteResult_t,
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )

    def AddItemToFavorites(
        self, nAppId: int, nPublishedFileID: int
    ) -> CallResult[structs.UserFavoriteItemsListChanged_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_AddItemToFavorites",
            structs.UserFavoriteItemsListChanged_t,
            _raw.integer(nAppId, 32, False, "nAppId"),
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )

    def RemoveItemFromFavorites(
        self, nAppId: int, nPublishedFileID: int
    ) -> CallResult[structs.UserFavoriteItemsListChanged_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_RemoveItemFromFavorites",
            structs.UserFavoriteItemsListChanged_t,
            _raw.integer(nAppId, 32, False, "nAppId"),
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )

    def SubscribeItem(
        self, nPublishedFileID: int
    ) -> CallResult[structs.RemoteStorageSubscribePublishedFileResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_SubscribeItem",
            structs.RemoteStorageSubscribePublishedFileResult_t,
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )

    def UnsubscribeItem(
        self, nPublishedFileID: int
    ) -> CallResult[structs.RemoteStorageUnsubscribePublishedFileResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_UnsubscribeItem",
            structs.RemoteStorageUnsubscribePublishedFileResult_t,
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )

    def GetNumSubscribedItems(self, bIncludeLocallyDisabled: bool) -> int:
        _result = self._call("SteamAPI_ISteamUGC_GetNumSubscribedItems", bIncludeLocallyDisabled)
        return _result

    def GetSubscribedItems(
        self, cMaxEntries: int, bIncludeLocallyDisabled: bool
    ) -> tuple[int, list[int]]:
        _cMaxEntries = _raw.integer(cMaxEntries, 32, False, "cMaxEntries")
        _pvecPublishedFileID = _raw.out_array(typedefs.PublishedFileId_t, _cMaxEntries)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetSubscribedItems",
            _pvecPublishedFileID,
            _cMaxEntries,
            bIncludeLocallyDisabled,
        )
        return _result, _raw.items(_pvecPublishedFileID, _result)

    def GetItemState(self, nPublishedFileID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamUGC_GetItemState",
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )
        return _result

    def GetItemInstallInfo(
        self, nPublishedFileID: int, cchFolderSize: int
    ) -> tuple[bool, int, str, int]:
        _cchFolderSize = _raw.integer(cchFolderSize, 32, False, "cchFolderSize")
        _punSizeOnDisk = typedefs.uint64()
        _pchFolder = _raw.out_array(ctypes.c_char, _cchFolderSize)
        _punTimeStamp = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamUGC_GetItemInstallInfo",
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
            _punSizeOnDisk,
            _pchFolder,
            _cchFolderSize,
            _punTimeStamp,
        )
        return _result, _punSizeOnDisk.value, _raw.text(_pchFolder), _punTimeStamp.value

    def GetItemDownloadInfo(self, nPublishedFileID: int) -> tuple[bool, int, int]:
        _punBytesDownloaded = typedefs.uint64()
        _punBytesTotal = typedefs.uint64()
        _result = self._call(
            "SteamAPI_ISteamUGC_GetItemDownloadInfo",
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
            _punBytesDownloaded,
            _punBytesTotal,
        )
        return _result, _punBytesDownloaded.value, _punBytesTotal.value

    def DownloadItem(self, nPublishedFileID: int, bHighPriority: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_DownloadItem",
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
            bHighPriority,
        )
        return _result

    def BInitWorkshopForGameServer(self, unWorkshopDepotID: int, pszFolder: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_BInitWorkshopForGameServer",
            _raw.integer(unWorkshopDepotID, 32, False, "unWorkshopDepotID"),
            _raw.string(pszFolder, "pszFolder"),
        )
        return _result

    def SuspendDownloads(self, bSuspend: bool) -> None:
        self._call("SteamAPI_ISteamUGC_SuspendDownloads", bSuspend)

    def StartPlaytimeTracking(
        self, pvecPublishedFileID: Sequence[int]
    ) -> CallResult[structs.StartPlaytimeTrackingResult_t]:
        _pvecPublishedFileID = _raw.array(
            typedefs.PublishedFileId_t,
            [_raw.integer(v, 64, False, "pvecPublishedFileID") for v in pvecPublishedFileID],
        )
        _unNumPublishedFileIDs = _raw.integer(
            _raw.length("unNumPublishedFileIDs", _pvecPublishedFileID),
            32,
            False,
            "unNumPublishedFileIDs",
        )
        return self._call_async(
            "SteamAPI_ISteamUGC_StartPlaytimeTracking",
            structs.StartPlaytimeTrackingResult_t,
            _pvecPublishedFileID,
            _unNumPublishedFileIDs,
        )

    def StopPlaytimeTracking(
        self, pvecPublishedFileID: Sequence[int]
    ) -> CallResult[structs.StopPlaytimeTrackingResult_t]:
        _pvecPublishedFileID = _raw.array(
            typedefs.PublishedFileId_t,
            [_raw.integer(v, 64, False, "pvecPublishedFileID") for v in pvecPublishedFileID],
        )
        _unNumPublishedFileIDs = _raw.integer(
            _raw.length("unNumPublishedFileIDs", _pvecPublishedFileID),
            32,
            False,
            "unNumPublishedFileIDs",
        )
        return self._call_async(
            "SteamAPI_ISteamUGC_StopPlaytimeTracking",
            structs.StopPlaytimeTrackingResult_t,
            _pvecPublishedFileID,
            _unNumPublishedFileIDs,
        )

    def StopPlaytimeTrackingForAllItems(self) -> CallResult[structs.StopPlaytimeTrackingResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_StopPlaytimeTrackingForAllItems",
            structs.StopPlaytimeTrackingResult_t,
        )

    def AddDependency(
        self, nParentPublishedFileID: int, nChildPublishedFileID: int
    ) -> CallResult[structs.AddUGCDependencyResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_AddDependency",
            structs.AddUGCDependencyResult_t,
            _raw.integer(nParentPublishedFileID, 64, False, "nParentPublishedFileID"),
            _raw.integer(nChildPublishedFileID, 64, False, "nChildPublishedFileID"),
        )

    def RemoveDependency(
        self, nParentPublishedFileID: int, nChildPublishedFileID: int
    ) -> CallResult[structs.RemoveUGCDependencyResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_RemoveDependency",
            structs.RemoveUGCDependencyResult_t,
            _raw.integer(nParentPublishedFileID, 64, False, "nParentPublishedFileID"),
            _raw.integer(nChildPublishedFileID, 64, False, "nChildPublishedFileID"),
        )

    def AddAppDependency(
        self, nPublishedFileID: int, nAppID: int
    ) -> CallResult[structs.AddAppDependencyResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_AddAppDependency",
            structs.AddAppDependencyResult_t,
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
            _raw.integer(nAppID, 32, False, "nAppID"),
        )

    def RemoveAppDependency(
        self, nPublishedFileID: int, nAppID: int
    ) -> CallResult[structs.RemoveAppDependencyResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_RemoveAppDependency",
            structs.RemoveAppDependencyResult_t,
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
            _raw.integer(nAppID, 32, False, "nAppID"),
        )

    def GetAppDependencies(
        self, nPublishedFileID: int
    ) -> CallResult[structs.GetAppDependenciesResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_GetAppDependencies",
            structs.GetAppDependenciesResult_t,
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )

    def DeleteItem(self, nPublishedFileID: int) -> CallResult[structs.DeleteItemResult_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_DeleteItem",
            structs.DeleteItemResult_t,
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )

    def ShowWorkshopEULA(self) -> bool:
        _result = self._call("SteamAPI_ISteamUGC_ShowWorkshopEULA")
        return _result

    def GetWorkshopEULAStatus(self) -> CallResult[structs.WorkshopEULAStatus_t]:
        return self._call_async(
            "SteamAPI_ISteamUGC_GetWorkshopEULAStatus", structs.WorkshopEULAStatus_t
        )

    def GetUserContentDescriptorPreferences(self, cMaxEntries: int) -> tuple[int, list[int]]:
        _cMaxEntries = _raw.integer(cMaxEntries, 32, False, "cMaxEntries")
        _pvecDescriptors = _raw.out_array(ctypes.c_int, _cMaxEntries)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetUserContentDescriptorPreferences", _pvecDescriptors, _cMaxEntries
        )
        return _result, _raw.items(_pvecDescriptors, _result)

    def SetItemsDisabledLocally(
        self, pvecPublishedFileIDs: Sequence[int], bDisabledLocally: bool
    ) -> bool:
        _pvecPublishedFileIDs = _raw.array(
            typedefs.PublishedFileId_t,
            [_raw.integer(v, 64, False, "pvecPublishedFileIDs") for v in pvecPublishedFileIDs],
        )
        _unNumPublishedFileIDs = _raw.integer(
            _raw.length("unNumPublishedFileIDs", _pvecPublishedFileIDs),
            32,
            False,
            "unNumPublishedFileIDs",
        )
        _result = self._call(
            "SteamAPI_ISteamUGC_SetItemsDisabledLocally",
            _pvecPublishedFileIDs,
            _unNumPublishedFileIDs,
            bDisabledLocally,
        )
        return _result

    def SetSubscriptionsLoadOrder(self, pvecPublishedFileIDs: Sequence[int]) -> bool:
        _pvecPublishedFileIDs = _raw.array(
            typedefs.PublishedFileId_t,
            [_raw.integer(v, 64, False, "pvecPublishedFileIDs") for v in pvecPublishedFileIDs],
        )
        _unNumPublishedFileIDs = _raw.integer(
            _raw.length("unNumPublishedFileIDs", _pvecPublishedFileIDs),
            32,
            False,
            "unNumPublishedFileIDs",
        )
        _result = self._call(
            "SteamAPI_ISteamUGC_SetSubscriptionsLoadOrder",
            _pvecPublishedFileIDs,
            _unNumPublishedFileIDs,
        )
        return _result

    def MarkDownloadedItemAsUnused(self, nPublishedFileID: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamUGC_MarkDownloadedItemAsUnused",
            _raw.integer(nPublishedFileID, 64, False, "nPublishedFileID"),
        )
        return _result

    def GetNumDownloadedItems(self) -> int:
        _result = self._call("SteamAPI_ISteamUGC_GetNumDownloadedItems")
        return _result

    def GetDownloadedItems(self, cMaxEntries: int) -> tuple[int, list[int]]:
        _cMaxEntries = _raw.integer(cMaxEntries, 32, False, "cMaxEntries")
        _pvecPublishedFileIDs = _raw.out_array(typedefs.PublishedFileId_t, _cMaxEntries)
        _result = self._call(
            "SteamAPI_ISteamUGC_GetDownloadedItems", _pvecPublishedFileIDs, _cMaxEntries
        )
        return _result, _raw.items(_pvecPublishedFileIDs, _result)


class ISteamHTMLSurface(_raw.Interface):
    __slots__ = ()

    def Init(self) -> bool:
        _result = self._call("SteamAPI_ISteamHTMLSurface_Init")
        return _result

    def Shutdown(self) -> bool:
        _result = self._call("SteamAPI_ISteamHTMLSurface_Shutdown")
        return _result

    def CreateBrowser(
        self, pchUserAgent: str, pchUserCSS: str
    ) -> CallResult[structs.HTML_BrowserReady_t]:
        return self._call_async(
            "SteamAPI_ISteamHTMLSurface_CreateBrowser",
            structs.HTML_BrowserReady_t,
            _raw.string(pchUserAgent, "pchUserAgent"),
            _raw.string(pchUserCSS, "pchUserCSS"),
        )

    def RemoveBrowser(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_RemoveBrowser",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def LoadURL(self, unBrowserHandle: int, pchURL: str, pchPostData: str) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_LoadURL",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.string(pchURL, "pchURL"),
            _raw.string(pchPostData, "pchPostData"),
        )

    def SetSize(self, unBrowserHandle: int, unWidth: int, unHeight: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_SetSize",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(unWidth, 32, False, "unWidth"),
            _raw.integer(unHeight, 32, False, "unHeight"),
        )

    def StopLoad(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_StopLoad",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def Reload(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_Reload",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def GoBack(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_GoBack",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def GoForward(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_GoForward",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def AddHeader(self, unBrowserHandle: int, pchKey: str, pchValue: str) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_AddHeader",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.string(pchKey, "pchKey"),
            _raw.string(pchValue, "pchValue"),
        )

    def ExecuteJavascript(self, unBrowserHandle: int, pchScript: str) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_ExecuteJavascript",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.string(pchScript, "pchScript"),
        )

    def MouseUp(self, unBrowserHandle: int, eMouseButton: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_MouseUp",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(eMouseButton, 32, True, "eMouseButton"),
        )

    def MouseDown(self, unBrowserHandle: int, eMouseButton: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_MouseDown",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(eMouseButton, 32, True, "eMouseButton"),
        )

    def MouseDoubleClick(self, unBrowserHandle: int, eMouseButton: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_MouseDoubleClick",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(eMouseButton, 32, True, "eMouseButton"),
        )

    def MouseMove(self, unBrowserHandle: int, x: int, y: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_MouseMove",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(x, 32, True, "x"),
            _raw.integer(y, 32, True, "y"),
        )

    def MouseWheel(self, unBrowserHandle: int, nDelta: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_MouseWheel",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(nDelta, 32, True, "nDelta"),
        )

    def KeyDown(
        self, unBrowserHandle: int, nNativeKeyCode: int, eHTMLKeyModifiers: int, bIsSystemKey: bool
    ) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_KeyDown",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(nNativeKeyCode, 32, False, "nNativeKeyCode"),
            _raw.integer(eHTMLKeyModifiers, 32, True, "eHTMLKeyModifiers"),
            bIsSystemKey,
        )

    def KeyUp(self, unBrowserHandle: int, nNativeKeyCode: int, eHTMLKeyModifiers: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_KeyUp",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(nNativeKeyCode, 32, False, "nNativeKeyCode"),
            _raw.integer(eHTMLKeyModifiers, 32, True, "eHTMLKeyModifiers"),
        )

    def KeyChar(self, unBrowserHandle: int, cUnicodeChar: int, eHTMLKeyModifiers: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_KeyChar",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(cUnicodeChar, 32, False, "cUnicodeChar"),
            _raw.integer(eHTMLKeyModifiers, 32, True, "eHTMLKeyModifiers"),
        )

    def SetHorizontalScroll(self, unBrowserHandle: int, nAbsolutePixelScroll: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_SetHorizontalScroll",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(nAbsolutePixelScroll, 32, False, "nAbsolutePixelScroll"),
        )

    def SetVerticalScroll(self, unBrowserHandle: int, nAbsolutePixelScroll: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_SetVerticalScroll",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(nAbsolutePixelScroll, 32, False, "nAbsolutePixelScroll"),
        )

    def SetKeyFocus(self, unBrowserHandle: int, bHasKeyFocus: bool) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_SetKeyFocus",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            bHasKeyFocus,
        )

    def ViewSource(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_ViewSource",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def CopyToClipboard(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_CopyToClipboard",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def PasteFromClipboard(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_PasteFromClipboard",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def Find(
        self, unBrowserHandle: int, pchSearchStr: str, bCurrentlyInFind: bool, bReverse: bool
    ) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_Find",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.string(pchSearchStr, "pchSearchStr"),
            bCurrentlyInFind,
            bReverse,
        )

    def StopFind(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_StopFind",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def GetLinkAtPosition(self, unBrowserHandle: int, x: int, y: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_GetLinkAtPosition",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            _raw.integer(x, 32, True, "x"),
            _raw.integer(y, 32, True, "y"),
        )

    def SetCookie(
        self,
        pchHostname: str,
        pchKey: str,
        pchValue: str,
        pchPath: str,
        nExpires: int,
        bSecure: bool,
        bHTTPOnly: bool,
    ) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_SetCookie",
            _raw.string(pchHostname, "pchHostname"),
            _raw.string(pchKey, "pchKey"),
            _raw.string(pchValue, "pchValue"),
            _raw.string(pchPath, "pchPath"),
            _raw.integer(nExpires, 32, False, "nExpires"),
            bSecure,
            bHTTPOnly,
        )

    def SetPageScaleFactor(
        self, unBrowserHandle: int, flZoom: float, nPointX: int, nPointY: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_SetPageScaleFactor",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            flZoom,
            _raw.integer(nPointX, 32, True, "nPointX"),
            _raw.integer(nPointY, 32, True, "nPointY"),
        )

    def SetBackgroundMode(self, unBrowserHandle: int, bBackgroundMode: bool) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_SetBackgroundMode",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            bBackgroundMode,
        )

    def SetDPIScalingFactor(self, unBrowserHandle: int, flDPIScaling: float) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_SetDPIScalingFactor",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            flDPIScaling,
        )

    def OpenDeveloperTools(self, unBrowserHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_OpenDeveloperTools",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
        )

    def AllowStartRequest(self, unBrowserHandle: int, bAllowed: bool) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_AllowStartRequest",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            bAllowed,
        )

    def JSDialogResponse(self, unBrowserHandle: int, bResult: bool) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_JSDialogResponse",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            bResult,
        )

    def FileLoadDialogResponse(self, unBrowserHandle: int, pchSelectedFiles: object) -> None:
        self._call(
            "SteamAPI_ISteamHTMLSurface_FileLoadDialogResponse",
            _raw.integer(unBrowserHandle, 32, False, "unBrowserHandle"),
            pchSelectedFiles,
        )


class ISteamInventory(_raw.Interface):
    __slots__ = ()

    def GetResultStatus(self, resultHandle: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamInventory_GetResultStatus",
            _raw.integer(resultHandle, 32, True, "resultHandle"),
        )
        return _result

    def GetResultItems(
        self, resultHandle: int, punOutItemsArraySize: int
    ) -> tuple[bool, list[structs.SteamItemDetails_t], int]:
        _punOutItemsArraySize = typedefs.uint32(
            _raw.integer(punOutItemsArraySize, 32, False, "punOutItemsArraySize")
        )
        _pOutItemsArray = _raw.out_array(structs.SteamItemDetails_t, _punOutItemsArraySize.value)
        _result = self._call(
            "SteamAPI_ISteamInventory_GetResultItems",
            _raw.integer(resultHandle, 32, True, "resultHandle"),
            _pOutItemsArray,
            _punOutItemsArraySize,
        )
        return (
            _result,
            _raw.items(_pOutItemsArray, _punOutItemsArraySize.value),
            _punOutItemsArraySize.value,
        )

    def GetResultItemProperty(
        self, resultHandle: int, unItemIndex: int, pchPropertyName: str, punValueBufferSizeOut: int
    ) -> tuple[bool, str, int]:
        _punValueBufferSizeOut = typedefs.uint32(
            _raw.integer(punValueBufferSizeOut, 32, False, "punValueBufferSizeOut")
        )
        _pchValueBuffer = _raw.out_array(ctypes.c_char, _punValueBufferSizeOut.value)
        _result = self._call(
            "SteamAPI_ISteamInventory_GetResultItemProperty",
            _raw.integer(resultHandle, 32, True, "resultHandle"),
            _raw.integer(unItemIndex, 32, False, "unItemIndex"),
            _raw.string(pchPropertyName, "pchPropertyName"),
            _pchValueBuffer,
            _punValueBufferSizeOut,
        )
        return _result, _raw.text(_pchValueBuffer), _punValueBufferSizeOut.value

    def GetResultTimestamp(self, resultHandle: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamInventory_GetResultTimestamp",
            _raw.integer(resultHandle, 32, True, "resultHandle"),
        )
        return _result

    def CheckResultSteamID(self, resultHandle: int, steamIDExpected: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamInventory_CheckResultSteamID",
            _raw.integer(resultHandle, 32, True, "resultHandle"),
            _raw.steam_id(steamIDExpected, "steamIDExpected"),
        )
        return _result

    def DestroyResult(self, resultHandle: int) -> None:
        self._call(
            "SteamAPI_ISteamInventory_DestroyResult",
            _raw.integer(resultHandle, 32, True, "resultHandle"),
        )

    def GetAllItems(self) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _result = self._call("SteamAPI_ISteamInventory_GetAllItems", _pResultHandle)
        return _result, _pResultHandle.value

    def GetItemsByID(self, pInstanceIDs: Sequence[int]) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _pInstanceIDs = _raw.array(
            typedefs.SteamItemInstanceID_t,
            [_raw.integer(v, 64, False, "pInstanceIDs") for v in pInstanceIDs],
        )
        _unCountInstanceIDs = _raw.integer(
            _raw.length("unCountInstanceIDs", _pInstanceIDs), 32, False, "unCountInstanceIDs"
        )
        _result = self._call(
            "SteamAPI_ISteamInventory_GetItemsByID",
            _pResultHandle,
            _pInstanceIDs,
            _unCountInstanceIDs,
        )
        return _result, _pResultHandle.value

    def SerializeResult(self, resultHandle: int, punOutBufferSize: int) -> tuple[bool, bytes, int]:
        _punOutBufferSize = typedefs.uint32(
            _raw.integer(punOutBufferSize, 32, False, "punOutBufferSize")
        )
        _pOutBuffer = _raw.out_array(ctypes.c_ubyte, _punOutBufferSize.value)
        _result = self._call(
            "SteamAPI_ISteamInventory_SerializeResult",
            _raw.integer(resultHandle, 32, True, "resultHandle"),
            _pOutBuffer,
            _punOutBufferSize,
        )
        return _result, _raw.data(_pOutBuffer, _punOutBufferSize.value), _punOutBufferSize.value

    def DeserializeResult(
        self, pBuffer: _raw.Bytes, bRESERVED_MUST_BE_FALSE: bool
    ) -> tuple[bool, int]:
        _pOutResultHandle = typedefs.SteamInventoryResult_t()
        _pBuffer = _raw.buffer(pBuffer)
        _unBufferSize = _raw.integer(
            _raw.length("unBufferSize", _pBuffer), 32, False, "unBufferSize"
        )
        _result = self._call(
            "SteamAPI_ISteamInventory_DeserializeResult",
            _pOutResultHandle,
            _pBuffer,
            _unBufferSize,
            bRESERVED_MUST_BE_FALSE,
        )
        return _result, _pOutResultHandle.value

    def GenerateItems(
        self, pArrayItemDefs: Sequence[int], punArrayQuantity: Sequence[int]
    ) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _pArrayItemDefs = _raw.array(
            typedefs.SteamItemDef_t,
            [_raw.integer(v, 32, True, "pArrayItemDefs") for v in pArrayItemDefs],
        )
        _punArrayQuantity = _raw.array(
            typedefs.uint32,
            [_raw.integer(v, 32, False, "punArrayQuantity") for v in punArrayQuantity],
        )
        _unArrayLength = _raw.integer(
            _raw.length("unArrayLength", _pArrayItemDefs, _punArrayQuantity),
            32,
            False,
            "unArrayLength",
        )
        _result = self._call(
            "SteamAPI_ISteamInventory_GenerateItems",
            _pResultHandle,
            _pArrayItemDefs,
            _punArrayQuantity,
            _unArrayLength,
        )
        return _result, _pResultHandle.value

    def GrantPromoItems(self) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _result = self._call("SteamAPI_ISteamInventory_GrantPromoItems", _pResultHandle)
        return _result, _pResultHandle.value

    def AddPromoItem(self, itemDef: int) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _result = self._call(
            "SteamAPI_ISteamInventory_AddPromoItem",
            _pResultHandle,
            _raw.integer(itemDef, 32, True, "itemDef"),
        )
        return _result, _pResultHandle.value

    def AddPromoItems(self, pArrayItemDefs: Sequence[int]) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _pArrayItemDefs = _raw.array(
            typedefs.SteamItemDef_t,
            [_raw.integer(v, 32, True, "pArrayItemDefs") for v in pArrayItemDefs],
        )
        _unArrayLength = _raw.integer(
            _raw.length("unArrayLength", _pArrayItemDefs), 32, False, "unArrayLength"
        )
        _result = self._call(
            "SteamAPI_ISteamInventory_AddPromoItems",
            _pResultHandle,
            _pArrayItemDefs,
            _unArrayLength,
        )
        return _result, _pResultHandle.value

    def ConsumeItem(self, itemConsume: int, unQuantity: int) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _result = self._call(
            "SteamAPI_ISteamInventory_ConsumeItem",
            _pResultHandle,
            _raw.integer(itemConsume, 64, False, "itemConsume"),
            _raw.integer(unQuantity, 32, False, "unQuantity"),
        )
        return _result, _pResultHandle.value

    def ExchangeItems(
        self,
        pArrayGenerate: Sequence[int],
        punArrayGenerateQuantity: Sequence[int],
        pArrayDestroy: Sequence[int],
        punArrayDestroyQuantity: Sequence[int],
    ) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _pArrayGenerate = _raw.array(
            typedefs.SteamItemDef_t,
            [_raw.integer(v, 32, True, "pArrayGenerate") for v in pArrayGenerate],
        )
        _punArrayGenerateQuantity = _raw.array(
            typedefs.uint32,
            [
                _raw.integer(v, 32, False, "punArrayGenerateQuantity")
                for v in punArrayGenerateQuantity
            ],
        )
        _pArrayDestroy = _raw.array(
            typedefs.SteamItemInstanceID_t,
            [_raw.integer(v, 64, False, "pArrayDestroy") for v in pArrayDestroy],
        )
        _punArrayDestroyQuantity = _raw.array(
            typedefs.uint32,
            [
                _raw.integer(v, 32, False, "punArrayDestroyQuantity")
                for v in punArrayDestroyQuantity
            ],
        )
        _unArrayGenerateLength = _raw.integer(
            _raw.length("unArrayGenerateLength", _pArrayGenerate, _punArrayGenerateQuantity),
            32,
            False,
            "unArrayGenerateLength",
        )
        _unArrayDestroyLength = _raw.integer(
            _raw.length("unArrayDestroyLength", _pArrayDestroy, _punArrayDestroyQuantity),
            32,
            False,
            "unArrayDestroyLength",
        )
        _result = self._call(
            "SteamAPI_ISteamInventory_ExchangeItems",
            _pResultHandle,
            _pArrayGenerate,
            _punArrayGenerateQuantity,
            _unArrayGenerateLength,
            _pArrayDestroy,
            _punArrayDestroyQuantity,
            _unArrayDestroyLength,
        )
        return _result, _pResultHandle.value

    def TransferItemQuantity(
        self, itemIdSource: int, unQuantity: int, itemIdDest: int
    ) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _result = self._call(
            "SteamAPI_ISteamInventory_TransferItemQuantity",
            _pResultHandle,
            _raw.integer(itemIdSource, 64, False, "itemIdSource"),
            _raw.integer(unQuantity, 32, False, "unQuantity"),
            _raw.integer(itemIdDest, 64, False, "itemIdDest"),
        )
        return _result, _pResultHandle.value

    def SendItemDropHeartbeat(self) -> None:
        self._call("SteamAPI_ISteamInventory_SendItemDropHeartbeat")

    def TriggerItemDrop(self, dropListDefinition: int) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _result = self._call(
            "SteamAPI_ISteamInventory_TriggerItemDrop",
            _pResultHandle,
            _raw.integer(dropListDefinition, 32, True, "dropListDefinition"),
        )
        return _result, _pResultHandle.value

    def TradeItems(
        self,
        steamIDTradePartner: SteamID | int,
        pArrayGive: Sequence[int],
        pArrayGiveQuantity: Sequence[int],
        pArrayGet: Sequence[int],
        pArrayGetQuantity: Sequence[int],
    ) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _pArrayGive = _raw.array(
            typedefs.SteamItemInstanceID_t,
            [_raw.integer(v, 64, False, "pArrayGive") for v in pArrayGive],
        )
        _pArrayGiveQuantity = _raw.array(
            typedefs.uint32,
            [_raw.integer(v, 32, False, "pArrayGiveQuantity") for v in pArrayGiveQuantity],
        )
        _pArrayGet = _raw.array(
            typedefs.SteamItemInstanceID_t,
            [_raw.integer(v, 64, False, "pArrayGet") for v in pArrayGet],
        )
        _pArrayGetQuantity = _raw.array(
            typedefs.uint32,
            [_raw.integer(v, 32, False, "pArrayGetQuantity") for v in pArrayGetQuantity],
        )
        _nArrayGiveLength = _raw.integer(
            _raw.length("nArrayGiveLength", _pArrayGive, _pArrayGiveQuantity),
            32,
            False,
            "nArrayGiveLength",
        )
        _nArrayGetLength = _raw.integer(
            _raw.length("nArrayGetLength", _pArrayGet, _pArrayGetQuantity),
            32,
            False,
            "nArrayGetLength",
        )
        _result = self._call(
            "SteamAPI_ISteamInventory_TradeItems",
            _pResultHandle,
            _raw.steam_id(steamIDTradePartner, "steamIDTradePartner"),
            _pArrayGive,
            _pArrayGiveQuantity,
            _nArrayGiveLength,
            _pArrayGet,
            _pArrayGetQuantity,
            _nArrayGetLength,
        )
        return _result, _pResultHandle.value

    def LoadItemDefinitions(self) -> bool:
        _result = self._call("SteamAPI_ISteamInventory_LoadItemDefinitions")
        return _result

    def GetItemDefinitionIDs(self, punItemDefIDsArraySize: int) -> tuple[bool, list[int], int]:
        _punItemDefIDsArraySize = typedefs.uint32(
            _raw.integer(punItemDefIDsArraySize, 32, False, "punItemDefIDsArraySize")
        )
        _pItemDefIDs = _raw.out_array(typedefs.SteamItemDef_t, _punItemDefIDsArraySize.value)
        _result = self._call(
            "SteamAPI_ISteamInventory_GetItemDefinitionIDs", _pItemDefIDs, _punItemDefIDsArraySize
        )
        return (
            _result,
            _raw.items(_pItemDefIDs, _punItemDefIDsArraySize.value),
            _punItemDefIDsArraySize.value,
        )

    def GetItemDefinitionProperty(
        self, iDefinition: int, pchPropertyName: str, punValueBufferSizeOut: int
    ) -> tuple[bool, str, int]:
        _punValueBufferSizeOut = typedefs.uint32(
            _raw.integer(punValueBufferSizeOut, 32, False, "punValueBufferSizeOut")
        )
        _pchValueBuffer = _raw.out_array(ctypes.c_char, _punValueBufferSizeOut.value)
        _result = self._call(
            "SteamAPI_ISteamInventory_GetItemDefinitionProperty",
            _raw.integer(iDefinition, 32, True, "iDefinition"),
            _raw.string(pchPropertyName, "pchPropertyName"),
            _pchValueBuffer,
            _punValueBufferSizeOut,
        )
        return _result, _raw.text(_pchValueBuffer), _punValueBufferSizeOut.value

    def RequestEligiblePromoItemDefinitionsIDs(
        self, steamID: SteamID | int
    ) -> CallResult[structs.SteamInventoryEligiblePromoItemDefIDs_t]:
        return self._call_async(
            "SteamAPI_ISteamInventory_RequestEligiblePromoItemDefinitionsIDs",
            structs.SteamInventoryEligiblePromoItemDefIDs_t,
            _raw.steam_id(steamID, "steamID"),
        )

    def GetEligiblePromoItemDefinitionIDs(
        self, steamID: SteamID | int, punItemDefIDsArraySize: int
    ) -> tuple[bool, list[int], int]:
        _punItemDefIDsArraySize = typedefs.uint32(
            _raw.integer(punItemDefIDsArraySize, 32, False, "punItemDefIDsArraySize")
        )
        _pItemDefIDs = _raw.out_array(typedefs.SteamItemDef_t, _punItemDefIDsArraySize.value)
        _result = self._call(
            "SteamAPI_ISteamInventory_GetEligiblePromoItemDefinitionIDs",
            _raw.steam_id(steamID, "steamID"),
            _pItemDefIDs,
            _punItemDefIDsArraySize,
        )
        return (
            _result,
            _raw.items(_pItemDefIDs, _punItemDefIDsArraySize.value),
            _punItemDefIDsArraySize.value,
        )

    def StartPurchase(
        self, pArrayItemDefs: Sequence[int], punArrayQuantity: Sequence[int]
    ) -> CallResult[structs.SteamInventoryStartPurchaseResult_t]:
        _pArrayItemDefs = _raw.array(
            typedefs.SteamItemDef_t,
            [_raw.integer(v, 32, True, "pArrayItemDefs") for v in pArrayItemDefs],
        )
        _punArrayQuantity = _raw.array(
            typedefs.uint32,
            [_raw.integer(v, 32, False, "punArrayQuantity") for v in punArrayQuantity],
        )
        _unArrayLength = _raw.integer(
            _raw.length("unArrayLength", _pArrayItemDefs, _punArrayQuantity),
            32,
            False,
            "unArrayLength",
        )
        return self._call_async(
            "SteamAPI_ISteamInventory_StartPurchase",
            structs.SteamInventoryStartPurchaseResult_t,
            _pArrayItemDefs,
            _punArrayQuantity,
            _unArrayLength,
        )

    def RequestPrices(self) -> CallResult[structs.SteamInventoryRequestPricesResult_t]:
        return self._call_async(
            "SteamAPI_ISteamInventory_RequestPrices", structs.SteamInventoryRequestPricesResult_t
        )

    def GetNumItemsWithPrices(self) -> int:
        _result = self._call("SteamAPI_ISteamInventory_GetNumItemsWithPrices")
        return _result

    def GetItemsWithPrices(
        self, unArrayLength: int
    ) -> tuple[bool, list[int], list[int], list[int]]:
        _unArrayLength = _raw.integer(unArrayLength, 32, False, "unArrayLength")
        _pArrayItemDefs = _raw.out_array(typedefs.SteamItemDef_t, _unArrayLength)
        _pCurrentPrices = _raw.out_array(typedefs.uint64, _unArrayLength)
        _pBasePrices = _raw.out_array(typedefs.uint64, _unArrayLength)
        _result = self._call(
            "SteamAPI_ISteamInventory_GetItemsWithPrices",
            _pArrayItemDefs,
            _pCurrentPrices,
            _pBasePrices,
            _unArrayLength,
        )
        return (
            _result,
            _raw.items(_pArrayItemDefs),
            _raw.items(_pCurrentPrices),
            _raw.items(_pBasePrices),
        )

    def GetItemPrice(self, iDefinition: int) -> tuple[bool, int, int]:
        _pCurrentPrice = typedefs.uint64()
        _pBasePrice = typedefs.uint64()
        _result = self._call(
            "SteamAPI_ISteamInventory_GetItemPrice",
            _raw.integer(iDefinition, 32, True, "iDefinition"),
            _pCurrentPrice,
            _pBasePrice,
        )
        return _result, _pCurrentPrice.value, _pBasePrice.value

    def StartUpdateProperties(self) -> int:
        _result = self._call("SteamAPI_ISteamInventory_StartUpdateProperties")
        return _result

    def RemoveProperty(self, handle: int, nItemID: int, pchPropertyName: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamInventory_RemoveProperty",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(nItemID, 64, False, "nItemID"),
            _raw.string(pchPropertyName, "pchPropertyName"),
        )
        return _result

    def SetPropertyString(
        self, handle: int, nItemID: int, pchPropertyName: str, pchPropertyValue: str
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamInventory_SetPropertyString",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(nItemID, 64, False, "nItemID"),
            _raw.string(pchPropertyName, "pchPropertyName"),
            _raw.string(pchPropertyValue, "pchPropertyValue"),
        )
        return _result

    def SetPropertyBool(
        self, handle: int, nItemID: int, pchPropertyName: str, bValue: bool
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamInventory_SetPropertyBool",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(nItemID, 64, False, "nItemID"),
            _raw.string(pchPropertyName, "pchPropertyName"),
            bValue,
        )
        return _result

    def SetPropertyInt64(
        self, handle: int, nItemID: int, pchPropertyName: str, nValue: int
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamInventory_SetPropertyInt64",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(nItemID, 64, False, "nItemID"),
            _raw.string(pchPropertyName, "pchPropertyName"),
            _raw.integer(nValue, 64, True, "nValue"),
        )
        return _result

    def SetPropertyFloat(
        self, handle: int, nItemID: int, pchPropertyName: str, flValue: float
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamInventory_SetPropertyFloat",
            _raw.integer(handle, 64, False, "handle"),
            _raw.integer(nItemID, 64, False, "nItemID"),
            _raw.string(pchPropertyName, "pchPropertyName"),
            flValue,
        )
        return _result

    def SubmitUpdateProperties(self, handle: int) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _result = self._call(
            "SteamAPI_ISteamInventory_SubmitUpdateProperties",
            _raw.integer(handle, 64, False, "handle"),
            _pResultHandle,
        )
        return _result, _pResultHandle.value

    def InspectItem(self, pchItemToken: str) -> tuple[bool, int]:
        _pResultHandle = typedefs.SteamInventoryResult_t()
        _result = self._call(
            "SteamAPI_ISteamInventory_InspectItem",
            _pResultHandle,
            _raw.string(pchItemToken, "pchItemToken"),
        )
        return _result, _pResultHandle.value


class ISteamTimeline(_raw.Interface):
    __slots__ = ()

    def SetTimelineTooltip(self, pchDescription: str, flTimeDelta: float) -> None:
        self._call(
            "SteamAPI_ISteamTimeline_SetTimelineTooltip",
            _raw.string(pchDescription, "pchDescription"),
            flTimeDelta,
        )

    def ClearTimelineTooltip(self, flTimeDelta: float) -> None:
        self._call("SteamAPI_ISteamTimeline_ClearTimelineTooltip", flTimeDelta)

    def SetTimelineGameMode(self, eMode: int) -> None:
        self._call(
            "SteamAPI_ISteamTimeline_SetTimelineGameMode", _raw.integer(eMode, 32, True, "eMode")
        )

    def AddInstantaneousTimelineEvent(
        self,
        pchTitle: str,
        pchDescription: str,
        pchIcon: str,
        unIconPriority: int,
        flStartOffsetSeconds: float,
        ePossibleClip: int,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamTimeline_AddInstantaneousTimelineEvent",
            _raw.string(pchTitle, "pchTitle"),
            _raw.string(pchDescription, "pchDescription"),
            _raw.string(pchIcon, "pchIcon"),
            _raw.integer(unIconPriority, 32, False, "unIconPriority"),
            flStartOffsetSeconds,
            _raw.integer(ePossibleClip, 32, True, "ePossibleClip"),
        )
        return _result

    def AddRangeTimelineEvent(
        self,
        pchTitle: str,
        pchDescription: str,
        pchIcon: str,
        unIconPriority: int,
        flStartOffsetSeconds: float,
        flDuration: float,
        ePossibleClip: int,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamTimeline_AddRangeTimelineEvent",
            _raw.string(pchTitle, "pchTitle"),
            _raw.string(pchDescription, "pchDescription"),
            _raw.string(pchIcon, "pchIcon"),
            _raw.integer(unIconPriority, 32, False, "unIconPriority"),
            flStartOffsetSeconds,
            flDuration,
            _raw.integer(ePossibleClip, 32, True, "ePossibleClip"),
        )
        return _result

    def StartRangeTimelineEvent(
        self,
        pchTitle: str,
        pchDescription: str,
        pchIcon: str,
        unPriority: int,
        flStartOffsetSeconds: float,
        ePossibleClip: int,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamTimeline_StartRangeTimelineEvent",
            _raw.string(pchTitle, "pchTitle"),
            _raw.string(pchDescription, "pchDescription"),
            _raw.string(pchIcon, "pchIcon"),
            _raw.integer(unPriority, 32, False, "unPriority"),
            flStartOffsetSeconds,
            _raw.integer(ePossibleClip, 32, True, "ePossibleClip"),
        )
        return _result

    def UpdateRangeTimelineEvent(
        self,
        ulEvent: int,
        pchTitle: str,
        pchDescription: str,
        pchIcon: str,
        unPriority: int,
        ePossibleClip: int,
    ) -> None:
        self._call(
            "SteamAPI_ISteamTimeline_UpdateRangeTimelineEvent",
            _raw.integer(ulEvent, 64, False, "ulEvent"),
            _raw.string(pchTitle, "pchTitle"),
            _raw.string(pchDescription, "pchDescription"),
            _raw.string(pchIcon, "pchIcon"),
            _raw.integer(unPriority, 32, False, "unPriority"),
            _raw.integer(ePossibleClip, 32, True, "ePossibleClip"),
        )

    def EndRangeTimelineEvent(self, ulEvent: int, flEndOffsetSeconds: float) -> None:
        self._call(
            "SteamAPI_ISteamTimeline_EndRangeTimelineEvent",
            _raw.integer(ulEvent, 64, False, "ulEvent"),
            flEndOffsetSeconds,
        )

    def RemoveTimelineEvent(self, ulEvent: int) -> None:
        self._call(
            "SteamAPI_ISteamTimeline_RemoveTimelineEvent",
            _raw.integer(ulEvent, 64, False, "ulEvent"),
        )

    def DoesEventRecordingExist(
        self, ulEvent: int
    ) -> CallResult[structs.SteamTimelineEventRecordingExists_t]:
        return self._call_async(
            "SteamAPI_ISteamTimeline_DoesEventRecordingExist",
            structs.SteamTimelineEventRecordingExists_t,
            _raw.integer(ulEvent, 64, False, "ulEvent"),
        )

    def StartGamePhase(self) -> None:
        self._call("SteamAPI_ISteamTimeline_StartGamePhase")

    def EndGamePhase(self) -> None:
        self._call("SteamAPI_ISteamTimeline_EndGamePhase")

    def SetGamePhaseID(self, pchPhaseID: str) -> None:
        self._call("SteamAPI_ISteamTimeline_SetGamePhaseID", _raw.string(pchPhaseID, "pchPhaseID"))

    def DoesGamePhaseRecordingExist(
        self, pchPhaseID: str
    ) -> CallResult[structs.SteamTimelineGamePhaseRecordingExists_t]:
        return self._call_async(
            "SteamAPI_ISteamTimeline_DoesGamePhaseRecordingExist",
            structs.SteamTimelineGamePhaseRecordingExists_t,
            _raw.string(pchPhaseID, "pchPhaseID"),
        )

    def AddGamePhaseTag(
        self, pchTagName: str, pchTagIcon: str, pchTagGroup: str, unPriority: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamTimeline_AddGamePhaseTag",
            _raw.string(pchTagName, "pchTagName"),
            _raw.string(pchTagIcon, "pchTagIcon"),
            _raw.string(pchTagGroup, "pchTagGroup"),
            _raw.integer(unPriority, 32, False, "unPriority"),
        )

    def SetGamePhaseAttribute(
        self, pchAttributeGroup: str, pchAttributeValue: str, unPriority: int
    ) -> None:
        self._call(
            "SteamAPI_ISteamTimeline_SetGamePhaseAttribute",
            _raw.string(pchAttributeGroup, "pchAttributeGroup"),
            _raw.string(pchAttributeValue, "pchAttributeValue"),
            _raw.integer(unPriority, 32, False, "unPriority"),
        )

    def OpenOverlayToGamePhase(self, pchPhaseID: str) -> None:
        self._call(
            "SteamAPI_ISteamTimeline_OpenOverlayToGamePhase", _raw.string(pchPhaseID, "pchPhaseID")
        )

    def OpenOverlayToTimelineEvent(self, ulEvent: int) -> None:
        self._call(
            "SteamAPI_ISteamTimeline_OpenOverlayToTimelineEvent",
            _raw.integer(ulEvent, 64, False, "ulEvent"),
        )


class ISteamVideo(_raw.Interface):
    __slots__ = ()

    def GetVideoURL(self, unVideoAppID: int) -> None:
        self._call(
            "SteamAPI_ISteamVideo_GetVideoURL",
            _raw.integer(unVideoAppID, 32, False, "unVideoAppID"),
        )

    def IsBroadcasting(self) -> tuple[bool, int]:
        _pnNumViewers = ctypes.c_int()
        _result = self._call("SteamAPI_ISteamVideo_IsBroadcasting", _pnNumViewers)
        return _result, _pnNumViewers.value

    def GetOPFSettings(self, unVideoAppID: int) -> None:
        self._call(
            "SteamAPI_ISteamVideo_GetOPFSettings",
            _raw.integer(unVideoAppID, 32, False, "unVideoAppID"),
        )

    def GetOPFStringForApp(self, unVideoAppID: int, pnBufferSize: int) -> tuple[bool, str, int]:
        _pnBufferSize = typedefs.int32(_raw.integer(pnBufferSize, 32, True, "pnBufferSize"))
        _pchBuffer = _raw.out_array(ctypes.c_char, _pnBufferSize.value)
        _result = self._call(
            "SteamAPI_ISteamVideo_GetOPFStringForApp",
            _raw.integer(unVideoAppID, 32, False, "unVideoAppID"),
            _pchBuffer,
            _pnBufferSize,
        )
        return _result, _raw.text(_pchBuffer), _pnBufferSize.value


class ISteamParentalSettings(_raw.Interface):
    __slots__ = ()

    def BIsParentalLockEnabled(self) -> bool:
        _result = self._call("SteamAPI_ISteamParentalSettings_BIsParentalLockEnabled")
        return _result

    def BIsParentalLockLocked(self) -> bool:
        _result = self._call("SteamAPI_ISteamParentalSettings_BIsParentalLockLocked")
        return _result

    def BIsAppBlocked(self, nAppID: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamParentalSettings_BIsAppBlocked",
            _raw.integer(nAppID, 32, False, "nAppID"),
        )
        return _result

    def BIsAppInBlockList(self, nAppID: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamParentalSettings_BIsAppInBlockList",
            _raw.integer(nAppID, 32, False, "nAppID"),
        )
        return _result

    def BIsFeatureBlocked(self, eFeature: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamParentalSettings_BIsFeatureBlocked",
            _raw.integer(eFeature, 32, True, "eFeature"),
        )
        return _result

    def BIsFeatureInBlockList(self, eFeature: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamParentalSettings_BIsFeatureInBlockList",
            _raw.integer(eFeature, 32, True, "eFeature"),
        )
        return _result


class ISteamRemotePlay(_raw.Interface):
    __slots__ = ()

    def GetSessionCount(self) -> int:
        _result = self._call("SteamAPI_ISteamRemotePlay_GetSessionCount")
        return _result

    def GetSessionID(self, iSessionIndex: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_GetSessionID",
            _raw.integer(iSessionIndex, 32, True, "iSessionIndex"),
        )
        return _result

    def BSessionRemotePlayTogether(self, unSessionID: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_BSessionRemotePlayTogether",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
        )
        return _result

    def GetSessionSteamID(self, unSessionID: int) -> SteamID:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_GetSessionSteamID",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
        )
        return SteamID(_result)

    def GetSessionGuestID(self, unSessionID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_GetSessionGuestID",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
        )
        return _result

    def GetSmallSessionAvatar(self, unSessionID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_GetSmallSessionAvatar",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
        )
        return _result

    def GetMediumSessionAvatar(self, unSessionID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_GetMediumSessionAvatar",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
        )
        return _result

    def GetLargeSessionAvatar(self, unSessionID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_GetLargeSessionAvatar",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
        )
        return _result

    def GetSessionClientName(self, unSessionID: int) -> str:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_GetSessionClientName",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
        )
        return _raw.decode(_result)

    def GetSessionClientFormFactor(self, unSessionID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_GetSessionClientFormFactor",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
        )
        return _result

    def BGetSessionClientResolution(self, unSessionID: int) -> tuple[bool, int, int]:
        _pnResolutionX = ctypes.c_int()
        _pnResolutionY = ctypes.c_int()
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_BGetSessionClientResolution",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
            _pnResolutionX,
            _pnResolutionY,
        )
        return _result, _pnResolutionX.value, _pnResolutionY.value

    def ShowRemotePlayTogetherUI(self) -> bool:
        _result = self._call("SteamAPI_ISteamRemotePlay_ShowRemotePlayTogetherUI")
        return _result

    def BSendRemotePlayTogetherInvite(self, steamIDFriend: SteamID | int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_BSendRemotePlayTogetherInvite",
            _raw.steam_id(steamIDFriend, "steamIDFriend"),
        )
        return _result

    def BEnableRemotePlayTogetherDirectInput(self) -> bool:
        _result = self._call("SteamAPI_ISteamRemotePlay_BEnableRemotePlayTogetherDirectInput")
        return _result

    def DisableRemotePlayTogetherDirectInput(self) -> None:
        self._call("SteamAPI_ISteamRemotePlay_DisableRemotePlayTogetherDirectInput")

    def GetInput(self, unMaxEvents: int) -> tuple[int, list[structs.RemotePlayInput_t]]:
        _unMaxEvents = _raw.integer(unMaxEvents, 32, False, "unMaxEvents")
        _pInput = _raw.out_array(structs.RemotePlayInput_t, _unMaxEvents)
        _result = self._call("SteamAPI_ISteamRemotePlay_GetInput", _pInput, _unMaxEvents)
        return _result, _raw.items(_pInput, _result)

    def SetMouseVisibility(self, unSessionID: int, bVisible: bool) -> None:
        self._call(
            "SteamAPI_ISteamRemotePlay_SetMouseVisibility",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
            bVisible,
        )

    def SetMousePosition(
        self, unSessionID: int, flNormalizedX: float, flNormalizedY: float
    ) -> None:
        self._call(
            "SteamAPI_ISteamRemotePlay_SetMousePosition",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
            flNormalizedX,
            flNormalizedY,
        )

    def CreateMouseCursor(
        self, nWidth: int, nHeight: int, nHotX: int, nHotY: int, pBGRA: object, nPitch: int
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamRemotePlay_CreateMouseCursor",
            _raw.integer(nWidth, 32, True, "nWidth"),
            _raw.integer(nHeight, 32, True, "nHeight"),
            _raw.integer(nHotX, 32, True, "nHotX"),
            _raw.integer(nHotY, 32, True, "nHotY"),
            pBGRA,
            _raw.integer(nPitch, 32, True, "nPitch"),
        )
        return _result

    def SetMouseCursor(self, unSessionID: int, unCursorID: int) -> None:
        self._call(
            "SteamAPI_ISteamRemotePlay_SetMouseCursor",
            _raw.integer(unSessionID, 32, False, "unSessionID"),
            _raw.integer(unCursorID, 32, False, "unCursorID"),
        )


class ISteamNetworkingMessages(_raw.Interface):
    __slots__ = ()

    def SendMessageToUser(
        self,
        identityRemote: structs.SteamNetworkingIdentity,
        pubData: _raw.Bytes,
        nSendFlags: int,
        nRemoteChannel: int,
    ) -> int:
        _pubData = _raw.buffer(pubData)
        _cubData = _raw.integer(_raw.length("cubData", _pubData), 32, False, "cubData")
        _result = self._call(
            "SteamAPI_ISteamNetworkingMessages_SendMessageToUser",
            identityRemote,
            _pubData,
            _cubData,
            _raw.integer(nSendFlags, 32, True, "nSendFlags"),
            _raw.integer(nRemoteChannel, 32, True, "nRemoteChannel"),
        )
        return _result

    def ReceiveMessagesOnChannel(
        self, nLocalChannel: int, ppOutMessages: object, nMaxMessages: int
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingMessages_ReceiveMessagesOnChannel",
            _raw.integer(nLocalChannel, 32, True, "nLocalChannel"),
            ppOutMessages,
            _raw.integer(nMaxMessages, 32, True, "nMaxMessages"),
        )
        return _result

    def AcceptSessionWithUser(self, identityRemote: structs.SteamNetworkingIdentity) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingMessages_AcceptSessionWithUser", identityRemote
        )
        return _result

    def CloseSessionWithUser(self, identityRemote: structs.SteamNetworkingIdentity) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingMessages_CloseSessionWithUser", identityRemote
        )
        return _result

    def CloseChannelWithUser(
        self, identityRemote: structs.SteamNetworkingIdentity, nLocalChannel: int
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingMessages_CloseChannelWithUser",
            identityRemote,
            _raw.integer(nLocalChannel, 32, True, "nLocalChannel"),
        )
        return _result

    def GetSessionConnectionInfo(
        self, identityRemote: structs.SteamNetworkingIdentity
    ) -> tuple[int, structs.SteamNetConnectionInfo_t, structs.SteamNetConnectionRealTimeStatus_t]:
        _pConnectionInfo = structs.SteamNetConnectionInfo_t()
        _pQuickStatus = structs.SteamNetConnectionRealTimeStatus_t()
        _result = self._call(
            "SteamAPI_ISteamNetworkingMessages_GetSessionConnectionInfo",
            identityRemote,
            _pConnectionInfo,
            _pQuickStatus,
        )
        return _result, _pConnectionInfo, _pQuickStatus


class ISteamNetworkingSockets(_raw.Interface):
    __slots__ = ()

    def CreateListenSocketIP(
        self,
        localAddress: structs.SteamNetworkingIPAddr,
        pOptions: Sequence[structs.SteamNetworkingConfigValue_t],
    ) -> int:
        _pOptions = _raw.array(structs.SteamNetworkingConfigValue_t, pOptions)
        _nOptions = _raw.integer(_raw.length("nOptions", _pOptions), 32, True, "nOptions")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_CreateListenSocketIP",
            localAddress,
            _nOptions,
            _pOptions,
        )
        return _result

    def ConnectByIPAddress(
        self,
        address: structs.SteamNetworkingIPAddr,
        pOptions: Sequence[structs.SteamNetworkingConfigValue_t],
    ) -> int:
        _pOptions = _raw.array(structs.SteamNetworkingConfigValue_t, pOptions)
        _nOptions = _raw.integer(_raw.length("nOptions", _pOptions), 32, True, "nOptions")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_ConnectByIPAddress", address, _nOptions, _pOptions
        )
        return _result

    def CreateListenSocketP2P(
        self, nLocalVirtualPort: int, pOptions: Sequence[structs.SteamNetworkingConfigValue_t]
    ) -> int:
        _pOptions = _raw.array(structs.SteamNetworkingConfigValue_t, pOptions)
        _nOptions = _raw.integer(_raw.length("nOptions", _pOptions), 32, True, "nOptions")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_CreateListenSocketP2P",
            _raw.integer(nLocalVirtualPort, 32, True, "nLocalVirtualPort"),
            _nOptions,
            _pOptions,
        )
        return _result

    def ConnectP2P(
        self,
        identityRemote: structs.SteamNetworkingIdentity,
        nRemoteVirtualPort: int,
        pOptions: Sequence[structs.SteamNetworkingConfigValue_t],
    ) -> int:
        _pOptions = _raw.array(structs.SteamNetworkingConfigValue_t, pOptions)
        _nOptions = _raw.integer(_raw.length("nOptions", _pOptions), 32, True, "nOptions")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_ConnectP2P",
            identityRemote,
            _raw.integer(nRemoteVirtualPort, 32, True, "nRemoteVirtualPort"),
            _nOptions,
            _pOptions,
        )
        return _result

    def AcceptConnection(self, hConn: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_AcceptConnection",
            _raw.integer(hConn, 32, False, "hConn"),
        )
        return _result

    def CloseConnection(self, hPeer: int, nReason: int, pszDebug: str, bEnableLinger: bool) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_CloseConnection",
            _raw.integer(hPeer, 32, False, "hPeer"),
            _raw.integer(nReason, 32, True, "nReason"),
            _raw.string(pszDebug, "pszDebug"),
            bEnableLinger,
        )
        return _result

    def CloseListenSocket(self, hSocket: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_CloseListenSocket",
            _raw.integer(hSocket, 32, False, "hSocket"),
        )
        return _result

    def SetConnectionUserData(self, hPeer: int, nUserData: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_SetConnectionUserData",
            _raw.integer(hPeer, 32, False, "hPeer"),
            _raw.integer(nUserData, 64, True, "nUserData"),
        )
        return _result

    def GetConnectionUserData(self, hPeer: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetConnectionUserData",
            _raw.integer(hPeer, 32, False, "hPeer"),
        )
        return _result

    def SetConnectionName(self, hPeer: int, pszName: str) -> None:
        self._call(
            "SteamAPI_ISteamNetworkingSockets_SetConnectionName",
            _raw.integer(hPeer, 32, False, "hPeer"),
            _raw.string(pszName, "pszName"),
        )

    def GetConnectionName(self, hPeer: int, nMaxLen: int) -> tuple[bool, str]:
        _nMaxLen = _raw.integer(nMaxLen, 32, True, "nMaxLen")
        _pszName = _raw.out_array(ctypes.c_char, _nMaxLen)
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetConnectionName",
            _raw.integer(hPeer, 32, False, "hPeer"),
            _pszName,
            _nMaxLen,
        )
        return _result, _raw.text(_pszName)

    def SendMessageToConnection(
        self, hConn: int, pData: _raw.Bytes, nSendFlags: int
    ) -> tuple[int, int]:
        _pData = _raw.buffer(pData)
        _pOutMessageNumber = typedefs.int64()
        _cbData = _raw.integer(_raw.length("cbData", _pData), 32, False, "cbData")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_SendMessageToConnection",
            _raw.integer(hConn, 32, False, "hConn"),
            _pData,
            _cbData,
            _raw.integer(nSendFlags, 32, True, "nSendFlags"),
            _pOutMessageNumber,
        )
        return _result, _pOutMessageNumber.value

    def SendMessages(
        self, nMessages: int, pMessages: object, bDeleteFailedMessages: bool
    ) -> list[int]:
        _nMessages = _raw.integer(nMessages, 32, True, "nMessages")
        _pOutMessageNumberOrResult = _raw.out_array(typedefs.int64, _nMessages)
        self._call(
            "SteamAPI_ISteamNetworkingSockets_SendMessages",
            _nMessages,
            pMessages,
            _pOutMessageNumberOrResult,
            bDeleteFailedMessages,
        )
        return _raw.items(_pOutMessageNumberOrResult)

    def FlushMessagesOnConnection(self, hConn: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_FlushMessagesOnConnection",
            _raw.integer(hConn, 32, False, "hConn"),
        )
        return _result

    def ReceiveMessagesOnConnection(
        self, hConn: int, ppOutMessages: object, nMaxMessages: int
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_ReceiveMessagesOnConnection",
            _raw.integer(hConn, 32, False, "hConn"),
            ppOutMessages,
            _raw.integer(nMaxMessages, 32, True, "nMaxMessages"),
        )
        return _result

    def GetConnectionInfo(self, hConn: int) -> tuple[bool, structs.SteamNetConnectionInfo_t]:
        _pInfo = structs.SteamNetConnectionInfo_t()
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetConnectionInfo",
            _raw.integer(hConn, 32, False, "hConn"),
            _pInfo,
        )
        return _result, _pInfo

    def GetConnectionRealTimeStatus(
        self, hConn: int, nLanes: int
    ) -> tuple[
        int,
        structs.SteamNetConnectionRealTimeStatus_t,
        list[structs.SteamNetConnectionRealTimeLaneStatus_t],
    ]:
        _nLanes = _raw.integer(nLanes, 32, True, "nLanes")
        _pStatus = structs.SteamNetConnectionRealTimeStatus_t()
        _pLanes = _raw.out_array(structs.SteamNetConnectionRealTimeLaneStatus_t, _nLanes)
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetConnectionRealTimeStatus",
            _raw.integer(hConn, 32, False, "hConn"),
            _pStatus,
            _nLanes,
            _pLanes,
        )
        return _result, _pStatus, _raw.items(_pLanes)

    def GetDetailedConnectionStatus(self, hConn: int, cbBuf: int) -> tuple[int, str]:
        _cbBuf = _raw.integer(cbBuf, 32, True, "cbBuf")
        _pszBuf = _raw.out_array(ctypes.c_char, _cbBuf)
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetDetailedConnectionStatus",
            _raw.integer(hConn, 32, False, "hConn"),
            _pszBuf,
            _cbBuf,
        )
        return _result, _raw.text(_pszBuf)

    def GetListenSocketAddress(self, hSocket: int) -> tuple[bool, structs.SteamNetworkingIPAddr]:
        _address = structs.SteamNetworkingIPAddr()
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetListenSocketAddress",
            _raw.integer(hSocket, 32, False, "hSocket"),
            _address,
        )
        return _result, _address

    def CreateSocketPair(
        self,
        bUseNetworkLoopback: bool,
        pPeerIdentity1: structs.SteamNetworkingIdentity | None,
        pPeerIdentity2: structs.SteamNetworkingIdentity | None,
    ) -> tuple[bool, int, int]:
        _pOutConnection1 = typedefs.HSteamNetConnection()
        _pOutConnection2 = typedefs.HSteamNetConnection()
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_CreateSocketPair",
            _pOutConnection1,
            _pOutConnection2,
            bUseNetworkLoopback,
            pPeerIdentity1,
            pPeerIdentity2,
        )
        return _result, _pOutConnection1.value, _pOutConnection2.value

    def ConfigureConnectionLanes(
        self, hConn: int, pLanePriorities: Sequence[int], pLaneWeights: Sequence[int]
    ) -> int:
        _pLanePriorities = _raw.array(
            ctypes.c_int, [_raw.integer(v, 32, True, "pLanePriorities") for v in pLanePriorities]
        )
        _pLaneWeights = _raw.array(
            typedefs.uint16, [_raw.integer(v, 16, False, "pLaneWeights") for v in pLaneWeights]
        )
        _nNumLanes = _raw.integer(
            _raw.length("nNumLanes", _pLanePriorities, _pLaneWeights), 32, True, "nNumLanes"
        )
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_ConfigureConnectionLanes",
            _raw.integer(hConn, 32, False, "hConn"),
            _nNumLanes,
            _pLanePriorities,
            _pLaneWeights,
        )
        return _result

    def GetIdentity(self) -> tuple[bool, structs.SteamNetworkingIdentity]:
        _pIdentity = structs.SteamNetworkingIdentity()
        _result = self._call("SteamAPI_ISteamNetworkingSockets_GetIdentity", _pIdentity)
        return _result, _pIdentity

    def InitAuthentication(self) -> int:
        _result = self._call("SteamAPI_ISteamNetworkingSockets_InitAuthentication")
        return _result

    def GetAuthenticationStatus(self) -> tuple[int, structs.SteamNetAuthenticationStatus_t]:
        _pDetails = structs.SteamNetAuthenticationStatus_t()
        _result = self._call("SteamAPI_ISteamNetworkingSockets_GetAuthenticationStatus", _pDetails)
        return _result, _pDetails

    def CreatePollGroup(self) -> int:
        _result = self._call("SteamAPI_ISteamNetworkingSockets_CreatePollGroup")
        return _result

    def DestroyPollGroup(self, hPollGroup: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_DestroyPollGroup",
            _raw.integer(hPollGroup, 32, False, "hPollGroup"),
        )
        return _result

    def SetConnectionPollGroup(self, hConn: int, hPollGroup: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_SetConnectionPollGroup",
            _raw.integer(hConn, 32, False, "hConn"),
            _raw.integer(hPollGroup, 32, False, "hPollGroup"),
        )
        return _result

    def ReceiveMessagesOnPollGroup(
        self, hPollGroup: int, ppOutMessages: object, nMaxMessages: int
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_ReceiveMessagesOnPollGroup",
            _raw.integer(hPollGroup, 32, False, "hPollGroup"),
            ppOutMessages,
            _raw.integer(nMaxMessages, 32, True, "nMaxMessages"),
        )
        return _result

    def ReceivedRelayAuthTicket(self, pvTicket: _raw.Bytes, pOutParsedTicket: object) -> bool:
        _pvTicket = _raw.buffer(pvTicket)
        _cbTicket = _raw.integer(_raw.length("cbTicket", _pvTicket), 32, True, "cbTicket")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_ReceivedRelayAuthTicket",
            _pvTicket,
            _cbTicket,
            pOutParsedTicket,
        )
        return _result

    def FindRelayAuthTicketForServer(
        self,
        identityGameServer: structs.SteamNetworkingIdentity,
        nRemoteVirtualPort: int,
        pOutParsedTicket: object,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_FindRelayAuthTicketForServer",
            identityGameServer,
            _raw.integer(nRemoteVirtualPort, 32, True, "nRemoteVirtualPort"),
            pOutParsedTicket,
        )
        return _result

    def ConnectToHostedDedicatedServer(
        self,
        identityTarget: structs.SteamNetworkingIdentity,
        nRemoteVirtualPort: int,
        pOptions: Sequence[structs.SteamNetworkingConfigValue_t],
    ) -> int:
        _pOptions = _raw.array(structs.SteamNetworkingConfigValue_t, pOptions)
        _nOptions = _raw.integer(_raw.length("nOptions", _pOptions), 32, True, "nOptions")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_ConnectToHostedDedicatedServer",
            identityTarget,
            _raw.integer(nRemoteVirtualPort, 32, True, "nRemoteVirtualPort"),
            _nOptions,
            _pOptions,
        )
        return _result

    def GetHostedDedicatedServerPort(self) -> int:
        _result = self._call("SteamAPI_ISteamNetworkingSockets_GetHostedDedicatedServerPort")
        return _result

    def GetHostedDedicatedServerPOPID(self) -> int:
        _result = self._call("SteamAPI_ISteamNetworkingSockets_GetHostedDedicatedServerPOPID")
        return _result

    def GetHostedDedicatedServerAddress(self) -> tuple[int, structs.SteamDatagramHostedAddress]:
        _pRouting = structs.SteamDatagramHostedAddress()
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetHostedDedicatedServerAddress", _pRouting
        )
        return _result, _pRouting

    def CreateHostedDedicatedServerListenSocket(
        self, nLocalVirtualPort: int, pOptions: Sequence[structs.SteamNetworkingConfigValue_t]
    ) -> int:
        _pOptions = _raw.array(structs.SteamNetworkingConfigValue_t, pOptions)
        _nOptions = _raw.integer(_raw.length("nOptions", _pOptions), 32, True, "nOptions")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_CreateHostedDedicatedServerListenSocket",
            _raw.integer(nLocalVirtualPort, 32, True, "nLocalVirtualPort"),
            _nOptions,
            _pOptions,
        )
        return _result

    def GetGameCoordinatorServerLogin(
        self, pcbSignedBlob: int
    ) -> tuple[int, structs.SteamDatagramGameCoordinatorServerLogin, int, bytes]:
        _pcbSignedBlob = ctypes.c_int(_raw.integer(pcbSignedBlob, 32, True, "pcbSignedBlob"))
        _pLoginInfo = structs.SteamDatagramGameCoordinatorServerLogin()
        _pBlob = _raw.out_array(ctypes.c_ubyte, _pcbSignedBlob.value)
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetGameCoordinatorServerLogin",
            _pLoginInfo,
            _pcbSignedBlob,
            _pBlob,
        )
        return _result, _pLoginInfo, _pcbSignedBlob.value, _raw.data(_pBlob, _pcbSignedBlob.value)

    def ConnectP2PCustomSignaling(
        self,
        pSignaling: object,
        pPeerIdentity: structs.SteamNetworkingIdentity | None,
        nRemoteVirtualPort: int,
        pOptions: Sequence[structs.SteamNetworkingConfigValue_t],
    ) -> int:
        _pOptions = _raw.array(structs.SteamNetworkingConfigValue_t, pOptions)
        _nOptions = _raw.integer(_raw.length("nOptions", _pOptions), 32, True, "nOptions")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_ConnectP2PCustomSignaling",
            pSignaling,
            pPeerIdentity,
            _raw.integer(nRemoteVirtualPort, 32, True, "nRemoteVirtualPort"),
            _nOptions,
            _pOptions,
        )
        return _result

    def ReceivedP2PCustomSignal(self, pMsg: _raw.Bytes, pContext: object) -> bool:
        _pMsg = _raw.buffer(pMsg)
        _cbMsg = _raw.integer(_raw.length("cbMsg", _pMsg), 32, True, "cbMsg")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_ReceivedP2PCustomSignal", _pMsg, _cbMsg, pContext
        )
        return _result

    def GetCertificateRequest(self, pcbBlob: int) -> tuple[bool, int, bytes, str]:
        _pcbBlob = ctypes.c_int(_raw.integer(pcbBlob, 32, True, "pcbBlob"))
        _pBlob = _raw.out_array(ctypes.c_ubyte, _pcbBlob.value)
        _errMsg = typedefs.SteamNetworkingErrMsg()
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetCertificateRequest", _pcbBlob, _pBlob, _errMsg
        )
        return (
            _result,
            _pcbBlob.value,
            _raw.data(_pBlob, _pcbBlob.value),
            _raw.decode(_errMsg.value),
        )

    def SetCertificate(self, pCertificate: _raw.Bytes) -> tuple[bool, str]:
        _pCertificate = _raw.buffer(pCertificate)
        _errMsg = typedefs.SteamNetworkingErrMsg()
        _cbCertificate = _raw.integer(
            _raw.length("cbCertificate", _pCertificate), 32, True, "cbCertificate"
        )
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_SetCertificate",
            _pCertificate,
            _cbCertificate,
            _errMsg,
        )
        return _result, _raw.decode(_errMsg.value)

    def ResetIdentity(self, pIdentity: structs.SteamNetworkingIdentity | None) -> None:
        self._call("SteamAPI_ISteamNetworkingSockets_ResetIdentity", pIdentity)

    def RunCallbacks(self) -> None:
        self._call("SteamAPI_ISteamNetworkingSockets_RunCallbacks")

    def BeginAsyncRequestFakeIP(self, nNumPorts: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_BeginAsyncRequestFakeIP",
            _raw.integer(nNumPorts, 32, True, "nNumPorts"),
        )
        return _result

    def GetFakeIP(self, idxFirstPort: int) -> structs.SteamNetworkingFakeIPResult_t:
        _pInfo = structs.SteamNetworkingFakeIPResult_t()
        self._call(
            "SteamAPI_ISteamNetworkingSockets_GetFakeIP",
            _raw.integer(idxFirstPort, 32, True, "idxFirstPort"),
            _pInfo,
        )
        return _pInfo

    def CreateListenSocketP2PFakeIP(
        self, idxFakePort: int, pOptions: Sequence[structs.SteamNetworkingConfigValue_t]
    ) -> int:
        _pOptions = _raw.array(structs.SteamNetworkingConfigValue_t, pOptions)
        _nOptions = _raw.integer(_raw.length("nOptions", _pOptions), 32, True, "nOptions")
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_CreateListenSocketP2PFakeIP",
            _raw.integer(idxFakePort, 32, True, "idxFakePort"),
            _nOptions,
            _pOptions,
        )
        return _result

    def GetRemoteFakeIPForConnection(self, hConn: int) -> tuple[int, structs.SteamNetworkingIPAddr]:
        _pOutAddr = structs.SteamNetworkingIPAddr()
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_GetRemoteFakeIPForConnection",
            _raw.integer(hConn, 32, False, "hConn"),
            _pOutAddr,
        )
        return _result, _pOutAddr

    def CreateFakeUDPPort(self, idxFakeServerPort: int) -> "ISteamNetworkingFakeUDPPort | None":
        _result = self._call(
            "SteamAPI_ISteamNetworkingSockets_CreateFakeUDPPort",
            _raw.integer(idxFakeServerPort, 32, True, "idxFakeServerPort"),
        )
        return self._object(ISteamNetworkingFakeUDPPort, _result)


class ISteamNetworkingUtils(_raw.Interface):
    __slots__ = ()

    def AllocateMessage(self, cbAllocateBuffer: int) -> structs.SteamNetworkingMessage_t | None:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_AllocateMessage",
            _raw.integer(cbAllocateBuffer, 32, True, "cbAllocateBuffer"),
        )
        return _raw.contents(_result)

    def InitRelayNetworkAccess(self) -> None:
        self._call("SteamAPI_ISteamNetworkingUtils_InitRelayNetworkAccess")

    def GetRelayNetworkStatus(self) -> tuple[int, structs.SteamRelayNetworkStatus_t]:
        _pDetails = structs.SteamRelayNetworkStatus_t()
        _result = self._call("SteamAPI_ISteamNetworkingUtils_GetRelayNetworkStatus", _pDetails)
        return _result, _pDetails

    def GetLocalPingLocation(self) -> tuple[float, structs.SteamNetworkPingLocation_t]:
        _result = structs.SteamNetworkPingLocation_t()
        _returned = self._call("SteamAPI_ISteamNetworkingUtils_GetLocalPingLocation", _result)
        return _returned, _result

    def EstimatePingTimeBetweenTwoLocations(
        self,
        location1: structs.SteamNetworkPingLocation_t,
        location2: structs.SteamNetworkPingLocation_t,
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_EstimatePingTimeBetweenTwoLocations",
            location1,
            location2,
        )
        return _result

    def EstimatePingTimeFromLocalHost(
        self, remoteLocation: structs.SteamNetworkPingLocation_t
    ) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_EstimatePingTimeFromLocalHost", remoteLocation
        )
        return _result

    def ConvertPingLocationToString(
        self, location: structs.SteamNetworkPingLocation_t, cchBufSize: int
    ) -> str:
        _cchBufSize = _raw.integer(cchBufSize, 32, True, "cchBufSize")
        _pszBuf = _raw.out_array(ctypes.c_char, _cchBufSize)
        self._call(
            "SteamAPI_ISteamNetworkingUtils_ConvertPingLocationToString",
            location,
            _pszBuf,
            _cchBufSize,
        )
        return _raw.text(_pszBuf)

    def ParsePingLocationString(
        self, pszString: str
    ) -> tuple[bool, structs.SteamNetworkPingLocation_t]:
        _result = structs.SteamNetworkPingLocation_t()
        _returned = self._call(
            "SteamAPI_ISteamNetworkingUtils_ParsePingLocationString",
            _raw.string(pszString, "pszString"),
            _result,
        )
        return _returned, _result

    def CheckPingDataUpToDate(self, flMaxAgeSeconds: float) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_CheckPingDataUpToDate", flMaxAgeSeconds
        )
        return _result

    def GetPingToDataCenter(self, popID: int) -> tuple[int, int]:
        _pViaRelayPoP = typedefs.SteamNetworkingPOPID()
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_GetPingToDataCenter",
            _raw.integer(popID, 32, False, "popID"),
            _pViaRelayPoP,
        )
        return _result, _pViaRelayPoP.value

    def GetDirectPingToPOP(self, popID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_GetDirectPingToPOP",
            _raw.integer(popID, 32, False, "popID"),
        )
        return _result

    def GetPOPCount(self) -> int:
        _result = self._call("SteamAPI_ISteamNetworkingUtils_GetPOPCount")
        return _result

    def GetPOPList(self, nListSz: int) -> tuple[int, list[int]]:
        _nListSz = _raw.integer(nListSz, 32, True, "nListSz")
        _list = _raw.out_array(typedefs.SteamNetworkingPOPID, _nListSz)
        _result = self._call("SteamAPI_ISteamNetworkingUtils_GetPOPList", _list, _nListSz)
        return _result, _raw.items(_list, _result)

    def GetLocalTimestamp(self) -> int:
        _result = self._call("SteamAPI_ISteamNetworkingUtils_GetLocalTimestamp")
        return _result

    def SetDebugOutputFunction(self, eDetailLevel: int, pfnFunc: object) -> None:
        self._call(
            "SteamAPI_ISteamNetworkingUtils_SetDebugOutputFunction",
            _raw.integer(eDetailLevel, 32, True, "eDetailLevel"),
            pfnFunc,
        )

    def IsFakeIPv4(self, nIPv4: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_IsFakeIPv4", _raw.integer(nIPv4, 32, False, "nIPv4")
        )
        return _result

    def GetIPv4FakeIPType(self, nIPv4: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_GetIPv4FakeIPType",
            _raw.integer(nIPv4, 32, False, "nIPv4"),
        )
        return _result

    def GetRealIdentityForFakeIP(
        self, fakeIP: structs.SteamNetworkingIPAddr
    ) -> tuple[int, structs.SteamNetworkingIdentity]:
        _pOutRealIdentity = structs.SteamNetworkingIdentity()
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_GetRealIdentityForFakeIP", fakeIP, _pOutRealIdentity
        )
        return _result, _pOutRealIdentity

    def SetGlobalConfigValueInt32(self, eValue: int, val: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalConfigValueInt32",
            _raw.integer(eValue, 32, True, "eValue"),
            _raw.integer(val, 32, True, "val"),
        )
        return _result

    def SetGlobalConfigValueFloat(self, eValue: int, val: float) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalConfigValueFloat",
            _raw.integer(eValue, 32, True, "eValue"),
            val,
        )
        return _result

    def SetGlobalConfigValueString(self, eValue: int, val: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalConfigValueString",
            _raw.integer(eValue, 32, True, "eValue"),
            _raw.string(val, "val"),
        )
        return _result

    def SetGlobalConfigValuePtr(self, eValue: int, val: object) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalConfigValuePtr",
            _raw.integer(eValue, 32, True, "eValue"),
            val,
        )
        return _result

    def SetConnectionConfigValueInt32(self, hConn: int, eValue: int, val: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetConnectionConfigValueInt32",
            _raw.integer(hConn, 32, False, "hConn"),
            _raw.integer(eValue, 32, True, "eValue"),
            _raw.integer(val, 32, True, "val"),
        )
        return _result

    def SetConnectionConfigValueFloat(self, hConn: int, eValue: int, val: float) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetConnectionConfigValueFloat",
            _raw.integer(hConn, 32, False, "hConn"),
            _raw.integer(eValue, 32, True, "eValue"),
            val,
        )
        return _result

    def SetConnectionConfigValueString(self, hConn: int, eValue: int, val: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetConnectionConfigValueString",
            _raw.integer(hConn, 32, False, "hConn"),
            _raw.integer(eValue, 32, True, "eValue"),
            _raw.string(val, "val"),
        )
        return _result

    def SetGlobalCallback_SteamNetConnectionStatusChanged(self, fnCallback: object) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalCallback_SteamNetConnectionStatusChanged",
            fnCallback,
        )
        return _result

    def SetGlobalCallback_SteamNetAuthenticationStatusChanged(self, fnCallback: object) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalCallback_SteamNetAuthenticationStatusChanged",
            fnCallback,
        )
        return _result

    def SetGlobalCallback_SteamRelayNetworkStatusChanged(self, fnCallback: object) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalCallback_SteamRelayNetworkStatusChanged",
            fnCallback,
        )
        return _result

    def SetGlobalCallback_FakeIPResult(self, fnCallback: object) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalCallback_FakeIPResult", fnCallback
        )
        return _result

    def SetGlobalCallback_MessagesSessionRequest(self, fnCallback: object) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalCallback_MessagesSessionRequest", fnCallback
        )
        return _result

    def SetGlobalCallback_MessagesSessionFailed(self, fnCallback: object) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetGlobalCallback_MessagesSessionFailed", fnCallback
        )
        return _result

    def SetConfigValue(
        self, eValue: int, eScopeType: int, scopeObj: int, eDataType: int, pArg: object
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetConfigValue",
            _raw.integer(eValue, 32, True, "eValue"),
            _raw.integer(eScopeType, 32, True, "eScopeType"),
            _raw.integer(scopeObj, 64, True, "scopeObj"),
            _raw.integer(eDataType, 32, True, "eDataType"),
            pArg,
        )
        return _result

    def SetConfigValueStruct(
        self, opt: structs.SteamNetworkingConfigValue_t, eScopeType: int, scopeObj: int
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SetConfigValueStruct",
            opt,
            _raw.integer(eScopeType, 32, True, "eScopeType"),
            _raw.integer(scopeObj, 64, True, "scopeObj"),
        )
        return _result

    def GetConfigValue(
        self, eValue: int, eScopeType: int, scopeObj: int, cbResult: int
    ) -> tuple[int, int, bytes, int]:
        _cbResult = ctypes.c_size_t(_raw.integer(cbResult, 64, False, "cbResult"))
        _pOutDataType = ctypes.c_int()
        _pResult = _raw.out_array(ctypes.c_ubyte, _cbResult.value)
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_GetConfigValue",
            _raw.integer(eValue, 32, True, "eValue"),
            _raw.integer(eScopeType, 32, True, "eScopeType"),
            _raw.integer(scopeObj, 64, True, "scopeObj"),
            _pOutDataType,
            _pResult,
            _cbResult,
        )
        return _result, _pOutDataType.value, _raw.data(_pResult, _cbResult.value), _cbResult.value

    def GetConfigValueInfo(self, eValue: int) -> tuple[str, int, int]:
        _pOutDataType = ctypes.c_int()
        _pOutScope = ctypes.c_int()
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_GetConfigValueInfo",
            _raw.integer(eValue, 32, True, "eValue"),
            _pOutDataType,
            _pOutScope,
        )
        return _raw.decode(_result), _pOutDataType.value, _pOutScope.value

    def IterateGenericEditableConfigValues(self, eCurrent: int, bEnumerateDevVars: bool) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_IterateGenericEditableConfigValues",
            _raw.integer(eCurrent, 32, True, "eCurrent"),
            bEnumerateDevVars,
        )
        return _result

    def SteamNetworkingIPAddr_ToString(
        self, addr: structs.SteamNetworkingIPAddr, cbBuf: int, bWithPort: bool
    ) -> str:
        _cbBuf = _raw.integer(cbBuf, 32, False, "cbBuf")
        _buf = _raw.out_array(ctypes.c_char, _cbBuf)
        self._call(
            "SteamAPI_ISteamNetworkingUtils_SteamNetworkingIPAddr_ToString",
            addr,
            _buf,
            _cbBuf,
            bWithPort,
        )
        return _raw.text(_buf)

    def SteamNetworkingIPAddr_ParseString(
        self, pszStr: str
    ) -> tuple[bool, structs.SteamNetworkingIPAddr]:
        _pAddr = structs.SteamNetworkingIPAddr()
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SteamNetworkingIPAddr_ParseString",
            _pAddr,
            _raw.string(pszStr, "pszStr"),
        )
        return _result, _pAddr

    def SteamNetworkingIPAddr_GetFakeIPType(self, addr: structs.SteamNetworkingIPAddr) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SteamNetworkingIPAddr_GetFakeIPType", addr
        )
        return _result

    def SteamNetworkingIdentity_ToString(
        self, identity: structs.SteamNetworkingIdentity, cbBuf: int
    ) -> str:
        _cbBuf = _raw.integer(cbBuf, 32, False, "cbBuf")
        _buf = _raw.out_array(ctypes.c_char, _cbBuf)
        self._call(
            "SteamAPI_ISteamNetworkingUtils_SteamNetworkingIdentity_ToString",
            identity,
            _buf,
            _cbBuf,
        )
        return _raw.text(_buf)

    def SteamNetworkingIdentity_ParseString(
        self, pszStr: str
    ) -> tuple[bool, structs.SteamNetworkingIdentity]:
        _pIdentity = structs.SteamNetworkingIdentity()
        _result = self._call(
            "SteamAPI_ISteamNetworkingUtils_SteamNetworkingIdentity_ParseString",
            _pIdentity,
            _raw.string(pszStr, "pszStr"),
        )
        return _result, _pIdentity


class ISteamGameServer(_raw.Interface):
    __slots__ = ()

    def SetProduct(self, pszProduct: str) -> None:
        self._call("SteamAPI_ISteamGameServer_SetProduct", _raw.string(pszProduct, "pszProduct"))

    def SetGameDescription(self, pszGameDescription: str) -> None:
        self._call(
            "SteamAPI_ISteamGameServer_SetGameDescription",
            _raw.string(pszGameDescription, "pszGameDescription"),
        )

    def SetModDir(self, pszModDir: str) -> None:
        self._call("SteamAPI_ISteamGameServer_SetModDir", _raw.string(pszModDir, "pszModDir"))

    def SetDedicatedServer(self, bDedicated: bool) -> None:
        self._call("SteamAPI_ISteamGameServer_SetDedicatedServer", bDedicated)

    def LogOn(self, pszToken: str) -> None:
        self._call("SteamAPI_ISteamGameServer_LogOn", _raw.string(pszToken, "pszToken"))

    def LogOnAnonymous(self) -> None:
        self._call("SteamAPI_ISteamGameServer_LogOnAnonymous")

    def LogOff(self) -> None:
        self._call("SteamAPI_ISteamGameServer_LogOff")

    def BLoggedOn(self) -> bool:
        _result = self._call("SteamAPI_ISteamGameServer_BLoggedOn")
        return _result

    def BSecure(self) -> bool:
        _result = self._call("SteamAPI_ISteamGameServer_BSecure")
        return _result

    def GetSteamID(self) -> SteamID:
        _result = self._call("SteamAPI_ISteamGameServer_GetSteamID")
        return SteamID(_result)

    def WasRestartRequested(self) -> bool:
        _result = self._call("SteamAPI_ISteamGameServer_WasRestartRequested")
        return _result

    def SetMaxPlayerCount(self, cPlayersMax: int) -> None:
        self._call(
            "SteamAPI_ISteamGameServer_SetMaxPlayerCount",
            _raw.integer(cPlayersMax, 32, True, "cPlayersMax"),
        )

    def SetBotPlayerCount(self, cBotplayers: int) -> None:
        self._call(
            "SteamAPI_ISteamGameServer_SetBotPlayerCount",
            _raw.integer(cBotplayers, 32, True, "cBotplayers"),
        )

    def SetServerName(self, pszServerName: str) -> None:
        self._call(
            "SteamAPI_ISteamGameServer_SetServerName", _raw.string(pszServerName, "pszServerName")
        )

    def SetMapName(self, pszMapName: str) -> None:
        self._call("SteamAPI_ISteamGameServer_SetMapName", _raw.string(pszMapName, "pszMapName"))

    def SetPasswordProtected(self, bPasswordProtected: bool) -> None:
        self._call("SteamAPI_ISteamGameServer_SetPasswordProtected", bPasswordProtected)

    def SetSpectatorPort(self, unSpectatorPort: int) -> None:
        self._call(
            "SteamAPI_ISteamGameServer_SetSpectatorPort",
            _raw.integer(unSpectatorPort, 16, False, "unSpectatorPort"),
        )

    def SetSpectatorServerName(self, pszSpectatorServerName: str) -> None:
        self._call(
            "SteamAPI_ISteamGameServer_SetSpectatorServerName",
            _raw.string(pszSpectatorServerName, "pszSpectatorServerName"),
        )

    def ClearAllKeyValues(self) -> None:
        self._call("SteamAPI_ISteamGameServer_ClearAllKeyValues")

    def SetKeyValue(self, pKey: str, pValue: str) -> None:
        self._call(
            "SteamAPI_ISteamGameServer_SetKeyValue",
            _raw.string(pKey, "pKey"),
            _raw.string(pValue, "pValue"),
        )

    def SetGameTags(self, pchGameTags: str) -> None:
        self._call("SteamAPI_ISteamGameServer_SetGameTags", _raw.string(pchGameTags, "pchGameTags"))

    def SetGameData(self, pchGameData: str) -> None:
        self._call("SteamAPI_ISteamGameServer_SetGameData", _raw.string(pchGameData, "pchGameData"))

    def SetRegion(self, pszRegion: str) -> None:
        self._call("SteamAPI_ISteamGameServer_SetRegion", _raw.string(pszRegion, "pszRegion"))

    def SetAdvertiseServerActive(self, bActive: bool) -> None:
        self._call("SteamAPI_ISteamGameServer_SetAdvertiseServerActive", bActive)

    def GetAuthSessionTicket(
        self, cbMaxTicket: int, pSnid: structs.SteamNetworkingIdentity | None
    ) -> tuple[int, bytes, int]:
        _cbMaxTicket = _raw.integer(cbMaxTicket, 32, True, "cbMaxTicket")
        _pTicket = _raw.out_array(ctypes.c_ubyte, _cbMaxTicket)
        _pcbTicket = typedefs.uint32()
        _result = self._call(
            "SteamAPI_ISteamGameServer_GetAuthSessionTicket",
            _pTicket,
            _cbMaxTicket,
            _pcbTicket,
            pSnid,
        )
        return _result, _raw.data(_pTicket, _pcbTicket.value), _pcbTicket.value

    def BeginAuthSession(self, pAuthTicket: _raw.Bytes, steamID: SteamID | int) -> int:
        _pAuthTicket = _raw.buffer(pAuthTicket)
        _cbAuthTicket = _raw.integer(
            _raw.length("cbAuthTicket", _pAuthTicket), 32, True, "cbAuthTicket"
        )
        _result = self._call(
            "SteamAPI_ISteamGameServer_BeginAuthSession",
            _pAuthTicket,
            _cbAuthTicket,
            _raw.steam_id(steamID, "steamID"),
        )
        return _result

    def EndAuthSession(self, steamID: SteamID | int) -> None:
        self._call("SteamAPI_ISteamGameServer_EndAuthSession", _raw.steam_id(steamID, "steamID"))

    def CancelAuthTicket(self, hAuthTicket: int) -> None:
        self._call(
            "SteamAPI_ISteamGameServer_CancelAuthTicket",
            _raw.integer(hAuthTicket, 32, False, "hAuthTicket"),
        )

    def UserHasLicenseForApp(self, steamID: SteamID | int, appID: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamGameServer_UserHasLicenseForApp",
            _raw.steam_id(steamID, "steamID"),
            _raw.integer(appID, 32, False, "appID"),
        )
        return _result

    def RequestUserGroupStatus(
        self, steamIDUser: SteamID | int, steamIDGroup: SteamID | int
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamGameServer_RequestUserGroupStatus",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.steam_id(steamIDGroup, "steamIDGroup"),
        )
        return _result

    def GetGameplayStats(self) -> None:
        self._call("SteamAPI_ISteamGameServer_GetGameplayStats")

    def GetServerReputation(self) -> CallResult[structs.GSReputation_t]:
        return self._call_async(
            "SteamAPI_ISteamGameServer_GetServerReputation", structs.GSReputation_t
        )

    def GetPublicIP(self) -> structs.SteamIPAddress_t:
        _result = self._call("SteamAPI_ISteamGameServer_GetPublicIP")
        return _result

    def HandleIncomingPacket(self, pData: _raw.Bytes, srcIP: int, srcPort: int) -> bool:
        _pData = _raw.buffer(pData)
        _cbData = _raw.integer(_raw.length("cbData", _pData), 32, True, "cbData")
        _result = self._call(
            "SteamAPI_ISteamGameServer_HandleIncomingPacket",
            _pData,
            _cbData,
            _raw.integer(srcIP, 32, False, "srcIP"),
            _raw.integer(srcPort, 16, False, "srcPort"),
        )
        return _result

    def GetNextOutgoingPacket(self, cbMaxOut: int) -> tuple[int, bytes, int, int]:
        _cbMaxOut = _raw.integer(cbMaxOut, 32, True, "cbMaxOut")
        _pOut = _raw.out_array(ctypes.c_ubyte, _cbMaxOut)
        _pNetAdr = typedefs.uint32()
        _pPort = typedefs.uint16()
        _result = self._call(
            "SteamAPI_ISteamGameServer_GetNextOutgoingPacket", _pOut, _cbMaxOut, _pNetAdr, _pPort
        )
        return _result, _raw.data(_pOut, _result), _pNetAdr.value, _pPort.value

    def AssociateWithClan(
        self, steamIDClan: SteamID | int
    ) -> CallResult[structs.AssociateWithClanResult_t]:
        return self._call_async(
            "SteamAPI_ISteamGameServer_AssociateWithClan",
            structs.AssociateWithClanResult_t,
            _raw.steam_id(steamIDClan, "steamIDClan"),
        )

    def ComputeNewPlayerCompatibility(
        self, steamIDNewPlayer: SteamID | int
    ) -> CallResult[structs.ComputeNewPlayerCompatibilityResult_t]:
        return self._call_async(
            "SteamAPI_ISteamGameServer_ComputeNewPlayerCompatibility",
            structs.ComputeNewPlayerCompatibilityResult_t,
            _raw.steam_id(steamIDNewPlayer, "steamIDNewPlayer"),
        )

    def SendUserConnectAndAuthenticate_DEPRECATED(
        self, unIPClient: int, pvAuthBlob: _raw.Bytes
    ) -> tuple[bool, SteamID]:
        _pvAuthBlob = _raw.buffer(pvAuthBlob)
        _pSteamIDUser = structs.CSteamID()
        _cubAuthBlobSize = _raw.integer(
            _raw.length("cubAuthBlobSize", _pvAuthBlob), 32, False, "cubAuthBlobSize"
        )
        _result = self._call(
            "SteamAPI_ISteamGameServer_SendUserConnectAndAuthenticate_DEPRECATED",
            _raw.integer(unIPClient, 32, False, "unIPClient"),
            _pvAuthBlob,
            _cubAuthBlobSize,
            _pSteamIDUser,
        )
        return _result, SteamID(_pSteamIDUser.m_steamid)

    def CreateUnauthenticatedUserConnection(self) -> SteamID:
        _result = self._call("SteamAPI_ISteamGameServer_CreateUnauthenticatedUserConnection")
        return SteamID(_result)

    def SendUserDisconnect_DEPRECATED(self, steamIDUser: SteamID | int) -> None:
        self._call(
            "SteamAPI_ISteamGameServer_SendUserDisconnect_DEPRECATED",
            _raw.steam_id(steamIDUser, "steamIDUser"),
        )

    def BUpdateUserData(self, steamIDUser: SteamID | int, pchPlayerName: str, uScore: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamGameServer_BUpdateUserData",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchPlayerName, "pchPlayerName"),
            _raw.integer(uScore, 32, False, "uScore"),
        )
        return _result


class ISteamGameServerStats(_raw.Interface):
    __slots__ = ()

    def RequestUserStats(self, steamIDUser: SteamID | int) -> CallResult[structs.GSStatsReceived_t]:
        return self._call_async(
            "SteamAPI_ISteamGameServerStats_RequestUserStats",
            structs.GSStatsReceived_t,
            _raw.steam_id(steamIDUser, "steamIDUser"),
        )

    def GetUserStatInt32(self, steamIDUser: SteamID | int, pchName: str) -> tuple[bool, int]:
        _pData = typedefs.int32()
        _result = self._call(
            "SteamAPI_ISteamGameServerStats_GetUserStatInt32",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            _pData,
        )
        return _result, _pData.value

    def GetUserStatFloat(self, steamIDUser: SteamID | int, pchName: str) -> tuple[bool, float]:
        _pData = ctypes.c_float()
        _result = self._call(
            "SteamAPI_ISteamGameServerStats_GetUserStatFloat",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            _pData,
        )
        return _result, _pData.value

    def GetUserAchievement(self, steamIDUser: SteamID | int, pchName: str) -> tuple[bool, bool]:
        _pbAchieved = ctypes.c_bool()
        _result = self._call(
            "SteamAPI_ISteamGameServerStats_GetUserAchievement",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            _pbAchieved,
        )
        return _result, _pbAchieved.value

    def SetUserStatInt32(self, steamIDUser: SteamID | int, pchName: str, nData: int) -> bool:
        _result = self._call(
            "SteamAPI_ISteamGameServerStats_SetUserStatInt32",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            _raw.integer(nData, 32, True, "nData"),
        )
        return _result

    def SetUserStatFloat(self, steamIDUser: SteamID | int, pchName: str, fData: float) -> bool:
        _result = self._call(
            "SteamAPI_ISteamGameServerStats_SetUserStatFloat",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            fData,
        )
        return _result

    def UpdateUserAvgRateStat(
        self,
        steamIDUser: SteamID | int,
        pchName: str,
        flCountThisSession: float,
        dSessionLength: float,
    ) -> bool:
        _result = self._call(
            "SteamAPI_ISteamGameServerStats_UpdateUserAvgRateStat",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
            flCountThisSession,
            dSessionLength,
        )
        return _result

    def SetUserAchievement(self, steamIDUser: SteamID | int, pchName: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamGameServerStats_SetUserAchievement",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
        )
        return _result

    def ClearUserAchievement(self, steamIDUser: SteamID | int, pchName: str) -> bool:
        _result = self._call(
            "SteamAPI_ISteamGameServerStats_ClearUserAchievement",
            _raw.steam_id(steamIDUser, "steamIDUser"),
            _raw.string(pchName, "pchName"),
        )
        return _result

    def StoreUserStats(self, steamIDUser: SteamID | int) -> CallResult[structs.GSStatsStored_t]:
        return self._call_async(
            "SteamAPI_ISteamGameServerStats_StoreUserStats",
            structs.GSStatsStored_t,
            _raw.steam_id(steamIDUser, "steamIDUser"),
        )


class ISteamNetworkingFakeUDPPort(_raw.Interface):
    __slots__ = ()

    def DestroyFakeUDPPort(self) -> None:
        self._call("SteamAPI_ISteamNetworkingFakeUDPPort_DestroyFakeUDPPort")

    def SendMessageToFakeIP(
        self, remoteAddress: structs.SteamNetworkingIPAddr, pData: _raw.Bytes, nSendFlags: int
    ) -> int:
        _pData = _raw.buffer(pData)
        _cbData = _raw.integer(_raw.length("cbData", _pData), 32, False, "cbData")
        _result = self._call(
            "SteamAPI_ISteamNetworkingFakeUDPPort_SendMessageToFakeIP",
            remoteAddress,
            _pData,
            _cbData,
            _raw.integer(nSendFlags, 32, True, "nSendFlags"),
        )
        return _result

    def ReceiveMessages(self, ppOutMessages: object, nMaxMessages: int) -> int:
        _result = self._call(
            "SteamAPI_ISteamNetworkingFakeUDPPort_ReceiveMessages",
            ppOutMessages,
            _raw.integer(nMaxMessages, 32, True, "nMaxMessages"),
        )
        return _result

    def ScheduleCleanup(self, remoteAddress: structs.SteamNetworkingIPAddr) -> None:
        self._call("SteamAPI_ISteamNetworkingFakeUDPPort_ScheduleCleanup", remoteAddress)


class SteamIPAddress_tMethods(_raw.Functions):
    __slots__ = ()

    def IsSet(self, this: structs.SteamIPAddress_t) -> bool:
        _result = self._call("SteamAPI_SteamIPAddress_t_IsSet", this)
        return _result


class MatchMakingKeyValuePair_tMethods(_raw.Functions):
    __slots__ = ()

    def Construct(self, this: structs.MatchMakingKeyValuePair_t) -> None:
        self._call("SteamAPI_MatchMakingKeyValuePair_t_Construct", this)


class servernetadr_tMethods(_raw.Functions):
    __slots__ = ()

    def Construct(self, this: structs.servernetadr_t) -> None:
        self._call("SteamAPI_servernetadr_t_Construct", this)

    def Init(
        self, this: structs.servernetadr_t, ip: int, usQueryPort: int, usConnectionPort: int
    ) -> None:
        self._call(
            "SteamAPI_servernetadr_t_Init",
            this,
            _raw.integer(ip, 32, False, "ip"),
            _raw.integer(usQueryPort, 16, False, "usQueryPort"),
            _raw.integer(usConnectionPort, 16, False, "usConnectionPort"),
        )

    def GetQueryPort(self, this: structs.servernetadr_t) -> int:
        _result = self._call("SteamAPI_servernetadr_t_GetQueryPort", this)
        return _result

    def SetQueryPort(self, this: structs.servernetadr_t, usPort: int) -> None:
        self._call(
            "SteamAPI_servernetadr_t_SetQueryPort", this, _raw.integer(usPort, 16, False, "usPort")
        )

    def GetConnectionPort(self, this: structs.servernetadr_t) -> int:
        _result = self._call("SteamAPI_servernetadr_t_GetConnectionPort", this)
        return _result

    def SetConnectionPort(self, this: structs.servernetadr_t, usPort: int) -> None:
        self._call(
            "SteamAPI_servernetadr_t_SetConnectionPort",
            this,
            _raw.integer(usPort, 16, False, "usPort"),
        )

    def GetIP(self, this: structs.servernetadr_t) -> int:
        _result = self._call("SteamAPI_servernetadr_t_GetIP", this)
        return _result

    def SetIP(self, this: structs.servernetadr_t, unIP: int) -> None:
        self._call("SteamAPI_servernetadr_t_SetIP", this, _raw.integer(unIP, 32, False, "unIP"))

    def GetConnectionAddressString(self, this: structs.servernetadr_t) -> str:
        _result = self._call("SteamAPI_servernetadr_t_GetConnectionAddressString", this)
        return _raw.decode(_result)

    def GetQueryAddressString(self, this: structs.servernetadr_t) -> str:
        _result = self._call("SteamAPI_servernetadr_t_GetQueryAddressString", this)
        return _raw.decode(_result)

    def IsLessThan(self, this: structs.servernetadr_t, netadr: structs.servernetadr_t) -> bool:
        _result = self._call("SteamAPI_servernetadr_t_IsLessThan", this, netadr)
        return _result

    def Assign(self, this: structs.servernetadr_t, that: structs.servernetadr_t) -> None:
        self._call("SteamAPI_servernetadr_t_Assign", this, that)

    def IsEqualTo(self, this: structs.servernetadr_t, rhs: structs.servernetadr_t) -> bool:
        _result = self._call("SteamAPI_servernetadr_t_IsEqualTo", this, rhs)
        return _result


class gameserveritem_tMethods(_raw.Functions):
    __slots__ = ()

    def Construct(self, this: structs.gameserveritem_t) -> None:
        self._call("SteamAPI_gameserveritem_t_Construct", this)

    def GetName(self, this: structs.gameserveritem_t) -> str:
        _result = self._call("SteamAPI_gameserveritem_t_GetName", this)
        return _raw.decode(_result)

    def SetName(self, this: structs.gameserveritem_t, pName: str) -> None:
        self._call("SteamAPI_gameserveritem_t_SetName", this, _raw.string(pName, "pName"))

    def IsEqualTo(self, this: structs.gameserveritem_t, rhs: structs.gameserveritem_t) -> bool:
        _result = self._call("SteamAPI_gameserveritem_t_IsEqualTo", this, rhs)
        return _result


class SteamNetworkingIPAddrMethods(_raw.Functions):
    __slots__ = ()

    def Clear(self, this: structs.SteamNetworkingIPAddr) -> None:
        self._call("SteamAPI_SteamNetworkingIPAddr_Clear", this)

    def IsIPv6AllZeros(self, this: structs.SteamNetworkingIPAddr) -> bool:
        _result = self._call("SteamAPI_SteamNetworkingIPAddr_IsIPv6AllZeros", this)
        return _result

    def SetIPv6(self, this: structs.SteamNetworkingIPAddr, ipv6: object, nPort: int) -> None:
        self._call(
            "SteamAPI_SteamNetworkingIPAddr_SetIPv6",
            this,
            ipv6,
            _raw.integer(nPort, 16, False, "nPort"),
        )

    def SetIPv4(self, this: structs.SteamNetworkingIPAddr, nIP: int, nPort: int) -> None:
        self._call(
            "SteamAPI_SteamNetworkingIPAddr_SetIPv4",
            this,
            _raw.integer(nIP, 32, False, "nIP"),
            _raw.integer(nPort, 16, False, "nPort"),
        )

    def IsIPv4(self, this: structs.SteamNetworkingIPAddr) -> bool:
        _result = self._call("SteamAPI_SteamNetworkingIPAddr_IsIPv4", this)
        return _result

    def GetIPv4(self, this: structs.SteamNetworkingIPAddr) -> int:
        _result = self._call("SteamAPI_SteamNetworkingIPAddr_GetIPv4", this)
        return _result

    def SetIPv6LocalHost(self, this: structs.SteamNetworkingIPAddr, nPort: int) -> None:
        self._call(
            "SteamAPI_SteamNetworkingIPAddr_SetIPv6LocalHost",
            this,
            _raw.integer(nPort, 16, False, "nPort"),
        )

    def IsLocalHost(self, this: structs.SteamNetworkingIPAddr) -> bool:
        _result = self._call("SteamAPI_SteamNetworkingIPAddr_IsLocalHost", this)
        return _result

    def ToString(self, this: structs.SteamNetworkingIPAddr, cbBuf: int, bWithPort: bool) -> str:
        _cbBuf = _raw.integer(cbBuf, 32, False, "cbBuf")
        _buf = _raw.out_array(ctypes.c_char, _cbBuf)
        self._call("SteamAPI_SteamNetworkingIPAddr_ToString", this, _buf, _cbBuf, bWithPort)
        return _raw.text(_buf)

    def ParseString(self, this: structs.SteamNetworkingIPAddr, pszStr: str) -> bool:
        _result = self._call(
            "SteamAPI_SteamNetworkingIPAddr_ParseString", this, _raw.string(pszStr, "pszStr")
        )
        return _result

    def IsEqualTo(
        self, this: structs.SteamNetworkingIPAddr, x: structs.SteamNetworkingIPAddr
    ) -> bool:
        _result = self._call("SteamAPI_SteamNetworkingIPAddr_IsEqualTo", this, x)
        return _result

    def GetFakeIPType(self, this: structs.SteamNetworkingIPAddr) -> int:
        _result = self._call("SteamAPI_SteamNetworkingIPAddr_GetFakeIPType", this)
        return _result

    def IsFakeIP(self, this: structs.SteamNetworkingIPAddr) -> bool:
        _result = self._call("SteamAPI_SteamNetworkingIPAddr_IsFakeIP", this)
        return _result


class SteamNetworkingIdentityMethods(_raw.Functions):
    __slots__ = ()

    def Clear(self, this: structs.SteamNetworkingIdentity) -> None:
        self._call("SteamAPI_SteamNetworkingIdentity_Clear", this)

    def IsInvalid(self, this: structs.SteamNetworkingIdentity) -> bool:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_IsInvalid", this)
        return _result

    def SetSteamID(self, this: structs.SteamNetworkingIdentity, steamID: SteamID | int) -> None:
        self._call(
            "SteamAPI_SteamNetworkingIdentity_SetSteamID", this, _raw.steam_id(steamID, "steamID")
        )

    def GetSteamID(self, this: structs.SteamNetworkingIdentity) -> SteamID:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_GetSteamID", this)
        return SteamID(_result)

    def SetSteamID64(self, this: structs.SteamNetworkingIdentity, steamID: int) -> None:
        self._call(
            "SteamAPI_SteamNetworkingIdentity_SetSteamID64",
            this,
            _raw.integer(steamID, 64, False, "steamID"),
        )

    def GetSteamID64(self, this: structs.SteamNetworkingIdentity) -> int:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_GetSteamID64", this)
        return _result

    def SetXboxPairwiseID(self, this: structs.SteamNetworkingIdentity, pszString: str) -> bool:
        _result = self._call(
            "SteamAPI_SteamNetworkingIdentity_SetXboxPairwiseID",
            this,
            _raw.string(pszString, "pszString"),
        )
        return _result

    def GetXboxPairwiseID(self, this: structs.SteamNetworkingIdentity) -> str:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_GetXboxPairwiseID", this)
        return _raw.decode(_result)

    def SetPSNID(self, this: structs.SteamNetworkingIdentity, id: int) -> None:
        self._call(
            "SteamAPI_SteamNetworkingIdentity_SetPSNID", this, _raw.integer(id, 64, False, "id")
        )

    def GetPSNID(self, this: structs.SteamNetworkingIdentity) -> int:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_GetPSNID", this)
        return _result

    def SetIPAddr(
        self, this: structs.SteamNetworkingIdentity, addr: structs.SteamNetworkingIPAddr
    ) -> None:
        self._call("SteamAPI_SteamNetworkingIdentity_SetIPAddr", this, addr)

    def GetIPAddr(
        self, this: structs.SteamNetworkingIdentity
    ) -> structs.SteamNetworkingIPAddr | None:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_GetIPAddr", this)
        return _raw.contents(_result)

    def SetIPv4Addr(self, this: structs.SteamNetworkingIdentity, nIPv4: int, nPort: int) -> None:
        self._call(
            "SteamAPI_SteamNetworkingIdentity_SetIPv4Addr",
            this,
            _raw.integer(nIPv4, 32, False, "nIPv4"),
            _raw.integer(nPort, 16, False, "nPort"),
        )

    def GetIPv4(self, this: structs.SteamNetworkingIdentity) -> int:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_GetIPv4", this)
        return _result

    def GetFakeIPType(self, this: structs.SteamNetworkingIdentity) -> int:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_GetFakeIPType", this)
        return _result

    def IsFakeIP(self, this: structs.SteamNetworkingIdentity) -> bool:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_IsFakeIP", this)
        return _result

    def SetLocalHost(self, this: structs.SteamNetworkingIdentity) -> None:
        self._call("SteamAPI_SteamNetworkingIdentity_SetLocalHost", this)

    def IsLocalHost(self, this: structs.SteamNetworkingIdentity) -> bool:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_IsLocalHost", this)
        return _result

    def SetGenericString(self, this: structs.SteamNetworkingIdentity, pszString: str) -> bool:
        _result = self._call(
            "SteamAPI_SteamNetworkingIdentity_SetGenericString",
            this,
            _raw.string(pszString, "pszString"),
        )
        return _result

    def GetGenericString(self, this: structs.SteamNetworkingIdentity) -> str:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_GetGenericString", this)
        return _raw.decode(_result)

    def SetGenericBytes(self, this: structs.SteamNetworkingIdentity, data: _raw.Bytes) -> bool:
        _data = _raw.buffer(data)
        _cbLen = _raw.integer(_raw.length("cbLen", _data), 32, False, "cbLen")
        _result = self._call(
            "SteamAPI_SteamNetworkingIdentity_SetGenericBytes", this, _data, _cbLen
        )
        return _result

    def GetGenericBytes(self, this: structs.SteamNetworkingIdentity) -> tuple[int | None, int]:
        _cbLen = ctypes.c_int()
        _result = self._call("SteamAPI_SteamNetworkingIdentity_GetGenericBytes", this, _cbLen)
        return _raw.address(_result), _cbLen.value

    def IsEqualTo(
        self, this: structs.SteamNetworkingIdentity, x: structs.SteamNetworkingIdentity
    ) -> bool:
        _result = self._call("SteamAPI_SteamNetworkingIdentity_IsEqualTo", this, x)
        return _result

    def ToString(self, this: structs.SteamNetworkingIdentity, cbBuf: int) -> str:
        _cbBuf = _raw.integer(cbBuf, 32, False, "cbBuf")
        _buf = _raw.out_array(ctypes.c_char, _cbBuf)
        self._call("SteamAPI_SteamNetworkingIdentity_ToString", this, _buf, _cbBuf)
        return _raw.text(_buf)

    def ParseString(self, this: structs.SteamNetworkingIdentity, pszStr: str) -> bool:
        _result = self._call(
            "SteamAPI_SteamNetworkingIdentity_ParseString", this, _raw.string(pszStr, "pszStr")
        )
        return _result


class SteamNetworkingMessage_tMethods(_raw.Functions):
    __slots__ = ()

    def Release(self, this: structs.SteamNetworkingMessage_t) -> None:
        self._call("SteamAPI_SteamNetworkingMessage_t_Release", this)


class SteamNetworkingConfigValue_tMethods(_raw.Functions):
    __slots__ = ()

    def SetInt32(self, this: structs.SteamNetworkingConfigValue_t, eVal: int, data: int) -> None:
        self._call(
            "SteamAPI_SteamNetworkingConfigValue_t_SetInt32",
            this,
            _raw.integer(eVal, 32, True, "eVal"),
            _raw.integer(data, 32, True, "data"),
        )

    def SetInt64(self, this: structs.SteamNetworkingConfigValue_t, eVal: int, data: int) -> None:
        self._call(
            "SteamAPI_SteamNetworkingConfigValue_t_SetInt64",
            this,
            _raw.integer(eVal, 32, True, "eVal"),
            _raw.integer(data, 64, True, "data"),
        )

    def SetFloat(self, this: structs.SteamNetworkingConfigValue_t, eVal: int, data: float) -> None:
        self._call(
            "SteamAPI_SteamNetworkingConfigValue_t_SetFloat",
            this,
            _raw.integer(eVal, 32, True, "eVal"),
            data,
        )

    def SetPtr(self, this: structs.SteamNetworkingConfigValue_t, eVal: int, data: object) -> None:
        self._call(
            "SteamAPI_SteamNetworkingConfigValue_t_SetPtr",
            this,
            _raw.integer(eVal, 32, True, "eVal"),
            data,
        )

    def SetString(
        self, this: structs.SteamNetworkingConfigValue_t, eVal: int, data: object
    ) -> None:
        self._call(
            "SteamAPI_SteamNetworkingConfigValue_t_SetString",
            this,
            _raw.integer(eVal, 32, True, "eVal"),
            data,
        )


class SteamDatagramHostedAddressMethods(_raw.Functions):
    __slots__ = ()

    def Clear(self, this: structs.SteamDatagramHostedAddress) -> None:
        self._call("SteamAPI_SteamDatagramHostedAddress_Clear", this)

    def GetPopID(self, this: structs.SteamDatagramHostedAddress) -> int:
        _result = self._call("SteamAPI_SteamDatagramHostedAddress_GetPopID", this)
        return _result

    def SetDevAddress(
        self, this: structs.SteamDatagramHostedAddress, nIP: int, nPort: int, popid: int
    ) -> None:
        self._call(
            "SteamAPI_SteamDatagramHostedAddress_SetDevAddress",
            this,
            _raw.integer(nIP, 32, False, "nIP"),
            _raw.integer(nPort, 16, False, "nPort"),
            _raw.integer(popid, 32, False, "popid"),
        )


# The interfaces a user session reaches through their accessors, and the methods of
# structs by the struct's name.
class UserInterfaces(_raw.Interfaces):
    __slots__ = ()

    ISteamUser = _raw.Accessor(ISteamUser, "SteamAPI_SteamUser_v023")
    ISteamFriends = _raw.Accessor(ISteamFriends, "SteamAPI_SteamFriends_v018")
    ISteamUtils = _raw.Accessor(ISteamUtils, "SteamAPI_SteamUtils_v011")
    ISteamMatchmaking = _raw.Accessor(ISteamMatchmaking, "SteamAPI_SteamMatchmaking_v009")
    ISteamMatchmakingServers = _raw.Accessor(
        ISteamMatchmakingServers, "SteamAPI_SteamMatchmakingServers_v003"
    )
    ISteamParties = _raw.Accessor(ISteamParties, "SteamAPI_SteamParties_v002")
    ISteamRemoteStorage = _raw.Accessor(ISteamRemoteStorage, "SteamAPI_SteamRemoteStorage_v016")
    ISteamUserStats = _raw.Accessor(ISteamUserStats, "SteamAPI_SteamUserStats_v013")
    ISteamApps = _raw.Accessor(ISteamApps, "SteamAPI_SteamApps_v009")
    ISteamNetworking = _raw.Accessor(ISteamNetworking, "SteamAPI_SteamNetworking_v006")
    ISteamScreenshots = _raw.Accessor(ISteamScreenshots, "SteamAPI_SteamScreenshots_v003")
    ISteamMusic = _raw.Accessor(ISteamMusic, "SteamAPI_SteamMusic_v001")
    ISteamHTTP = _raw.Accessor(ISteamHTTP, "SteamAPI_SteamHTTP_v003")
    ISteamInput = _raw.Accessor(ISteamInput, "SteamAPI_SteamInput_v007")
    ISteamController = _raw.Accessor(ISteamController, "SteamAPI_SteamController_v008")
    ISteamUGC = _raw.Accessor(ISteamUGC, "SteamAPI_SteamUGC_v021")
    ISteamHTMLSurface = _raw.Accessor(ISteamHTMLSurface, "SteamAPI_SteamHTMLSurface_v005")
    ISteamInventory = _raw.Accessor(ISteamInventory, "SteamAPI_SteamInventory_v003")
    ISteamTimeline = _raw.Accessor(ISteamTimeline, "SteamAPI_SteamTimeline_v004")
    ISteamVideo = _raw.Accessor(ISteamVideo, "SteamAPI_SteamVideo_v007")
    ISteamParentalSettings = _raw.Accessor(
        ISteamParentalSettings, "SteamAPI_SteamParentalSettings_v001"
    )
    ISteamRemotePlay = _raw.Accessor(ISteamRemotePlay, "SteamAPI_SteamRemotePlay_v004")
    ISteamNetworkingMessages = _raw.Accessor(
        ISteamNetworkingMessages, "SteamAPI_SteamNetworkingMessages_SteamAPI_v002"
    )
    ISteamNetworkingSockets = _raw.Accessor(
        ISteamNetworkingSockets, "SteamAPI_SteamNetworkingSockets_SteamAPI_v013"
    )
    ISteamNetworkingUtils = _raw.Accessor(
        ISteamNetworkingUtils, "SteamAPI_SteamNetworkingUtils_SteamAPI_v004"
    )
    SteamIPAddress_t = _raw.StructFunctions(SteamIPAddress_tMethods)
    MatchMakingKeyValuePair_t = _raw.StructFunctions(MatchMakingKeyValuePair_tMethods)
    servernetadr_t = _raw.StructFunctions(servernetadr_tMethods)
    gameserveritem_t = _raw.StructFunctions(gameserveritem_tMethods)
    SteamNetworkingIPAddr = _raw.StructFunctions(SteamNetworkingIPAddrMethods)
    SteamNetworkingIdentity = _raw.StructFunctions(SteamNetworkingIdentityMethods)
    SteamNetworkingMessage_t = _raw.StructFunctions(SteamNetworkingMessage_tMethods)
    SteamNetworkingConfigValue_t = _raw.StructFunctions(SteamNetworkingConfigValue_tMethods)
    SteamDatagramHostedAddress = _raw.StructFunctions(SteamDatagramHostedAddressMethods)


__all__ = [
    "ISteamApps",
    "ISteamClient",
    "ISteamController",
    "ISteamFriends",
    "ISteamGameServer",
    "ISteamGameServerStats",
    "ISteamHTMLSurface",
    "ISteamHTTP",
    "ISteamInput",
    "ISteamInventory",
    "ISteamMatchmaking",
    "ISteamMatchmakingServers",
    "ISteamMusic",
    "ISteamNetworking",
    "ISteamNetworkingFakeUDPPort",
    "ISteamNetworkingMessages",
    "ISteamNetworkingSockets",
    "ISteamNetworkingUtils",
    "ISteamParentalSettings",
    "ISteamParties",
    "ISteamRemotePlay",
    "ISteamRemoteStorage",
    "ISteamScreenshots",
    "ISteamTimeline",
    "ISteamUGC",
    "ISteamUser",
    "ISteamUserStats",
    "ISteamUtils",
    "ISteamVideo",
    "MatchMakingKeyValuePair_tMethods",
    "SteamDatagramHostedAddressMethods",
    "SteamIPAddress_tMethods",
    "SteamNetworkingConfigValue_tMethods",
    "SteamNetworkingIPAddrMethods",
    "SteamNetworkingIdentityMethods",
    "SteamNetworkingMessage_tMethods",
    "UserInterfaces",
    "gameserveritem_tMethods",
    "servernetadr_tMethods",
]
