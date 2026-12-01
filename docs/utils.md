# The Steam client

`steam.utils` has the user's country and the server time, tells whether the game runs in Big
Picture, in VR or on a Steam Deck, and shows the gamepad keyboards:

```python
from steamctypes.utils import SteamHardware

if steam.utils.hardware is SteamHardware.STEAM_DECK:
    ...
```

## API

::: steamctypes.utils
    options:
      show_root_heading: false
      heading_level: 3
