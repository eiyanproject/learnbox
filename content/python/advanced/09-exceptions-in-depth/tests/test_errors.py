import inspect

import pytest

import errors
from errors import AppError, count_by_kind, load_port, validate_all, with_row_note


def catch(error, call, why):
    """Run call() and return the exception it raised; fail unless it is an error."""
    try:
        call()
    except error as e:
        return e
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def test_hierarchy():
    for name in ("ConfigError", "NetworkError"):
        cls = getattr(errors, name, None)
        assert isinstance(cls, type) and issubclass(cls, AppError), f"define class {name}(AppError)"
    assert issubclass(AppError, Exception), "AppError should subclass Exception"
    e = errors.NetworkError("down", retryable=True)
    assert str(e) == "down", f"str(NetworkError('down', retryable=True)) is {str(e)!r}; call super().__init__(message)"
    assert e.retryable is True, "NetworkError should store retryable as an attribute"


def test_load_port_ok():
    assert load_port({"port": "8080"}) == 8080, "load_port({'port': '8080'}) should return 8080"
    assert load_port({"port": 1}) == 1, "load_port({'port': 1}) should return 1"


def test_load_port_chains_cause():
    e = catch(errors.ConfigError, lambda: load_port({"port": "http"}), "'http' is not a number")
    assert isinstance(e.__cause__, ValueError), f"the cause is {e.__cause__!r}; raise ConfigError(...) from e"
    e = catch(errors.ConfigError, lambda: load_port({}), "the port key is missing")
    assert isinstance(e.__cause__, KeyError), f"the cause is {e.__cause__!r}; catch KeyError too and chain with from e"


def test_load_port_range_has_no_cause():
    e = catch(errors.ConfigError, lambda: load_port({"port": "70000"}), "70000 is out of range")
    assert e.__cause__ is None, f"an out-of-range error should have no cause, got {e.__cause__!r}"
    assert e.__suppress_context__ is True, "raise the range error with `from None`"


def test_with_row_note():
    def check(row):
        if row < 0:
            raise ValueError("negative")

    with_row_note(check, [1, 2])
    e = catch(ValueError, lambda: with_row_note(check, [5, 6, -1]), "row 2 is negative; re-raise it")
    notes = getattr(e, "__notes__", None)
    assert notes == ["row 2"], f"the notes are {notes!r}, expected ['row 2']; use e.add_note"
    assert str(e) == "negative", f"the message became {str(e)!r}; re-raise the same exception with a bare raise"


def test_validate_all_ok():
    got = validate_all([{"id": 1, "qty": 0}, {"id": 2, "qty": 5}])
    assert got is True, f"valid records returned {got!r}, expected True"


def test_validate_all_groups_every_problem():
    records = [{"qty": 1}, {"id": 2, "qty": -1}, {"qty": -5}]
    e = catch(ExceptionGroup, lambda: validate_all(records), "collect every problem into one ExceptionGroup")
    kinds = sorted(type(x).__name__ for x in e.exceptions)
    assert kinds == ["KeyError", "KeyError", "ValueError", "ValueError"], (
        f"the group holds {kinds}; expected 2 KeyErrors and 2 ValueErrors (check both problems on every record)"
    )


def test_count_by_kind():
    got = count_by_kind([{"qty": 1}, {"id": 2, "qty": -1}, {"qty": -5}])
    assert got == {"key": 2, "value": 2}, f"count_by_kind returned {got!r}, expected {{'key': 2, 'value': 2}}"
    got = count_by_kind([{"id": 1, "qty": 1}])
    assert got == {"key": 0, "value": 0}, f"valid records gave {got!r}, expected both counts 0"


def test_count_by_kind_uses_except_star():
    assert "except*" in inspect.getsource(count_by_kind), "count_by_kind should handle the group with except*"
