import inspect
import itertools

from generators import chunked, countdown, fibonacci, read_records, take


def test_countdown_is_a_generator():
    assert inspect.isgeneratorfunction(countdown), "countdown should be a generator function: use yield, not return"
    got = list(countdown(3))
    assert got == [3, 2, 1], f"list(countdown(3)) is {got!r}, expected [3, 2, 1]"
    got = list(countdown(0))
    assert got == [], f"list(countdown(0)) is {got!r}, expected []"


def test_read_records():
    lines = ["# header\n", "ana,31\n", "\n", "  budi,27  \n", "#skip"]
    got = list(read_records(lines))
    assert got == [["ana", "31"], ["budi", "27"]], (
        f"read_records gave {got!r}; expected [['ana', '31'], ['budi', '27']]: "
        "strip each line, skip blank and # lines, split at commas"
    )


def test_read_records_is_lazy():
    def exploding():
        yield "a,b"
        raise AssertionError(
            "read_records read a second line before the first record was used: "
            "yield each record as soon as its line is read"
        )

    records = read_records(exploding())
    got = next(records)
    assert got == ["a", "b"], f"the first record is {got!r}, expected ['a', 'b']"


def test_fibonacci_infinite():
    assert inspect.isgeneratorfunction(fibonacci), "fibonacci should be a generator function: use yield"
    got = list(itertools.islice(fibonacci(), 10))
    assert got == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34], f"the first ten of fibonacci() are {got!r}"


def test_take():
    got = take(3, fibonacci())
    assert got == [0, 1, 1], f"take(3, fibonacci()) is {got!r}, expected [0, 1, 1]"
    got = take(5, [1, 2])
    assert got == [1, 2], f"take(5, [1, 2]) is {got!r}; with fewer items, return them all"
    got = take(0, fibonacci())
    assert got == [], f"take(0, fibonacci()) is {got!r}, expected []"


def test_chunked():
    got = list(chunked(range(7), 3))
    assert got == [[0, 1, 2], [3, 4, 5], [6]], f"chunked(range(7), 3) gave {got!r}; the last chunk may be shorter"
    got = list(chunked([], 2))
    assert got == [], f"chunked([], 2) gave {got!r}; an empty input yields no chunks, not an empty one"


def test_chunked_works_on_infinite_input():
    first = next(chunked(itertools.count(), 4))
    assert first == [0, 1, 2, 3], (
        f"the first chunk of an endless input is {first!r}, expected [0, 1, 2, 3]: "
        "yield each chunk as soon as it is full"
    )
