import drills


def test_drill_01_unique_in_order():
    got = drills.unique_in_order([3, 1, 3, 2, 1])
    assert got == [3, 1, 2], "unique_in_order([3, 1, 3, 2, 1]) returned " + repr(got)
    import time
    big = list(range(50000)) * 2
    start = time.perf_counter()
    got = drills.unique_in_order(big)
    took = time.perf_counter() - start
    assert got == list(range(50000)), "the 100,000-item list gave the wrong result"
    assert took < 1, f"100,000 items took {took:.1f} s: check membership with a set, not the result list"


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
