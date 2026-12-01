# The user and their friends

`steam.user` is the user logged in to Steam, and `steam.friends` their friends:

```python
print(steam.user.name, steam.user.level)

for friend in steam.friends.all():
    if friend.app_id is not None:
        print(friend.name, "is playing", friend.app_id)
```

`steam.friends.get(steam_id)` returns the same `Friend` for any user. Steam may not know a user's
name or level yet: call `request_info()` and wait for `PersonaStateChange_t`.

## Avatars

`avatar()` returns the pixels of an avatar as RGBA bytes, or `None` while Steam fetches it. Try
again when `AvatarImageLoaded_t` arrives:

```python
image = steam.friends.avatar(steam.user.steam_id, "medium")
if image is not None:
    texture = make_texture(image.width, image.height, image.rgba)
```

## Rich presence

Rich presence is what friends see about the user's game, such as a status line:

```python
steam.friends.set_rich_presence("status", "In the main menu")
```

The keys Steam shows, such as `steam_display`, are described in the
[Steamworks documentation](https://partner.steamgames.com/doc/features/enhancedrichpresence).

## API

::: steamctypes.friends
    options:
      show_root_heading: false
      heading_level: 3
