---
title: Decorators
summary: Wrap functions to add behaviour, keep their identity with functools.wraps, and write decorators that take arguments.
order: 3
files: [drills.py, decorators.py]
run: python -i decorators.py
hints:
  - "Every decorator here has the same shape: `def deco(func): @functools.wraps(func) def wrapper(*args, **kwargs): ... return func(*args, **kwargs); return wrapper`."
  - "`count_calls`: store the count on the wrapper itself, `wrapper.calls = 0`, and `wrapper.calls += 1` inside."
  - "`uppercase_result`: the wrapper returns `func(*args, **kwargs).upper()`."
  - "`retry(times)` has three levels: `retry(times)` returns a decorator, which returns a wrapper. Loop `for _ in range(times)`, `try: return func(...)`, remember the exception in `except`, and raise it after the loop."
  - "`memoize`: a dict keyed by `args`; `if args not in cache: cache[args] = func(*args)`, then `return cache[args]`."
---

## What you'll learn

Timing, logging, retrying and caching are needed by many functions, but they
are not what any one function is for. A decorator lets you write that extra
behaviour once and add it to any function with one line.

After this lesson you can:

- read `@name` and say what it does to the function it decorates;
- write a decorator that wraps any function, keeping its name with
  `functools.wraps`;
- keep state between calls on the wrapper;
- write a decorator that takes arguments, with its three levels.

Builds on: lesson 1, *Functions in depth* (`*args`, `**kwargs`, functions as
values), lesson 2, *Scope and closures*, and Beginner lesson 10, *Errors and
exceptions*.

This lesson covers function decorators. It does not cover `@property` and
the other class decorators (Advanced lesson 1, *Inheritance, properties and
ABCs*) or `@contextmanager` (lesson 7, *Context managers*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **decorator** | a function that takes a function and returns a replacement for it, usually one that does something extra |
| **`@` syntax** | `@timer` before a `def` means `f = timer(f)` after defining it |
| **wrapper** | the inner function a decorator returns; it runs on every call and calls the original |
| **closure** | a function that remembers variables from where it was defined; the wrapper remembers `func` |
| **`...`** (Ellipsis) as a body | a placeholder that does nothing, like `pass` |
| **`*args, **kwargs`** | accept any arguments and pass them straight on, so the decorator fits any function |
| **metadata** | what describes a function: its `__name__`, docstring, `__wrapped__` |
| **state** | data kept between calls, here as an attribute on the wrapper |
| **decorator with arguments** | `@repeat(3)`: a call that returns the decorator, so three levels: arguments, function, call |
| **`_`** | the conventional name for a value you do not need |
| **stacking** | several decorators on one function; applied bottom up, the outermost runs first |
| **retry** | calling again after a failure |
| **memoize** (cache) | remember the result for each set of arguments and return it without running the body again |
| **re-raise** | let the exception being handled carry on to the caller |
| **generator** | a function that hands out values one at a time (a later lesson) |

### Python names and functions

| Name | What it does |
|---|---|
| `import functools`, `import time` | bring in those standard modules |
| `@functools.wraps(func)` | copies the original's name and docstring onto the wrapper and sets `__wrapped__` |
| `time.perf_counter()` | a clock for measuring short intervals; subtract two readings for seconds |
| `func.__name__` | the name a function was defined with |
| `wrapper.calls = 0` | sets an attribute on a function object |
| `for _ in range(n):` | repeats `n` times |
| `raise` (bare, inside `except`) | re-raises the exception being handled |
| `try` / `except Exception` | catch any ordinary error |
| `@functools.cache`, `@functools.lru_cache` | remember results (`lru_cache` keeps a limited number) |
| `@property`, `@staticmethod`, `@classmethod` | change how a method behaves (Advanced section) |
| `@dataclasses.dataclass` | writes `__init__`, `__repr__` and `__eq__` for a class |
| `@contextlib.contextmanager` | turns a generator into something usable with `with` |
| `s.upper()` | the string in upper case |
| `help(f)` | shows a function's docstring, which needs `wraps` to stay correct |

---

Say you want to time ten different functions, or log every call to them,
or retry them when they fail. You could paste the same few lines into each
one. Then the extra code is mixed in with what each function is really
for, and repeated ten times. A **decorator** lets you write that extra
behaviour once and apply it to any function with a single line.

A decorator is a function that takes a function and returns a replacement
for it. The replacement usually does something extra and calls the original
along the way. This builds on the last two lessons. Functions are values
that can be passed and returned, and an inner function can remember the
function it was given.

The `@` syntax, placed on the line before a `def`, is shorthand:

```python
@timer
def build_report(): ...

# is exactly
def build_report(): ...
build_report = timer(build_report)
```

The function is defined as normal, then passed to `timer`, and whatever
`timer` returns is stored under the name `build_report`. From then on, every
call to `build_report()` is a call to that replacement. (`...` as a function
body is a placeholder that does nothing, like `pass`.)

## Writing one

```python
import functools
import time

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.3f}s")
        return result
    return wrapper


@timer
def slow_sum(n):
    return sum(range(n))

print(slow_sum(10_000_000))
```

Running it prints something like this. The time depends on the machine, so
yours will differ:

```text
slow_sum took 0.142s
49999995000000
```

The timing line comes first because `wrapper` prints it as soon as the
original function finishes. Only then does it return the result to the
`print` that called it.

`timer` runs once, when the decorated function is defined. It does not time
anything itself; it builds `wrapper` and returns it. `wrapper` is what runs
on every call. It notes the time, calls the original function, and prints
how long that took. Then it hands back the original's result.
`time.perf_counter()` is a clock for measuring short intervals. One reading
means nothing on its own, but the difference between two is a precise
number of seconds. `func.__name__` is the name the function was
defined with, so the message says which function was timed.

The important details:

- `wrapper(*args, **kwargs)` accepts any arguments and passes them on
  unchanged, so the decorator works on any function.
- Always `return` the result of calling `func(...)`, or the decorated function
  returns `None` and anyone using its result gets nothing.
- `wrapper` is a closure: it remembers `func`, the original function, even
  though `timer` has long since returned.
- `@functools.wraps(func)` is itself a decorator, applied to `wrapper`. The
  next section shows what it is for.

> Try it: run the `timer` example, then remove `return result` from
> `wrapper`. Predict what `print(slow_sum(10))` shows now, and check.

::drill 1

## functools.wraps

After decorating, the name `build_report` refers to `wrapper`, a different
function. Without `functools.wraps`, the function's name and docstring now
describe the wrapper instead:

```python
import functools

def plain(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

def wrapped(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@plain
def build_report(): ...

@wrapped
def build_summary(): ...

print(build_report.__name__)     # without wraps
print(build_summary.__name__)    # with wraps
```

```output
wrapper
build_summary
```

`wraps` copies the name, docstring and a few other details from the original
onto the wrapper. It also sets `__wrapped__` on the wrapper to point at the
original. Debuggers, `help()`, error messages and test tools rely on these.
Without them, every decorated function in a traceback would be called
`wrapper`. It costs one line, so always use it.

::drill 2

## Attaching state

Functions are objects, so you can set attributes on them as on any object.
A wrapper can use that to carry state between calls:

```python
def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper
```

`wrapper.calls = 0` runs once, when the decorator is applied. `wrapper.calls
+= 1` runs on every call. Because the decorated name *is* `wrapper`, the
count can be read from outside. After decorating `greet` with this and
calling it twice, `greet.calls` is 2. With an attribute, no `nonlocal` is
needed, and the caller can see the count.

::drill 3

## Decorators with arguments

This is the one that catches people out, so build it up one level at a
time.

Every decorator so far had **two** levels: a decorator that takes a function, and a
wrapper inside it. But `@repeat(3)` is not a decorator - it is a **call**.
Python evaluates `repeat(3)` first, and whatever comes back is then used as the
decorator:

```python
@repeat(3)
def ping(): print("ping")

# is exactly
def ping(): print("ping")
ping = repeat(3)(ping)          # note the two sets of brackets
```

So `repeat(3)` has to *return a decorator*, which means one more level. Three
functions, each with one job:

```python
import functools

def repeat(n):                              # 1. takes the ARGUMENTS
    def decorator(func):                    # 2. takes the FUNCTION
        @functools.wraps(func)
        def wrapper(*args, **kwargs):       # 3. takes the CALL's arguments
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper                      # 2 returns 3
    return decorator                        # 1 returns 2

@repeat(3)
def ping():
    print("ping")

ping()
```

```output
ping
ping
ping
```

Read the returns from the bottom up: `repeat` returns `decorator`,
`decorator` returns `wrapper`, and `wrapper` is what `ping` becomes. Each
level closes over what the level outside it was given. `wrapper` can still
see `n`, two levels out, because it is a closure.

`for _ in range(n)` uses `_` as the loop variable, the usual name for "a
value I do not need". The loop only exists to repeat `n` times.

The shape is always the same, and it is worth memorising as a shape:
arguments, then function, then call. When a decorator with arguments goes
wrong, one of the three levels is usually missing. Or a level returns the
wrong one of the other two.

> Try it: change `@repeat(3)` to `@repeat` and predict what happens when
> the file runs. Which level does `ping` land in?

::drill 4

## Optional: stacking

Several decorators can be applied to one function by stacking them, one per
line. They are applied from the bottom up, starting with the one nearest the
`def`:

```python
@a
@b
def f(): ...          # f = a(b(f)): the decorator nearest the function applies first
```

So `b` wraps the original `f`, and `a` wraps the result of that. When the
final function is called, `a`'s wrapper runs first, as the outermost layer.
It calls into `b`'s wrapper, which calls the real `f`. The order can
matter: timing a function that is cached gives a different answer from
caching a function that is timed.

You can watch the order with two decorators that label what they wrap:

```python
def a(func):
    return lambda: "a(" + func() + ")"

def b(func):
    return lambda: "b(" + func() + ")"

@a
@b
def f():
    return "f"

print(f())
```

```output
a(b(f))
```

## Optional: in the standard library

Python ships with many decorators. A few you will meet often:

- `@functools.cache` and `@functools.lru_cache`: remember results, as the
  `memoize` exercise in *Your turn* does (`lru_cache` keeps only a limited number).
- `@property`, `@staticmethod` and `@classmethod`: change how a method in a
  class behaves (Advanced section).
- `@dataclasses.dataclass`: writes `__init__`, `__repr__` and `__eq__` for a
  class, as you saw at the end of the Beginner section. (A decorator can be
  applied to a class as well as to a function.)
- `@contextlib.contextmanager`: turns a generator into something you can use
  with `with` (a later lesson in this section).


## Your turn

In `decorators.py`, write four decorators, using `functools.wraps` in each:

- `count_calls` gives the decorated function a `.calls` attribute that
  starts at `0` and goes up by one every time it is called. After two calls
  of a decorated `add`, `add.calls` is `2`.
- `uppercase_result` calls the function and returns its string result in
  upper case.
- `retry(times)` is a decorator with arguments, so it has three levels,
  used as `@retry(3)`. The wrapper calls the function, and if it raises an
  exception, calls it again, up to `times` calls in total. It returns the
  first result that comes back without an exception. If every call raises,
  it raises the last exception to the caller.
- `memoize` remembers the result for each set of positional arguments. The
  second time the function is called with the same arguments, it returns
  the remembered result without running the function body again. Inside the
  wrapper, `args` is a tuple, and tuples can be dict keys. A dict from
  `args` to result is all the memory you need.

Press **Run**, decorate a small function of your own at the `>>>` prompt,
then **Check**. You pass when every test passes.

## Key points

- `@deco` on a `def` means `f = deco(f)`: the name now refers to whatever
  the decorator returned.
- A decorator returns a `wrapper(*args, **kwargs)` that calls `func` and
  returns its result; `@functools.wraps(func)` keeps the original's name
  and docstring.
- An attribute on the wrapper, such as `wrapper.calls`, keeps state between
  calls and is visible to the caller.
- A decorator with arguments has three levels: arguments, then function,
  then call.

Next: lesson 4, *Iterators and generators*, shows how `for` really works,
and how to write sequences that produce their values one at a time.
