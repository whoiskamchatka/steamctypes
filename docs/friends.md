# Users and Friends

`steam.user` describes the user logged in to Steam. `steam.friends` covers their friends list,
other users' profiles, avatars and rich presence.

## Current User

```python
print(steam.user.steam_id, steam.user.name, steam.user.level)
if not steam.user.logged_on:
    print("Steam is offline")
```

## Friends

`all()` returns a `Friend` for each friend, with their name, nickname, status, Steam level, and the
app and lobby they are in. `get(steam_id)` returns the same information for any user:

```python
for friend in steam.friends.all():
    if friend.app_id is not None:
        print(friend.name, "is running app", friend.app_id)
```

Steam may not have a user's name or level yet. `request_info()` fetches them, and
`PersonaStateChange_t` follows once they arrive.

## Avatars

`avatar()` returns an avatar as RGBA pixels in one of three sizes: 32, 64 or 184 pixels square. It
returns `None` while Steam downloads the image; `AvatarImageLoaded_t` follows when it is ready.

```python
image = steam.friends.avatar(steam.user.steam_id, "medium")
if image is not None:
    texture = make_texture(image.width, image.height, image.rgba)
```

## Rich Presence

Rich presence is the status friends see for the user while the app runs:

```python
steam.friends.set_rich_presence("status", "In the main menu")
```

The keys Steam displays, such as `steam_display`, are described in the
[Steamworks documentation](https://partner.steamgames.com/doc/features/enhancedrichpresence).

## API

::: steamctypes.friends
    options:
      show_root_heading: false
