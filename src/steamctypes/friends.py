"""Users, friends, avatars and rich presence."""

from dataclasses import dataclass
from typing import Literal

from steamctypes._generated.enums import EFriendFlags, EPersonaState
from steamctypes._generated.interfaces import UserInterfaces
from steamctypes.errors import SteamError
from steamctypes.types import SteamEnum, SteamID

# A game id holds an app id in its low 24 bits and its type in the 8 above. An app and a mod of
# one carry the app's id there; a shortcut to a non-Steam game carries 0.
_APP_ID_MASK = 0xFF_FFFF
_TYPE_SHIFT = 24
_TYPE_MASK = 0xFF
_TYPE_SHORTCUT = 2
_AVATAR_LOADING = -1  # the image handle while Steam fetches an avatar


class PersonaState(SteamEnum):
    OFFLINE = EPersonaState.k_EPersonaStateOffline
    ONLINE = EPersonaState.k_EPersonaStateOnline
    BUSY = EPersonaState.k_EPersonaStateBusy
    AWAY = EPersonaState.k_EPersonaStateAway
    SNOOZE = EPersonaState.k_EPersonaStateSnooze
    LOOKING_TO_TRADE = EPersonaState.k_EPersonaStateLookingToTrade
    LOOKING_TO_PLAY = EPersonaState.k_EPersonaStateLookingToPlay
    INVISIBLE = EPersonaState.k_EPersonaStateInvisible


@dataclass(frozen=True)
class Friend:
    """What Steam knows about a user. Until it has fetched them, name and level may be empty."""

    steam_id: SteamID
    name: str
    nickname: str | None  # the one the current user gave them
    state: PersonaState
    level: int
    app_id: int | None  # the app they are running
    lobby: SteamID | None  # the lobby they are in, in that app


@dataclass(frozen=True)
class Image:
    width: int
    height: int
    rgba: bytes  # 4 bytes a pixel, row by row from the top


class User:
    """The user logged in to Steam."""

    __slots__ = ("_friends", "_user")

    def __init__(self, raw: UserInterfaces) -> None:
        self._user = raw.ISteamUser
        self._friends = raw.ISteamFriends

    @property
    def steam_id(self) -> SteamID:
        return self._user.GetSteamID()

    @property
    def name(self) -> str:
        return self._friends.GetPersonaName()

    @property
    def state(self) -> PersonaState:
        return PersonaState(self._friends.GetPersonaState())

    @property
    def level(self) -> int:
        return self._user.GetPlayerSteamLevel()

    @property
    def logged_on(self) -> bool:
        """Whether the client is connected to Steam's servers."""
        return self._user.BLoggedOn()


class Friends:
    """The user's friends, and the rich presence they see."""

    __slots__ = ("_raw", "_utils")

    def __init__(self, raw: UserInterfaces) -> None:
        self._raw = raw.ISteamFriends
        self._utils = raw.ISteamUtils

    def all(self) -> list[Friend]:
        raw, immediate = self._raw, EFriendFlags.k_EFriendFlagImmediate
        return [
            self.get(raw.GetFriendByIndex(i, immediate))
            for i in range(raw.GetFriendCount(immediate))
        ]

    def get(self, user: SteamID | int) -> Friend:
        """What Steam knows about any user, not only friends."""
        raw = self._raw
        playing, info = raw.GetFriendGamePlayed(user)
        lobby = info.m_steamIDLobby.m_steamid
        game_id = info.m_gameID.m_ulGameID
        in_app = playing and (game_id >> _TYPE_SHIFT) & _TYPE_MASK != _TYPE_SHORTCUT
        return Friend(
            steam_id=SteamID(int(user)),
            name=raw.GetFriendPersonaName(user),
            nickname=raw.GetPlayerNickname(user) or None,
            state=PersonaState(raw.GetFriendPersonaState(user)),
            level=raw.GetFriendSteamLevel(user),
            app_id=game_id & _APP_ID_MASK if in_app else None,
            lobby=SteamID(lobby) if playing and lobby else None,
        )

    def is_friend(self, user: SteamID | int) -> bool:
        return self._raw.HasFriend(user, EFriendFlags.k_EFriendFlagImmediate)

    def request_info(self, user: SteamID | int, name_only: bool = False) -> bool:
        """Ask Steam to fetch a user's name and avatar, and level unless name_only.

        Returns False if Steam has them already; otherwise PersonaStateChange_t follows.
        """
        return self._raw.RequestUserInformation(user, name_only)

    def avatar(
        self, user: SteamID | int, size: Literal["small", "medium", "large"] = "large"
    ) -> Image | None:
        """A user's avatar: 32, 64 or 184 pixels square, or None until Steam has it.

        While Steam fetches it, AvatarImageLoaded_t follows. When Steam knows nothing of the user
        yet, nothing follows: call request_info() and wait for PersonaStateChange_t.
        """
        get = {
            "small": self._raw.GetSmallFriendAvatar,
            "medium": self._raw.GetMediumFriendAvatar,
            "large": self._raw.GetLargeFriendAvatar,
        }[size]
        image = get(user)
        if image in (0, _AVATAR_LOADING):
            return None
        found, width, height = self._utils.GetImageSize(image)
        if not found:
            raise SteamError(f"Steam has no image {image}")
        copied, rgba = self._utils.GetImageRGBA(image, width * height * 4)
        if not copied:
            raise SteamError(f"Steam could not copy image {image}")
        return Image(width, height, rgba)

    def set_rich_presence(self, key: str, value: str) -> None:
        """Show friends a value, such as "status" or "steam_display"; "" removes the key."""
        if not self._raw.SetRichPresence(key, value):
            raise SteamError(
                f"Steam refused rich presence {key!r}: the key or value is too long, or the user "
                "has too many keys"
            )

    def clear_rich_presence(self) -> None:
        self._raw.ClearRichPresence()

    def rich_presence(self, user: SteamID | int, key: str) -> str:
        """A friend's rich presence value, or "" if they have none for key."""
        return self._raw.GetFriendRichPresence(user, key)
