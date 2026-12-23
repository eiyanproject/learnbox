---
title: "Service monitor 3: the live monitor"
summary: The monitor now checks every service at the same time and sends alerts when one goes down. Seven parts are missing.
order: 3
files: [main.py, watchpost/errors.py, watchpost/checks.py, watchpost/runner.py, watchpost/window.py, watchpost/state.py, watchpost/alerts.py, watchpost/models.py, watchpost/demo.py]
run: python main.py
hints:
  - "`check_errors`: a `try` around a bare `yield`, then three `except` clauses. `TimeoutError` is a subclass of `OSError`, so its clause has to come first. `raise CheckFailed(...) from e` sets `__cause__`."
  - "`HttpCheck.run`: `asyncio.open_connection(host, port)` gives a reader and a writer. Everything after that goes in a `try`, with `writer.close()` in its `finally`. `TcpCheck` in the same file shows the first step."
  - "`run_check`: the order of the blocks matters. `asyncio.timeout` raises its `TimeoutError` when its own block ends, so `check_errors` has to be outside it, and the `try` that catches `CheckFailed` outside both."
  - "`check_all`: write a small `async def` inside it that takes a slot with `async with semaphore:` and then awaits `run_check`. Give one call per check to `asyncio.gather`, which returns the results in the order you passed them."
  - "`RollingWindow`: `self._results` already is a sequence. Each of the three methods can pass the question on to it with `len(...)`, `iter(...)` and `[index]`."
  - "`LatestResults.record`: inside one `with self._lock:`, get the previous result and store the new one. Compare the two after the block; that needs only your own variables."
  - "`notify_all`: `asyncio.to_thread(notifier.send, alert)` for each notifier, all given to `asyncio.gather` with `return_exceptions=True`. Failures then come back in the list, in order. Pick out the exceptions and raise `ExceptionGroup(\"alerts failed\", errors)` if there are any."
---

## What you'll learn

Checking services one after the other is slow: one that does not answer
holds up all the rest. This version checks them all at the same time. It
runs on, keeps a short memory of each service, and sends an alert when one
changes.

After this project you can:

- run many network calls at once, with a time limit on each;
- turn many kinds of failure into one exception the program understands;
- make a class behave like a built-in sequence;
- protect shared data with a lock;
- run blocking code beside an event loop, and report several failures at once.

Builds on: stage 2 of this project (its ideas, not your code), and Advanced
lessons 2, 4, 7, 8 and 9.

This project covers the monitor's engine. It does not cover a command line,
plugins or a status page (stage 4, *The monitoring tool*).

## Chapter 0: the words in this lesson

Every term this project uses that its lessons did not, or that is worth a
reminder. Read it first, or come back whenever a word is unfamiliar.

| Term | Meaning |
|---|---|
| **event loop** | the part of asyncio that switches between tasks while they wait |
| **blocking** | keeping the whole thread waiting, so the event loop cannot switch |
| **timeout** | the longest time something may take before it counts as failed |
| **semaphore** | a counter that lets only a limited number of tasks past at once |
| **rolling window** | the newest few items, where each new one pushes out the oldest |
| **alert** | a message that a service went down or came back |
| **notifier** | anything that can send an alert |
| **race** | a bug where the result depends on which thread happens to go first |
| **HTTP status** | the number a web server answers with; 200 means all is well |
| **drain** | wait until the data you wrote has been handed to the network |

---

## The program

```text
round 2: 8 checks in 0.51s
  shop     up     100%  HTTP 200
  api      down    50%  HTTP 503
  ALERT api is down (HTTP 503)
  search   down     0%  timed out
```

(Five of the round's lines are left out here.) The service `search` never
answers in time, yet the whole round takes as long as one timeout.

| File | What it does | Gaps |
|---|---|---|
| `main.py` | the loop: check, remember, alert | |
| `watchpost/errors.py` | `CheckFailed` | `check_errors` |
| `watchpost/checks.py` | the kinds of check | `HttpCheck.run` |
| `watchpost/runner.py` | runs checks | `run_check`, `check_all` |
| `watchpost/window.py` | the last few results of a service | `RollingWindow`: `__len__`, `__iter__`, `__getitem__` |
| `watchpost/state.py` | the latest result of each service | `LatestResults.record` |
| `watchpost/alerts.py` | sends alerts | `notify_all` |
| `watchpost/models.py`, `demo.py` | the values, pretend services | |

`Check` and `Notifier` are protocols. `run_check` works with anything that has
a `name` and an async `run()`; the tests use that to pass in checks of their
own.

> Try it: `TimeoutError`, `ConnectionRefusedError` and `OSError` can all come
> out of a check. Which of them are subclasses of another? Ask Python with
> `issubclass`, before you write `check_errors`.

## How to work on it

1. Press **Run**. The program starts, reaches the first gap it needs, and
   names it: `Still to write: check_all() in watchpost/runner.py`.
2. Open that file. The text under the `def` line says what the function has
   to do, and which lesson it practises. Read the code around it too: who
   calls this function, and with what?
3. Replace the `raise NotImplementedError(...)` line with your code.
4. Press **Run** again. The program gets further, up to the next gap.

**Check** tests each gap on its own, so you can check after every function
and write them in any order. The tests named *whole program* pass last, when
nothing is missing. Everything outside the gaps is finished and works. You
can change it, but you do not need to.

## Your turn

Fill in the gaps:

- `check_errors(service)` turns three kinds of error into `CheckFailed`.
- `HttpCheck.run()` asks a web server for a page, and returns `"HTTP 200"` or
  raises.
- `run_check(check, timeout)` returns a `CheckResult`, also when the check
  fails.
- `check_all(checks, timeout, limit)` returns all results, in order.
- `RollingWindow` gets `__len__`, `__iter__` and `__getitem__`.
- `LatestResults.record(result)` returns `True` when the status changed.
- `notify_all(notifiers, alert)` uses every notifier, then raises an
  `ExceptionGroup` if some failed.

Type `python main.py 10` for ten rounds, and look at `data/alerts.log`
afterwards.

Press **Run** to see how far the program gets, then **Check**. You pass when
every test passes.

## Key points

- With `gather`, a round takes as long as its slowest check, not as long as
  all of them together. A timeout sets how slow that can be.
- Turn low-level errors into one of your own at the edge, with `from`, and
  the rest of the program has one thing to catch.
- `len()`, `for` and `[ ]` work on any class that has the three methods.
- Looking and then storing is one step for a lock, not two.
- Blocking code goes to a thread, and one failure must not hide the others.

Next: Pro lesson 1, *Metaprogramming*, or, after that section, the last stage
of this project, *The monitoring tool*.
