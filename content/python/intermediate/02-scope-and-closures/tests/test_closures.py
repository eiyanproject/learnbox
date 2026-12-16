from closures import make_accumulator, make_adders, make_counter, make_multiplier


def test_counter_counts():
    c = make_counter()
    got = [c(), c(), c()]
    assert got == [1, 2, 3], (
        f"three calls of make_counter() gave {got!r}, expected [1, 2, 3]: "
        "keep count in the outer function and use nonlocal"
    )


def test_counter_start_and_independence():
    a = make_counter(10)
    b = make_counter()
    got = a()
    assert got == 11, f"make_counter(10)() returned {got!r}; the first call should give start + 1, 11"
    got = b()
    assert got == 1, f"a second counter returned {got!r} on its first call, expected 1: counters must not share a count"
    got = a()
    assert got == 12, f"the first counter's second call returned {got!r}, expected 12"


def test_multiplier():
    double = make_multiplier(2)
    triple = make_multiplier(3)
    assert double(21) == 42, f"make_multiplier(2)(21) returned {double(21)!r}, expected 42"
    assert triple(5) == 15, f"make_multiplier(3)(5) returned {triple(5)!r}, expected 15"


def test_accumulator_running_average():
    add = make_accumulator()
    got = [add(10), add(20), add(30)]
    assert got == [10, 15, 20], (
        f"add(10), add(20), add(30) returned {got!r}; expected the running averages 10, 15, 20"
    )


def test_accumulators_are_independent():
    a, b = make_accumulator(), make_accumulator()
    a(100)
    got = b(2)
    assert got == 2, (
        f"a fresh accumulator's add(2) returned {got!r}, expected 2: "
        "create the list inside make_accumulator so each one has its own"
    )


def test_adders_capture_each_value():
    got = [f(10) for f in make_adders(4)]
    assert got == [10, 11, 12, 13], (
        f"calling each of make_adders(4) with 10 gave {got!r}, expected [10, 11, 12, 13]: "
        "the late-binding trap; capture i with a default, lambda x, i=i: x + i"
    )
