# Utilities

`steam.utils` provides information about the Steam client and the device, and the on-screen
keyboards.

## Client and Device

```python
from steamctypes.utils import SteamHardware

print(steam.utils.ip_country, steam.utils.server_time)
if steam.utils.hardware is SteamHardware.STEAM_DECK:
    ...
```

`big_picture` and `vr` report whether Steam runs in Big Picture mode or in VR, and `battery`
returns the battery level, or `None` on AC power.

## On-Screen Keyboards

`show_text_input()` opens the full-screen keyboard, available in Big Picture mode;
`GamepadTextInputDismissed_t` follows, and `entered_text()` returns the text. `show_keyboard()`
opens the floating keyboard, which types directly into the app.

## API

::: steamctypes.utils
    options:
      show_root_heading: false
