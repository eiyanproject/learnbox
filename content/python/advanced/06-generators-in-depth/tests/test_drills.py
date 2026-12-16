import drills


def test_drill_01_shouter():
    g = drills.shouter()
    next(g)
    got = g.send("hi")
    assert got == "HI", "send('hi') returned " + repr(got)
    got = g.send("bye")
    assert got == "BYE", "send('bye') returned " + repr(got)


def test_drill_02_numbers_with_cleanup():
    log = []
    g = drills.numbers_with_cleanup(log)
    assert next(g) == 1, "the first value should be 1"
    g.close()
    assert log == ["closed"], "after close() the log is " + repr(log) + ", expected ['closed']"
    log = []
    assert list(drills.numbers_with_cleanup(log)) == [1, 2, 3], "it should yield 1, 2, 3"
    assert log == ["closed"], "after running to the end the log is " + repr(log)


def test_drill_03_each_and_count():
    g = drills.each_and_count("ab")
    got = [next(g), next(g)]
    assert got == ["a", "b"], "the first two next() calls gave " + repr(got) + ", expected ['a', 'b']: yield each item"
    try:
        next(g)
    except StopIteration as stop:
        assert stop.value == 2, "the StopIteration carried " + repr(stop.value) + ", expected 2: return the count after the loop"
    else:
        raise AssertionError("a third next() gave a value, expected StopIteration: yield only the items of items")


def test_drill_04_chain_all():
    got = list(drills.chain_all([1, 2], "ab"))
    assert got == [1, 2, "a", "b"], "list(chain_all([1, 2], 'ab')) is " + repr(got)
    assert list(drills.chain_all()) == [], "chain_all() with nothing passed should yield nothing"
