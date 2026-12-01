# Steam Cloud

`steam.cloud` reads and writes the app's files in the user's Steam Cloud by name. Steam keeps a
local copy of each file and synchronizes it with the cloud. The app's quota is configured on the
Steamworks site.

## Reading and Writing Files

```python
if steam.cloud.exists("save1.dat"):
    data = steam.cloud.read("save1.dat")
steam.cloud.write("save1.dat", b"level 3")
```

Reading or deleting a missing file raises `FileNotFoundError`. A write that Steam rejects, because
of an invalid name, a file over 100 MiB or an exceeded quota, raises `SteamError`.

## Batches

Writes and deletes inside `batch()` are synchronized together:

```python
with steam.cloud.batch():
    steam.cloud.write("save1.dat", b"level 3")
    steam.cloud.write("settings.ini", b"volume=80\n")
```

## API

::: steamctypes.cloud
    options:
      show_root_heading: false
