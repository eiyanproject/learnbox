import inspect

import pytest

from coroutines import accumulate_until_none, batch_totals, primed, running_average


def test_primed_advances_to_first_yield():
    @primed
    def gen():
        x = yield "ready"
        yield f"got {x}"

    g = gen()
    assert inspect.isgenerator(g), f"calling a @primed function returned {g!r}; the wrapper should return the generator"
    state = inspect.getgeneratorstate(g)
    assert state == inspect.GEN_SUSPENDED, f"the generator is {state}; primed should call next(gen) once"
    got = g.send("a")
    assert got == "got a", f"after priming, send('a') returned {got!r}, expected 'got a'"


def test_primed_keeps_name():
    @primed
    def my_gen():
        yield

    assert my_gen.__name__ == "my_gen", f"the decorated function is named {my_gen.__name__!r}; use @functools.wraps"


def test_running_average():
    avg = running_average()
    for sent, expected in [(10, 10), (20, 15), (0, 10)]:
        got = avg.send(sent)
        assert got == expected, f"send({sent}) returned {got!r}, expected {expected} (the average so far)"


def test_running_averages_are_independent():
    a, b = running_average(), running_average()
    a.send(100)
    got = b.send(1)
    assert got == 1, f"a second running_average returned {got!r} after send(1); keep the totals in local variables"


def test_accumulate_returns_total():
    g = accumulate_until_none()
    next(g)
    g.send(5)
    g.send(7)
    try:
        g.send(None)
    except StopIteration as stop:
        assert stop.value == 12, f"the generator returned {stop.value!r}, expected 12 (5 + 7)"
    else:
        pytest.fail("send(None) should end the generator: `if value is None: return total`")


def test_batch_totals():
    results = []
    b = batch_totals(results)
    for x in (1, 2, 3, None, 10, None, None):
        b.send(x)
    assert results == [6, 10, 0], f"sending 1, 2, 3, None, 10, None, None gave results {results!r}, expected [6, 10, 0]"


def test_batch_totals_uses_yield_from():
    source = inspect.getsource(getattr(batch_totals, "__wrapped__", batch_totals))
    assert "yield from" in source, "batch_totals should delegate with `yield from accumulate_until_none()`"


def test_generator_close_is_clean():
    avg = running_average()
    avg.send(1)
    avg.close()
    state = inspect.getgeneratorstate(avg)
    assert state == inspect.GEN_CLOSED, f"after close(), the generator is {state}, expected GEN_CLOSED"
