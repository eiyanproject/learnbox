import asyncio
import inspect
import time

from async_tools import collect, fetch_all, fetch_with_timeout, limited_gather, ticker


async def slow_upper(s, delay=0.2):
    await asyncio.sleep(delay)
    return s.upper()


def test_fetch_all_concurrent_and_ordered():
    urls = [f"u{i}" for i in range(20)]
    start = time.perf_counter()
    result = asyncio.run(fetch_all(urls, slow_upper))
    took = time.perf_counter() - start
    assert list(result or []) == [u.upper() for u in urls], "fetch_all should return every result, in input order"
    assert took < 1, f"20 fetches of 0.2s took {took:.1f}s; run them together with asyncio.gather"


def test_fetch_with_timeout_ok():
    got = asyncio.run(fetch_with_timeout(slow_upper("a", 0.01), 1))
    assert got == "A", f"a fetch well inside the timeout returned {got!r}, expected 'A'"


def test_fetch_with_timeout_default():
    start = time.perf_counter()
    got = asyncio.run(fetch_with_timeout(slow_upper("a", 5), 0.1, default="late"))
    took = time.perf_counter() - start
    assert got == "late", f"a 5s fetch with a 0.1s timeout returned {got!r}, expected the default 'late'"
    assert took < 1, f"it took {took:.1f}s; give up after the timeout with asyncio.wait_for"


def test_limited_gather_respects_limit():
    running = 0
    peak = 0

    async def tracked(u):
        nonlocal running, peak
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0.05)
        running -= 1
        return u * 2

    result = asyncio.run(limited_gather(list(range(12)), tracked, 3))
    assert list(result or []) == [u * 2 for u in range(12)], "limited_gather should return every result, in input order"
    assert peak == 3, f"at most {peak} fetches ran at once with limit 3; expected exactly 3 (use a Semaphore)"


def test_ticker_is_async_generator():
    assert inspect.isasyncgenfunction(ticker), "ticker should be an async generator: async def with yield"
    start = time.perf_counter()
    got = asyncio.run(collect(ticker(3, 0.05)))
    took = time.perf_counter() - start
    assert got == [0, 1, 2], f"collect(ticker(3, 0.05)) returned {got!r}, expected [0, 1, 2]"
    assert took >= 0.14, f"3 ticks of 0.05s took {took:.2f}s; sleep with await asyncio.sleep(delay) before each"


def test_collect_any_async_iterable():
    class Countdown:
        def __init__(self, n):
            self.n = n

        def __aiter__(self):
            return self

        async def __anext__(self):
            if self.n == 0:
                raise StopAsyncIteration
            self.n -= 1
            return self.n + 1

    got = asyncio.run(collect(Countdown(3)))
    assert got == [3, 2, 1], f"collect(Countdown(3)) returned {got!r}, expected [3, 2, 1]; use async for"
