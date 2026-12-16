---
title: Comprehensions
summary: Build lists, dicts and sets in one readable line, and know when a loop is clearer.
order: 9
files: [drills.py, comprehensions.py]
run: python -i comprehensions.py
hints:
  - "Write each function as the loop you know first: an empty result, a `for`, an `append`. Then fold it up: the appended value goes first, then the `for` header without its colon, then any `if`."
  - "`evens_squared`: the `if` is a filter, so it goes at the end: `[n * n for n in numbers if n % 2 == 0]`."
  - "`lengths`: a dict comprehension has `key: value` before the `for`: `{word: len(word) for word in words}`."
  - "`flatten`: two `for` clauses, in the same order you would nest the loops: `[x for row in grid for x in row]`."
  - "`multiplication_table(n)`: a list comprehension inside a list comprehension. The outer one makes one row per `i`; the inner one makes the values `(i + 1) * (j + 1)` in that row."
---

## What you'll learn

"Start with an empty list, loop, append" is the most common pattern you have
written so far. A comprehension says the same thing in one line, and
experienced Python code uses it everywhere.

After this lesson you can:

- rewrite an append loop as a list comprehension;
- keep only some items with an `if` at the end, and choose each value with
  `if ... else` at the front;
- build a dict with a dict comprehension;
- write a nested comprehension that makes a flat list or a grid.

Builds on: lessons 5 to 8. You need the append loop (lesson 6), the `x if
condition else y` form (lesson 5), lists of lists (lesson 7) and dicts
(lesson 8).

This lesson covers comprehensions. It does not cover generators in depth;
those are in Intermediate lesson 4, *Iterators and generators*.

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **comprehension** | a whole list, dict or set built from a loop in one expression |
| **expression** | code that produces a value, which you can assign, return or pass on |
| **list comprehension** | `[n * n for n in range(10)]`: "`n * n` for each `n`" |
| **filter** | an `if` at the **end**: decides whether an item goes in at all; no `else` |
| **conditional expression** | an `x if condition else y` at the **front**: decides what goes in; `else` required |
| **dict comprehension** | `{key: value for ...}` |
| **set comprehension** | `{value for ...}`, dropping duplicates |
| **generator expression** | a comprehension without brackets inside a function call: `sum(n * n for n in ...)`; values one at a time, no list built |
| **nested loops** | one loop inside another; several `for` clauses run in the order written |
| **outer** / **inner** loop | the first `for` / the one inside it, which runs fully for each outer value |
| **flat list** | one list with all the items, not a list of lists |
| **side effect** | something code does rather than builds, such as printing; a reason to use a loop instead |
| **readability** | how easily a person can follow code |
| **multiplication table** | a grid where row `i`, column `j` holds `(i + 1) * (j + 1)` |

### Python keywords and functions

| Name | What it does |
|---|---|
| `for ... in ...` | the loop part of a comprehension, written without a colon |
| `if` | at the end, a filter; with `else` at the front, a choice of value |
| `sum()`, `max()` | total; largest |
| `any(...)` | `True` if at least one value is true |
| `len(word)` | the length |
| `w.upper()` | upper case |
| `try` / `except` | catching errors (the next lesson); a reason to use an ordinary loop |
| `return` | each function here is one `return` of a comprehension |

---

In lesson 6 you built lists by starting with `[]` and appending inside a
`for` loop. That pattern is so common that Python has a shorter way to write
it. A **comprehension** builds a whole collection from a loop in one
expression. An expression is one piece of code that produces a value, so you
can assign it, return it or pass it straight to a function. This loop:

```python
squares = []
for n in range(10):
    squares.append(n * n)
print(squares)
```

```output
[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

is the same as:

```python
squares = [n * n for n in range(10)]
print(squares)
```

```output
[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

Read it left to right as "`n * n`, for each `n` in `range(10)`". The square
brackets say "make a list". Inside them, the part before `for` is what goes
into the list for each item. The `for ... in ...` part is the loop header
you would write in an ordinary loop, without the colon. There is no `append`
and no empty list to start from; the comprehension does both.

The loop variable, `n` here, only exists inside the comprehension. After the
line has run, there is no `n` left over.

> Try it: predict what this loop builds, then write it as a comprehension
> at the `>>>` prompt: start with `doubled = []`, loop `for w in ["a",
> "bc"]:` and `doubled.append(w * 2)`.

::drill 1

## Filtering

Add an `if` at the end to keep only some items. Items for which the
condition is false are skipped, so the result can be shorter than the
input:

```pycon
>>> [n for n in range(20) if n % 3 == 0]
[0, 3, 6, 9, 12, 15, 18]
>>> words = ["sky", "river", "tree", "ocean"]
>>> [w.upper() for w in words if len(w) > 3]
['RIVER', 'TREE', 'OCEAN']
```

To choose between two values for every item, the condition goes at the
front instead. It is a conditional expression, the `x if condition else y`
form from lesson 5:

```pycon
>>> ["even" if n % 2 == 0 else "odd" for n in range(4)]
['even', 'odd', 'even', 'odd']
```

The position of the `if` is what tells the two apart, and the two are often
mixed up:

- An `if` **at the end** is a filter. It decides *whether* an item goes in
  at all, and has no `else`.
- An `if ... else` **at the front** is part of the value. Every item goes in,
  and the condition decides *what* goes in for it. The `else` is required.

> Try it: predict `[n for n in range(6) if n > 2]` and
> `[n if n > 2 else 0 for n in range(6)]`. How long is each list?

::drill 2 3

## Dict and set comprehensions

The same idea works with curly braces. With a `key: value` pair before the
`for`, you get a dict; with a single value, you get a set (which, as usual,
drops duplicates):

```pycon
>>> {name: len(name) for name in ["Ana", "Budi"]}
{'Ana': 3, 'Budi': 4}
>>> {word[0] for word in ["ant", "asp", "bee"]} == {"a", "b"}
True
```

(The set is compared rather than shown, because a set's printed order can
change between runs.)

::drill 4 5

## Optional: generator expressions

Sometimes you only want to feed the values into a function such as `sum()`,
`max()` or `any()`. Then you can leave out the square brackets and write the
comprehension directly inside the function's brackets. This is called a
**generator expression**. It produces the values one at a time as the
function asks for them, without building a whole list first:

```pycon
>>> sum(n * n for n in range(4))       # 0 + 1 + 4 + 9
14
>>> sum(1 for w in ["a", "", "b"] if w)   # count the non-empty strings
2
```

The second line is a handy counting trick: it adds up a 1 for every item
that passes the filter.

## Nested loops

Several `for` clauses run nested, in the order written. The first `for` is
the outer loop and the second is the inner loop, exactly as if you had
written one `for` inside the other:

```pycon
>>> [(x, y) for x in range(2) for y in range(3)]
[(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
```

As ordinary loops, that is:

```python
pairs = []
for x in range(2):
    for y in range(3):
        pairs.append((x, y))
print(pairs)
```

```output
[(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
```

`y` runs through all of its values for each single value of `x`, which is
why `x` stays at 0 for the first three pairs.

That gives one flat list. A comprehension can also sit *inside* another
one, which gives a list of lists, such as a grid:

```pycon
>>> [[0 for col in range(3)] for row in range(2)]
[[0, 0, 0], [0, 0, 0]]
```

Read that from the outside in. The **outer** comprehension makes the rows,
two of them, one per `row`. The value it puts in for each row is the whole
**inner** comprehension, which makes the three values inside that row.
(The loop variables `col` and `row` are not used in the values here; the
loops are only there to repeat things the right number of times.)

The inner comprehension can use the outer loop variable, so the values can
depend on both:

```pycon
>>> [[row + col for col in range(3)] for row in range(2)]
[[0, 1, 2], [1, 2, 3]]
```

Row 0 gives `0+0, 0+1, 0+2`; row 1 gives `1+0, 1+1, 1+2`. If you are unsure
what a nested comprehension will do, write it as two ordinary `for` loops
first, get it right, and then fold it up.

> Try it: predict `[[row * col for col in range(3)] for row in range(3)]`
> row by row before you run it.

::drill 6

## When not to

A comprehension is for building a collection, and nothing else. Write an
ordinary loop instead when:

- each item needs several steps, or temporary variables, to work out;
- you need `try`/`except` around part of the work (lesson 10);
- the point of the loop is a **side effect**, something it does rather than
  something it builds, such as printing or writing to a file. A comprehension
  used only for its side effects builds a list of `None`s that nobody wants.

Readability is the other limit. Two `for` clauses, or one `for` and an `if`,
is about as much as a reader can take in at a glance. Past that, the loop
version is easier to follow, and being short is not worth being hard to read.

## Your turn

In `comprehensions.py`, write each function body as a single `return`
statement whose value is a comprehension:

- `evens_squared(numbers)` returns the squares of the even numbers, in
  order: `[1, 2, 3, 4]` gives `[4, 16]`.
- `lengths(words)` returns a dict from each word to its length:
  `["hi", "there"]` gives `{"hi": 2, "there": 5}`.
- `flatten(grid)` returns one flat list holding all the items of a list of
  lists, in order: `[[1, 2], [3]]` gives `[1, 2, 3]`. This is the two-`for`
  form from "Nested loops": an outer loop over the rows, then an inner loop
  over the items in each row.
- `multiplication_table(n)` returns the times table as an n by n grid:
  `multiplication_table(3)` gives `[[1, 2, 3], [2, 4, 6], [3, 6, 9]]`. It is
  the hardest one here, a nested comprehension like the `row + col`
  example. The first row is 1 to n, the second row is the same numbers
  doubled, the third tripled. Counting rows and columns from 0, as `range`
  does, the number at row `i`, column `j` is `(i + 1) * (j + 1)`.

Press **Run** and try each function at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- `[value for item in items]` is the append loop in one line; the value
  comes first, then the loop header.
- An `if` at the end filters; `a if test else b` at the front chooses a
  value for every item.
- `{key: value for ...}` builds a dict; two `for` clauses nest like two
  loops, outer first.
- Use a plain loop when each item needs several steps, or when the loop is
  for printing or writing rather than building.

Next: lesson 10, *Errors and exceptions*, deals with what happens when a
line fails.
