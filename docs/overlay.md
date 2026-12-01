# Overlay

`steam.overlay` controls the Steam overlay: it opens dialogs, user profiles, web pages and store
pages over the app, and positions Steam's notifications.

## Opening the Overlay

```python
steam.overlay.open("achievements")
steam.overlay.open_store(480, add_to_cart=True)
steam.overlay.open_web_page("https://example.com", modal=True)
```

## Detecting the Overlay

`GameOverlayActivated_t` reports the overlay opening and closing, for example to pause the app.
The overlay renders into the app's frames, so it requires an app that renders with Direct3D,
OpenGL or Vulkan. `enabled` may be `False` for a few seconds after the app starts.

## Notifications

`set_notification_position()` and `set_notification_inset()` choose where Steam shows
notifications such as unlocked achievements.

## API

::: steamctypes.overlay
    options:
      show_root_heading: false
