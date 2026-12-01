# Leaderboards

`steam.leaderboards` finds the app's leaderboards by name. Finding, uploading and downloading are
requests to Steam's servers, so they return a [`CallResult`](callbacks.md#call-results).

## Finding a Leaderboard

```python
board = steam.leaderboards.find("Feet Traveled").wait(timeout=10)
```

`find()` fails with `SteamError` if the app has no leaderboard of that name. `find_or_create()`
creates it with the given sort method and display type instead.

## Uploading Scores

```python
uploaded = board.upload(1234).wait(timeout=10)
print("rank", uploaded.rank, "previously", uploaded.previous_rank)
```

By default, Steam keeps the user's best score; pass `force=True` to replace it.

## Downloading Entries

| Method | Entries |
| --- | --- |
| `entries(first, last)` | By global rank, from 1 |
| `entries_around_user(before, after)` | Around the user's own entry |
| `friend_entries()` | The user and their friends |
| `user_entries(users)` | Specific users, up to 100 |

```python
for entry in board.entries(1, 10).wait(timeout=10):
    print(entry.rank, entry.user, entry.score)
```

## API

::: steamctypes.leaderboards
    options:
      show_root_heading: false
