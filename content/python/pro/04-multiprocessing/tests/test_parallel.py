import inspect
import os

from helpers_for_parallel import inverse, pid_of
from parallel import count_primes_in_range, is_prime, map_with_errors, parallel_prime_count, split_range


def test_is_prime():
    got = [n for n in range(30) if is_prime(n)]
    assert got == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], f"the primes below 30 came out as {got}; check 0, 1 and 2"
    assert is_prime(7919), "7919 is prime"
    assert not is_prime(7917), "7917 is 3 x 7 x 13 x 29, not prime"


def test_count_primes_in_range():
    for bounds, expected in [((0, 100), 25), ((100, 200), 21), ((5, 5), 0)]:
        got = count_primes_in_range(bounds)
        assert got == expected, f"count_primes_in_range({bounds}) returned {got!r}, expected {expected}"


def test_split_range_covers_exactly():
    for args, expected in [((0, 10, 3), [(0, 4), (4, 8), (8, 10)]), ((10, 13, 8), [(10, 11), (11, 12), (12, 13)]), ((0, 0, 4), [])]:
        got = split_range(*args)
        assert got == expected, f"split_range{args} returned {got!r}, expected {expected!r}"


def test_split_range_no_gaps_or_overlaps():
    chunks = split_range(7, 1001, 6)
    assert chunks, "split_range(7, 1001, 6) returned no chunks"
    assert len(chunks) <= 6, f"split_range(7, 1001, 6) made {len(chunks)} chunks; round the chunk size up"
    assert chunks[0][0] == 7 and chunks[-1][1] == 1001, f"the chunks run from {chunks[0][0]} to {chunks[-1][1]}, expected 7 to 1001"
    gaps = [(a, b) for a, b in zip(chunks, chunks[1:]) if a[1] != b[0]]
    assert not gaps, f"these neighbouring chunks do not meet: {gaps}"


def test_parallel_prime_count_matches_serial():
    got = parallel_prime_count(0, 50_000, workers=2)
    assert got == 5133, f"parallel_prime_count(0, 50_000) returned {got!r}, expected 5133"


def test_parallel_uses_process_pool():
    assert "ProcessPoolExecutor" in inspect.getsource(parallel_prime_count), (
        "parallel_prime_count should count the chunks in a ProcessPoolExecutor"
    )


def test_map_with_errors_order_and_errors():
    got = map_with_errors(inverse, [1, 0, 4], workers=2)
    want = [("ok", 1.0), ("error", "ZeroDivisionError"), ("ok", 0.25)]
    assert got == want, f"map_with_errors(1/x, [1, 0, 4]) returned {got!r}, expected {want!r}"


def test_work_runs_in_other_processes():
    results = map_with_errors(pid_of, range(4), workers=2) or []
    assert len(results) == 4 and all(status == "ok" for status, _ in results), f"map_with_errors(pid_of, ...) returned {results!r}"
    pids = {value for _, value in results}
    assert os.getpid() not in pids, "the work ran in the test's own process; submit it to a ProcessPoolExecutor"
