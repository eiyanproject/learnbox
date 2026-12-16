import functools
import json
from types import SimpleNamespace

import pytest

from functional import Report, by_fields, compose, parse_bits, to_json_like


def test_compose_left_to_right():
    f = compose(lambda x: x + 1, lambda x: x * 10, str)
    assert callable(f), "compose(...) should return a function"
    assert f(1) == "20", f"compose(+1, *10, str)(1) returned {f(1)!r}; expected '20' (apply left to right)"
    g = compose()
    assert callable(g) and g(42) == 42, "compose() with no functions should return a function that returns its argument"


def test_parse_bits_is_partial():
    assert isinstance(parse_bits, functools.partial), f"parse_bits is a {type(parse_bits).__name__}; use functools.partial(int, base=2)"
    assert parse_bits("1010") == 10, f"parse_bits('1010') returned {parse_bits('1010')!r}, expected 10"
    assert parse_bits("11111111") == 255, "parse_bits('11111111') should be 255"


def test_to_json_like_is_singledispatch():
    assert hasattr(to_json_like, "register") and hasattr(to_json_like, "dispatch"), (
        "to_json_like should be decorated with @functools.singledispatch"
    )


@pytest.mark.parametrize(
    "value, expected",
    [(3, "3"), (2.5, "2.5"), ("hi", '"hi"'), (True, "true"), (False, "false"), (None, "null")],
)
def test_to_json_like_scalars(value, expected):
    got = to_json_like(value)
    assert got == expected, f"to_json_like({value!r}) returned {got!r}, expected {expected!r}"


def test_to_json_like_nested_is_valid_json():
    value = {"b": [1, "two", None], "a": {"ok": True}}
    text = to_json_like(value)
    assert isinstance(text, str), f"to_json_like(dict) returned {text!r}; register a dict version"
    assert text.startswith('{"a"'), f"got {text!r}; the keys should be sorted, so 'a' comes first"
    try:
        back = json.loads(text)
    except json.JSONDecodeError as e:
        pytest.fail(f"{text!r} is not valid JSON: {e}")
    assert back == value, f"{text!r} reads back as {back!r}, expected {value!r}"


def test_to_json_like_rejects_unknown():
    try:
        to_json_like({1, 2})
    except TypeError:
        return
    except Exception as e:
        pytest.fail(f"to_json_like(a set) raised {type(e).__name__}; the fallback should raise TypeError")
    pytest.fail("to_json_like(a set) should raise TypeError from the undecorated fallback")


def test_by_fields():
    people = [
        SimpleNamespace(last="Wijaya", first="Budi"),
        SimpleNamespace(last="Santoso", first="Ana"),
        SimpleNamespace(last="Wijaya", first="Ana"),
    ]
    ordered = sorted(people, key=by_fields("last", "first"))
    got = [(p.last, p.first) for p in ordered]
    assert got == [("Santoso", "Ana"), ("Wijaya", "Ana"), ("Wijaya", "Budi")], (
        f"sorted by last, then first, gave {got!r}"
    )


def test_report_caches():
    r = Report([3, 4, 5])
    assert r.summary == {"count": 3, "total": 12}, f"Report([3, 4, 5]).summary is {r.summary!r}"
    assert r.summary is r.summary, "reading summary twice should return the same cached dict"
    assert r.computations == 1, f"computations is {r.computations} after several reads, expected 1"
    del r.summary
    r.summary
    assert r.computations == 2, f"after del r.summary and a read, computations is {r.computations}, expected 2"


def test_report_uses_cached_property():
    got = Report.__dict__.get("summary")
    assert isinstance(got, functools.cached_property), f"Report.summary is {got!r}; decorate it with @functools.cached_property"
