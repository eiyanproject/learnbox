---
title: Generators in depth
summary: send, throw and close; return values through yield from; and generator-based pipelines with state.
order: 6
files: [drills.py, coroutines.py]
run: python -i coroutines.py
hints:
  - "Write `primed` first, because two of the others use it. Each coroutine keeps its state in local variables and gets new values from `value = yield ...`."
  - "`primed(genfunc)` is a decorator whose wrapper, decorated with `@functools.wraps(genfunc)`, creates the generator, calls `next(gen)` once, and returns it."
  - "`running_average()`: `total = count = 0; average = None`, then `while True: value = yield average; total += value; count += 1; average = total / count`."
  - "`accumulate_until_none()`: loop `value = yield`; `if value is None: return total`. The return value arrives as `StopIteration.value`, and `yield from` hands it back for you."
  - "`batch_totals(results)` is `@primed` and its whole body is `while True: total = yield from accumulate_until_none(); results.append(total)`."
---

## What you'll learn

A generator can receive values as well as hand them out. That makes it a
small coroutine: a function that keeps its state between values, which
suits processing a stream one item at a time.

After this lesson you can:

- send values into a paused generator, and prime it first;
- stop or interrupt a generator with `close` and `throw`, knowing its
  `finally` runs;
- return a value from a generator and read it back;
- split a coroutine into smaller ones with `yield from`, which passes
  sends through and returns the result.

Builds on: Intermediate lesson 4, *Iterators and generators*, lesson 3,
*Decorators*, and Beginner lesson 10, *Errors and exceptions*.

This lesson covers generator-based coroutines. It does not cover `async`
and `await` (lesson 8, *asyncio*), which grew out of these mechanisms.

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **generator** | a function with `yield` that pauses and resumes, keeping its local variables |
| **coroutine** | a generator that also **receives** values while paused, keeping private state between visits |
| **`yield` as an expression** | the paused `yield` evaluates to whatever the caller sends in |
| **priming** | the first `next(g)` (or `g.send(None)`), running the body to its first `yield` so it can receive |
| **`GeneratorExit`** | the special exception `close()` raises at the paused `yield` |
| **garbage collection** | Python freeing objects nothing refers to; it calls `close()` on generators then |
| **`StopIteration.value`** | where a generator's `return` value travels when it ends |
| **walrus operator** (`:=`) | assigns a value and also gives it to the surrounding expression |
| **delegation** | handing control to a sub-generator with `yield from`, which passes `send`, `throw` and `close` through |
| **sub-generator** | the generator `yield from` delegates to; its return value becomes the expression's value |
| **stateful stream processing** | handling values one at a time while remembering state, such as a running average |
| **state machine** | code that reacts to each input depending on what state it is in |
| **batch** | a group of values, here separated by `None` |
| **running average** | the average of everything received so far |

### Python names and methods

| Name | What it does |
|---|---|
| `next(gen)` | resumes the generator to its next `yield` |
| `gen.send(value)` | resumes it, making the paused `yield` evaluate to `value`; returns the next yielded value |
| `gen.throw(exc)` | raises `exc` at the paused `yield` |
| `gen.close()` | raises `GeneratorExit` there, so `finally` blocks run |
| `(yield)` | yields `None` and evaluates to what is sent in |
| `return value` (in a generator) | ends it, putting `value` in `StopIteration` |
| `result = yield from sub()` | delegates to `sub` and receives its return value |
| `except StopIteration as stop: stop.value` | catches the end by hand and reads the return value |
| `@functools.wraps(genfunc)` | keeps the decorated function's name |
| `async`, `await` | the newer syntax that grew out of these mechanisms (the Asyncio lesson) |

### Errors

| Error | Means |
|---|---|
| `TypeError` | "can't send non-None value to a just-started generator": it was not primed |
| `StopIteration` | the generator finished |

---

In Intermediate lesson 4, generators only produced values: each `next()`
pulled one out. But the conversation can go the other way. A generator can
also **receive** values while it is paused. That turns it into a small
**coroutine**: a function that can be paused and resumed many times,
keeping private state in its local variables between visits. It can keep a
running average of numbers as they arrive, without writing a class.

This lesson is also the background for lesson 8, *asyncio*: `async` and
`await` grew directly out of these mechanisms.

## send

So far `yield` has been a statement that hands a value out. It is also an
**expression**: it has a value of its own, which is whatever the caller
sends in when it resumes the generator. `gen.send(value)` resumes the
generator, and the paused `yield` evaluates to `value`:

```pycon
>>> def echo():
...     received = None
...     while True:
...         received = yield f"got {received}"
...
>>> g = echo()
>>> next(g)            # run to the first yield ("priming")
'got None'
>>> g.send("hi")
'got hi'
>>> g.send(42)
'got 42'
```

The line `received = yield f"got {received}"` does two things at two
different moments. That is the confusing part:

1. When execution reaches it, the generator hands out `f"got {received}"`
   and pauses.
2. Later, someone calls `g.send(x)`. The generator wakes up *on the same
   line*, the `yield` expression evaluates to `x`, and that is assigned to
   `received`. The loop then comes back round, reaches the `yield` again,
   hands out the new text, and pauses once more.

So each `send` both delivers a value in and gets the next value out.

A new generator has not reached any `yield` yet, so there is nothing
waiting to receive a value. The first call must be `next(g)` (or
`g.send(None)`), which runs the body up to the first `yield`. This is
called **priming**. Sending anything other than `None` to an unprimed
generator is a `TypeError`:

```pycon
>>> fresh = echo()
>>> fresh.send("too early")
Traceback (most recent call last):
  ...
TypeError: can't send non-None value to a just-started generator
```

A small decorator removes that step, creating the generator and priming
it in one go. This is the first part of the exercise:

```python
def primed(genfunc):
    @functools.wraps(genfunc)
    def start(*args, **kwargs):
        gen = genfunc(*args, **kwargs)
        next(gen)
        return gen
    return start
```

> Try it: with `echo` decorated by this `primed`, predict what `echo().send("x")`
> returns. Why does the `'got None'` never appear?

::drill 1

## throw and close

Two more methods let the caller reach into a paused generator:

- `gen.throw(exc)` raises the exception `exc` **at the paused `yield`**,
  as if that line had raised it. The generator can catch it with `try` /
  `except` and carry on, or let it travel back out to the caller.
- `gen.close()` raises the special exception `GeneratorExit` at the paused
  `yield`. The generator is expected to finish, so any `finally` blocks run:
  generators clean up after themselves.

```pycon
>>> def worker():
...     try:
...         while True:
...             job = yield
...             print("processing", job)
...     except ValueError as e:
...         print("worker got an error:", e)
...         yield "recovered"
...     finally:
...         print("cleaning up")
...
>>> w = worker(); next(w)
>>> w.send("job 1")
processing job 1
>>> w.throw(ValueError("bad input"))
worker got an error: bad input
'recovered'
>>> w.close()
cleaning up
```

`throw` raised the `ValueError` at the paused `job = yield`. The outer
`except` caught it, printed, and yielded `"recovered"`, which became the
return value of `throw`. `close()` then raised `GeneratorExit` at that last
`yield`. Nothing caught it, and on the way out the `finally` block ran.
Python also calls `close()` on a generator when it is garbage collected.
So `finally` clean-up happens even if nobody remembers to call it.

> Try it: make a fresh `worker`, prime it, and call `w.close()` straight
> away. Predict what it prints.

::drill 2

## Returning a value

A generator can `return value`, like a function. The caller is receiving
values through `next` or `send`, so the return value cannot be handed out
the normal way. It travels inside the `StopIteration` that ends the
generator, as its `.value` attribute:

```pycon
>>> def collect():
...     items = []
...     while (x := (yield)) is not None:
...         items.append(x)
...     return items
...
>>> g = collect(); next(g)
>>> g.send(1); g.send(2)
>>> try:
...     g.send(None)
... except StopIteration as stop:
...     print(stop.value)
...
[1, 2]
```

Two new pieces of syntax here:

- `(yield)` on its own yields `None` and evaluates to what is sent in.
- `x := ...` is the **walrus operator**: it assigns a value to `x` and also
  gives that value to the surrounding expression. So
  `while (x := (yield)) is not None:` means "receive a value into `x`, and
  keep looping as long as it is not `None`".

Sending 1 and 2 adds them to `items`. Sending `None` ends the loop, and
the function returns `items`. The `send` then raises `StopIteration`
carrying `[1, 2]`.

Catching `StopIteration` by hand like this is clumsy. You rarely need to,
because of the next section.

::drill 3

## yield from, fully

In Intermediate lesson 4, `yield from sub` looked like a shortcut for
`for x in sub: yield x`. It does more than loop over `sub`:

- it passes `send`, `throw` and `close` from the caller straight through
  to the sub-generator; the caller talks to the sub-generator without
  knowing it exists;
- and the whole `yield from` expression **evaluates to the sub-generator's
  return value**, catching the `StopIteration` for you.

That makes it possible to split a coroutine into smaller ones, the way a
function calls helper functions:

```pycon
>>> def outer():
...     while True:
...         batch = yield from collect()     # delegate until collect returns
...         print("batch done:", batch)
...
>>> o = outer(); next(o)
>>> o.send("a"); o.send("b")       # passed straight through to collect
>>> o.send(None)                   # collect returns, and outer prints it
batch done: ['a', 'b']
```

Following it through: priming `o` runs `outer` up to
`yield from collect()`, which starts `collect` and runs it to its first
`yield`. Sending `"a"` and `"b"` goes straight through `outer` into
`collect`. Sending `None` makes `collect` return `["a", "b"]`. So
`yield from` evaluates to that list, and `outer` prints it. The loop then
starts a fresh `collect()` for the next batch.

> Try it: send `"c"` and then `None` to `o`. Predict the printed batch.
> Is `"a"` in it?

This delegation is what `async`/`await` grew out of; lesson 8, *asyncio*,
builds on it. `await something` is, underneath, very close to
`yield from something`.

::drill 4

## Optional: when to use it

Coroutines built this way suit **stateful stream processing**: running
statistics, parsers fed one token at a time, protocol state machines that
react to each incoming message. The state lives in ordinary local
variables, with no class needed. For waiting on many network connections
at once, `asyncio` (lesson 8) is the modern tool.

## Your turn

In `coroutines.py`, write four functions:

- `primed(genfunc)` is a decorator. Calling the decorated function creates
  the generator and advances it to its first `yield`, so the caller can
  `send` to it straight away. Use `functools.wraps`, so the decorated
  function keeps its name.
- `running_average()` is a primed coroutine. Each `send(x)` returns the
  average of everything sent so far: after `avg = running_average()`,
  `avg.send(10)` returns `10.0` and `avg.send(20)` returns `15.0`. Two
  separate `running_average()`s keep separate totals.
- `accumulate_until_none()` is a coroutine that is not primed: the caller
  calls `next()` first. It adds up the numbers sent to it. When it is sent
  `None`, it finishes and **returns** the total with `return`. That is the
  value `yield from` hands back to whoever delegated to it.
- `batch_totals(results)` is a primed coroutine that never finishes by
  itself. In a loop, it delegates to a fresh `accumulate_until_none()` with
  `yield from`, and appends the total that comes back to `results`. A test
  checks that its source uses `yield from`. Sending `1`, `2`, `None`, `10`,
  `None` leaves `results` as `[3, 10]`. A `None` with no numbers before it
  is an empty batch, with total `0`.

Press **Run** and try your code at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- `yield` is also an expression: `x = yield value` hands `value` out,
  then receives what `send` passes in.
- Prime a new generator with `next(gen)` before the first `send`; a
  decorator can do it for you.
- `throw` raises an exception at the paused `yield`; `close` raises
  `GeneratorExit`, and `finally` blocks run.
- A generator's `return value` travels in `StopIteration.value`;
  `x = yield from sub()` receives it for you.

Next: lesson 7, *Threads and futures*, runs work at the same time with
threads, locks and thread pools.
