# Generated from Steamworks SDK 1.65 by tools/generator. Do not edit.
from typing import Final

k_uAppIdInvalid: Final[int] = 0
k_uDepotIdInvalid: Final[int] = 0
k_uAPICallInvalid: Final[int] = 0
k_uAccountIdInvalid: Final[int] = 0
k_ulPartyBeaconIdInvalid: Final[int] = 0
k_HAuthTicketInvalid: Final[int] = 0
k_unSteamAccountIDMask: Final[int] = 4294967295
k_unSteamAccountInstanceMask: Final[int] = 1048575
k_unSteamUserDefaultInstance: Final[int] = 1
k_cchGameExtraInfoMax: Final[int] = 64
k_cchMaxSteamErrMsg: Final[int] = 1024
k_cchMaxFriendsGroupName: Final[int] = 64
k_cFriendsGroupLimit: Final[int] = 100
k_FriendsGroupID_Invalid: Final[int] = -1
k_cEnumerateFollowersMax: Final[int] = 50
k_usFriendGameInfoQueryPort_NotInitialized: Final[int] = 65535
k_usFriendGameInfoQueryPort_Error: Final[int] = 65534
k_cubChatMetadataMax: Final[int] = 8192
k_cbMaxGameServerGameDir: Final[int] = 32
k_cbMaxGameServerMapName: Final[int] = 32
k_cbMaxGameServerGameDescription: Final[int] = 64
k_cbMaxGameServerName: Final[int] = 64
k_cbMaxGameServerTags: Final[int] = 128
k_cbMaxGameServerGameData: Final[int] = 2048
HSERVERQUERY_INVALID: Final[int] = -1
k_unFavoriteFlagNone: Final[int] = 0
k_unFavoriteFlagFavorite: Final[int] = 1
k_unFavoriteFlagHistory: Final[int] = 2
k_unMaxCloudFileChunkSize: Final[int] = 104857600
k_PublishedFileIdInvalid: Final[int] = 0
k_UGCHandleInvalid: Final[int] = 18446744073709551615
k_PublishedFileUpdateHandleInvalid: Final[int] = 18446744073709551615
k_UGCFileStreamHandleInvalid: Final[int] = 18446744073709551615
k_cchPublishedDocumentTitleMax: Final[int] = 129
k_cchPublishedDocumentDescriptionMax: Final[int] = 8000
k_cchPublishedDocumentChangeDescriptionMax: Final[int] = 8000
k_unEnumeratePublishedFilesMaxResults: Final[int] = 50
k_cchTagListMax: Final[int] = 1025
k_cchFilenameMax: Final[int] = 260
k_cchPublishedFileURLMax: Final[int] = 256
k_cubAppProofOfPurchaseKeyMax: Final[int] = 240
k_nScreenshotMaxTaggedUsers: Final[int] = 32
k_nScreenshotMaxTaggedPublishedFiles: Final[int] = 32
k_cubUFSTagTypeMax: Final[int] = 255
k_cubUFSTagValueMax: Final[int] = 255
k_ScreenshotThumbWidth: Final[int] = 200
k_UGCQueryHandleInvalid: Final[int] = 18446744073709551615
k_UGCUpdateHandleInvalid: Final[int] = 18446744073709551615
kNumUGCResultsPerPage: Final[int] = 50
k_cchDeveloperMetadataMax: Final[int] = 10000
INVALID_HTMLBROWSER: Final[int] = 0
k_SteamItemInstanceIDInvalid: Final[int] = 18446744073709551615
k_SteamInventoryResultInvalid: Final[int] = -1
k_SteamInventoryUpdateHandleInvalid: Final[int] = 18446744073709551615
k_unMaxTimelinePriority: Final[int] = 1000
k_unTimelinePriority_KeepCurrentValue: Final[int] = 1000000
k_flMaxTimelineEventDuration: Final[float] = 600.0
k_cchMaxPhaseIDLength: Final[int] = 64
k_HSteamNetConnection_Invalid: Final[int] = 0
k_HSteamListenSocket_Invalid: Final[int] = 0
k_HSteamNetPollGroup_Invalid: Final[int] = 0
k_cchMaxSteamNetworkingErrMsg: Final[int] = 1024
k_cchSteamNetworkingMaxConnectionCloseReason: Final[int] = 128
k_cchSteamNetworkingMaxConnectionDescription: Final[int] = 128
k_cchSteamNetworkingMaxConnectionAppName: Final[int] = 32
k_nSteamNetworkConnectionInfoFlags_Unauthenticated: Final[int] = 1
k_nSteamNetworkConnectionInfoFlags_Unencrypted: Final[int] = 2
k_nSteamNetworkConnectionInfoFlags_LoopbackBuffers: Final[int] = 4
k_nSteamNetworkConnectionInfoFlags_Fast: Final[int] = 8
k_nSteamNetworkConnectionInfoFlags_Relayed: Final[int] = 16
k_nSteamNetworkConnectionInfoFlags_DualWifi: Final[int] = 32
k_cbMaxSteamNetworkingSocketsMessageSizeSend: Final[int] = 524288
k_nSteamNetworkingSend_Unreliable: Final[int] = 0
k_nSteamNetworkingSend_NoNagle: Final[int] = 1
k_nSteamNetworkingSend_UnreliableNoNagle: Final[int] = 1
k_nSteamNetworkingSend_NoDelay: Final[int] = 4
k_nSteamNetworkingSend_UnreliableNoDelay: Final[int] = 5
k_nSteamNetworkingSend_Reliable: Final[int] = 8
k_nSteamNetworkingSend_ReliableNoNagle: Final[int] = 9
k_nSteamNetworkingSend_UseCurrentThread: Final[int] = 16
k_nSteamNetworkingSend_AutoRestartBrokenSession: Final[int] = 32
k_cchMaxSteamNetworkingPingLocationString: Final[int] = 1024
k_nSteamNetworkingPing_Failed: Final[int] = -1
k_nSteamNetworkingPing_Unknown: Final[int] = -2
k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Default: Final[int] = -1
k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Disable: Final[int] = 0
k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Relay: Final[int] = 1
k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Private: Final[int] = 2
k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Public: Final[int] = 4
k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_All: Final[int] = 2147483647
k_SteamDatagramPOPID_dev: Final[int] = 6579574
STEAMGAMESERVER_QUERY_PORT_SHARED: Final[int] = 65535
MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE: Final[int] = 65535
k_cbSteamDatagramMaxSerializedTicket: Final[int] = 512
k_cbMaxSteamDatagramGameCoordinatorServerLoginAppData: Final[int] = 2048
k_cbMaxSteamDatagramGameCoordinatorServerLoginSerialized: Final[int] = 4096
k_cbSteamNetworkingSocketsFakeUDPPortRecommendedMTU: Final[int] = 1200
k_cbSteamNetworkingSocketsFakeUDPPortMaxMessageSize: Final[int] = 4096
SteamNetworkingIPAddr_k_cchMaxString: Final[int] = 48
SteamNetworkingIdentity_k_cchMaxString: Final[int] = 128
SteamNetworkingIdentity_k_cchMaxGenericString: Final[int] = 32
SteamNetworkingIdentity_k_cchMaxXboxPairwiseID: Final[int] = 33
SteamNetworkingIdentity_k_cbMaxGenericBytes: Final[int] = 32
SteamNetworkingFakeIPResult_t_k_nMaxReturnPorts: Final[int] = 8
STEAM_CONTROLLER_MAX_ACTIVE_LAYERS: Final[int] = 16
STEAM_CONTROLLER_MAX_COUNT: Final[int] = 16
STEAM_CONTROLLER_MAX_ORIGINS: Final[int] = 8
STEAM_INPUT_MAX_ACTIVE_LAYERS: Final[int] = 16
STEAM_INPUT_MAX_COUNT: Final[int] = 16
STEAM_INPUT_MAX_ORIGINS: Final[int] = 8

__all__ = [
    "HSERVERQUERY_INVALID",
    "INVALID_HTMLBROWSER",
    "MASTERSERVERUPDATERPORT_USEGAMESOCKETSHARE",
    "STEAMGAMESERVER_QUERY_PORT_SHARED",
    "STEAM_CONTROLLER_MAX_ACTIVE_LAYERS",
    "STEAM_CONTROLLER_MAX_COUNT",
    "STEAM_CONTROLLER_MAX_ORIGINS",
    "STEAM_INPUT_MAX_ACTIVE_LAYERS",
    "STEAM_INPUT_MAX_COUNT",
    "STEAM_INPUT_MAX_ORIGINS",
    "SteamNetworkingFakeIPResult_t_k_nMaxReturnPorts",
    "SteamNetworkingIPAddr_k_cchMaxString",
    "SteamNetworkingIdentity_k_cbMaxGenericBytes",
    "SteamNetworkingIdentity_k_cchMaxGenericString",
    "SteamNetworkingIdentity_k_cchMaxString",
    "SteamNetworkingIdentity_k_cchMaxXboxPairwiseID",
    "kNumUGCResultsPerPage",
    "k_FriendsGroupID_Invalid",
    "k_HAuthTicketInvalid",
    "k_HSteamListenSocket_Invalid",
    "k_HSteamNetConnection_Invalid",
    "k_HSteamNetPollGroup_Invalid",
    "k_PublishedFileIdInvalid",
    "k_PublishedFileUpdateHandleInvalid",
    "k_ScreenshotThumbWidth",
    "k_SteamDatagramPOPID_dev",
    "k_SteamInventoryResultInvalid",
    "k_SteamInventoryUpdateHandleInvalid",
    "k_SteamItemInstanceIDInvalid",
    "k_UGCFileStreamHandleInvalid",
    "k_UGCHandleInvalid",
    "k_UGCQueryHandleInvalid",
    "k_UGCUpdateHandleInvalid",
    "k_cEnumerateFollowersMax",
    "k_cFriendsGroupLimit",
    "k_cbMaxGameServerGameData",
    "k_cbMaxGameServerGameDescription",
    "k_cbMaxGameServerGameDir",
    "k_cbMaxGameServerMapName",
    "k_cbMaxGameServerName",
    "k_cbMaxGameServerTags",
    "k_cbMaxSteamDatagramGameCoordinatorServerLoginAppData",
    "k_cbMaxSteamDatagramGameCoordinatorServerLoginSerialized",
    "k_cbMaxSteamNetworkingSocketsMessageSizeSend",
    "k_cbSteamDatagramMaxSerializedTicket",
    "k_cbSteamNetworkingSocketsFakeUDPPortMaxMessageSize",
    "k_cbSteamNetworkingSocketsFakeUDPPortRecommendedMTU",
    "k_cchDeveloperMetadataMax",
    "k_cchFilenameMax",
    "k_cchGameExtraInfoMax",
    "k_cchMaxFriendsGroupName",
    "k_cchMaxPhaseIDLength",
    "k_cchMaxSteamErrMsg",
    "k_cchMaxSteamNetworkingErrMsg",
    "k_cchMaxSteamNetworkingPingLocationString",
    "k_cchPublishedDocumentChangeDescriptionMax",
    "k_cchPublishedDocumentDescriptionMax",
    "k_cchPublishedDocumentTitleMax",
    "k_cchPublishedFileURLMax",
    "k_cchSteamNetworkingMaxConnectionAppName",
    "k_cchSteamNetworkingMaxConnectionCloseReason",
    "k_cchSteamNetworkingMaxConnectionDescription",
    "k_cchTagListMax",
    "k_cubAppProofOfPurchaseKeyMax",
    "k_cubChatMetadataMax",
    "k_cubUFSTagTypeMax",
    "k_cubUFSTagValueMax",
    "k_flMaxTimelineEventDuration",
    "k_nScreenshotMaxTaggedPublishedFiles",
    "k_nScreenshotMaxTaggedUsers",
    "k_nSteamNetworkConnectionInfoFlags_DualWifi",
    "k_nSteamNetworkConnectionInfoFlags_Fast",
    "k_nSteamNetworkConnectionInfoFlags_LoopbackBuffers",
    "k_nSteamNetworkConnectionInfoFlags_Relayed",
    "k_nSteamNetworkConnectionInfoFlags_Unauthenticated",
    "k_nSteamNetworkConnectionInfoFlags_Unencrypted",
    "k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_All",
    "k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Default",
    "k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Disable",
    "k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Private",
    "k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Public",
    "k_nSteamNetworkingConfig_P2P_Transport_ICE_Enable_Relay",
    "k_nSteamNetworkingPing_Failed",
    "k_nSteamNetworkingPing_Unknown",
    "k_nSteamNetworkingSend_AutoRestartBrokenSession",
    "k_nSteamNetworkingSend_NoDelay",
    "k_nSteamNetworkingSend_NoNagle",
    "k_nSteamNetworkingSend_Reliable",
    "k_nSteamNetworkingSend_ReliableNoNagle",
    "k_nSteamNetworkingSend_Unreliable",
    "k_nSteamNetworkingSend_UnreliableNoDelay",
    "k_nSteamNetworkingSend_UnreliableNoNagle",
    "k_nSteamNetworkingSend_UseCurrentThread",
    "k_uAPICallInvalid",
    "k_uAccountIdInvalid",
    "k_uAppIdInvalid",
    "k_uDepotIdInvalid",
    "k_ulPartyBeaconIdInvalid",
    "k_unEnumeratePublishedFilesMaxResults",
    "k_unFavoriteFlagFavorite",
    "k_unFavoriteFlagHistory",
    "k_unFavoriteFlagNone",
    "k_unMaxCloudFileChunkSize",
    "k_unMaxTimelinePriority",
    "k_unSteamAccountIDMask",
    "k_unSteamAccountInstanceMask",
    "k_unSteamUserDefaultInstance",
    "k_unTimelinePriority_KeepCurrentValue",
    "k_usFriendGameInfoQueryPort_Error",
    "k_usFriendGameInfoQueryPort_NotInitialized",
]
