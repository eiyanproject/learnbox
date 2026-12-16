import drills


def test_drill_01_longest():
    got = drills.longest(["a", "abc", "ab"])
    assert got == "abc", "longest(['a', 'abc', 'ab']) returned " + repr(got)
    got = drills.longest([])
    assert got is None, "longest([]) returned " + repr(got)
    hints = drills.longest.__annotations__
    assert "words" in hints and "return" in hints, "longest needs hints on words and on the return: " + repr(hints)


def test_drill_02_last():
    got = drills.last([1, 2, 3])
    assert got == 3, "last([1, 2, 3]) returned " + repr(got)
    assert drills.last(["a"]) == "a", "last(['a']) should be 'a'"
    assert drills.last.__type_params__, "last has no type parameter: write def last[T](items: list[T]) -> T"


def test_drill_03_greets():
    class Robot:
        def greet(self):
            return "beep"
    assert isinstance(Robot(), drills.Greets), "a Robot with greet() is not a Greets: make it a runtime-checkable Protocol"
    assert not isinstance(42, drills.Greets), "42 counts as Greets, but it has no greet()"
