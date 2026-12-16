---
title: asyncio
summary: Coroutines, the event loop, gather, timeouts, limiting concurrency with semaphores, and async iteration.
order: 8
files: [drills.py, async_tools.py]
run: python -i async_tools.py
hints:
  - "Each task uses one tool from the lesson: `gather` for `fetch_all`, `wait_for` for `fetch_with_timeout`, a `Semaphore` for `limited_gather`, and `yield` inside `async def` for `ticker`. `collect` uses `async for`."
  - "`fetch_all(urls, fetch)`: `return await asyncio.gather(*(fetch(u) for u in urls))`. `gather` keeps input order."
  - "`fetch_with_timeout`: `try: return await asyncio.wait_for(coro, timeout)` / `except TimeoutError: return default`."
  - "`limited_gather`: create `sem = asyncio.Semaphore(limit)` and wrap each call: `async def one(u): async with sem: return await fetch(u)`, then gather those."
  - "`ticker(n, delay)` is an async generator: `for i in range(n): await asyncio.sleep(delay); yield i`. `collect` is `return [x async for x in agen]`."
---

## What you'll learn

`asyncio` overlaps waiting in a single thread. Tasks switch only where you
wrote `await`, so shared data needs no locks, and one thread can handle
thousands of connections.

After this lesson you can:

- write coroutines with `async def` and `await`, and start them with
  `asyncio.run`;
- run coroutines at the same time with `gather`, and say why a blocking
  call freezes them all;
- give up on slow work with a timeout;
- cap how many run at once with a semaphore;
- write and loop over an async generator.

Builds on: lesson 6, *Generators in depth*, and lesson 7, *Threads and
futures*.

This lesson covers asyncio in one program. It does not cover serving
network clients with it (Pro lesson 5, *An async network server*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **asyncio** | the standard module for running many tasks concurrently in one thread |
| **coroutine** | a function that can pause and resume; made by an `async def` |
| **coroutine object** | what calling an `async def` returns; it runs nothing until awaited |
| **event loop** | the scheduler that runs whichever task is ready while the others wait |
| **await point** | where a coroutine may be suspended; switching happens only there |
| **blocking call** | a call that waits without `await`ing, such as `time.sleep`, freezing every task on the loop |
| **task** | a coroutine scheduled to run in the background on the loop |
| **structured concurrency** | every task created in a group is awaited when the group ends (`TaskGroup`) |
| **timeout** | the longest to wait before giving up |
| **cancellation** | stopping a task by raising `CancelledError` at the `await` it is paused on |
| **rate limit** | a server's cap on how many requests it accepts |
| **file descriptor** | the operating system's limited handle for an open connection or file |
| **semaphore** | like a lock, but allowing up to N holders at once |
| **async generator** | an `async def` with `yield`; it can `await` between values |
| **async comprehension** | `[t async for t in agen]` |
| **async iterable** | anything `async for` can loop over, through `__aiter__` and `__anext__` |

### Python names and functions

| Name | What it does |
|---|---|
| `async def` | defines a coroutine function |
| `await x` | runs `x` and suspends this coroutine until it finishes; only inside `async def` |
| `asyncio.run(coro)` | starts an event loop from ordinary code, runs the coroutine, returns its result |
| `asyncio.sleep(s)` | the async version of `time.sleep` |
| `asyncio.to_thread(func, *args)` | runs blocking work in a thread, awaitably |
| `asyncio.gather(*coros)` | runs coroutines concurrently; results in the order given |
| `asyncio.create_task(coro)` | starts a coroutine in the background, returning a task to await later |
| `asyncio.TaskGroup()` | `async with` group of tasks, all awaited at the end; one failure cancels the rest (3.11+) |
| `asyncio.wait_for(coro, timeout)` | waits at most `timeout` seconds, else raises `TimeoutError` |
| `asyncio.timeout(s)` | the same for a whole `async with` block (3.11+) |
| `asyncio.Semaphore(n)`, `async with sem:` | at most `n` inside the block at once |
| `async with`, `async for` | the async versions of `with` and `for` |
| `__aenter__`, `__aexit__`, `__aiter__`, `__anext__` | their special methods, which are coroutines |

### Errors

| Error | Means |
|---|---|
| `TimeoutError` | a timeout ran out (on 3.10 and earlier, catch `asyncio.TimeoutError`) |
| `CancelledError` | the task was cancelled; never swallow it |
| `StopAsyncIteration` | an async iterator has no more items |
| "coroutine ... was never awaited" | a warning: a coroutine object was thrown away without running |

---

Lesson 7 overlapped waiting with threads. `asyncio` overlaps it another
way: it runs many tasks **at the same time in one thread**. Each task is a
coroutine, the idea from lesson 6: a function that can pause and resume. A
scheduler called the **event loop** runs whichever task is ready while the
others wait.

The key difference from threads is *when* switching happens. The operating
system can switch threads at any moment, even halfway through `count += 1`.
That is why threads need locks. Async code switches only at an `await`, a
point you wrote yourself. Between two `await`s your code runs without
interruption, so shared state is far easier to reason about. It shines for
large numbers of network connections: one thread can juggle thousands of
them, where thousands of threads would be expensive.

## Coroutines and the event loop

```pycon
>>> import asyncio
>>> async def greet(name, delay):
...     await asyncio.sleep(delay)      # yields control while waiting
...     return f"hi {name}"
...
>>> greet("ana", 1)                     # calling it only makes a coroutine...
<coroutine object greet at 0x...>
>>> asyncio.run(greet("ana", 1))        # ...run starts an event loop and runs it
'hi ana'
```

- `async def` defines a **coroutine function**. Calling it returns a
  coroutine object and runs **nothing** yet, the same as calling a
  generator function.
- `await x` runs `x` and suspends this coroutine until it finishes, letting
  the event loop run other tasks meanwhile. `await` can only be used inside
  an `async def`.
- `asyncio.run(coro)` is the entry point from ordinary code: it starts an
  event loop, runs the coroutine to the end, and returns its result.

A coroutine object that is never awaited does nothing at all. Python warns
"coroutine ... was never awaited" when it is thrown away. The bare
`greet("ana", 1)` in the example triggers that warning; it was only there
to show what calling it returns.

`asyncio.sleep` is the async version of `time.sleep`. While one coroutine
is sleeping, the loop can run others. That is the whole trick: every
`await` on something slow is a chance for other work to happen.

Never call blocking functions (`time.sleep`, `requests.get`, heavy loops)
inside a coroutine. They do not `await`, so they never give control back.
They freeze **every** task on the loop until they finish. Use the async
version, or push blocking work to a thread with
`await asyncio.to_thread(func, *args)`.

::drill 1

## Running things concurrently

`await a(); await b()` is still one after another: the first `await` waits
for `a` to finish before `b` even starts. To overlap them, hand several
coroutines to the loop at once. `asyncio.gather` runs them at the same time
and returns their results as a list, in the order you passed them:

```pycon
>>> import time
>>> async def main():
...     start = time.perf_counter()
...     results = await asyncio.gather(greet("a", 0.2), greet("b", 0.2), greet("c", 0.2))
...     return results, time.perf_counter() - start < 0.5
...
>>> asyncio.run(main())                 # three 0.2s waits overlap: about 0.2s
(['hi a', 'hi b', 'hi c'], True)
```

> Try it: change `main` to `await greet("a", 0.2)` three times in a row, and
> predict whether the time check is still `True`.

`asyncio.create_task(coro)` starts a coroutine running in the background
right away. It gives you a **task** to `await` later, so you can do other
work in the meantime:

```python
task = asyncio.create_task(fetch(4))    # starts running in the background
...                                     # other work here
result = await task
```

`TaskGroup` (3.11+) is the structured version: every task created in the
group is awaited when the `async with` block ends. If one task fails, the
others are cancelled, and the errors are raised together:

```python
async with asyncio.TaskGroup() as tg:
    t1 = tg.create_task(fetch(1))
    t2 = tg.create_task(fetch(2))
print(t1.result(), t2.result())
```

These are sketches: `fetch` stands for any coroutine function of yours.

::drill 2

## Timeouts and cancellation

A network call can hang. `asyncio.wait_for(coro, timeout)` waits at most
`timeout` seconds. It raises `TimeoutError` if the coroutine has not
finished by then. `asyncio.timeout(seconds)` does the same for a whole
block:

```python
try:
    data = await asyncio.wait_for(fetch(url), timeout=2)
except TimeoutError:
    data = None

async with asyncio.timeout(2):          # 3.11+
    data = await fetch(url)
```

```pycon
>>> async def slow():
...     await asyncio.sleep(10)
...     return "done"
...
>>> async def main():
...     try:
...         return await asyncio.wait_for(slow(), timeout=0.1)
...     except TimeoutError:
...         return "gave up"
...
>>> asyncio.run(main())                  # returns after 0.1s, not 10s
'gave up'
```

`except TimeoutError` in this example also needs **3.11+**, where
`asyncio.TimeoutError` became another name for the built-in. On 3.10 and
earlier, a bare `except TimeoutError:` does not catch it; write
`except asyncio.TimeoutError:` there.

Timeouts work by **cancelling** the task: a `CancelledError` is raised
inside it, at whichever `await` it is paused on, so it stops there. Clean
up in `finally`. Do not catch `CancelledError` without re-raising it, or
the task cannot be stopped and the timeout will not work.

> Try it: change the timeout in `main` to `11` and predict what
> `asyncio.run(main())` returns, and roughly when.

::drill 3

## Limiting concurrency

Starting 10,000 requests at once will get you rate-limited by the server.
Or it runs out of **file descriptors**: the operating system's limited
supply of open connections and files. A **semaphore** caps how many run at
a time. It is like a lock that allows up to N holders instead of one.
`async with sem:` waits until one of the N places is free, takes it, and
gives it back when the block ends:

```python
sem = asyncio.Semaphore(10)

async def polite_fetch(url):
    async with sem:
        return await fetch(url)
```

Gathering 10,000 `polite_fetch` calls still starts them all. But at most
10 are inside the `async with` block, making a request, at any moment. The
rest wait their turn.

## Async iteration

An `async def` that contains `yield` is an **async generator**. It is like
an ordinary generator, except that it can `await` between values. So it
can produce values that take time to arrive, such as messages from a
network connection. You loop over one with `async for`, inside an
`async def`:

```pycon
>>> async def ticks(n):
...     for i in range(n):
...         await asyncio.sleep(0.01)
...         yield i                     # an async generator
...
>>> async def main():
...     seen = []
...     async for t in ticks(3):
...         seen.append(t)
...     return seen, [t async for t in ticks(2)]
...
>>> asyncio.run(main())
([0, 1, 2], [0, 1])
```

`[t async for t in ticks(2)]` is an **async comprehension**, the same idea as
a list comprehension.

`async with` and `async for` are the async versions of context managers
and iterators. They use their own special methods, `__aenter__` /
`__aexit__` and `__aiter__` / `__anext__`. Those are coroutines, so setup,
cleanup and fetching the next item can all `await`. An async iterator
signals the end by raising `StopAsyncIteration`, the async counterpart of
`StopIteration`.

::drill 4

## Your turn

In `async_tools.py`, write five things. The tests call them with
`asyncio.run`, so each one is an `async def`; `ticker` is an async
generator.

- `fetch_all(urls, fetch)` runs the async `fetch(url)` for all urls at the
  same time, and returns the results in input order. The tests run 20
  fetches of 0.2 seconds each and expect them to finish in under 1 second.
- `fetch_with_timeout(coro, timeout, default=None)` awaits `coro` and
  returns its result, or returns `default` if it takes longer than
  `timeout` seconds. It must give up on time, not wait for the slow
  coroutine to finish.
- `limited_gather(urls, fetch, limit)` returns the same as `fetch_all`, but
  never runs more than `limit` fetches at once. A test tracks how many run
  at the same time and expects the peak to be exactly `limit`, so they must
  still overlap up to that number.
- `ticker(n, delay)` is an async generator yielding `0` to `n - 1`,
  sleeping `delay` seconds before each.
- `collect(agen)` returns a list of everything an async iterator produces,
  in order. It must work on any async iterable, not only async generators.

Press **Run** and try your code at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- `async def` makes a coroutine; calling it runs nothing until it is
  awaited or passed to `asyncio.run`.
- Switches happen only at `await`; one blocking call such as `time.sleep`
  freezes every task.
- `asyncio.gather` runs coroutines at the same time and returns results in
  the order given.
- `asyncio.wait_for` cancels work that takes too long and raises
  `TimeoutError`.
- `async with asyncio.Semaphore(n)` lets at most `n` in at once; `yield`
  in an `async def` makes an async generator, read with `async for`.

Next: lesson 9, *Exceptions in depth*, covers exception chaining, groups
of exceptions, and custom exception hierarchies.
