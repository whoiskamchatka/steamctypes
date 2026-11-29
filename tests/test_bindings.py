"""Every flat function of a supported interface or struct can be called from Python."""

import ast
import inspect

from steamctypes import interfaces
from steamctypes._generated import interfaces as generated
from steamctypes._generated.functions import ACCESSORS, PROTOTYPES
from steamctypes._raw import Accessor, Interface

# How many arguments of each call helper come before the ones passed to the flat function.
_LEADING = {"_call": 1, "_call_async": 2, "_call_async_into": 3}


def _calls() -> dict[str, int]:
    """Each flat function a generated method calls, with how many arguments it gets."""
    calls: dict[str, int] = {}
    for cls in vars(interfaces).values():
        if not (inspect.isclass(cls) and cls.__module__ == generated.__name__):
            continue
        this = 1 if issubclass(cls, Interface) else 0  # the interface object goes first
        [node] = ast.parse(inspect.getsource(cls)).body
        assert isinstance(node, ast.ClassDef)
        for method in node.body:
            if not isinstance(method, ast.FunctionDef):
                continue
            [call] = [
                n
                for n in ast.walk(method)
                if isinstance(n, ast.Call)
                and isinstance(n.func, ast.Attribute)
                and n.func.attr in _LEADING
            ]
            name = call.args[0]
            assert isinstance(call.func, ast.Attribute)
            assert isinstance(name, ast.Constant) and isinstance(name.value, str)
            calls[name.value] = this + len(call.args) - _LEADING[call.func.attr]
    return calls


def test_every_method_passes_every_argument() -> None:
    calls = _calls()
    owners = [name.removesuffix("Methods") for name in interfaces.__all__]
    methods = {name for name in PROTOTYPES for o in owners if name.startswith(f"SteamAPI_{o}_")}
    assert sorted(methods - calls.keys()) == []
    assert {name: len(PROTOTYPES[name][1]) for name in calls} == calls


def test_every_user_interface_has_its_accessor() -> None:
    attributes = vars(interfaces.UserInterfaces).values()
    wired = {a.accessor for a in attributes if isinstance(a, Accessor)}
    # Game server accessors need a game server session, which steamctypes does not start.
    user = {a for kinds in ACCESSORS.values() for kind, a in kinds.items() if kind != "gameserver"}
    assert wired == user
