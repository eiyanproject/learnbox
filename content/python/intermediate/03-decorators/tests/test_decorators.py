import pytest

from decorators import count_calls, memoize, retry, uppercase_result


def test_count_calls():
    @count_calls
    def add(a, b):
        return a + b

    assert getattr(add, "calls", None) == 0, (
        "a function decorated with count_calls should have .calls == 0 before any call: "
        "set wrapper.calls = 0 before returning wrapper"
    )
    got = add(2, 3)
    assert got == 5, f"add(2, 3) returned {got!r} after decorating; the wrapper must return func's result"
    add(1, b=1)
    assert add.calls == 2, f"after two calls, .calls is {add.calls!r}, expected 2"


def test_wraps_keeps_identity():
    @count_calls
    def documented():
        """Docs survive."""

    @uppercase_result
    def name():
        return "x"

    assert documented.__name__ == "documented", (
        f"count_calls changed the name to {documented.__name__!r}: add @functools.wraps(func) to the wrapper"
    )
    assert documented.__doc__ == "Docs survive.", "count_calls lost the docstring: use @functools.wraps(func)"
    assert name.__name__ == "name", (
        f"uppercase_result changed the name to {name.__name__!r}: add @functools.wraps(func)"
    )


def test_retry_eventually_succeeds():
    attempts = []

    @retry(3)
    def flaky():
        attempts.append(1)
        if len(attempts) < 3:
            raise ConnectionError("try again")
        return "ok"

    got = flaky()
    assert got == "ok", f"a function that fails twice then succeeds returned {got!r} under @retry(3), expected 'ok'"
    assert len(attempts) == 3, f"it was called {len(attempts)} times, expected 3"


def test_retry_gives_up():
    attempts = []

    @retry(2)
    def broken():
        attempts.append(1)
        raise ValueError(f"attempt {len(attempts)}")

    try:
        broken()
    except ValueError as e:
        assert str(e) == "attempt 2", f"the error raised was {e!r}; after the last try, raise the last exception"
    else:
        pytest.fail("@retry(2) on a function that always fails returned normally; raise the last exception")
    assert len(attempts) == 2, f"@retry(2) called the function {len(attempts)} times, expected 2"


def test_retry_keeps_name():
    @retry(1)
    def f():
        return 1

    assert f.__name__ == "f", f"retry changed the name to {f.__name__!r}: use @functools.wraps(func) in the wrapper"


def test_memoize_runs_once_per_argument():
    runs = []

    @memoize
    def slow_square(n):
        runs.append(n)
        return n * n

    got = [slow_square(4), slow_square(4), slow_square(5)]
    assert got == [16, 16, 25], f"slow_square(4), (4), (5) returned {got!r}, expected [16, 16, 25]"
    assert runs == [4, 5], (
        f"the body ran for {runs!r}; expected [4, 5]: the second call with 4 should use the remembered result"
    )


def test_memoize_fibonacci_is_fast():
    @memoize
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    got = fib(200)
    assert got == 280571172992510140037611932413038677189525, f"memoized fib(200) returned {got!r}"


def test_uppercase_result():
    @uppercase_result
    def greet(name, punctuation="!"):
        return f"hello {name}{punctuation}"

    got = greet("ana")
    assert got == "HELLO ANA!", f"greet('ana') returned {got!r}, expected 'HELLO ANA!'"
    got = greet("budi", punctuation="?")
    assert got == "HELLO BUDI?", (
        f"greet('budi', punctuation='?') returned {got!r}: pass **kwargs on to func"
    )
