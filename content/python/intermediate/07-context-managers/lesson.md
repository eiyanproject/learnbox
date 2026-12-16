---
title: Context managers
summary: How with works, writing your own with a class or @contextmanager, and cleanup you can rely on.
order: 7
files: [drills.py, contexts.py]
run: python -i contexts.py
hints:
  - "Two are classes with `__enter__` and `__exit__`, and two are `@contextmanager` generators. In every one, the clean-up must run even when the block raises."
  - "`Timer`: `__enter__` records `time.perf_counter()` and returns `self`; `__exit__(self, exc_type, exc, tb)` sets `self.elapsed` and returns `False` so exceptions still propagate."
  - "`changed_dir` with `@contextmanager`: save `os.getcwd()`, `os.chdir(path)`, then `try: yield` / `finally: os.chdir(old)`."
  - "`ignore_errors(*types)`: `try: yield` / `except exception_types: pass`. `except` accepts a tuple of exception classes."
  - "`Transaction`: `__enter__` stores and returns `dict(self.data)`. In `__exit__`, if `exc_type is None`, `self.data.clear()` then `self.data.update(working)`; otherwise leave it. Return `False` either way."
---

## What you'll learn

Many jobs come in pairs: open and close, lock and unlock, change and change
back. A context manager makes sure the second half runs, even when the code
in between raises an error.

After this lesson you can:

- list the steps `with` takes, and when `__exit__` runs;
- write a context manager as a class with `__enter__` and `__exit__`;
- write one as a generator with `@contextmanager`, using `try` / `finally`;
- choose whether an exception from the block is suppressed or passed on.

Builds on: Beginner lesson 10, *Errors and exceptions*, lesson 11, *Files
and data*, lesson 3, *Decorators*, and lesson 4, *Iterators and generators*.

This lesson covers context managers. It does not cover locks for threads
(Advanced lesson 7, *Threads and futures*) or `async with` (Advanced lesson
8, *asyncio*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **context manager** | an object that packages setup and cleanup, used with `with` |
| **setup** / **cleanup** | the first half of a paired job (open, lock) / the second half (close, release) |
| **context manager protocol** | the two special methods `__enter__` and `__exit__` |
| **`__enter__`** | called on entering the `with`; what it returns goes to the name after `as` |
| **`__exit__(exc_type, exc, tb)`** | called on leaving, always; told the exception's type, object and traceback (all `None` if none) |
| **suppress** (swallow) | stop an exception so the program carries on after the `with`; `__exit__` does it by returning a true value |
| **propagate** | let an exception carry on upwards to the caller |
| **`BaseException`** | the parent of every exception, including Ctrl+C's `KeyboardInterrupt` |
| **generator-based context manager** | a generator split at its one `yield`: setup before, cleanup after |
| **current working directory** | the folder relative paths are looked up in |
| **standard output** (stdout) | where `print` writes, normally the terminal |
| **lock** | a guard that lets only one thread at a time into some code |
| **transaction** | changes that are applied all together, or not at all |
| **in place** | changing the caller's own dict rather than a new one |

### Python names and functions

| Name | What it does |
|---|---|
| `with mgr as name:` | calls `__enter__`, runs the block, then always calls `__exit__` |
| `return False` (in `__exit__`) | do not swallow the exception |
| `time.perf_counter()`, `time.sleep(s)` | a clock for intervals; wait `s` seconds |
| `from contextlib import contextmanager` | the decorator that turns a generator into a context manager |
| `try: yield ... finally: ...` | makes the cleanup run even when the block raises |
| `raise` (bare) | re-raises the exception being handled |
| `contextlib.suppress(*exceptions)` | ignores those exception types in its block |
| `contextlib.chdir(path)` | changes directory for the block, then back |
| `contextlib.redirect_stdout(f)` | sends `print` output in the block to `f` |
| `contextlib.ExitStack()`, `stack.enter_context(m)` | manages any number of context managers, closing them all at the end |
| `os.chdir(path)`, `os.getcwd()` | change the current directory; tell you the current one |
| `os.remove(path)` | deletes a file |
| `tempfile.TemporaryDirectory()` | a folder deleted when the `with` ends |
| `except (KeyError, ZeroDivisionError):` | `except` accepts a tuple of exception types |
| `d.copy()`, `d.clear()`, `d.update(other)` | a shallow copy; empty the dict; copy pairs in |

### Errors

| Error | Means |
|---|---|
| `ZeroDivisionError` | the example's error raised inside a `with` block |
| `FileNotFoundError` | removing a file that is not there (suppressed in the example) |
| `KeyboardInterrupt` | Ctrl+C; a `BaseException`, so `with` still cleans up |

---

Many jobs come in pairs: open a file and close it, take a lock and release
it, change a setting and change it back. The second half is often forgotten.
It is also skipped by accident when an exception jumps out of the middle,
before the clean-up line is reached. A **context manager** is an object that
packages both halves. The `with` statement makes sure setup is paired with
cleanup, even when the block raises:

```python
with open("data.txt") as f:
    data = f.read()
# the file is closed here, exception or not
```

You have used this since Beginner lesson 11, *Files and data*. This lesson
shows what `with` actually does, so you can write context managers of your
own.

## The protocol

Any object with two special methods, `__enter__` and `__exit__`, works in a
`with`. When Python runs `with something as name:`, the steps are:

1. Work out `something`, which gives the context manager object.
2. Call its `__enter__()`. Whatever that returns is put in `name` (the
   `as name` part is optional).
3. Run the indented block.
4. Call its `__exit__(...)`, whether the block finished normally or raised.

Printing from each method shows the order:

```pycon
>>> class Noisy:
...     def __enter__(self):
...         print("enter")
...         return "the value for as"
...     def __exit__(self, exc_type, exc, tb):
...         print("exit, exception was:", exc_type)
...         return False
...
>>> with Noisy() as v:
...     print("block got:", v)
...
enter
block got: the value for as
exit, exception was: None
```

And when the block raises, `__exit__` still runs before the error carries on
upwards:

```text
>>> with Noisy():
...     1 / 0
...
enter
exit, exception was: <class 'ZeroDivisionError'>
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

`exit` is printed before the traceback. `__exit__` ran first and was told
which exception happened. It returned `False`, and only then did the error
continue on its way.

> Try it: change `return False` to `return True` in `Noisy`, run the
> `1 / 0` block again, and predict what is printed. Where did the error go?

A useful context manager does real work in those methods. This one measures
how long its block takes:

```pycon
>>> import time
>>> class Timer:
...     def __enter__(self):
...         self.start = time.perf_counter()
...         return self                        # bound to the name after `as`
...     def __exit__(self, exc_type, exc, tb):
...         self.elapsed = time.perf_counter() - self.start
...         return False                       # do not swallow exceptions
...
>>> with Timer() as t:
...     time.sleep(0.1)
...
>>> 0.09 < t.elapsed < 1
True
```

`__enter__` returns `self`, so `t` is the `Timer` object itself. After the
block, `t.elapsed` holds the seconds taken: a little over 0.1 here. The
exact number varies, which is why the example checks a range instead of
printing it.

`__exit__` receives three arguments describing what happened in the block:
the exception's type, the exception object, and its traceback. When the
block finished normally, all three are `None`. Its return value decides what
happens next. If it returns a true value, the exception is **suppressed**.
It stops there, and the program carries on after the `with` as if nothing
had gone wrong. Return `False` (or nothing, which is `None` and also false)
unless suppressing is the point. Otherwise errors vanish without a trace.

Roughly, `with` does this:

```python
mgr = Timer()
value = mgr.__enter__()
try:
    ...block...
except BaseException as e:
    if not mgr.__exit__(type(e), e, e.__traceback__):
        raise
else:
    mgr.__exit__(None, None, None)
```

This is a sketch, not something to run: `...block...` stands for your code.
`BaseException` is the parent of every exception, including Ctrl+C's
`KeyboardInterrupt`, so the clean-up runs whatever went wrong. A bare
`raise` inside `except` re-raises the exception being handled.

::drill 1

## @contextmanager

Writing a class with two special methods is a lot of ceremony for a short
job. The `contextlib` module can turn a generator function into a context
manager instead. The function's code is split at its single `yield`:

- the code **before** `yield` is the setup, run on entering the `with`;
- the value it yields is what `as` receives;
- the code **after** `yield` is the cleanup, run on leaving the `with`.

```pycon
>>> from contextlib import contextmanager
>>> @contextmanager
... def tag(name):
...     print(f"<{name}>")
...     try:
...         yield name.upper()
...     finally:
...         print(f"</{name}>")
...
>>> with tag("p") as t:
...     print("inside, got", t)
...
<p>
inside, got P
</p>
```

The `try` / `finally` matters. If the `with` block raises, the exception is
raised inside the generator **at the `yield`**, as if the `yield` line
itself had failed. Without `finally`, the lines after `yield` would be
skipped. The cleanup would never run, which is exactly what a context
manager exists to prevent. Writing `try: yield` / `finally: cleanup` makes the cleanup run
either way.

A real one looks the same, with real setup and cleanup in place of the
prints. This is a fragment: `connect` stands for whatever opens your
database.

```python
@contextmanager
def opened_db(path):
    conn = connect(path)
    try:
        yield conn
    finally:
        conn.close()
```

To suppress an exception in a generator-based context manager, catch it
around the `yield` with `try` / `except` instead of letting it pass through.

> Try it: remove the `try` and `finally` lines from `tag`, keeping the
> prints. Predict what `with tag("p"): 1 / 0` prints, then check.

::drill 2

## Optional: ready-made tools in contextlib

The module ships with several context managers for common needs:

- `suppress(*exceptions)` ignores the listed exception types inside its
  block. It is a short, explicit form of `try` / `except ...: pass`.
- `chdir(path)` changes the current directory for the block and changes it
  back afterwards.
- `redirect_stdout(f)` sends everything `print`ed in the block to `f`
  instead of the terminal.
- `ExitStack()` manages a number of context managers that is only known
  while the program runs, such as one open file per item in a list. It
  closes them all at the end.

```pycon
>>> import os
>>> from contextlib import suppress
>>> with suppress(FileNotFoundError):
...     os.remove("no-such-file.tmp")      # would raise; suppressed instead
...
>>> print("carried on")
carried on
```

`ExitStack` in use. This is a fragment: `paths` is a list of file names.

```python
from contextlib import ExitStack

with ExitStack() as stack:                 # a dynamic number of managers
    files = [stack.enter_context(open(p)) for p in paths]
    # every file is open here
# and every file is closed here
```

## Optional: common uses

Context managers fit anything shaped like "do X, and always undo it". Some
examples: locks in threaded code (`with lock:`), temporary directories
(`tempfile.TemporaryDirectory()`), database transactions, and changing and
restoring global state. Whenever you write a `try` / `finally` whose only
job is to undo something, consider making it a context manager. Every
caller then gets the clean-up for free.

## Your turn

In `contexts.py`, write four context managers:

- `Timer` is a class. After the block, its `.elapsed` holds the seconds
  taken, as a float. Exceptions from the block must not be swallowed, and
  `.elapsed` must be set even when the block raises.
- `changed_dir(path)` is a `@contextmanager` that switches the current
  working directory to `path` (`os.chdir`) for the block. It **always**
  switches back to the directory it started in, even if the block raises.
  `os.getcwd()` tells you the current one.
- `ignore_errors(*exception_types)` suppresses only the given exception
  types. `with ignore_errors(KeyError, ZeroDivisionError):` hides those
  two; any other exception passes through as normal.
- `Transaction(data)` is a class. `with Transaction(d) as working:` hands
  out a copy of the dict, and the block changes the copy, so `d` does not
  change during the block. If the block finishes normally, `d` is updated
  to match the copy exactly, including keys the block deleted. If it
  raises, `d` is left as it was and the exception is passed on. Update `d`
  itself, in place: the caller still holds that same dict.

Press **Run** and try `with Timer() as t:` at the `>>>` prompt, then
**Check**. You pass when every test passes.

## Key points

- `with x as v:` calls `x.__enter__()`, puts its result in `v`, runs the
  block, then calls `x.__exit__(...)`, whether the block raised or not.
- `__exit__` gets the exception's type, object and traceback, or three
  `None`s; returning a true value suppresses the exception.
- `@contextmanager` splits a generator at its `yield`: setup before,
  cleanup after, and the yielded value goes to `as`.
- Put the `yield` in `try` / `finally`, or the cleanup is skipped when the
  block raises.

Next: lesson 8, *Modules and packages*, shows how Python finds and loads
the code you `import`, and how to split your own code into files.
