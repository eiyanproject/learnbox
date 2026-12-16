import drills


SETUP = "items = list(range(10_000)); s = set(items); x = 9_999"


def test_drill_01_faster():
    got = drills.faster("x in s", "x in items", SETUP)
    assert got == "a", "faster('x in s', 'x in items', SETUP) returned " + repr(got) + ", expected 'a': the set lookup is faster"
    got = drills.faster("x in items", "x in s", SETUP)
    assert got == "b", "faster('x in items', 'x in s', SETUP) returned " + repr(got) + ", expected 'b': time both statements and compare"


def test_drill_02_count_wanted():
    got = drills.count_wanted(["a", "b", "a"], ["a"])
    assert got == 2, "count_wanted(['a', 'b', 'a'], ['a']) returned " + repr(got)
    import time
    words = [str(i) for i in range(20000)]
    start = time.perf_counter()
    got = drills.count_wanted(words, words)
    took = time.perf_counter() - start
    assert got == 20000, "count_wanted on 20,000 words returned " + repr(got)
    assert took < 1, f"20,000 words took {took:.1f} s: turn wanted into a set first"
