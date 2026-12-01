# Achievements and Stats

`steam.stats` reads and updates the achievements and stats defined for the app on the Steamworks
site, by their API names.

## Loading

Steam loads the user's achievements and stats as the session starts. Until they arrive,
`achievements()` returns an empty list and the other methods raise `SteamError`. Steam may not post
`UserStatsReceived_t` for this initial load, so do not wait for it.

## Reading and Updating

```python
steam.stats.unlock("ACH_WIN_ONE_GAME")
steam.stats.set_int("NumGames", steam.stats.get_int("NumGames") + 1)
steam.stats.store()
```

Changes are kept locally until `store()` sends them to Steam's servers; `UserStatsStored_t` reports
the outcome. Methods raise `SteamError` for an unknown API name or a value the stat's settings
reject.

## Global Achievement Percentages

`global_achievement_percentages()` requests the share of players who unlocked each achievement
and returns a `CallResult` of a `dict` from API name to percentage:

```python
percentages = steam.stats.global_achievement_percentages().wait(timeout=10)
```

## API

::: steamctypes.stats
    options:
      show_root_heading: false
