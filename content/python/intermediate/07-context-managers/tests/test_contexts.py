import os
import time

import pytest

from contexts import Timer, Transaction, changed_dir, ignore_errors


def expect_raise(error, run, why):
    """Run run(); fail with a helpful message unless it raises error."""
    try:
        run()
    except error:
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def test_timer_measures():
    with Timer() as t:
        time.sleep(0.05)
    elapsed = getattr(t, "elapsed", None)
    assert elapsed is not None, "after the block, t.elapsed should be set: set it in __exit__, and return self from __enter__"
    assert 0.04 < elapsed < 1, f"a 0.05 s sleep gave t.elapsed = {elapsed!r}"


def test_timer_does_not_swallow_exceptions():
    t = Timer()

    def block():
        with t:
            raise KeyError("boom")

    expect_raise(KeyError, block, "the KeyError from the block was swallowed: return False from __exit__")
    assert getattr(t, "elapsed", -1) >= 0, "t.elapsed should be set even when the block raises"


def test_changed_dir(tmp_path):
    before = os.getcwd()
    with changed_dir(tmp_path):
        assert os.path.samefile(os.getcwd(), tmp_path), (
            f"inside the block the directory is {os.getcwd()!r}, expected {str(tmp_path)!r}"
        )
    assert os.getcwd() == before, f"after the block the directory is {os.getcwd()!r}, expected {before!r}"


def test_changed_dir_restores_after_error(tmp_path):
    before = os.getcwd()

    def block():
        with changed_dir(tmp_path):
            raise RuntimeError

    expect_raise(RuntimeError, block, "the error from the block should pass through changed_dir")
    assert os.getcwd() == before, (
        f"after an error the directory is {os.getcwd()!r}, expected {before!r}: change back in a finally"
    )


def test_ignore_errors_suppresses_listed():
    try:
        with ignore_errors(KeyError, ZeroDivisionError):
            1 / 0
        with ignore_errors(KeyError):
            {}["x"]
    except Exception as e:
        pytest.fail(f"{type(e).__name__} was listed in ignore_errors but still got through")


def test_ignore_errors_lets_others_through():
    def block():
        with ignore_errors(KeyError):
            raise ValueError

    expect_raise(ValueError, block, "ignore_errors(KeyError) should let a ValueError through")


def test_transaction_commits():
    d = {"balance": 10}
    with Transaction(d) as working:
        working["balance"] -= 3
        working["note"] = "paid"
        assert d == {"balance": 10}, f"d changed to {d!r} during the block: hand out a copy from __enter__"
    assert d == {"balance": 7, "note": "paid"}, f"after a normal block d is {d!r}; copy the changes back in __exit__"


def test_transaction_rolls_back():
    d = {"balance": 10}

    def block():
        with Transaction(d) as working:
            working["balance"] = -5
            raise ValueError("insufficient funds")

    expect_raise(ValueError, block, "the error from the block should pass through Transaction")
    assert d == {"balance": 10}, f"after an error d is {d!r}; leave it unchanged when exc_type is not None"


def test_transaction_commit_removes_deleted_keys():
    d = {"a": 1, "b": 2}
    with Transaction(d) as working:
        del working["b"]
    assert d == {"a": 1}, f"after deleting 'b' in the block, d is {d!r}: clear d before copying the result in"
