# Architecture

steamctypes consists of three layers: bindings generated from the Steamworks SDK, a hand-written
runtime that loads the library and dispatches callbacks, and the high-level API built on both.

## Binding Generator

The Steamworks SDK describes its flat C API in `steam_api.json`: interfaces and their methods,
structs, callbacks, enums, constants and typedefs. The generator in `tools/generator` converts
this description into Python. It runs only on a maintainer's machine with the SDK and is not
part of the package.

1. **Parsing.** The JSON is read strictly: an unknown key or type is an error, not skipped.
2. **Corrections.** `tools/generator/overrides.toml` supplies what the JSON omits or describes
   incorrectly: struct packing, unions, types it only names, interfaces Python cannot implement,
   and the use of pointer parameters. Every entry must still be needed, or generation fails.
3. **Resolution.** Types are resolved and constant expressions evaluated.
4. **Classification.** Each method parameter is assigned a role: string, array and its count,
   buffer, output, output capacity, and so on. The role determines the Python signature, so
   `steam.raw` accepts and returns Python values. A pointer of unclear use stops generation until
   an override describes it.
5. **Emission.** Python modules are written to `src/steamctypes/_generated` and formatted with
   ruff.

| Module | Contents |
| --- | --- |
| `typedefs`, `constants`, `enums` | Type aliases, constants and enums |
| `structs` | Every struct as a `ctypes.Structure`, packed as on each platform |
| `callbacks` | The callback id of each callback struct |
| `functions` | A `ctypes` prototype for every exported function |
| `interfaces` | The interface classes behind `steam.raw` |

The generated code is committed, so neither users nor CI need the SDK. A manifest records the
hashes of the generator's inputs and of every generated file; CI fails if the code was edited by
hand or not regenerated after a change.

A new SDK cannot change the bindings silently. Generation fails until a maintainer decides on
anything new: an enum that resembles flags, an interface initialization may need to check, an
interface no app can reach, or a pointer parameter of unknown use.

## ABI Verification

The JSON does not describe memory layout, and a wrong offset or argument type would read invalid
data instead of failing. `tools/abi` therefore compiles the SDK headers with clang for each
platform (Windows x64, Linux x64 and ARM64, and macOS on Intel and Apple silicon) and records:

- the size, alignment and field offsets of every struct;
- the return and parameter types of every function;
- the functions each `steam_api` library exports.

The snapshots in `tools/abi/snapshots` contain only names and numbers. The test suite compares
them with the generated `ctypes` code on every platform in CI.

## Runtime

1. **Loading.** steamctypes locates the `steam_api` library and verifies that it exports every
   function of the SDK. A library that is not the SDK's own file only issues a warning, since
   another SDK version may lay out structs differently.
2. **Initialization.** Steam is initialized with the SDK's interface versions, so a Steam client
   that does not support them fails immediately with `VersionMismatchError`.
3. **Dispatch.** Steam queues callbacks instead of calling into Python from its own threads.
   `run_callbacks()` drains the queue, copies each struct, runs the handlers and completes call
   results. See [Callbacks and Call Results](callbacks.md).
