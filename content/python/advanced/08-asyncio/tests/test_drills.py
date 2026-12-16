import drills


def test_drill_01_double_later():
    import asyncio
    got = asyncio.run(drills.double_later(4))
    assert got == 8, "double_later(4) gave " + repr(got)


def test_drill_02_sum_concurrently():
    import asyncio, time
    async def slow(n):
        await asyncio.sleep(0.1)
        return n
    start = time.perf_counter()
    got = asyncio.run(drills.sum_concurrently([slow(1), slow(2), slow(3)]))
    took = time.perf_counter() - start
    assert got == 6, "the sum is " + repr(got) + ", expected 6"
    assert took < 0.25, f"took {took:.2f} s: the coroutines ran one after another, so use asyncio.gather"


def test_drill_03_finished_in_time():
    import asyncio
    got = asyncio.run(drills.finished_in_time(asyncio.sleep(1), 0.05))
    assert got is False, "a 1 s sleep with a 0.05 s limit gave " + repr(got)
    got = asyncio.run(drills.finished_in_time(asyncio.sleep(0), 1))
    assert got is True, "an instant coroutine with a 1 s limit gave " + repr(got)


def test_drill_04_countdown():
    import asyncio
    async def collect():
        return [x async for x in drills.countdown(3)]
    got = asyncio.run(collect())
    assert got == [3, 2, 1], "countdown(3) gave " + repr(got)
