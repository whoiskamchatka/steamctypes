# Leaderboards

`steam.leaderboards` finds leaderboards by name. Finding, uploading and downloading are calls to
Steam's servers, so they return a [`CallResult`](callbacks.md#call-results):

```python
board = steam.leaderboards.find("Feet Traveled").wait(timeout=10)
uploaded = board.upload(1234).wait(timeout=10)
print("rank", uploaded.rank)
for entry in board.entries(1, 10).wait(timeout=10):
    print(entry.rank, entry.user, entry.score)
```

`entries_around_user()`, `friend_entries()` and `user_entries(users)` download other ranges, and
`find_or_create()` creates a leaderboard the app does not have yet.

## API

::: steamctypes.leaderboards
    options:
      show_root_heading: false
      heading_level: 3
