# Apps and DLC

`steam.apps` describes the running app and the user's other apps and DLC.

## The Running App

```python
print(steam.apps.app_id, steam.apps.build_id, steam.apps.language, steam.apps.beta)
```

`owner` is the account that owns the app, which differs from the user under Steam Family Sharing.

## Ownership and DLC

```python
for dlc in steam.apps.dlcs():
    if steam.apps.owns(dlc.app_id):
        print("owned:", dlc.name)
```

`install_dlc()` and `uninstall_dlc()` manage optional DLC; `DlcInstalled_t` follows when an
installation completes.

## Launch Parameters

`launch_param()` and `launch_command_line()` return the parameters of the `steam://run` link that
launched the app.

## API

::: steamctypes.apps
    options:
      show_root_heading: false
