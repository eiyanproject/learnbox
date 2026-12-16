---
title: Recursion and algorithms
summary: Think recursively, memoise overlapping work, search sorted data in O(log n), and reason about complexity.
order: 10
files: [drills.py, algorithms.py]
run: python -i algorithms.py
hints:
  - "For each recursive function, write the base case first (what is the answer for the smallest input?), then the case that calls itself on something smaller."
  - "`flatten`: for each item, `if isinstance(item, list): result.extend(flatten(item))`, else append it."
  - "`binary_search`: keep `lo, hi = 0, len(items) - 1`; while `lo <= hi`, compare `items[mid]` with the target and move one bound past `mid`."
  - "`permutations(items)`: the base case `[]` gives `[[]]`. For each index `i`, take `items[i]` as the first item and put it in front of every permutation of the rest, `items[:i] + items[i+1:]`."
  - "`count_paths(rows, cols)`: decorate it with `@functools.cache`; a 1-row or 1-column grid has one path; otherwise return `count_paths(rows - 1, cols) + count_paths(rows, cols - 1)`."
---

## What you'll learn

Some problems are easiest to describe through a smaller copy of themselves,
such as nested lists or folders. Recursion turns that description into
code. Knowing how work grows with the input tells you whether that code
will stay fast.

After this lesson you can:

- write a recursive function with a base case and a smaller recursive case;
- make overlapping recursive calls fast by caching them with
  `functools.cache`;
- say how the work of a piece of code grows, in Big-O terms;
- write binary search on a sorted list, and say why it needs sorted data.

Builds on: lesson 3, *Decorators* (`memoize`), lesson 5, *The collections
toolbox* (`bisect`), and Beginner lesson 7, *Lists and tuples*.

This lesson covers recursion, caching, Big-O and binary search. It does not
cover measuring real speed (Advanced lesson 10, *Performance*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **recursion** | a function solving a problem by calling itself on a smaller version of it |
| **base case** | the input a recursive function answers directly, without calling itself |
| **recursive case** | the call on a smaller input, so every chain of calls reaches the base case |
| **factorial** (`n!`) | `1 * 2 * ... * n`; also the number of orderings of `n` items |
| **frame** | one waiting call kept in memory: its local variables and where it had got to |
| **recursion limit** | how deep calls may go, about 1000 by default |
| **recursive data** | data containing smaller data of the same shape: nested lists, trees, folders |
| **Fibonacci numbers** | 0, 1, 1, 2, 3, 5, 8, ...: each the sum of the two before |
| **overlapping subproblems** | the same smaller problem solved again and again |
| **memoisation** | remembering each result the first time and reusing it |
| **dynamic programming** | solving each overlapping subproblem once and storing the answer |
| **Big-O notation** | how the work grows as the input size `n` grows, ignoring constant factors |
| **`O(1)`, `O(log n)`, `O(n)`, `O(n log n)`, `O(n²)`** | constant; logarithmic (one more step when `n` doubles); linear; a bit more than linear (good sorting); quadratic (four times the work when `n` doubles) |
| **membership test** | `x in collection`: `O(n)` on a list, `O(1)` on a set |
| **binary search** | on sorted data, compare with the middle and discard the half that cannot hold the target |
| **bounds** (`lo`, `hi`) | the first and last positions still in play |
| **permutation** | one ordering of the items |
| **backtracking** | trying choices one at a time and undoing them to try the next |
| **grid path** | a route from the top-left square to the bottom-right, moving right or down |

### Python names and functions

| Name | What it does |
|---|---|
| `isinstance(item, list)` | `True` if the item is a list |
| `result.extend(other)` | appends every item of `other` to the list |
| `sys.getrecursionlimit()` | the recursion limit |
| `global calls` | lets a function reassign a module-level counter (only for counting here) |
| `from functools import cache`, `@cache` | remembers each call's result by its arguments |
| `(lo + hi) // 2` | the middle position |
| `items[:i] + items[i+1:]` | the list without the item at `i` |
| `bisect`, `.index(` | ready-made searches the exercise forbids |
| `itertools.permutations` | the standard-library version of `permutations` |
| `x.is_dir()`, `x.stat().st_size`, `folder.iterdir()` | `Path` methods: is it a folder; a file's size in bytes; the folder's contents |

### Errors

| Error | Means |
|---|---|
| `RecursionError` | calls went past the recursion limit, often from a missing base case |

---

Some problems are easiest to describe in terms of a smaller version of
themselves. "The total size of a folder is the size of its files plus the
total size of each folder inside it." "The factorial of 5 is 5 times the
factorial of 4." This lesson turns that way of thinking into code. Then it
looks at how to judge whether code will stay fast as its input grows. Last
comes the classic technique that makes searching sorted data almost free.

## Recursion

A **recursive** function solves a problem by calling itself on a smaller
version of it. Every recursive function needs:

1. a **base case** that answers directly, without calling itself, and
2. a **recursive case** that calls itself on a smaller input, so that every
   chain of calls eventually reaches the base case.

```pycon
>>> def factorial(n):
...     if n <= 1:              # base case
...         return 1
...     return n * factorial(n - 1)
...
>>> factorial(5)
120
```

The factorial of `n` is `1 * 2 * ... * n`. To see how the function gets
there, follow the calls. Each call waits for the one it made to return:

```text
factorial(5) = 5 * factorial(4)
                   factorial(4) = 4 * factorial(3)
                                      factorial(3) = 3 * factorial(2)
                                                         factorial(2) = 2 * factorial(1)
                                                                            factorial(1) = 1   <- base case
                                                         factorial(2) = 2 * 1 = 2
                                      factorial(3) = 3 * 2 = 6
                   factorial(4) = 4 * 6 = 24
factorial(5) = 5 * 24 = 120
```

The calls go down until `n` reaches 1, which answers directly. Then the
answers come back up, each call finishing its multiplication with the
result it was waiting for. Every waiting call is kept in memory as a
**frame**: its own local variables and where it had got to. There are five
frames at the deepest point.

The two rules matter. Without a base case, or with a recursive case that
does not get smaller, the calls never stop.

> Try it: predict `factorial(0)` and `factorial(1)`, then check. What would
> happen if the base case were `if n == 1:` and you called `factorial(0)`?

Recursion fits naturally on data that is itself recursive: nested lists,
trees, file systems, expressions. Each item of a nested list is either an
ordinary item or a smaller nested list. So a function over it calls itself
for each inner list:

```pycon
>>> def nested_sum(items):
...     total = 0
...     for item in items:
...         if isinstance(item, list):
...             total += nested_sum(item)   # a smaller nested list
...         else:
...             total += item               # an ordinary number
...     return total
...
>>> nested_sum([1, [2, 3], [4, [5]]])
15
```

`isinstance(item, list)` asks "is this a list?". A folder is the same
shape, so this one-liner adds up the size of everything under a folder,
however deep. It is a fragment: `folder` is a `Path`, from Beginner lesson
11.

```python
def total_size(folder):
    return sum(total_size(x) if x.is_dir() else x.stat().st_size for x in folder.iterdir())
```

Python limits how deep recursion can go, to about 1000 frames by default;
`sys.getrecursionlimit()` gives the exact number. Going past it raises
`RecursionError`, which is also what a missing base case looks like:

```pycon
>>> def forever(n):
...     return forever(n + 1)       # no base case
...
>>> forever(0)
Traceback (most recent call last):
  ...
RecursionError: maximum recursion depth exceeded...
```

So deep recursion over long, flat data is better written as a loop. An
example is walking a list of a million items, one call per item. Recursion
shines when each call splits the problem, so the depth stays small.

::drill 1

## Overlapping subproblems and memoisation

The Fibonacci numbers are 0, 1, 1, 2, 3, 5, 8, ..., each the sum of the two
before it. The definition translates directly into code, but this naive
version recomputes the same values exponentially many times:

```python
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)    # fib(35) takes seconds
```

`fib(5)` calls `fib(4)` and `fib(3)`. But `fib(4)` *also* calls `fib(3)`,
and each `fib(3)` calls `fib(2)` again, and so on. Counting the calls shows
how fast that grows:

```pycon
>>> calls = 0
>>> def fib(n):
...     global calls
...     calls += 1
...     return n if n < 2 else fib(n - 1) + fib(n - 2)
...
>>> fib(20)
6765
>>> calls
21891
```

Almost 22,000 calls to work out 21 different values. Each step up in `n`
multiplies the work by about 1.6, so `fib(35)` makes about 30 million calls.
(`global` is used here only to count; as lesson 2 said, avoid it in real
code.)

The fix is to remember each result the first time it is worked out, and
reuse it after that. This is **memoisation**; you wrote a `memoize`
decorator in lesson 3. `functools.cache` is the ready-made version. Cache
each result once and the work becomes linear:

```pycon
>>> from functools import cache
>>> calls = 0
>>> @cache
... def fib(n):
...     global calls
...     calls += 1
...     return n if n < 2 else fib(n - 1) + fib(n - 2)
...
>>> fib(20)
6765
>>> calls                   # each value from 0 to 20 worked out once
21
>>> fib(300)                # instant
222232244629420445529739893461909967206666939096499764990979600
```

This "recursion plus a cache" is the heart of **dynamic programming**. When
a problem breaks into subproblems that overlap, solve each one once and
store the answer. This lesson's `count_paths` exercise is one.

::drill 2

## Big-O in one paragraph

**Big-O** notation describes how the work a piece of code does grows as its
input size `n` grows. It ignores constant factors, such as whether each step
takes one nanosecond or ten. For large inputs, the *shape* of the growth
decides whether code finishes:

| Big-O | Name | What happens when `n` doubles | Example |
|---|---|---|---|
| `O(1)` | constant | no change | a dict lookup |
| `O(log n)` | logarithmic | one more step | binary search |
| `O(n)` | linear | twice the work | a loop over the items |
| `O(n log n)` | | a bit more than twice | good sorting, such as `sorted()` |
| `O(n²)` | quadratic | four times the work | a loop inside a loop over the same data |

`O(n²)` is where "works on my test data" turns into "hangs in production".
A loop that takes 1 ms on 100 items takes 100 seconds on 100,000 items.

A common, quiet case is membership tests. `x in some_list` is `O(n)`,
since it checks the items one by one. `x in some_set` is `O(1)`, like a
dict lookup. Testing each of `n` items against a list of `n` items is
therefore `O(n²)`. Converting the list to a set once, before many lookups,
makes it `O(n)`. It is one of the most common cheap speed-ups there is.

> Try it: say the Big-O of `sum(items)`, of `items[0]`, and of checking
> every pair of items with two nested loops. Which one hurts first as
> `items` grows?

::drill 3

## Binary search

Looking for a word in a dictionary, you do not start at page one. You open
it in the middle, see whether the word comes before or after that page, and
repeat on the half that must contain it. **Binary search** does the same on
**sorted** data. Each step compares with the middle item, and discards the
half that cannot hold the target:

```pycon
>>> def contains(items, target):
...     lo, hi = 0, len(items) - 1
...     while lo <= hi:
...         mid = (lo + hi) // 2
...         if items[mid] == target:
...             return True
...         if items[mid] < target:
...             lo = mid + 1
...         else:
...             hi = mid - 1
...     return False
...
>>> contains([2, 5, 8, 11, 14, 17], 14)
True
>>> contains([2, 5, 8, 11, 14, 17], 6)
False
```

`lo` and `hi` are the first and last positions still in play. Looking for 14:

1. `lo` is 0 and `hi` is 5, so `mid` is 2, and `items[2]` is 8. 8 is less
   than 14, so 14 can only be to the right: `lo` becomes 3.
2. `lo` is 3, `hi` is 5, `mid` is 4, and `items[4]` is 14. Found.

For 6, the range shrinks until `lo` passes `hi`: there is nowhere left to
look, and the loop ends with `False`. Moving the bound *past* `mid`
(`mid + 1`, `mid - 1`) matters. `mid` has already been checked, and leaving
it in the range can make the loop run forever.

> Try it: trace `contains([2, 5, 8, 11, 14, 17], 6)` on paper, writing
> `lo`, `hi` and `mid` for each step, then add a `print` to check.

Each step halves what is left, so a million items take at most 20 steps.
The standard library version is `bisect`, from lesson 5. It only works
because the data is sorted; on unsorted data, discarding half is not safe.

## Generating combinations

Recursion is the natural way to build every arrangement of some items. Pick
a first item, then recurse to arrange the rest, and repeat for each
possible first item. For `[1, 2, 3]`, take 1 first and arrange `[2, 3]`,
giving `[1, 2, 3]` and `[1, 3, 2]`. Then take 2 first and arrange `[1, 3]`,
then 3 first and arrange `[1, 2]`. Arranging a list of one item, or of
none, is the base case: there is only one way.

The number of arrangements grows fast: `n` items have `n!` (n factorial)
orderings, so 10 items already have 3,628,800. `itertools.permutations`
exists, but writing it once teaches the pattern behind **backtracking**
search. Backtracking tries choices one at a time and undoes them to try the
next.

::drill 4

## Your turn

In `algorithms.py`, write four functions:

- `flatten(nested)` returns arbitrarily nested lists as one flat list, in
  order: `[1, [2, [3, []]]]` gives `[1, 2, 3]`, and `[]` gives `[]`.
- `binary_search(items, target)` returns the index of `target` in the
  sorted list, or `-1` if it is not there: `binary_search([2, 5, 8, 11], 8)`
  is `2`, and an empty list gives `-1`. Write the loop yourself. A test
  reads your file and fails if the word `bisect` or the text `.index(`
  appears anywhere in it, comments included. Another test times it on two
  million items, so it must halve the range each step.
- `permutations(items)` returns a list of every ordering of the list, each
  one a list. Build them by choosing the first item, then every ordering of
  the rest, taking choices from left to right. That gives this order:
  `permutations([1, 2, 3])` is
  `[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]`. The
  empty list has one ordering, the empty one, so `permutations([])` is
  `[[]]`.
- `count_paths(rows, cols)` returns how many routes cross a grid of `rows`
  by `cols` squares. You start in the top-left square and finish in the
  bottom-right one; each move goes one square right or one square down.
  `count_paths(2, 2)` is `2` (right then down, or down then right), and
  `count_paths(3, 3)` is `6`. A single row or column has one route. Every
  route arrives either from the square over the finish or from the square
  to its left. It must finish 30 by 30 in under a second, so cache the
  overlapping subproblems.

Press **Run** and try each function at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- A recursive function needs a base case that answers directly, and a
  recursive case that calls itself on a smaller input.
- When recursive calls overlap, `@functools.cache` works out each one once,
  which can turn exponential work into linear work.
- Big-O says how work grows with the input: a loop is `O(n)`, a loop in a
  loop is `O(n²)`, and `x in some_set` is `O(1)`.
- Binary search halves a sorted list each step, so it is `O(log n)`; it
  moves a bound past `mid` every time.

Next: that is the end of the Intermediate section. Advanced lesson 1,
*Inheritance, properties and ABCs*, goes deeper into classes.
