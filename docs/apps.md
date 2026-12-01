# The app and its DLC

`steam.apps` has the running app's id, build, language and beta branch, its DLC, and the apps and
DLC the user owns or has installed:

```python
print(steam.apps.app_id, steam.apps.language)
for dlc in steam.apps.dlcs():
    if steam.apps.owns(dlc.app_id):
        print("owned:", dlc.name)
```

## API

::: steamctypes.apps
    options:
      show_root_heading: false
      heading_level: 3
