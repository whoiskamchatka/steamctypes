# Steam Cloud

`steam.cloud` reads and writes the app's files in the user's Steam Cloud by name. Steam keeps a
copy on the computer and syncs it with the cloud:

```python
if steam.cloud.exists("save1.dat"):
    print("saved:", steam.cloud.read("save1.dat"))
with steam.cloud.batch():  # synced together
    steam.cloud.write("save1.dat", b"level 3")
    steam.cloud.write("settings.ini", b"volume=80\n")
```

Reading or deleting a missing file raises `FileNotFoundError`; a write Steam refuses raises
`SteamError`. The app's cloud quota is set on the Steamworks site.

## API

::: steamctypes.cloud
    options:
      show_root_heading: false
      heading_level: 3
