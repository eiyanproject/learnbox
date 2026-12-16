import pytest

from classes import Account


def expect_value_error(call, why):
    """Run call(); fail with a helpful message unless it raises ValueError."""
    try:
        call()
    except ValueError:
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected ValueError: {why}")
    pytest.fail(f"nothing was raised, expected ValueError: {why}")


def test_new_account_defaults():
    a = Account("Ana")
    assert getattr(a, "owner", None) == "Ana", "Account('Ana') needs self.owner = 'Ana', set in __init__"
    assert getattr(a, "balance", None) == 0, "Account('Ana') should start with self.balance = 0"
    assert getattr(a, "history", None) == [], "Account('Ana') should start with self.history = []"


def test_opening_balance():
    got = getattr(Account("Ana", 100), "balance", None)
    assert got == 100, f"Account('Ana', 100).balance is {got!r}; store the balance argument on self"


def test_accounts_do_not_share_history():
    a, b = Account("A"), Account("B")
    a.deposit(5)
    assert b.history == [], (
        f"depositing into one account changed another's history to {b.history!r}: "
        "create self.history = [] inside __init__"
    )


def test_deposit_and_withdraw():
    a = Account("Ana", 10)
    a.deposit(15)
    a.withdraw(20)
    assert a.balance == 5, f"10 + 15 - 20 should leave 5, but balance is {a.balance!r}"
    assert a.history == [("deposit", 15), ("withdraw", 20)], (
        f"history is {a.history!r}; expected [('deposit', 15), ('withdraw', 20)]"
    )


def test_withdraw_too_much_changes_nothing():
    a = Account("Ana", 10)
    expect_value_error(lambda: a.withdraw(11), "withdraw(11) from a balance of 10")
    assert a.balance == 10, f"a refused withdrawal changed the balance to {a.balance!r}: check before subtracting"
    assert a.history == [], f"a refused withdrawal added {a.history!r} to history: check before appending"


@pytest.mark.parametrize("bad", [0, -1])
def test_non_positive_amounts(bad):
    a = Account("Ana", 10)
    expect_value_error(lambda: a.deposit(bad), f"deposit({bad}): amounts must be positive")
    expect_value_error(lambda: a.withdraw(bad), f"withdraw({bad}): amounts must be positive")


def test_transfer():
    a, b = Account("Ana", 50), Account("Budi", 5)
    a.transfer_to(b, 20)
    assert (a.balance, b.balance) == (30, 25), (
        f"after moving 20, the balances are {(a.balance, b.balance)!r}; expected (30, 25)"
    )


def test_failed_transfer_changes_neither():
    a, b = Account("Ana", 10), Account("Budi", 5)
    expect_value_error(lambda: a.transfer_to(b, 11), "transfer_to(b, 11) from a balance of 10")
    assert (a.balance, b.balance) == (10, 5), (
        f"a failed transfer left the balances at {(a.balance, b.balance)!r}; "
        "expected (10, 5). Withdraw first, deposit second"
    )
    assert b.history == [], f"a failed transfer added {b.history!r} to the other account's history"


def test_repr():
    got = repr(Account("Ana", 5))
    assert got == "Account('Ana', 5)", (
        f"repr(Account('Ana', 5)) is {got!r}; __repr__ must return "
        "\"Account('Ana', 5)\": use {self.owner!r} for the quotes"
    )


def test_equality():
    assert Account("Ana", 5) == Account("Ana", 5), (
        "two accounts with the same owner and balance should be ==: define __eq__"
    )
    assert Account("Ana", 5) != Account("Ana", 6), "accounts with different balances should not be =="
    assert Account("Ana", 5) != "Account('Ana', 5)", (
        "an Account should not equal a string: check isinstance(other, Account) first"
    )
