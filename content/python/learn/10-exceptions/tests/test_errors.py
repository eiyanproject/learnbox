import pytest

from errors import InsufficientFunds, parse_age, safe_divide, total_valid_prices, withdraw


def expect_raise(error, call, why):
    """Run call(); fail with a helpful message unless it raises error."""
    try:
        call()
    except error:
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def test_safe_divide():
    got = safe_divide(10, 4)
    assert got == 2.5, f"safe_divide(10, 4) returned {got!r}; expected 10 / 4 = 2.5"


def test_safe_divide_by_zero_returns_none():
    got = safe_divide(1, 0)
    assert got is None, (
        f"safe_divide(1, 0) returned {got!r}; catch ZeroDivisionError and "
        "return None"
    )


def test_parse_age_valid():
    for text, age in [("42", 42), ("0", 0), ("150", 150)]:
        got = parse_age(text)
        assert got == age, f"parse_age({text!r}) returned {got!r}; expected the int {age}"


def test_parse_age_not_a_number():
    expect_raise(ValueError, lambda: parse_age("forty"),
                 "parse_age('forty') must raise ValueError; int() does this for you")
    expect_raise(ValueError, lambda: parse_age("4.5"),
                 "parse_age('4.5') must raise ValueError: 4.5 is not a whole number")


def test_parse_age_out_of_range():
    expect_raise(ValueError, lambda: parse_age("-1"),
                 "parse_age('-1') must raise ValueError: ages start at 0")
    expect_raise(ValueError, lambda: parse_age("151"),
                 "parse_age('151') must raise ValueError: ages stop at 150")


def test_total_valid_prices():
    got = total_valid_prices(["1.50", "abc", "2.25", "", "3"])
    assert got == (6.75, 2), (
        f"total_valid_prices(['1.50', 'abc', '2.25', '', '3']) returned {got!r}; "
        "expected (6.75, 2): the total of the three numbers, and 2 skipped"
    )
    got = total_valid_prices([])
    assert got == (0, 0), f"total_valid_prices([]) returned {got!r}; expected (0, 0)"


def test_withdraw_ok():
    got = withdraw(100, 30)
    assert got == 70, f"withdraw(100, 30) returned {got!r}; expected the new balance, 70"
    got = withdraw(50, 50)
    assert got == 0, (
        f"withdraw(50, 50) returned {got!r}; taking the whole balance is "
        "allowed and leaves 0"
    )


def test_withdraw_too_much():
    expect_raise(InsufficientFunds, lambda: withdraw(20, 21),
                 "withdraw(20, 21) asks for more than the balance")


def test_withdraw_non_positive():
    expect_raise(ValueError, lambda: withdraw(20, 0),
                 "withdraw(20, 0): an amount of 0 is not positive")
    expect_raise(ValueError, lambda: withdraw(20, -5),
                 "withdraw(20, -5): a negative amount is not positive")
