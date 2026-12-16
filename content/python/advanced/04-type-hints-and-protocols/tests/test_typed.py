import inspect
import typing

import pytest

import typed
from typed import Config, Stack, SupportsArea, first, parse_config, total_area


def missing_annotations(func):
    """Return the names of parameters (and 'return') that have no annotation."""
    sig = inspect.signature(func)
    missing = [name for name, p in sig.parameters.items() if name != "self" and p.annotation is inspect.Parameter.empty]
    if sig.return_annotation is inspect.Signature.empty:
        missing.append("return")
    return missing


def test_first():
    assert first([3, 2]) == 3, f"first([3, 2]) returned {first([3, 2])!r}, expected 3"
    assert first("xy") == "x", f"first('xy') returned {first('xy')!r}, expected 'x'"
    assert first([]) is None, f"first([]) returned {first([])!r}, expected None"


def test_first_is_generic():
    hints = typing.get_type_hints(first)
    assert "items" in hints, "annotate first's parameter: items: Sequence[T]"
    args = getattr(hints["items"], "__args__", ())
    assert args and isinstance(args[0], typing.TypeVar), (
        f"first's items is annotated {hints['items']!r}; use a sequence of a TypeVar, Sequence[T]"
    )


def test_stack():
    s: Stack[int] = Stack()
    assert len(s) == 0 and s.peek() is None, "a new Stack should have len 0 and peek() None"
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and len(s) == 2, f"after push(1), push(2): peek() is {s.peek()!r}, len is {len(s)}"
    assert s.pop() == 2 and s.pop() == 1, "pop() should return the most recent item first: 2, then 1"
    try:
        s.pop()
    except IndexError:
        pass
    except Exception as e:
        pytest.fail(f"pop() on an empty Stack raised {type(e).__name__}; expected IndexError")
    else:
        pytest.fail("pop() on an empty Stack should raise IndexError")


def test_stack_is_generic():
    assert typing.Generic in Stack.__mro__, "Stack should inherit from Generic[T]"
    assert Stack[str] is not None


def test_protocol_is_structural():
    class Square:
        def __init__(self, side):
            self.side = side

        def area(self) -> float:
            return self.side**2

    class NoArea:
        pass

    assert typing.Protocol in SupportsArea.__mro__, "SupportsArea should inherit from Protocol"
    assert isinstance(Square(2), SupportsArea), "an object with area() should be a SupportsArea: add @runtime_checkable"
    assert not isinstance(NoArea(), SupportsArea), "an object without area() should not be a SupportsArea"
    got = total_area([Square(2), Square(3)])
    assert got == 13, f"total_area of squares with sides 2 and 3 is {got!r}, expected 13"
    assert total_area([]) == 0, f"total_area([]) is {total_area([])!r}, expected 0"


def test_config_typed_dict():
    assert typing.is_typeddict(Config), "Config should be a TypedDict: class Config(TypedDict)"
    got = typing.get_type_hints(Config)
    assert got == {"host": str, "port": int, "debug": bool}, f"Config's keys are {got!r}; expected host: str, port: int, debug: bool"


def test_parse_config():
    got = parse_config({"host": "db", "port": "5432", "debug": "Yes"})
    assert got == {"host": "db", "port": 5432, "debug": True}, f"parse_config(... debug 'Yes') returned {got!r}"
    assert parse_config({"host": "x", "port": "80", "debug": "no"})["debug"] is False, "debug 'no' should be False"
    assert parse_config({"host": "x", "port": "80"})["debug"] is False, "a missing debug key should be False"


def test_everything_is_annotated():
    for func in (first, total_area, parse_config, Stack.push, Stack.pop, Stack.peek, Stack.__len__):
        missing = missing_annotations(func)
        assert not missing, f"{func.__qualname__} has no annotation for: {', '.join(missing)}"
    assert typed.__name__ == "typed"
