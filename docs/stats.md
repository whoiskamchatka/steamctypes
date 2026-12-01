# Achievements and stats

`steam.stats` reads and changes the achievements and stats the app defines on the Steamworks site,
by their API names. Steam loads them as the session starts, and sends changes to its servers on
`store()`:

```python
steam.stats.unlock("ACH_WIN_ONE_GAME")
steam.stats.set_int("NumGames", steam.stats.get_int("NumGames") + 1)
steam.stats.store()
```

Until the stats have loaded, `achievements()` is empty and the other methods raise `SteamError`.
They also raise it for an unknown name or a value the stat's rules refuse. `UserStatsStored_t`
reports whether `store()` reached Steam's servers.

`global_achievement_percentages()` asks Steam's servers how many players unlocked each
achievement:

```python
percentages = steam.stats.global_achievement_percentages().wait(timeout=10)
```

## API

::: steamctypes.stats
    options:
      show_root_heading: false
      heading_level: 3
