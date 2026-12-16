import math
import pathlib
import time

from algorithms import binary_search, count_paths, flatten, permutations


def test_flatten():
    for nested, want in [([1, [2, [3, []]], 4], [1, 2, 3, 4]), ([], []), ([[[["deep"]]]], ["deep"])]:
        got = flatten(nested)
        assert got == want, f"flatten({nested!r}) returned {got!r}, expected {want!r}"


def test_binary_search_found():
    items = list(range(0, 100, 3))
    for i, v in enumerate(items):
        got = binary_search(items, v)
        assert got == i, f"binary_search(multiples of 3, {v}) returned {got!r}, expected index {i}"


def test_binary_search_missing():
    for items, target in [([1, 3, 5], 4), ([], 1), ([1, 3, 5], 99)]:
        got = binary_search(items, target)
        assert got == -1, f"binary_search({items!r}, {target}) returned {got!r}; a missing target gives -1"


def test_binary_search_is_logarithmic():
    items = list(range(2_000_000))
    start = time.perf_counter()
    for target in range(0, 2_000_000, 20_000):
        got = binary_search(items, target)
        assert got == target, f"binary_search(range(2_000_000), {target}) returned {got!r}"
    taken = time.perf_counter() - start
    assert taken < 0.5, (
        f"100 searches of two million items took {taken:.2f} s; that looks like a scan of every item. "
        "Halve the range each step"
    )


def test_binary_search_is_handwritten():
    source = (pathlib.Path(__file__).parent / "algorithms.py").read_text()
    assert "bisect" not in source and ".index(" not in source, (
        "algorithms.py mentions bisect or .index( : write the search loop yourself"
    )


def test_permutations():
    assert permutations([]) == [[]], f"permutations([]) returned {permutations([])!r}; expected [[]], one empty ordering"
    assert permutations([1]) == [[1]], f"permutations([1]) returned {permutations([1])!r}, expected [[1]]"
    got = permutations([1, 2, 3])
    assert got == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]], (
        f"permutations([1, 2, 3]) returned {got!r}; choose each first item from left to right"
    )


def test_permutations_count():
    got = len(permutations(list("abcdef")))
    assert got == math.factorial(6), f"6 items gave {got} orderings, expected 720"


def test_count_paths_small():
    for rows, cols, want in [(1, 1, 1), (2, 2, 2), (3, 3, 6), (3, 7, 28)]:
        got = count_paths(rows, cols)
        assert got == want, f"count_paths({rows}, {cols}) returned {got!r}, expected {want}"


def test_count_paths_fast():
    start = time.perf_counter()
    got = count_paths(30, 30)
    taken = time.perf_counter() - start
    assert got == math.comb(58, 29), f"count_paths(30, 30) returned {got!r}"
    assert taken < 1, f"count_paths(30, 30) took {taken:.2f} s: cache the subproblems with @functools.cache"
