---
title: Iterators and generators
summary: The iterator protocol, yield, lazy pipelines, and the itertools toolbox.
order: 4
files: [drills.py, generators.py]
run: python -i generators.py
hints:
  - "Each function except `take` is a generator: a `def` with `yield` in it. `yield` hands out one value and pauses until the next one is asked for."
  - "`countdown(n)`: `while n > 0: yield n; n -= 1`. `fibonacci()` is an infinite `while True` loop that yields `a`, then moves on with `a, b = b, a + b`."
  - "`read_records(lines)`: loop, `line = line.strip()`, skip `not line or line.startswith(\"#\")` with `continue`, then `yield line.split(\",\")`."
  - "`take(n, iterable)` is `list(itertools.islice(iterable, n))`."
  - "`chunked`: keep a list, append each item, and `yield` it (then start a new one) when it reaches `size`. After the loop, yield what is left if it is not empty."
---

## What you'll learn

A `for` loop works on lists, strings, dicts, files and ranges through one
mechanism. Plug into it with a generator, and you can process a file bigger
than your memory, or a sequence that never ends.

After this lesson you can:

- explain what `iter()`, `next()` and `StopIteration` do in a `for` loop;
- write a generator function with `yield`, and say when its body runs;
- build a lazy pipeline that reads only as much as it needs;
- take the first few items of any iterator with `itertools.islice`.

Builds on: Beginner lesson 6, *Loops*, lesson 9, *Comprehensions*, and
lesson 11, *Files and data*.

This lesson covers iterators and generators. It does not cover the
`collections` types (lesson 5, *The collections toolbox*) or sending values
into a generator (Advanced lesson 6, *Generators in depth*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **iterable** | anything a `for` loop can go through: lists, strings, dicts, sets, files, ranges |
| **iterator** | the object that hands out an iterable's items one by one and remembers its position; once used up, it stays used up |
| **iterator protocol** | `iter()` gives an iterator, `next()` gives the next item, `StopIteration` means none are left |
| **generator function** | a function containing `yield`; calling it returns a generator instead of running the body |
| **generator** | an iterator made by a generator function or a generator expression |
| **lazy** | working out values only when they are asked for |
| **pause** / **resume** | a generator stops at each `yield` with its local variables kept, and carries on from there at the next `next()` |
| **infinite generator** | one that never ends, such as `while True: yield n`; never pass it to `list()` |
| **generator expression** | a comprehension in round brackets: `(n * n for n in range(5))` |
| **stop early** | `any` and `all` return as soon as the answer is known |
| **pipeline** | generators chained so each stage pulls from the one before; only one item in memory at a time |
| **recursion** | a function calling itself, here for each nested list |
| **run** | neighbouring equal items, as `groupby` groups them |
| **combination** (product) | every way of picking from the given items |
| **Fibonacci sequence** | `0, 1, 1, 2, 3, 5, ...`: each number the sum of the two before |
| **chunk** | a group of `size` items |

### Python keywords and functions

| Name | What it does |
|---|---|
| `iter(iterable)` | gives an iterator |
| `next(iterator)` | the next item; raises `StopIteration` at the end |
| `yield value` | hands out a value and pauses the generator |
| `yield from iterable` | yields every value of another iterable |
| `while True:` | loops forever, unless something stops it |
| `map(function, iterable)` | an iterator applying the function to each item |
| `list(iterator)` | collects every remaining item |
| `sum`, `max`, `min`, `"".join` | consume a sequence once |
| `any(...)`, `all(...)` | true if at least one value is true; true only if every value is |
| `isinstance(item, list)` | `True` if the item is a list |
| `__iter__`, `__next__` | the special methods `iter()` and `next()` call, for writing an iterator by hand |
| `import itertools as it` | imports `itertools` under the shorter name `it` |
| `it.count(start)`, `it.cycle(items)` | count up forever; repeat items forever |
| `it.islice(iterator, n)` | the first `n` items of any iterator |
| `it.chain(a, b)` | `a` then `b` as one sequence |
| `it.takewhile(test, items)` | items while the test passes, stopping at the first failure |
| `it.accumulate(items)` | running totals |
| `it.groupby(items)` | `(key, run)` pairs for runs of equal neighbouring items |
| `it.pairwise(items)` | each item with the one after it |
| `it.product("ab", repeat=2)` | every combination of two picks |
| `line.strip()`, `line.startswith("#")`, `line.split(",")` | trim spaces; check the start; break at commas |
| `open("huge.log")` | a file, which is itself an iterator of lines |

### Errors

| Error | Means |
|---|---|
| `StopIteration` | the iterator has no items left; a `for` loop catches it and ends |

---

A `for` loop works on lists, strings, dicts, files, ranges and more. This
lesson shows the single mechanism behind all of them, and how to plug your
own code into it. The payoff is **generators**: functions that produce a
sequence of values one at a time, on demand.

## The iterator protocol

A `for` loop works on anything **iterable**: any object that can hand out
its items one after another. Lists, strings, dicts, sets, files and ranges
are all iterable.

The handing out is done by a second kind of object, an **iterator**. You get
one by passing an iterable to `iter()`. You ask it for the next item with
`next()`. When there are no items left, `next()` raises `StopIteration`.
That rule, and nothing more, is called the **iterator protocol**:

```pycon
>>> it = iter([10, 20])     # ask the iterable for an iterator
>>> next(it)
10
>>> next(it)
20
>>> next(it)                # a for loop ends here
Traceback (most recent call last):
  ...
StopIteration
```

A `for` loop does exactly this for you. `for x in items:` works like this:

1. Call `iter(items)` once, to get an iterator.
2. Call `next()` on it, and put the result in `x`.
3. Run the loop body.
4. Go back to step 2. When `next()` raises `StopIteration`, the loop
   catches it and ends quietly.

The difference between the two kinds of object matters. A list is iterable
but is not itself an iterator. You can loop over it as often as you like,
because each loop gets a fresh iterator that starts at the beginning. An
**iterator** remembers its position and hands out one value per `next()`.
Once used up, it stays used up.

`map(function, iterable)` is a built-in that gives you an iterator. It
applies the function to each item as that item is asked for. Being an
iterator, it can only be gone through once:

```pycon
>>> squares = map(lambda x: x * x, [1, 2, 3])
>>> list(squares)
[1, 4, 9]
>>> list(squares)   # already used up
[]
```

The second `list()` gets nothing, and no error either. The iterator is at
its end, so it raises `StopIteration` at once, and `list()` treats that as
"no items". This catches people out when they loop over the same iterator
twice. If you need the values more than once, store them in a list first.

> Try it: make `it = iter("hey")` and call `next(it)` four times. Predict
> each result first. Then try `next(iter([1, 2]))` twice: why is it 1 both
> times?

::drill 1

## Generators

Writing an iterator by hand means writing a class that keeps track of where
it is. A generator gets you the same thing from an ordinary-looking function.

A function containing `yield` anywhere in its body is a **generator
function**. Calling it does not run the body; it returns a **generator**, a
kind of iterator. The body then runs **lazily**: only as far as it must, a
piece at a time, as values are asked for:

1. Calling `countdown(3)` creates the generator. None of the body runs yet.
2. The first `next()` runs the body from the top until it reaches a `yield`.
   The value after `yield` is handed out, and the function **pauses** there,
   with all its local variables kept as they are.
3. The next `next()` resumes from exactly that point, straight after the
   `yield`, and runs on to the next `yield`.
4. When the body reaches its end (or a `return`), the generator raises
   `StopIteration`, and any loop over it finishes.

```pycon
>>> def countdown(n):
...     print("starting")
...     while n > 0:
...         yield n
...         n -= 1
...
>>> g = countdown(3)     # nothing printed yet
>>> next(g)              # runs the body as far as the first yield
starting
3
>>> list(g)              # carries on from where it paused
[2, 1]
```

`"starting"` was printed by the first `next()`, not by `countdown(3)`. That
is the laziness. `list(g)` then called `next()` until the generator
finished, collecting 2 and 1.

Local variables survive between `yield`s: `n` keeps its value while the
function is paused. That is what makes generators so convenient. The
alternative is a class with `__iter__` and `__next__` methods, the special
methods `iter()` and `next()` call. It has to store its position in
attributes by hand.

> Try it: predict what `list(countdown(2))` prints, including the
> `"starting"` line, then run it. What does a second `list(g)` give?

::drill 2

## Why lazy matters

A generator produces values only when asked, so it never needs to hold the
whole sequence at once. That lets it handle streams that do not fit in
memory, or that never end at all. This one counts upwards forever:

```pycon
>>> def naturals():
...     n = 1
...     while True:
...         yield n
...         n += 1
...
>>> nums = naturals()
>>> next(nums), next(nums), next(nums)
(1, 2, 3)
```

`while True` would freeze an ordinary function, but here each `yield`
pauses it, so it only runs as far as you ask. Do not call
`list(naturals())`, though. `list` asks for every value, and there is no
last one, so it would run until the computer ran out of memory.

::drill 3

## Generator expressions

A comprehension with **round** brackets is a generator rather than a list. It
builds nothing up front and produces each value as it is asked for:

```python
[n * n for n in range(1_000_000)]     # a list: a million values, all in memory
(n * n for n in range(1_000_000))     # a generator: nothing yet
```

You can see the difference at the prompt. The generator is shown as an
object rather than as values, because it has not worked any out yet:

```pycon
>>> gen = (n * n for n in range(5))
>>> gen
<generator object <genexpr> at 0x...>
>>> list(gen)
[0, 1, 4, 9, 16]
```

(The `0x...` is a memory address, which is different every time.)

Functions that go through a sequence once, such as `sum`, `any`, `all`,
`max`, `min` and `"".join`, take one directly. The extra brackets can be
dropped when it is the only argument:

```pycon
>>> sum(n * n for n in range(1000))
332833500
>>> log = ["INFO start", "ERROR disk full", "INFO stop"]
>>> any(line.startswith("ERROR") for line in log)
True
>>> all(line.startswith("INFO") for line in log)
False
```

`any` is true if at least one value is true, and `all` only if every value
is.

`any` and `all` also **stop early**. `any` returns as soon as something is
true. On a million-line log that matches on line 3, only three lines are
ever read. With a list comprehension you would have built the whole million
first.

Generators compose into **pipelines**, each stage pulling from the one
before. This is the shape of a real log-processing script. It is a fragment:
it needs a `huge.log` file to run.

```python
import itertools

lines = open("huge.log")                             # a file is an iterator of lines
errors = (l for l in lines if "ERROR" in l)          # generator expression
fields = (l.split("|") for l in errors)
first_ten = itertools.islice(fields, 10)             # stops reading after 10 matches
```

None of these lines reads anything. They only connect the stages. Work
starts when something asks `first_ten` for a value. It asks `fields`, which
asks `errors`, which reads lines from the file until one contains `ERROR`.
The single matching line travels back up the chain. After ten matches,
`islice` stops asking, so the rest of the file is never read. However big the
file, only one line is in memory at a time.

The same pipeline works on a list standing in for the file:

```pycon
>>> import itertools
>>> lines = ["ok|1", "ERROR|disk", "ok|2", "ERROR|net", "ERROR|cpu"]
>>> errors = (l for l in lines if "ERROR" in l)
>>> fields = (l.split("|") for l in errors)
>>> list(itertools.islice(fields, 2))
[['ERROR', 'disk'], ['ERROR', 'net']]
```

> Try it: add `print("read", l)` to the pipeline by writing `errors` as a
> generator function instead. Predict how many lines it reads for
> `islice(fields, 2)`, then check.

::drill 4

## Optional: yield from

`yield from something` yields every value from another iterable, one by
one, as if you had written `for x in something: yield x`. It is handy when
a generator calls itself, as this one does for each nested list:

```python
def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

print(list(flatten([1, [2, [3, 4]], 5])))
```

```output
[1, 2, 3, 4, 5]
```

For the inner list `[2, [3, 4]]`, `flatten` calls itself. It passes every
value that inner call yields on to the outer caller, so the values come out
in order however deep the nesting goes.

## Optional: itertools highlights

The `itertools` module is a toolbox of ready-made iterators for common jobs.
Each of these returns an iterator; `list()` shows what it produces. (`import
itertools as it` imports the module under the shorter name `it`.)

```pycon
>>> import itertools as it
>>> list(it.islice(it.count(10), 5))    # count(10) goes 10, 11, 12... forever;
[10, 11, 12, 13, 14]
>>> list(it.islice(it.cycle("ab"), 5))  # islice takes the first few of any iterator
['a', 'b', 'a', 'b', 'a']
>>> list(it.chain([1, 2], [3]))
[1, 2, 3]
>>> list(it.takewhile(lambda x: x < 5, [1, 4, 6, 2]))   # stops at the first fail
[1, 4]
>>> list(it.accumulate([1, 2, 3]))      # running totals
[1, 3, 6]
>>> [(key, len(list(run))) for key, run in it.groupby("aaabcc")]
[('a', 3), ('b', 1), ('c', 2)]
>>> list(it.pairwise([1, 2, 3]))
[(1, 2), (2, 3)]
>>> ["".join(p) for p in it.product("ab", repeat=2)]
['aa', 'ab', 'ba', 'bb']
```

What each one does:

- `count(start)` counts up forever, and `cycle(items)` repeats its items
  forever. Both are infinite, so they are always paired with something that
  stops, such as `islice`.
- `islice(iterator, n)` takes the first `n` items, like slicing a list with
  `[:n]`, but it works on any iterator, including infinite ones.
- `chain(a, b)` runs through `a` and then `b`, as one sequence.
- `takewhile(test, items)` hands out items while the test passes, and stops
  for good at the first one that fails. The `2` at the end is never reached,
  even though it is less than 5.
- `accumulate(items)` gives running totals: 1, then 1 + 2, then 1 + 2 + 3.
- `groupby(items)` gives `(key, run)` pairs, one per run of equal items
  next to each other. `run` is itself an iterator over that run.
- `pairwise(items)` gives each item together with the one after it.
- `product("ab", repeat=2)` gives every combination of two picks from `"ab"`.

`groupby` only groups **neighbouring** equal keys. Sort first if equal
items can be apart:

```pycon
>>> [key for key, run in it.groupby("abab")]      # no two equal letters touch
['a', 'b', 'a', 'b']
>>> [key for key, run in it.groupby(sorted("abab"))]
['a', 'b']
```

## Your turn

In `generators.py`, write each of these as a generator function (using
`yield`), except `take`, which returns a list:

- `countdown(n)` yields `n`, `n - 1`, ... down to `1`: `countdown(3)`
  yields `3`, `2`, `1`, and `countdown(0)` yields nothing at all.
- `read_records(lines)` strips the spaces from each line first. It skips the
  line if it is now blank or starts with `#`; otherwise it splits the line
  at the commas and yields the fields as a list. The lines `"a,b"`, `""`,
  `" # note"` and `" c,d "` yield `["a", "b"]` and then `["c", "d"]`. It
  must be lazy: yield each record as soon as its line has been read. A test
  feeds it a generator that fails if it is read too far.
- `fibonacci()` yields `0, 1, 1, 2, 3, 5, ...` forever, each number the sum
  of the two before it.
- `take(n, iterable)` returns a **list** of the first `n` items. It must
  work on infinite generators: `take(5, fibonacci())` is `[0, 1, 1, 2, 3]`.
  So it cannot turn the whole iterable into a list first. With fewer than
  `n` items, it returns all of them: `take(5, [1, 2])` is `[1, 2]`.
- `chunked(iterable, size)` yields lists of `size` items, and the last may
  be shorter: `chunked(range(5), 2)` yields `[0, 1]`, `[2, 3]`, `[4]`. It
  must work on iterators that cannot be sliced or measured with `len()`, so
  collect items as you loop.

Press **Run** and try `take(10, fibonacci())` at the `>>>` prompt, then
**Check**. You pass when every test passes.

## Key points

- A `for` loop calls `iter()` once, then `next()` until `StopIteration`; an
  iterator can be gone through only once.
- A function with `yield` returns a generator. Its body runs only when a
  value is asked for, and pauses at each `yield` with its variables kept.
- Generators chained into a pipeline read one item at a time, so they can
  handle huge or endless input.
- `itertools.islice(iterator, n)` takes the first `n` items of any
  iterator, even an infinite one.

Next: lesson 5, *The collections toolbox*, covers `Counter`,
`defaultdict`, `deque` and the other ready-made containers.
