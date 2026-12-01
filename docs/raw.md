# Raw interfaces

`steam.raw` has an attribute for every Steamworks interface a game can reach, such as
`ISteamFriends` or `ISteamUserStats`, including the ones the guides do not cover yet. Methods and
parameters keep the names of the Steamworks API, so the
[Steamworks documentation](https://partner.steamgames.com/doc/api) applies to them:

```python
name = steam.raw.ISteamFriends.GetPersonaName()
found, games = steam.raw.ISteamUserStats.GetStatInt32("NumGames")
on_beta, branch = steam.raw.ISteamApps.GetCurrentBetaName(256)
```

## Values

Values are converted both ways:

- A method returns its result, then everything Steam writes through pointers, as a tuple. A method
  that writes nothing returns its result alone.
- Strings are `str`, Steam IDs `SteamID` (or `int` going in), arrays and buffers Python sequences
  and `bytes`. Their counts are filled in, and outputs stop at the length Steam reports through a
  parameter or the return value. Where Steam writes into your buffer, you pass its capacity, as
  `256` above.
- Integers are checked against their C type and raise `ValueError` instead of being truncated.
- Methods that return a call result return a [`CallResult`](callbacks.md#call-results) of its
  struct.
- Methods that return an interface, such as `CreateFakeUDPPort`, return its interface object.

The methods of structs are under the struct's name and take the struct first, for example
`steam.raw.SteamNetworkingMessage_t.Release(message)`.

On x86-64 Linux and Intel macOS, `ISteamParties.GetBeaconLocationData` raises `SteamError`:
ctypes cannot pass its struct argument the way the library expects there.

## Modules

| Module | Contents |
| --- | --- |
| `steamctypes.structs` | Structs and callback structs, as `ctypes.Structure` classes |
| `steamctypes.enums` | Enums, as `IntEnum` and `IntFlag` classes |
| `steamctypes.constants` | Constants |
| `steamctypes.interfaces` | The interface classes |

## Memory

Memory stays Steam's or yours, as in C:

- Pointer fields of a callback struct are valid only while its handler runs.
- A struct a method returns by pointer may point into memory Steam frees later.
- Whatever you pass Steam a pointer to must stay alive as long as Steam uses it.

Every call after shutdown raises `SteamError`.
