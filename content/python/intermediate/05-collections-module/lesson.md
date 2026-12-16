---
title: The collections toolbox
summary: Counter, defaultdict, deque and namedtuple, plus heapq and bisect for ordered data.
order: 5
files: [drills.py, toolbox.py]
run: python -i toolbox.py
hints:
  - "Each function is one tool from the lesson: `Counter`, `defaultdict`, `deque`, `heapq` and `bisect`, in that order. Each body is only a few lines."
  - "`top_words`: `Counter(text.lower().split()).most_common(n)` already returns `(word, count)` pairs in the right order."
  - "`index_by_tag`: `defaultdict(list)`, then `index[tag].append(name)` for each tag of each item. Return `dict(index)`."
  - "`moving_average`: `deque(maxlen=window)` drops the oldest value by itself; after each append, yield `sum(d) / window` once `len(d) == window`."
  - "`k_smallest` is `heapq.nsmallest(k, items)`. `grade_for` is `\"FDCBA\"[bisect.bisect([60, 70, 80, 90], score)]`."
---

## What you'll learn

Counting, grouping, queues and "the smallest so far" come up in almost every
program. The standard library has a ready-made, fast tool for each, so you
do not have to write the loop again.

After this lesson you can:

- count items with `Counter` and find the most common;
- group values with `defaultdict`, and hand back a plain `dict`;
- keep the last N items, or a queue, with `deque`;
- take the smallest items with `heapq`, and find a value's place in a
  sorted list with `bisect`.

Builds on: Beginner lesson 7, *Lists and tuples*, lesson 8, *Dictionaries
and sets*, and lesson 4, *Iterators and generators* (`moving_average` is a
generator).

This lesson covers the `collections`, `heapq` and `bisect` modules. It does
not cover classes that hold named data (lesson 6, *Dataclasses and enums*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **`collections` module** | standard tools that fill gaps in `list`, `dict` and `set` |
| **`Counter`** | a dict from each item to how many times it appears; missing items count as 0 |
| **`defaultdict`** | a dict that creates a value for a missing key the first time it is asked for |
| **default factory** | the function `defaultdict` calls to make a missing value: `list`, `int`, `set`, a `lambda` |
| **deque** ("deck", double-ended queue) | a sequence with fast appends and pops at both ends |
| **queue** | items join at one end and leave from the other |
| **`maxlen`** | a deque's size limit; appending to a full one drops an item from the other end |
| **namedtuple** | a tuple whose positions also have names: `p.x` as well as `p[0]` |
| **immutable** | cannot change; `_replace` makes a new namedtuple instead |
| **heap** | a list in a partial order where `heap[0]` is always the smallest; not a sorted list |
| **priority queue** | items come out most urgent first; with a heap, push `(priority, item)` tuples |
| **binary search** (bisect) | finding a place in a sorted list by halving the part searched each time |
| **window** / **moving average** | a run of consecutive values / the average at each position as the window slides |
| **grade boundary** | the lowest score for a grade, such as "70 or more" |

### Python classes and functions

| Name | What it does |
|---|---|
| `Counter(iterable)` | counts each item |
| `c.most_common(n)` | the `n` highest counts as `(item, count)` pairs; ties in first-seen order |
| `c.update(iterable)` | adds more counts |
| `Counter + Counter` | adds counts key by key |
| `defaultdict(list)` | missing keys get a new empty list (pass the function, not `list()`) |
| `dict(d)` | a plain dict copy, which raises `KeyError` for missing keys again |
| `key in d` | checks for a key without creating it |
| `deque(items)`, `deque(maxlen=3)` | a deque; one that keeps only the last 3 items |
| `q.append(x)`, `q.appendleft(x)` | add at the right; at the left |
| `q.pop()`, `q.popleft()` | remove from the right; from the left |
| `q.rotate(1)` | moves every item one place right, the last wrapping to the front |
| `namedtuple("Point", "x y")` | creates a class `Point` with fields `x` and `y` |
| `p._replace(x=10)` | a new tuple with one field changed |
| `heapq.heappush(heap, x)`, `heapq.heappop(heap)` | add keeping the heap order; remove the smallest |
| `heapq.nsmallest(k, items)`, `heapq.nlargest(k, items, key=len)` | the `k` smallest or largest of any iterable, in order |
| `bisect.bisect(sorted_list, x)` | the position `x` would go in, after any equal values |
| `bisect.bisect_left(sorted_list, x)` | the same, before any equal values |
| `bisect.insort(sorted_list, x)` | inserts `x` keeping the list sorted |
| `text.lower().split()` | lower-case words split on whitespace |
| `yield` | hands out the next value from a generator |

### Errors

| Error | Means |
|---|---|
| `KeyError` | a missing key in a plain dict; `Counter` and `defaultdict` do not raise it |

---

The built-in `list`, `dict` and `set` cover most needs. The `collections`
module fills the gaps, and each tool replaces a pattern you would otherwise
write by hand.

## Counter

In Beginner lesson 8 you counted things with
`counts[word] = counts.get(word, 0) + 1` in a loop. A `Counter` does that in
one step: give it any iterable and it counts how many times each item
appears. It is a dict underneath, with the items as keys and the counts as
values, plus a few extra methods:

```pycon
>>> from collections import Counter
>>> c = Counter("mississippi")
>>> c["s"]
4
>>> c["z"]              # missing keys count as zero, no KeyError
0
>>> c.most_common(2)
[('i', 4), ('s', 4)]
>>> c.update("sss")     # add more counts
>>> c["s"]
7
>>> Counter(a=3) + Counter(a=1, b=2)
Counter({'a': 4, 'b': 2})
```

Line by line: a string is iterable, so `Counter("mississippi")` counts its
letters. Asking for a letter that never appeared gives 0 instead of a
`KeyError`, which is usually what you want from a count. `most_common(n)`
returns the `n` highest counts as `(item, count)` pairs, largest first. `i`
and `s` both appear 4 times; on a tie, the item seen first comes first.
`update()` adds counts from another iterable instead of replacing them. And
`+` adds two counters together, key by key.

> Try it: predict `Counter("banana").most_common(1)` and
> `Counter("banana")["n"]`, then check at the `>>>` prompt.

::drill 1

## defaultdict

`defaultdict` is a dict that creates a value for a missing key the first
time you ask for it. It replaces the `setdefault` grouping pattern from
Beginner lesson 8:

```python
from collections import defaultdict

groups = defaultdict(list)
for name, team in [("ana", "red"), ("budi", "blue"), ("citra", "red")]:
    groups[team].append(name)
print(dict(groups))
```

```output
{'red': ['ana', 'citra'], 'blue': ['budi']}
```

The argument is a function that makes the default. `defaultdict` calls it
with no arguments whenever a key is missing: `list` makes `[]`, `int` makes
`0`, `set` makes an empty set, and `lambda: "unknown"` makes the string
`"unknown"`. Pass the function itself, without brackets: `defaultdict(list)`,
not `defaultdict(list())`.

The first time `groups["red"]` is used, there is no `"red"` key. An empty
list is created and stored under it, and `append` adds `"ana"` to it. The
second time, the list already exists and `"citra"` joins it.

The catch is that *any* lookup of a missing key creates it, even one that
only meant to check:

```pycon
>>> from collections import defaultdict
>>> d = defaultdict(list)
>>> d["typo"]              # only looking...
[]
>>> dict(d)                # ...but the key now exists
{'typo': []}
>>> "other" in d           # `in` is safe: it never creates keys
False
```

That is why the result is converted with `dict(groups)` before it is handed
to other code. A plain dict raises `KeyError` for a missing key, as the
caller would expect, instead of quietly growing.

::drill 2

## deque

A **deque** (pronounced "deck", short for double-ended queue) is a sequence
with fast appends and pops at **both** ends. A list is fast at the end but
slow at the front. `insert(0, x)` or `pop(0)` has to shift every other item
along by one place, which takes longer the bigger the list. A deque never
shifts anything. So it is the right type for a **queue**, where items join
at one end and leave from the other:

```pycon
>>> from collections import deque
>>> q = deque([1, 2, 3])
>>> q.appendleft(0)
>>> q
deque([0, 1, 2, 3])
>>> q.popleft()
0
>>> q.rotate(1)                # the last item moves to the front
>>> q
deque([3, 1, 2])
>>> recent = deque(maxlen=3)   # keeps only the last 3 items
>>> for x in range(10):
...     recent.append(x)
...
>>> list(recent)
[7, 8, 9]
```

`appendleft` and `popleft` are the front-end versions of `append` and
`pop`. `rotate(1)` moves every item one place to the right, wrapping the
last one round to the front, like the `rotate` exercise in Beginner lesson
7. With `maxlen`, the deque never grows past that size. Appending to a full
deque silently drops an item from the other end. That makes "the last N
things" a one-liner.

> Try it: make `d = deque(maxlen=2)`, append 1, 2 and 3, and predict
> `list(d)`. Then predict what `d.appendleft(0)` drops.

::drill 3

## Optional: namedtuple

A **namedtuple** is a tuple whose positions also have names, so `p.x` can be
used instead of `p[0]`. It stays a real tuple, immutable and lightweight,
but reads far better:

```pycon
>>> from collections import namedtuple
>>> Point = namedtuple("Point", "x y")
>>> p = Point(3, 4)
>>> p.x, p[1]            # by name or by position
(3, 4)
>>> p._replace(x=10)     # a new tuple; p itself cannot change
Point(x=10, y=4)
```

`namedtuple("Point", "x y")` creates a new class called `Point` with two
fields, `x` and `y`. The field names are given in one string, separated by
spaces. Because tuples cannot change, `_replace` returns a new tuple with
one field swapped and leaves `p` as it was. The leading underscore is only
there so the method name cannot clash with a field you might call `replace`.

(`dataclasses`, next lesson, are the more flexible option.)

## heapq: always know the smallest

Sometimes you keep adding items and repeatedly need the smallest one: the
next task by priority, the earliest event. Sorting the list after every
addition works but is wasteful. A **heap** is a list kept in a special
partial order where `heap[0]` is always the smallest item. The `heapq`
module's functions keep it that way as you push and pop. Pushing and
popping are fast even for huge lists:

```pycon
>>> import heapq
>>> heap = []
>>> for n in [5, 1, 8, 3]:
...     heapq.heappush(heap, n)
...
>>> heap[0]                      # the smallest, always
1
>>> heapq.heappop(heap)
1
>>> heap[0]                      # the next smallest moved up
3
>>> heapq.nsmallest(2, [5, 1, 8])
[1, 5]
>>> heapq.nlargest(2, ["fig", "banana", "kiwi"], key=len)
['banana', 'kiwi']
```

A heap is not a sorted list. Only `heap[0]` is sure to be the smallest. The
rest are in an order that is only good enough to find the next smallest
quickly:

```pycon
>>> heap
[3, 5, 8]
>>> heapq.heappush(heap, 4)
>>> heap                         # 4 is not after 3 in sorted position...
[3, 4, 8, 5]
>>> heapq.heappop(heap), heapq.heappop(heap)   # ...but pops come out in order
(3, 4)
```

So always take items out with `heappop`, never by indexing past `[0]`.
`nsmallest` and `nlargest` are one-off helpers that need no heap of your
own. They return the `k` smallest or largest of any iterable, in order.

To build a **priority queue**, where the most urgent task comes out first,
push `(priority, item)` tuples. Tuples compare by their first item, so the
smallest priority number is always popped first:

```pycon
>>> tasks = []
>>> heapq.heappush(tasks, (2, "write report"))
>>> heapq.heappush(tasks, (1, "fix outage"))
>>> heapq.heappush(tasks, (3, "tidy desk"))
>>> heapq.heappop(tasks)
(1, 'fix outage')
```

::drill 4

## bisect: searching sorted lists

Finding where a value belongs in a sorted list does not need a loop over
every item. `bisect` repeatedly halves the part of the list it is
searching. Even in a list of a million items, it needs only about twenty
comparisons:

```pycon
>>> import bisect
>>> scores = [60, 70, 80, 90]
>>> bisect.bisect(scores, 75)       # the position where 75 would go
2
>>> bisect.insort(scores, 85)       # insert, keeping the list sorted
>>> scores
[60, 70, 80, 85, 90]
```

75 belongs between 70 (position 1) and 80 (position 2), so it would go in at
position 2. The list must already be sorted, or the answer is meaningless.

The returned position is useful in its own right. It tells you how many
values are less than or equal to yours. When the value is equal to one in
the list, `bisect` puts it **after** the equal one; `bisect_left` would put
it before:

```pycon
>>> bisect.bisect([60, 70, 80, 90], 70)
2
>>> bisect.bisect_left([60, 70, 80, 90], 70)
1
```

That "after" behaviour is what you want for grade boundaries like "70 or
more": a score of exactly 70 must land past the 70 mark.

> Try it: with `marks = [60, 70, 80, 90]`, predict `bisect.bisect(marks, s)`
> for `s` = 59, 60 and 95. Then predict `"FDCBA"[2]`.

::drill 5

## Your turn

In `toolbox.py`, write five functions:

- `top_words(text, n)` returns the `n` most common words, lower-cased, as
  `(word, count)` pairs, most common first:
  `top_words("The cat and the hat and the bat", 2)` is
  `[("the", 3), ("and", 2)]`. Split the text into words on whitespace. An
  empty text has no words, so it returns `[]`.
- `index_by_tag(items)` takes `(name, tags)` pairs, where `tags` is a list.
  It returns a plain `dict` from each tag to the names that carry it, in the
  order they appear: `[("pen", ["blue", "small"]), ("sky", ["blue"])]` gives
  `{"blue": ["pen", "sky"], "small": ["pen"]}`. A test checks that it is a
  `dict`, not a `defaultdict`.
- `moving_average(values, window)` is a generator. It slides a window of
  `window` consecutive values along the input and yields the average at
  each position: `moving_average([1, 2, 3, 4], 2)` yields `1.5`, `2.5`,
  `3.5`. An input shorter than the window yields nothing. It must yield each
  average as soon as enough values have arrived; a test feeds it an endless
  generator.
- `k_smallest(items, k)` returns the `k` smallest items, sorted:
  `k_smallest([5, 1, 4, 2], 2)` is `[1, 2]`. With fewer than `k` items, it
  returns them all, sorted.
- `grade_for(score)` returns `"F"` under 60, `"D"` from 60, `"C"` from 70,
  `"B"` from 80 and `"A"` from 90, using `bisect`. So 69 is a `"D"` and 70
  is a `"C"`.

Press **Run** and try each function at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- `Counter(items)` counts in one step; `most_common(n)` gives the top `n`
  as `(item, count)` pairs.
- `defaultdict(list)` creates a missing key's value on first use; convert
  it with `dict(...)` before handing it on.
- `deque(maxlen=n)` keeps the last `n` items and is fast at both ends.
- `heapq` keeps the smallest item at `heap[0]`, and `bisect` finds where a
  value belongs in a sorted list.

Next: lesson 6, *Dataclasses and enums*, gives your own data named fields
and a fixed set of choices.
