# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import asyncio


# Drill 1: Write a coroutine function that waits `asyncio.sleep(0)` and then returns twice `n`. Example: `asyncio.run(double_later(4))` returns `8`.
# Uses: `async def`, `await`
async def double_later(n):
    await asyncio.sleep(0)  # hands control back to the event loop once
    return n * 2


# Drill 2: Await every coroutine in the list `coros` at the same time and return the sum of their results. Example: three coroutines that each sleep 0.1 s finish in about 0.1 s, not 0.3.
# Uses: `asyncio.gather`
async def sum_concurrently(coros):
    # gather runs them together and returns the results in order.
    results = await asyncio.gather(*coros)
    return sum(results)


# Drill 3: Await `coro` for at most `seconds` and return `True` if it finished, `False` if it was cut off. Example: a coroutine sleeping 1 s with `seconds` 0.05 gives `False`.
# Uses: `asyncio.timeout` or `asyncio.wait_for`, `TimeoutError`
async def finished_in_time(coro, seconds):
    try:
        async with asyncio.timeout(seconds):
            await coro
    except TimeoutError:
        return False
    return True


# Drill 4: Write an async generator that yields `n`, `n - 1`, ... down to 1, with `await asyncio.sleep(0)` before each. Example: collecting it with `async for` gives `[3, 2, 1]` for `n` 3.
# Uses: `async def` with `yield`
async def countdown(n):
    while n > 0:
        await asyncio.sleep(0)
        yield n
        n -= 1
