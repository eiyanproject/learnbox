import asyncio


async def fetch_all(urls, fetch):
    # gather runs them all at once and returns results in input order.
    return await asyncio.gather(*(fetch(u) for u in urls))


async def fetch_with_timeout(coro, timeout, default=None):
    try:
        # wait_for cancels coro when time runs out, so we never wait longer.
        return await asyncio.wait_for(coro, timeout)
    except TimeoutError:
        return default


async def limited_gather(urls, fetch, limit):
    sem = asyncio.Semaphore(limit)  # at most `limit` inside `async with sem`

    async def one(u):
        async with sem:
            return await fetch(u)

    return await asyncio.gather(*(one(u) for u in urls))


async def ticker(n, delay):
    for i in range(n):
        await asyncio.sleep(delay)  # await before yield: an async generator
        yield i


async def collect(agen):
    # async for works on any object with __aiter__/__anext__.
    return [x async for x in agen]
