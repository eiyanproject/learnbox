import pytest

from loops import collatz_steps, first_repeated, fizzbuzz, sum_to


@pytest.mark.parametrize("n, expected", [(10, 55), (1, 1), (0, 0), (1000, 500500)])
def test_sum_to(n, expected):
    got = sum_to(n)
    assert got == expected, (
        f"sum_to({n}) returned {got!r}; expected {expected}. Start the total "
        "at 0 before the loop and loop over range(1, n + 1)"
    )


def test_fizzbuzz_first_five():
    got = fizzbuzz(5)
    assert got == ["1", "2", "Fizz", "4", "Buzz"], (
        f"fizzbuzz(5) returned {got!r}; expected ['1', '2', 'Fizz', '4', "
        "'Buzz']. Plain numbers must be strings: str(i)"
    )


def test_fizzbuzz_fifteen():
    result = fizzbuzz(15)
    assert len(result) == 15, f"fizzbuzz(15) has {len(result)} items; expected one per number, 15"
    assert result[14] == "FizzBuzz", (
        f"15 became {result[14]!r}; expected 'FizzBuzz'. Check i % 15 == 0 "
        "before the 3 and 5 checks"
    )
    assert result[8] == "Fizz", f"9 became {result[8]!r}; expected 'Fizz'"
    assert result[9] == "Buzz", f"10 became {result[9]!r}; expected 'Buzz'"


def test_fizzbuzz_empty():
    got = fizzbuzz(0)
    assert got == [], f"fizzbuzz(0) returned {got!r}; with no numbers the list is empty, []"


@pytest.mark.parametrize("n, expected", [(1, 0), (6, 8), (27, 111)])
def test_collatz(n, expected):
    got = collatz_steps(n)
    assert got == expected, (
        f"collatz_steps({n}) returned {got!r}; expected {expected}. Count one "
        "step each time the rule is applied, and stop when n is 1"
    )


def test_first_repeated():
    got = first_repeated(["a", "b", "c", "b", "a"])
    assert got == "b", (
        f"first_repeated(['a', 'b', 'c', 'b', 'a']) returned {got!r}; "
        "expected 'b', the first word to turn up a second time"
    )
    got = first_repeated(["x", "y", "x"])
    assert got == "x", f"first_repeated(['x', 'y', 'x']) returned {got!r}; expected 'x'"


def test_first_repeated_none():
    got = first_repeated(["one", "two", "three"])
    assert got is None, (
        f"first_repeated(['one', 'two', 'three']) returned {got!r}; with no "
        "repeat, return None after the loop"
    )
    got = first_repeated([])
    assert got is None, f"first_repeated([]) returned {got!r}; expected None"
