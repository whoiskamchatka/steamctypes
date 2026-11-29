"""Decide the role of every parameter of the interface and struct methods.

steam_api.json annotates only some pointer parameters. Rules cover the patterns whose meaning is
clear from the C type and the parameter after it; the rest need an entry in the [params] section
of overrides.toml, so a new SDK cannot slip an unclear pointer through with a guessed role.
"""

import re
from collections.abc import Mapping, Sequence
from dataclasses import replace
from typing import Any, cast

from tools.generator.ctype import INTEGER_TYPES
from tools.generator.model import (
    INPUT_ROLES,
    OUTPUT_ROLES,
    AnnotationKind,
    Api,
    CType,
    Function,
    FunctionPointer,
    Named,
    NamedKind,
    Param,
    Pointer,
    Primitive,
    Role,
)
from tools.generator.overrides import OverrideError

# A role and the parameter or constant that sizes it.
Decision = tuple[Role, str | None]

_SIZED = INPUT_ROLES | OUTPUT_ROLES
_BYTES = frozenset({Primitive("void"), Primitive("unsigned char")})
_OPAQUE_KINDS = frozenset({NamedKind.INTERFACE, NamedKind.OPAQUE})
# The rules take a size from the next parameter only when it is named as a count, such as cubData,
# cchName or cMaxEntries. CreateMouseCursor's nPitch follows its buffer but counts bytes per row.
_COUNT = re.compile(r"(cb|cub|cch|c)[A-Z]")
# Keys of a [params] entry besides role and size. count: the integer output, or "return", that
# says how much of an output Steam wrote. result: for a SteamAPICall_t written through a pointer,
# the struct its call result delivers. unit: "bytes" when the size of an out_array counts bytes.
_EXTRAS = frozenset({"count", "result", "unit"})
# An output followed by a pointer named like these, such as pcbTicket, may be an array the pointer
# counts rather than one value.
_COUNT_POINTER = re.compile(r"p(cb|cub|cch|c)[A-Z]")
_CALL_HANDLE = "SteamAPICall_t"


class _Classifier:
    def __init__(self, api: Api, overrides: Mapping[str, Any]) -> None:
        self.typedefs = {t.name: t.type for t in api.typedefs}
        self.constants = {c.qualified_name for c in api.constants} | {m.name for m in api.macros}
        self.callbacks = {s.name for s in api.callbacks}
        self.overrides = overrides
        self.problems: list[str] = []

    def resolve(self, ctype: CType) -> CType:
        while isinstance(ctype, Named) and ctype.kind is NamedKind.TYPEDEF:
            ctype = self.typedefs[ctype.name]
        return ctype

    def is_integer(self, ctype: CType) -> bool:
        resolved = self.resolve(ctype)
        return (
            isinstance(resolved, Primitive)
            and resolved.name in INTEGER_TYPES
            and resolved.name != "char"
        )

    def is_integer_pointer(self, ctype: CType) -> bool:
        return isinstance(ctype, Pointer) and not ctype.const and self.is_integer(ctype.target)

    def by_annotation(self, param: Param) -> Decision | str:
        kinds = {a.kind: a for a in param.annotations}
        # GetItemsWithPrices marks its outputs with array_count too; the out_ annotation decides.
        for kind, role in (
            (AnnotationKind.OUT_ARRAY_COUNT, Role.OUT_ARRAY),
            (AnnotationKind.OUT_ARRAY_CALL, Role.OUT_ARRAY),
            (AnnotationKind.OUT_STRING_COUNT, Role.OUT_STRING),
            (AnnotationKind.OUT_BUFFER_COUNT, Role.OUT_BUFFER),
            (AnnotationKind.BUFFER_COUNT, Role.BUFFER),
        ):
            if kind in kinds:
                return role, kinds[kind].size
        ctype = param.type
        target = self.resolve(ctype.target) if isinstance(ctype, Pointer) else None
        if AnnotationKind.OUT_STRUCT in kinds:
            if isinstance(target, Named) and target.kind is NamedKind.STRUCT:
                return Role.OUT, None
            return "out_struct on a parameter that is not a pointer to a struct"
        if AnnotationKind.OUT_STRING in kinds:
            # Steam writes a pointer to a string it owns: a char * here would be one byte.
            if target == Pointer(Primitive("char")):
                return Role.OUT, None
            return "out_string on a parameter that is not a char **"
        if (
            isinstance(ctype, Pointer)
            and ctype.const
            and not isinstance(self.resolve(ctype.target), Pointer)
        ):
            if (count := kinds.get(AnnotationKind.ARRAY_COUNT)) is not None:
                return Role.ARRAY, count.size
            return f"annotations classify.py does not know: {', '.join(k.value for k in kinds)}"
        return "array_count on a pointer the method may write through"

    def by_rule(self, params: Sequence[Param], index: int) -> Decision | str:
        """The role the rules give the parameter, or why they cannot decide."""
        param = params[index]
        if param.annotations:
            return self.by_annotation(param)
        following = params[index + 1] if index + 1 < len(params) else None
        integer = following.name if following and self.is_integer(following.type) else None
        size = integer if integer and _COUNT.match(integer) else None
        unnamed = f"followed by {integer}, which is not named as a size" if integer else None

        ctype = param.type
        if isinstance(self.resolve(ctype), FunctionPointer):
            return Role.RAW, None
        # Typedefs of pointers are handles, such as HServerListRequest.
        if not isinstance(ctype, Pointer):
            return Role.VALUE, None
        target = self.resolve(ctype.target)
        if isinstance(target, Pointer | FunctionPointer) or (
            isinstance(target, Named) and target.kind in _OPAQUE_KINDS
        ):
            return Role.RAW, None
        is_struct = isinstance(target, Named) and target.kind is NamedKind.STRUCT
        if ctype.reference:
            if not ctype.const:
                return Role.OUT, None
            return (Role.STRUCT, None) if is_struct else "a const reference to a non-struct"
        if ctype.const:
            if target == Primitive("char"):
                return Role.STRING, None
            if target in _BYTES:
                return (Role.BUFFER, size) if size else unnamed or (Role.RAW, None)
            if is_struct:
                return Role.STRUCT, None
            if size:
                return Role.ARRAY, size
            return unnamed or "a const pointer without a count after it"
        if target == Primitive("char"):
            if size:
                return Role.OUT_STRING, size
            return unnamed or "a char buffer without a capacity after it"
        if target == Primitive("void"):
            return "a buffer the method may read or write" if integer else (Role.RAW, None)
        if integer:
            return f"an output followed by {integer}, which may be its capacity"
        if (
            following
            and self.is_integer_pointer(following.type)
            and _COUNT_POINTER.match(following.name)
        ):
            return f"an output followed by {following.name}, which may count it"
        return Role.OUT, None

    def override(
        self, value: object, rule: Decision | str, params: Sequence[Param], index: int, where: str
    ) -> tuple[Decision, dict[str, str]]:
        """The decision of an override, and its keys besides the role and size."""
        if isinstance(value, str):
            spec: dict[str, Any] = {"role": value}
        elif isinstance(value, dict):
            spec = cast(dict[str, Any], value)
        else:
            self.problems.append(f"{where}: expected a role or a table")
            return (Role.RAW, None), {}
        if unknown := spec.keys() - {"role", "size", *_EXTRAS}:
            self.problems.append(f"{where}: unknown keys {', '.join(sorted(unknown))}")
        extras: dict[str, str] = {}
        for key in sorted(_EXTRAS & spec.keys()):
            if isinstance(spec[key], str):
                extras[key] = spec[key]
            else:
                self.problems.append(f"{where}: {key} must be a string")
        if "role" not in spec:
            # Only extras: the role stays what the rules give.
            if not extras or "size" in spec:
                self.problems.append(f"{where}: give a role, or only {', '.join(sorted(_EXTRAS))}")
            elif isinstance(rule, str):
                self.problems.append(f"{where}: {rule}; give the role as well")
            else:
                return rule, extras
            return (Role.RAW, None), {}
        try:
            role = Role(spec["role"])
        except ValueError:
            self.problems.append(f"{where}: role must be one of {', '.join(r.value for r in Role)}")
            return (Role.RAW, None), {}
        if role not in _SIZED:
            if "size" in spec:
                self.problems.append(f"{where}: a {role.value} parameter has no size")
            return (role, None), extras
        size = spec.get("size")
        if size is None:
            following = params[index + 1] if index + 1 < len(params) else None
            if following is None or not self.is_integer(following.type):
                self.problems.append(f"{where}: no integer parameter follows; give the size")
            else:
                size = following.name
        if size is not None and not isinstance(size, str):
            self.problems.append(f"{where}: size must name a parameter or constant")
            size = None
        return (role, size), extras

    def call_results(
        self,
        function: Function,
        decided: Mapping[str, Decision],
        results: Mapping[str, str],
        unclear: dict[str, str],
    ) -> None:
        """A SteamAPICall_t must always come with the struct its call result delivers."""
        here = function.flat_name
        returns = function.returns
        if isinstance(returns, Named) and returns.name == _CALL_HANDLE and not function.call_result:
            self.problems.append(f"{here}: returns a {_CALL_HANDLE} without a callresult")
        for param in function.params:
            handle = isinstance(param.type, Pointer) and param.type.target == Named(
                _CALL_HANDLE, NamedKind.TYPEDEF
            )
            out = decided.get(param.name, (None, None))[0] is Role.OUT
            result = results.get(param.name)
            if result is None:
                if handle and out:
                    unclear[param.name] = (
                        f"Steam writes a {_CALL_HANDLE} through it; give the struct it delivers "
                        "as result"
                    )
            elif not handle or not out:
                self.problems.append(
                    f"{here}({param.name}): only an out {_CALL_HANDLE} has a result"
                )
            elif result not in self.callbacks:
                self.problems.append(f"{here}({param.name}): {result} is not a callback struct")
            elif function.call_result or len(results) > 1:
                self.problems.append(f"{here}: more than one call result")

    def method(self, function: Function) -> Function:
        where = f"params.{function.flat_name}"
        fixes = cast(dict[str, object], self.overrides.get(function.flat_name, {}))
        params = function.params
        by_name = {p.name: p for p in params}
        self.problems += [f"{where}.{name}: no such parameter" for name in fixes.keys() - by_name]

        decided: dict[str, Decision] = {}
        extras: dict[str, dict[str, str]] = {}
        unclear: dict[str, str] = {}
        for index, param in enumerate(params):
            rule = self.by_rule(params, index)
            if param.name in fixes:
                here = f"{where}.{param.name}"
                fix, extra = self.override(fixes[param.name], rule, params, index, here)
                if fix == rule and not extra:
                    self.problems.append(f"{here}: the rules already decide that")
                decided[param.name] = fix
                extras[param.name] = extra
            elif isinstance(rule, str):
                unclear[param.name] = rule
            else:
                decided[param.name] = rule

        sizes: dict[str, Role] = {}
        for name, (role, size) in decided.items():
            if role not in _SIZED:
                continue
            here = f"{function.flat_name}({name})"
            sized = by_name.get(size or "")
            if size in self.constants:
                if role is not Role.OUT_ARRAY:
                    self.problems.append(f"{here}: only an out_array can have a constant size")
                continue
            if size is None or sized is None or size == name:
                self.problems.append(f"{here}: the size {size!r} is not another parameter")
                continue
            if self.is_integer(sized.type):
                size_role = Role.SIZE if role in INPUT_ROLES else Role.CAPACITY
            elif role in OUTPUT_ROLES and self.is_integer_pointer(sized.type):
                size_role = Role.IN_OUT_SIZE
            else:
                self.problems.append(f"{here}: the size {size} is not an integer")
                continue
            if sizes.setdefault(size, size_role) is not size_role:
                self.problems.append(f"{here}: {size} sizes both inputs and outputs")
        for size, size_role in sizes.items():
            current = decided.get(size, (None, None))[0]
            if size in fixes or current not in (None, Role.VALUE, Role.OUT):
                self.problems.append(f"{function.flat_name}({size}): a size cannot have a role")
            decided[size] = size_role, None
            unclear.pop(size, None)
        counts = {name: e["count"] for name, e in extras.items() if "count" in e}
        results = {name: e["result"] for name, e in extras.items() if "result" in e}
        units = {name: e["unit"] for name, e in extras.items() if "unit" in e}
        for name, unit in units.items():
            if unit != "bytes" or decided[name][0] is not Role.OUT_ARRAY:
                self.problems.append(f"{function.flat_name}({name}): only an out_array has a unit")
        self.call_results(function, decided, results, unclear)
        for name, count in counts.items():
            here = f"{function.flat_name}({name})"
            counter = by_name.get(count)
            if decided[name][0] not in (Role.OUT_ARRAY, Role.OUT_BUFFER):
                self.problems.append(f"{here}: only an out_array or out_buffer has a count")
            elif count == "return":
                if not self.is_integer(function.returns):
                    self.problems.append(f"{here}: the method does not return an integer")
            elif (
                counter is None
                or decided.get(count, (None, None))[0] is not Role.OUT
                or not self.is_integer_pointer(counter.type)
            ):
                self.problems.append(f"{here}: the count {count} is not an integer output")
        self.problems += [
            f"{function.flat_name}({name}): {reason}; describe it in [params]"
            for name, reason in unclear.items()
        ]
        if unclear:
            return function
        return replace(
            function,
            params=tuple(
                replace(
                    p,
                    role=decided[p.name][0],
                    size=decided[p.name][1],
                    count=counts.get(p.name),
                    call_result=results.get(p.name),
                    bytes_size=p.name in units,
                )
                for p in params
            ),
        )


def classify_params(api: Api, overrides: Mapping[str, Any]) -> Api:
    """The API with a role on every parameter of the struct and supported interface methods."""
    classifier = _Classifier(api, overrides)
    known = {m.flat_name for i in api.interfaces if not i.unsupported for m in i.methods}
    known |= {m.flat_name for s in api.structs for m in s.methods}
    classifier.problems += [
        f"params.{name}: no method of a struct or supported interface"
        for name in overrides.keys() - known
    ]
    interfaces = tuple(
        interface
        if interface.unsupported
        else replace(interface, methods=tuple(map(classifier.method, interface.methods)))
        for interface in api.interfaces
    )
    structs = tuple(
        replace(struct, methods=tuple(map(classifier.method, struct.methods)))
        for struct in api.structs
    )
    if classifier.problems:
        raise OverrideError(
            f"{len(classifier.problems)} parameters cannot be classified:\n  "
            + "\n  ".join(classifier.problems)
        )
    return replace(api, interfaces=interfaces, structs=structs)
