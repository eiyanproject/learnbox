---
title: Dictionaries and sets
summary: Look things up by key, count occurrences, and ask set questions like "what do these share?"
order: 8
files: [drills.py, lookup.py]
run: python -i lookup.py
hints:
  - "Each function builds a new dict (or list) in a loop and returns it after the loop. Start with `{}`, then add one key or one count each time round."
  - "`word_counts`: lower-case each word and strip punctuation with `.strip(\".,!?;:\")`, then `counts[word] = counts.get(word, 0) + 1`."
  - "`invert`: build a new dict and, for each `key, value` in `d.items()`, set `result[value] = key`."
  - "`group_by_first_letter`: the key is `word[0].lower()`; `groups.setdefault(letter, []).append(word)` creates the list the first time."
  - "`common_friends`: `set(a) & set(b)` keeps the names in both lists once each; `sorted(...)` turns that into a list in order."
---

## What you'll learn

Much of programming is looking things up: the price for a product code, the
count for each word, the friends two people share. Dictionaries and sets do
that in one step instead of a search.

After this lesson you can:

- store and look up values by key, and handle a missing key with `get()`;
- count how often each item appears, with a dict;
- group items into lists, one list per key;
- drop duplicates with a set, and find what two collections share.

Builds on: lesson 6, *Loops*, and lesson 7, *Lists and tuples*, plus the
string methods from lesson 4, *Strings*.

This lesson covers dictionaries and sets. It does not cover building them in
one line (lesson 9, *Comprehensions*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **dict** (dictionary) | pairs of keys and values, in curly braces: `{"Ana": 31}` |
| **key** | what you look a value up by; each appears at most once |
| **value** | what a key is linked to |
| **pair** | one key with its value, written `key: value` |
| **default** | the value `get` returns when the key is missing (`None` unless you give one) |
| **counting pattern** | `counts[x] = counts.get(x, 0) + 1` |
| **grouping** | collecting items into one list per key |
| **hashable** (cannot change) | what a key must be: strings, numbers, tuples; never a list |
| **set** | unique items with no order, in curly braces: `{"python", "web"}` |
| **duplicate** | a value that appears more than once; a set keeps only one |
| **set operations** | the operations from Venn diagrams: intersection, union, difference |
| **intersection** (`&`) | the items in both sets |
| **union** (`\|`) | the items in either set |
| **difference** (`-`) | the items in the first set but not the second |
| **empty set** (`set()`) | a set with no items; `{}` is an empty **dict** |
| **invert** | swap keys and values |
| **punctuation** | marks like `.,!?;:` |

### Python operations and methods

| Name | What it does |
|---|---|
| `d[key]` | the value for `key` (`KeyError` if missing) |
| `d[key] = value` | adds the pair, or replaces the value if the key exists |
| `del d[key]` | removes the pair |
| `key in d` | `True` if the dict has that key |
| `len(d)` | the number of pairs |
| `d.get(key, default)` | the value, or `default` if the key is missing |
| `for key in d:` | loops over the keys, in the order they were added |
| `d.items()` | key-value pairs, unpacked as `for k, v in d.items():` |
| `d.values()` | the values only |
| `d.setdefault(key, default)` | the value for `key`; first stores `default` if the key is missing |
| `s.add(x)` | adds `x` to a set (nothing happens if it is already there) |
| `set(items)` | a set of the items, dropping duplicates |
| `sorted(s)` | a list of the items in a fixed order |
| `word.lower()`, `word.strip(".,!?;:")` | lower case; removes those characters from both ends |

### Errors

| Error | Means |
|---|---|
| `KeyError` | the key is not in the dict |
| `TypeError` | the operation does not fit the type, such as a list used as a key, or `tags[0]` on a set |

---

## Dictionaries

A **dict** (short for dictionary) stores pairs: each **key** is linked to a
**value**. Think of a real dictionary: you look up a word (the key) to find
its meaning (the value). A list finds things by position; a dict finds them
by key. You never need to know *where* something is stored, only what it is
called.

A dict is written with curly braces, with a colon between each key and its
value and commas between the pairs. Looking up a key is fast however big the
dict gets. Python does not search the pairs one by one; it jumps straight to
the right place.

```pycon
>>> ages = {"Ana": 31, "Budi": 27}
>>> ages["Ana"]
31
>>> ages["Citra"] = 45   # add or replace
>>> del ages["Budi"]     # remove
>>> ages
{'Ana': 31, 'Citra': 45}
>>> "Ana" in ages        # 'in' checks the keys
True
>>> len(ages)
2
```

Each key appears at most once. Assigning to a key that already exists
replaces its value; assigning to a new key adds a pair. The same line,
`ages["Citra"] = 45`, does whichever is needed.

Asking for a key that is not there is an error, a `KeyError`. When a key
might be missing, use `get` instead. It returns the value if the key exists,
and otherwise a default: `None`, unless you give your own.

```pycon
>>> ages["Dewi"]
Traceback (most recent call last):
  ...
KeyError: 'Dewi'
>>> print(ages.get("Dewi"))
None
>>> ages.get("Dewi", 0)
0
```

(`print()` is used for the first `get` because the prompt shows nothing at
all when a result is `None`.)

> Try it: with `ages = {"Ana": 31}` at the `>>>` prompt, predict
> `ages.get("Ana", 0)`, `ages.get("Bo", 0)` and `"Bo" in ages`, then check.

::drill 1

## Looping over a dict

Looping over a dict directly gives you its keys. `.items()` gives you each
key and value together as a pair, which you unpack into two names.
`.values()` gives only the values:

```python
ages = {"Ana": 31, "Citra": 45}

for name in ages:                 # the keys only
    print(name)

for name, age in ages.items():    # key and value together
    print(f"{name} is {age}")

for age in ages.values():         # the values only
    print(age)
```

```output
Ana
Citra
Ana is 31
Citra is 45
31
45
```

Dicts remember the order keys were added, so a loop always visits them in
that order.

::drill 2

## Counting: the most common dict pattern

To count how many times each thing appears, use the things as keys and the
counts as values. The trick is `counts.get(fruit, 0)`: the current count, or
0 if this is the first time the fruit has turned up. Adding 1 and storing it
back works for the first time and every time after:

```python
counts = {}
for fruit in ["apple", "mango", "apple"]:
    counts[fruit] = counts.get(fruit, 0) + 1
print(counts)
```

```output
{'apple': 2, 'mango': 1}
```

> Try it: predict `counts` for the list `["a", "b", "a", "a"]` before you
> run the loop on it. What does `counts.get("z", 0)` give afterwards?

::drill 3

## Grouping

Grouping means collecting items into lists, one list per key: all the words
starting with "a" in one list, all those starting with "b" in another.
`setdefault(key, default)` does the awkward part. If the key is already in
the dict, it returns the value stored there. If not, it first stores the
default under that key and then returns it. Either way you get back the list
for that key, ready to `append` to:

```python
groups = {}
for word in ["ant", "bee", "asp"]:
    groups.setdefault(word[0], []).append(word)
print(groups)
```

```output
{'a': ['ant', 'asp'], 'b': ['bee']}
```

Going through it: for `"ant"`, there is no `"a"` key yet, so an empty list
is stored under `"a"` and `"ant"` is appended to it. For `"bee"`, the same
happens with `"b"`. For `"asp"`, the `"a"` list already exists, so
`setdefault` returns it and `"asp"` joins `"ant"`.

Keys must be values that cannot change: strings, numbers and tuples work,
lists do not. The dict files each pair according to its key. If a key
could change after it was stored, the dict could no longer find it. Using a list as a key is a `TypeError`. Values have no such rule;
anything can be a value, including lists and other dicts.

::drill 4

## Sets

A **set** holds unique items with no order: each value is either in the set
or not, and it cannot be in it twice. It is written with curly braces like a
dict, but with single values instead of `key: value` pairs. Adding a
duplicate does nothing:

```pycon
>>> tags = {"python", "web"}
>>> tags.add("python")
>>> len(tags)              # still two items
2
>>> set([3, 1, 3, 2])      # a quick way to drop duplicates
{1, 2, 3}
```

Sets answer "is this in here?" (`x in tags`) as fast as a dict looks up a
key, however large they get. `in` on a list has to check the items one by
one. Sets also do the **set operations** from maths lessons with Venn diagrams:

- `&` gives the items in both sets (the intersection);
- `|` gives the items in either set (the union);
- `-` gives the items in the first but not the second (the difference).

```pycon
>>> a = {"ana", "budi", "citra"}
>>> b = {"budi", "dewi"}
>>> a & b             # in both
{'budi'}
>>> sorted(a | b)     # in either
['ana', 'budi', 'citra', 'dewi']
>>> sorted(a - b)     # in a but not b
['ana', 'citra']
```

A set has no order, so the same set can print its items in a different
order from one run to the next. `sorted()` turns it into a list in a fixed
order, which is why the example uses it.

> Try it: predict `{1, 2, 3} - {2}`, `{1, 2} | {2, 5}` and
> `len(set("banana"))`, then check them.

Because a set has no order, it has no positions either: `tags[0]` is an
error. To go through a set, loop over it with `for`, or sort it first.

`{}` is an empty **dict**, not an empty set; dicts came first, so they got the
short form. An empty set is written `set()`.

::drill 5 6

## Your turn

In `lookup.py`, write:

- `word_counts(text)` returns a dict of how often each word appears,
  ignoring case and the punctuation `.,!?;:` at the ends of words:
  `word_counts("The cat. The dog!")` gives `{"the": 2, "cat": 1, "dog": 1}`.
  "Ignoring case" means `The` and `the` count as the same word, so lower-case
  each word before counting it. `.strip(".,!?;:")` removes any of those
  characters from both ends of a word, but leaves the middle alone.
- `invert(d)` returns a new dict with the keys and values swapped: each old
  value becomes a key that points back at its old key. `{"a": 1, "b": 2}`
  gives `{1: "a", 2: "b"}`. You can assume no two keys share a value.
- `group_by_first_letter(words)` returns a dict that groups the words by
  their first letter. Each key is a lower-case first letter. Its value is a
  list of the words that start with that letter, in their original order
  and spelling. `["apple", "Avocado", "banana"]` gives
  `{"a": ["apple", "Avocado"], "b": ["banana"]}`.
- `common_friends(a, b)` returns a **sorted list** of the names that appear
  in both lists: `common_friends(["Zed", "Ana", "Bo"], ["Bo", "Zed", "Cy"])`
  gives `["Bo", "Zed"]`.

Press **Run** and try each function at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- A dict maps keys to values: `d[key]` looks up, `d[key] = value` adds or
  replaces, and `d.get(key, default)` avoids a `KeyError`.
- Counting is `counts[x] = counts.get(x, 0) + 1` inside a loop.
- Grouping is `groups.setdefault(key, []).append(item)`: one list per key.
- A set keeps each value once; `&`, `|` and `-` answer "in both", "in
  either" and "in one but not the other".

Next: lesson 9, *Comprehensions*, builds lists, dicts and sets in a single
line.
