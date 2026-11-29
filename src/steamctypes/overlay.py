"""The Steam overlay."""

from enum import IntEnum
from typing import Literal

from steamctypes._generated.enums import (
    EActivateGameOverlayToWebPageMode,
    ENotificationPosition,
    EOverlayToStoreFlag,
)
from steamctypes._generated.interfaces import UserInterfaces
from steamctypes.types import SteamID

Dialog = Literal[
    "friends", "community", "players", "settings", "officialgamegroup", "stats", "achievements"
]
UserDialog = Literal[
    "steamid",
    "chat",
    "jointrade",
    "stats",
    "achievements",
    "friendadd",
    "friendremove",
    "friendrequestaccept",
    "friendrequestignore",
]


class NotificationPosition(IntEnum):
    TOP_LEFT = ENotificationPosition.k_EPositionTopLeft
    TOP_RIGHT = ENotificationPosition.k_EPositionTopRight
    BOTTOM_LEFT = ENotificationPosition.k_EPositionBottomLeft
    BOTTOM_RIGHT = ENotificationPosition.k_EPositionBottomRight


class Overlay:
    """The Steam overlay over the game. GameOverlayActivated_t reports it opening and closing."""

    __slots__ = ("_friends", "_utils")

    def __init__(self, raw: UserInterfaces) -> None:
        self._friends = raw.ISteamFriends
        self._utils = raw.ISteamUtils

    @property
    def enabled(self) -> bool:
        """Whether the overlay can open; it may take a few seconds after the game starts."""
        return self._utils.IsOverlayEnabled()

    def open(self, dialog: Dialog = "friends") -> None:
        self._friends.ActivateGameOverlay(dialog)

    def open_user(self, dialog: UserDialog, user: SteamID | int) -> None:
        """Open a dialog about a user, such as "steamid" for their profile."""
        self._friends.ActivateGameOverlayToUser(dialog, user)

    def open_web_page(self, url: str, modal: bool = False) -> None:
        """Open the overlay's browser; a modal one closes with the page instead of the overlay."""
        mode = (
            EActivateGameOverlayToWebPageMode.k_EActivateGameOverlayToWebPageMode_Modal
            if modal
            else EActivateGameOverlayToWebPageMode.k_EActivateGameOverlayToWebPageMode_Default
        )
        self._friends.ActivateGameOverlayToWebPage(url, mode)

    def open_store(self, app_id: int, add_to_cart: bool = False) -> None:
        flag = (
            EOverlayToStoreFlag.k_EOverlayToStoreFlag_AddToCartAndShow
            if add_to_cart
            else EOverlayToStoreFlag.k_EOverlayToStoreFlag_None
        )
        self._friends.ActivateGameOverlayToStore(app_id, flag)

    def open_invite_dialog(self, lobby: SteamID | int) -> None:
        """Let the user invite friends to a lobby."""
        self._friends.ActivateGameOverlayInviteDialog(lobby)

    def set_notification_position(self, position: NotificationPosition) -> None:
        """Where Steam shows its notifications, such as unlocked achievements."""
        self._utils.SetOverlayNotificationPosition(position)

    def set_notification_inset(self, horizontal: int, vertical: int) -> None:
        """Move notifications this many pixels in from the corner they are in."""
        self._utils.SetOverlayNotificationInset(horizontal, vertical)
