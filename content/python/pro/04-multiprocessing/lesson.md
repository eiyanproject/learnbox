---
title: Multiprocessing
summary: Use every CPU core for CPU-bound work with ProcessPoolExecutor, chunk work sensibly, and know what can cross a process boundary.
order: 4
files: [drills.py, parallel.py]
run: python parallel.py
hints:
  - "Write and test the three single-process functions first (`is_prime`, `count_primes_in_range`, `split_range`); the two pool functions only hand chunks of that work to `ProcessPoolExecutor`. Keep every function at module top level so it can be pickled."
  - "`is_prime`: numbers under 2 are not prime, 2 is, other even numbers are not; then try odd divisors from 3 to `math.isqrt(n)`. `count_primes_in_range(bounds)` unpacks `start, stop = bounds` and counts with `sum(1 for n in range(start, stop) if is_prime(n))`."
  - "`split_range(start, stop, parts)`: return `[]` when `stop <= start`; otherwise `step = math.ceil((stop - start) / parts)` and build `(lo, min(lo + step, stop))` for `lo in range(start, stop, step)`."
  - "`parallel_prime_count`: `with ProcessPoolExecutor(max_workers=workers) as pool: return sum(pool.map(count_primes_in_range, split_range(start, stop, workers * 4)))`."
  - "`map_with_errors`: submit each item, then loop over the futures in submission order: `try: results.append((\"ok\", fut.result()))` / `except Exception as e: results.append((\"error\", type(e).__name__))`."
---

## What you'll learn

Threads overlap waiting but cannot make Python computation faster.
Processes can: each has its own interpreter and runs on its own core. This
lesson shows how, and what it costs.

After this lesson you can:

- say why processes speed up CPU-bound Python and threads do not;
- run work on several cores with `ProcessPoolExecutor`;
- say what can be sent to a worker process, and why a lambda cannot;
- split a big job into a few large chunks, and collect errors per item.

Builds on: Advanced lesson 7, *Threads and futures*, Advanced lesson 5,
*Functional tools* (pickling), and Intermediate lesson 8, *Modules and
packages* (the `__main__` guard).

This lesson covers process pools. It does not cover sharing one copy of
large data between processes with `multiprocessing.shared_memory`, or
measuring where time goes (Advanced lesson 10, *Performance*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **process** | a running program with its own memory, interpreter and GIL |
| **CPU core** | one processing unit; processes can run in parallel, one per core |
| **CPU-bound** | limited by calculation speed, not by waiting |
| **GIL** | the lock letting only one thread of a process run Python code at a time |
| **pickle** / **unpickle** | convert an object to bytes to send it / convert the bytes back |
| **bytes** | raw binary data, Python's `bytes` type |
| **process pool** | a fixed set of worker processes that run the calls you hand them |
| **spawn**, **forkserver**, **fork** | ways to start worker processes: import the module fresh (spawn, forkserver) or copy the running process (fork) |
| **`__main__` guard** | `if __name__ == "__main__":`; mandatory so workers importing the file do not start pools themselves |
| **picklable** | can be pickled; functions only by name, so they must live at module top level (never lambdas or nested functions) |
| **chunking** | sending a few large pieces of work instead of many tiny ones, to cut pickling overhead |
| **ceiling division** | dividing and rounding **up**: `-(-a // b)` |
| **overhead** | extra cost that is not the work itself, such as starting processes and pickling |
| **shared memory** | one copy of data that several processes can read, instead of pickling it to each |
| **prime number** | a whole number greater than 1 divisible only by 1 and itself; trying divisors up to its square root is enough |
| **LXC** | the Linux container this course runs in, with shared memory and process limits |

### Python names and functions

| Name | What it does |
|---|---|
| `from concurrent.futures import ProcessPoolExecutor` | a pool of worker processes, with the same interface as `ThreadPoolExecutor` |
| `ProcessPoolExecutor(max_workers=n)` | a pool of `n` processes (default `os.cpu_count()`) |
| `pool.map(func, items, chunksize=500)` | runs the calls in parallel, results in input order, sending items in batches |
| `pool.submit(func, x)`, `future.result()` | one call; its result, or its exception raised again |
| `os.cpu_count()` | the number of cores the machine reports |
| `pickle.dumps(obj)`, `pickle.loads(data)` | object to bytes; bytes to object |
| `math.ceil(x)`, `math.isqrt(n)` | round up; the whole-number square root |
| `min(lo + step, stop)` | stops the last chunk at the end of the range |
| `multiprocessing.shared_memory` | lets processes share one copy of data |
| `type(e).__name__` | an exception's class name |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python parallel.py` | runs the script, which uses the pool under the `__main__` guard |

### Errors

| Error | Means |
|---|---|
| `PicklingError` | an object that cannot be pickled, such as a lambda |
| `ZeroDivisionError` | an example error reported as `("error", "ZeroDivisionError")` |

---

Advanced lesson 7 made waiting overlap. It could not make *computing*
faster: counting the primes under ten million on four threads takes as
long as on one, because of the GIL. Most computers have several CPU cores,
though, and pure computation could use all of them at once. This lesson
shows how, with **processes**, and what you give up to get it.

## Why processes

A **process** is a running program with its own memory. Threads share one
interpreter and, in standard CPython, one GIL: only one of them runs Python
code at a time. So pure-Python computation does not get faster with
threads. Processes each have their own interpreter and their own GIL.
CPU-bound work, limited by calculation speed instead of waiting, then
really runs in parallel, one process per core.

The cost: processes do not share memory. A worker process cannot see your
variables, so every argument has to be sent to it and every result sent
back. To send a Python object to another process, it is **pickled**. The
`pickle` module converts it into bytes, sends them across, and
**unpickles** them into an equal object on the other side. That overhead is
real, and it decides how to split the work.

```pycon
>>> import pickle
>>> data = pickle.dumps({"range": (0, 100)})    # object -> bytes
>>> type(data)
<class 'bytes'>
>>> pickle.loads(data)                           # bytes -> an equal object
{'range': (0, 100)}
```

## ProcessPoolExecutor

`ProcessPoolExecutor` has the same interface as `ThreadPoolExecutor` from
Advanced lesson 7 (`map`, `submit`, futures), but each worker is a separate
process:

```python
from concurrent.futures import ProcessPoolExecutor

def crunch(n):                       # top-level function: picklable
    return sum(i * i for i in range(n))

if __name__ == "__main__":
    with ProcessPoolExecutor() as pool:            # defaults to os.cpu_count() workers
        results = list(pool.map(crunch, [10**6] * 8))
```

This sends the number `10**6` to a worker eight times, spread over the
pool's processes. Each worker computes `crunch` on its own core, and the
eight results come back in input order. With four cores it takes about a
quarter of the time the eight calls would take in a row. `os.cpu_count()`
is the number of cores the machine reports.

This block is a script, not something to paste into the `>>>` prompt.
Process pools need the function to live in an importable file, as the next
section explains.

## Rules that bite

- **The `__main__` guard is mandatory** on platforms that start workers by
  importing your module fresh. That is "spawn", the default on macOS and
  Windows, and "forkserver", the default on Linux since Python 3.14. Earlier
  versions on Linux used "fork", which copies the running process instead,
  but the guard is still the portable habit. Each worker imports your file
  to find the worker function. Without the guard, that import would run the
  pool-creating code again, and each worker would try to start its own pool.
- **Only picklable things cross.** Functions are pickled *by name*: the
  worker receives "the function `crunch` in module `parallel`" and looks it
  up by importing that module. So worker functions must live at module top
  level, where they can be found by name. Lambdas and nested functions have
  no importable name. Open files, sockets and locks are tied to the process
  they were opened in. None of these can be sent.
- **Workers do not see your later changes to globals.** Each worker has its
  own copy of the module's memory. Pass everything a task needs as
  arguments.
- **Exceptions come back** through `future.result()`, as with threads. The
  exception is pickled in the worker and raised again in the parent.

You can check the pickling rule without any pool:

```pycon
>>> pickle.dumps(lambda x: x * 2)
Traceback (most recent call last):
  ...
_pickle.PicklingError: Can't pickle <function <lambda> at 0x...>: ...
```

The exact message varies between Python versions, but a lambda can never
be pickled.

> Try it: predict which of these pickle: `pickle.dumps(len)`,
> `pickle.dumps(math.sqrt)` after `import math`, and
> `pickle.dumps(open(__file__))`. Then check.

::drill 1

## Chunking

Sending a task costs a pickle on the way out and another on the way back.
If each task is tiny, say "is 7 prime?", the sending takes longer than the
work. A million tiny tasks spend nearly all their time pickling. Send a few
large chunks instead, roughly one or a few per worker: "count the primes
from 0 to 250,000", "from 250,000 to 500,000", and so on. Each chunk is one
message out and one number back.

Splitting a range into chunks takes one line of arithmetic:

```pycon
>>> def split(start, stop, parts):
...     step = -(-(stop - start) // parts)       # ceiling division
...     return [(lo, min(lo + step, stop)) for lo in range(start, stop, step)]
...
>>> split(0, 10, 3)        # the last chunk takes what is left
[(0, 4), (4, 8), (8, 10)]
```

`-(-a // b)` is a common trick for dividing and rounding **up**: `//`
rounds down, and doing it on the negated number rounds the other way. 10
values in 3 parts gives chunks of 4 (3.33 rounded up). So the chunks start
at 0, 4 and 8, and `min(lo + step, stop)` stops the last one at 10 instead
of 12.

> Try it: predict `split(0, 10, 4)` and `split(0, 3, 8)`. How many chunks
> does each give, and is any of them empty?

`pool.map(func, items, chunksize=500)` does the same batching for you when
the items are individually small. It sends them 500 at a time instead of
one by one.

::drill 2

## Optional: when it is not worth it

- **Short jobs.** Starting worker processes takes time (tens of milliseconds
  each), and so does pickling. A job that takes a tenth of a second in one
  process will be slower with a pool.
- **Work that is mostly I/O.** Waiting does not need extra cores; threads or
  asyncio are much lighter.
- **Data too large to copy cheaply.** Sending a gigabyte array to each
  worker means pickling a gigabyte each time. `multiprocessing.shared_memory`
  or memory-mapped files let processes share one copy instead.

In this LXC, all learner processes share a memory and process-count limit.
A pool of a few workers is plenty.

## Your turn

In `parallel.py`, write five functions:

- `is_prime(n)` returns `True` for prime numbers. 0 and 1 are not prime; 2
  is. Trying divisors up to the square root of `n` is enough: if `n` has a
  factor larger than its square root, it also has one smaller.
- `count_primes_in_range(bounds)` takes a **single** `(start, stop)` tuple,
  so it can be passed straight to `pool.map`. It returns the number of
  primes in `range(start, stop)`: `count_primes_in_range((0, 10))` returns
  `4` (2, 3, 5 and 7), and an empty range gives `0`.
- `split_range(start, stop, parts)` returns consecutive `(lo, hi)` chunks,
  each meaning `range(lo, hi)`, that together cover `range(start, stop)`
  with no gaps or overlaps. Every chunk holds the length of the range
  divided by `parts`, **rounded up**, except the last, which holds what is
  left. That gives at most `parts` chunks, and never an empty one:
  - `split_range(0, 10, 3)` returns `[(0, 4), (4, 8), (8, 10)]`, chunks of 4;
  - `split_range(10, 13, 8)` returns `[(10, 11), (11, 12), (12, 13)]`: only
    three values, so three chunks of 1;
  - `split_range(0, 0, 4)` returns `[]`.
- `parallel_prime_count(start, stop, workers=2)` returns the number of
  primes in `range(start, stop)`. It splits the range into chunks and
  counts each chunk in a `ProcessPoolExecutor` with `workers` processes.
  The answer must match the single-process count exactly.
- `map_with_errors(func, items, workers=2)` runs `func` on each item in a
  process pool. It returns a list in input order with one tuple per item:
  `("ok", result)` if the call returned, or `("error", "<ExceptionClassName>")`
  if it raised, such as `("error", "ZeroDivisionError")`. One failing item
  must not stop the others. The tests pass functions from a separate helper
  module, since a function defined inside a test could not be pickled.

Press **Run** to time the single-process count against the parallel one,
then press **Check**. You pass when every test passes.

## Key points

- Each process has its own interpreter and GIL, so CPU-bound Python runs
  in parallel; threads only overlap waiting.
- `ProcessPoolExecutor` has the same `map` and `submit` as the thread pool;
  keep pool code under the `__main__` guard.
- Arguments and results are pickled; worker functions must be top-level,
  and lambdas, open files and locks cannot cross.
- Send a few large chunks, not many tiny tasks; `future.result()`
  re-raises a worker's exception, so each item's error can be caught.

Next: lesson 5, *An async network server*, serves many network clients
at once with asyncio.
