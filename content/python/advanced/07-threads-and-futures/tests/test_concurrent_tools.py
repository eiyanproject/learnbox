import sys
import threading
import time

import pytest

from concurrent_tools import Counter, fetch_all, first_success, worker_pipeline


def slow_fetch(url):
    time.sleep(0.2)
    return url.upper()


def test_fetch_all_order():
    got = fetch_all(["a", "b", "c"], str.upper)
    assert got == ["A", "B", "C"], f"fetch_all(['a', 'b', 'c'], str.upper) returned {got!r}; keep the input order"


def test_fetch_all_is_concurrent():
    urls = [f"u{i}" for i in range(16)]
    start = time.perf_counter()
    got = fetch_all(urls, slow_fetch, max_workers=16)
    took = time.perf_counter() - start
    assert got == [u.upper() for u in urls], "fetch_all should return every result, in input order"
    assert took < 1.5, f"16 calls of 0.2s took {took:.1f}s; run them on a ThreadPoolExecutor so they overlap"


def test_counter_is_thread_safe():
    old = sys.getswitchinterval()
    sys.setswitchinterval(1e-6)  # switch threads very often to expose races
    try:
        c = Counter()

        def hammer():
            for _ in range(20_000):
                c.increment()

        threads = [threading.Thread(target=hammer) for _ in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        assert c.value == 160_000, (
            f"8 threads x 20,000 increments gave {c.value}, expected 160000; "
            "hold a lock around the read and the write"
        )
    finally:
        sys.setswitchinterval(old)


def test_counter_holds_the_lock_between_read_and_write():
    # A Counter whose writes pause first, so another thread always runs
    # between reading value and writing it back. Only a lock around both
    # keeps the count right.
    class SlowWrites(Counter):
        @property
        def value(self):
            return self._v

        @value.setter
        def value(self, v):
            time.sleep(0.0005)
            self._v = v

    c = SlowWrites()

    def hammer():
        for _ in range(50):
            c.increment()

    threads = [threading.Thread(target=hammer) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert c.value == 200, (
        f"4 threads x 50 increments gave {c.value}, expected 200; "
        "hold the lock across the read and the write: `with self._lock: self.value += 1`"
    )


def test_first_success_returns_fastest_good_result():
    def fail_fast():
        raise ValueError

    def slow_ok():
        time.sleep(0.5)
        return "slow"

    def quick_ok():
        time.sleep(0.05)
        return "quick"

    got = first_success([fail_fast, slow_ok, quick_ok])
    assert got == "quick", f"first_success returned {got!r}, expected 'quick': use as_completed, skip failures"


def test_first_success_all_fail():
    def boom():
        raise OSError

    try:
        first_success([boom, boom])
    except RuntimeError:
        return
    except Exception as e:
        pytest.fail(f"when every function fails, raise RuntimeError, not {type(e).__name__}")
    pytest.fail("when every function fails, first_success should raise RuntimeError")


def test_worker_pipeline():
    seen_threads = set()
    lock = threading.Lock()

    def process(x):
        with lock:
            seen_threads.add(threading.get_ident())
        time.sleep(0.01)
        return x * x

    got = worker_pipeline(range(40), process, 4)
    assert got == sorted(x * x for x in range(40)), f"worker_pipeline returned {got!r}; return the sorted squares"
    assert len(seen_threads) > 1, f"process ran on {len(seen_threads)} thread(s); start n_workers threads"


def test_worker_pipeline_stops_its_threads():
    before = threading.active_count()
    worker_pipeline([1, 2, 3], lambda x: x, 3)
    after = threading.active_count()
    assert after == before, f"{after - before} thread(s) still running; send one sentinel per worker and join them"
