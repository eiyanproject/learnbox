import time

from fast import build_report, common_items, has_pair_with_sum, word_frequencies

# Sized so the quadratic versions take seconds and the linear ones milliseconds.
LIMIT = 0.5


def timed(fn, *args):
    start = time.perf_counter()
    result = fn(*args)
    return result, time.perf_counter() - start


def test_common_items_correct():
    got = common_items([3, 1, 3, 2, 5], [5, 3, 9, 3])
    assert got == [3, 5], f"common_items([3, 1, 3, 2, 5], [5, 3, 9, 3]) returned {got!r}, expected [3, 5]"
    assert common_items([], [1]) == [], "common_items([], [1]) should return []"


def test_common_items_fast():
    n = 20_000
    a = list(range(n))
    b = list(range(n // 2, n + n // 2))
    result, secs = timed(common_items, a, b)
    assert result == list(range(n // 2, n)), "common_items gave a different result on the large input; keep order, no duplicates"
    assert secs < LIMIT, f"common_items took {secs:.2f}s on 20,000 items; build set(b) once instead of `in b`"


def test_pair_correct():
    for nums, expected in [([1, 4, 6, 9], True), ([5, 1], False), ([5, 5], True), ([5], False)]:
        got = has_pair_with_sum(nums, 10)
        assert got is expected, f"has_pair_with_sum({nums}, 10) returned {got!r}, expected {expected}"


def test_pair_fast():
    nums = list(range(0, 12_000, 2))
    result, secs = timed(has_pair_with_sum, nums, -1)
    assert result is False, "no two numbers add up to -1, so the result should be False"
    assert secs < LIMIT, f"has_pair_with_sum took {secs:.2f}s on 6,000 numbers; keep a set of seen numbers"


def test_word_frequencies_correct():
    got = word_frequencies("b a b c a b")
    assert got == {"b": 3, "a": 2, "c": 1}, f"word_frequencies('b a b c a b') returned {got!r}"
    got = list(word_frequencies("z y z"))
    assert got == ["z", "y"], f"the keys of word_frequencies('z y z') are {got!r}; keep first-appearance order"


def test_word_frequencies_fast():
    text = " ".join(f"w{i % 10_000}" for i in range(40_000))
    result, secs = timed(word_frequencies, text)
    assert len(result) == 10_000 and result["w0"] == 4, "word_frequencies gave wrong counts on the large input"
    assert secs < LIMIT, f"word_frequencies took {secs:.2f}s on 40,000 words; count with collections.Counter"


def test_build_report_correct():
    got = build_report([("a", 1), ("b", 2.5)])
    assert got == "a: 1\nb: 2.5\n", f"build_report returned {got!r}, expected 'a: 1\\nb: 2.5\\n'"
    assert build_report([]) == "", "build_report([]) should return an empty string"


def test_build_report_fast():
    rows = [(f"row{i}", "x" * 50) for i in range(100_000)]
    result, secs = timed(build_report, rows)
    assert result.count("\n") == 100_000, "build_report should return one line per row"
    assert secs < LIMIT, f"build_report took {secs:.2f}s on 100,000 rows; join the pieces once"
