"""Steamworks structs and callback structs, laid out as the steam_api library expects."""

from steamctypes._generated import structs as _generated
from steamctypes._generated.structs import *  # noqa: F403

__all__: list[str] = []
__all__ += _generated.__all__
