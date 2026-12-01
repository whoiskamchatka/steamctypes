# The overlay

`steam.overlay` opens the Steam overlay over the game: on a dialog, a user's profile, a web page or
the store page of an app.

```python
steam.overlay.open("achievements")
steam.overlay.open_store(480, add_to_cart=True)
```

`GameOverlayActivated_t` reports the overlay opening and closing, for example to pause the game.
The overlay draws itself into the game's frames, so it needs a game that renders with Direct3D,
OpenGL or Vulkan.

## API

::: steamctypes.overlay
    options:
      show_root_heading: false
      heading_level: 3
