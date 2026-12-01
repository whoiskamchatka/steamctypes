# Versions

Each release of steamctypes is built for one version of the Steamworks SDK and requires the
`steam_api` library from that version. `steamctypes.SDK_VERSION` reports it at runtime.

## Compatibility

| steamctypes | Steamworks SDK |
| --- | --- |
| 0.1.0 | 1.65 |

## Versioning Policy

steamctypes follows [Semantic Versioning](https://semver.org/). The version describes the Python
API; the SDK version is not part of it.

| Change | Version |
| --- | --- |
| A new Steamworks SDK | Minor, such as 0.1.0 to 0.2.0, since the raw interfaces may change |
| New features, such as Pythonic wrappers for more interfaces | Minor |
| Bug fixes | Patch, such as 0.1.0 to 0.1.1 |

Before 1.0.0, a minor release may also change the Python API in incompatible ways; the
[changelog](changelog.md) lists every such change. To stay on one SDK version, pin steamctypes to the releases built
for it.
