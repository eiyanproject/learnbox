---
title: Strings
summary: Index, slice, search and reshape text with Python's string methods.
order: 4
files: [drills.py, strings.py]
run: python -i strings.py
hints:
  - "Each function builds a new string and returns it; the string you were given never changes. Start a result as `\"\"` and add to it, or use a method that returns a new string."
  - "`initials`: `.split()` gives the words. Loop over them, add `word[0]` to a result string, and `.upper()` it at the end."
  - "`is_palindrome`: clean the text first. Loop over `text.lower()` and add `ch` only `if ch.isalpha():`. Then compare the cleaned text with its reverse, `cleaned[::-1]`."
  - "`mask_card`: one `*` for every character except the last four, then those four: `\"*\" * (len(number) - 4) + number[-4:]`."
  - "`slugify`: `.lower()`, then `\"-\".join(text.split())`. `split()` with no argument drops every run of spaces, at the ends too."
---

## What you'll learn

Names, messages, file contents and web pages are all text, and most
programs spend much of their time cleaning and reshaping it.

After this lesson you can:

- pick out characters and parts of a string with indexes and slices;
- clean and reshape text with methods such as `strip()`, `lower()`,
  `split()` and `join()`;
- go through a string one character at a time and build a new string;
- build strings with `+` and `*`.

Builds on: lesson 2, *Variables and numbers* (`+=`), and lesson 3,
*Functions* (`return` and f-strings).

This lesson covers strings. It does not cover lists in depth (lesson 7,
*Lists and tuples*); `for` and `if` appear only as a short preview here and
are taught in lessons 5 and 6.

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **string** | Python's type for text (`str`) |
| **character** | one letter, digit, space or punctuation mark; `"Hi 5!"` has five |
| **sequence** | values stored in order, each with a numbered position; strings and lists are sequences |
| **index** | a position number in square brackets, `word[0]`; counting starts at 0 |
| **negative index** | counts from the end: `word[-1]` is the last character |
| **slice** (`[start:stop]`) | a new string from `start` up to, but not including, `stop` |
| **step** (`[start:stop:step]`) | how far a slice moves each time; `[::-1]` walks backwards, reversing |
| **immutable** | cannot be changed in place; you build a new string instead |
| **method** | a function that belongs to a value, called with a dot: `s.upper()` |
| **whitespace** | spaces, tabs and newlines |
| **list** | several values in square brackets, `['a', 'b']` (a later lesson) |
| **concatenate** | join strings end to end with `+` |
| **loop** | code that repeats its block, here once per character (a later lesson) |
| **format specification** | instructions after a colon inside an f-string's braces: `{price:.2f}` |
| **fixed-point** (`.2f`) | written with exactly that many decimals |
| **palindrome** | text that reads the same backwards |

### Python operators, functions and methods

| Name | What it does |
|---|---|
| `s[i]`, `s[a:b]`, `s[a:b:step]` | one character; a slice; a slice with a step |
| `s.strip()` | removes whitespace at both ends |
| `s.lower()`, `s.upper()` | the text in lower case; in upper case |
| `s.replace(old, new)` | every `old` replaced by `new` |
| `s.split(sep)` | breaks the text into a list at each `sep`; with no argument, at any whitespace, dropping empty pieces |
| `glue.join(pieces)` | joins a list of strings with `glue` between them: `"-".join(["a", "b"])` is `'a-b'` |
| `s.startswith(text)` | `True` if `s` begins with `text` |
| `s.count(text)` | how many times `text` appears |
| `s.find(text)` | the first position of `text`, or `-1` if absent |
| `s.isalpha()`, `s.isdigit()`, `s.isspace()` | `True` if every character is a letter; a digit; whitespace (`False` for an empty string) |
| `a in b` | `True` if `a` appears anywhere inside `b` |
| `len(s)` | the number of characters |
| `+`, `*` on strings | join two strings; repeat a string: `"ab" * 3` is `'ababab'` |
| `str(x)` | converts a value to text, so it can be joined with `+` |
| `for ch in s:` | runs the block once per character, with `ch` set to it |
| `if test:` | runs the block under it only when `test` is `True` (a preview; lesson 5 covers it) |
| `f"{x:.2f}"`, `{x:>5}`, `{x:.0%}` | two decimals; right-aligned in 5 characters (`<` left, `^` centre); as a percentage |

### Errors

| Error | Means |
|---|---|
| `IndexError` | an index past the end of the string (a slice past the end is not an error) |
| `TypeError` | an operation on the wrong type, such as `"Level " + 3` |

---

Almost every program handles text: names, messages, file contents, web
pages. Python's type for text is the string, and it comes with a large set
of tools for cutting text up, searching it and reshaping it, so you rarely
have to do those jobs character by character yourself.

A string is a **sequence** of characters: the characters are stored in order,
and each one has a numbered position. Letters, digits, spaces and punctuation
are all characters, so `"Hi 5!"` is five characters long. Python has other
sequence types too, such as the lists you meet later, and most things that
work on one sequence work on all of them. What you learn here carries over.

## Indexing and slicing

Square brackets after a string pick out part of it. A single number is an
**index** and gives you one character. Positions start at 0, not 1, so the
first character is `[0]` and the second is `[1]`. Negative positions count
from the end: `[-1]` is the last character, `[-2]` the one before it.

```pycon
>>> word = "learnbox"
>>> word[0]
'l'
>>> word[-1]
'x'
>>> word[0:5]    # start is included, stop is not
'learn'
>>> word[5:]     # leave out stop to go to the end
'box'
>>> word[:5]     # leave out start to begin at 0
'learn'
>>> word[::-1]   # a step of -1 walks backwards
'xobnrael'
```

`[start:stop]` with a colon is a **slice**: it gives you a new string made of
several characters. The start position is included and the stop position is
not, so `word[0:5]` is positions 0, 1, 2, 3 and 4. It helps to picture the
positions as sitting *between* the characters:

```text
  l   e   a   r   n   b   o   x
0   1   2   3   4   5   6   7   8
```

`word[0:5]` is everything between mark 0 and mark 5. A useful result of this
rule: `stop - start` is the length of the slice, and `word[:5]` plus
`word[5:]` always gives back the whole word.

A third number, `[start:stop:step]`, is the step: how far to move each time.
A step of 2 takes every other character, and a step of -1 walks backwards from
the end, which is the usual Python way to reverse a string.

An index past the end is an error, but a slice past the end is not; it stops
quietly at the end:

```pycon
>>> word[20]
Traceback (most recent call last):
  ...
IndexError: string index out of range
>>> word[5:20]
'box'
```

Strings cannot be changed in place: once a string exists, its characters
stay as they are. `word[0] = "L"` is an error. You build a new string
instead, for example `"L" + word[1:]`, and point a variable at that.

> Try it: with `word = "learnbox"` at the `>>>` prompt, predict
> `word[2:5]`, `word[-3:]` and `word[::2]`, then check each one.

::drill 1 2

## Common methods

A **method** is a function that belongs to a value. You call it by writing
the value, a dot, and the method's name, like `s.upper()`, and it works on
the value before the dot. Strings come with dozens of them. Because a string
can never change, none of these methods change the original; each returns a
new string, and `s` itself is the same afterwards. To keep a result, assign
it: `s = s.strip()`.

```pycon
>>> s = "  Hello, World  "
>>> s.strip()              # trim spaces at both ends
'Hello, World'
>>> s.lower()
'  hello, world  '
>>> s.upper()
'  HELLO, WORLD  '
>>> s.replace("World", "Python")
'  Hello, Python  '
>>> "a,b,c".split(",")
['a', 'b', 'c']
>>> "one  two".split()     # no argument: split on any whitespace
['one', 'two']
>>> "-".join(["a", "b"])   # the opposite of split
'a-b'
>>> "hello".startswith("he")
True
>>> "hello".count("l")
2
>>> "hello".find("l")      # the first position...
2
>>> "hello".find("z")      # ...or -1 if it is not there
-1
```

`split()` breaks a string into a **list** of smaller strings (lists are
covered properly later; for now, a list is several values in square
brackets). With an argument, it cuts at every place that text appears. With no
argument, it cuts at any run of spaces, tabs or newlines and drops empty
pieces, which is usually what you want for words. `join()` goes the other way:
the string before the dot is the glue that is placed between the pieces.

> Try it: predict `"  Ada  Lovelace ".lower().split()`, then
> `"_".join("a b c".split())`. Each method works on the result of the one
> before it.

::drill 3 4

Some methods answer a yes-or-no question about what a string contains. They
return `True` only if **every** character in the string passes, and `False`
for an empty string:

```pycon
>>> "a".isalpha()
True
>>> "7".isdigit()
True
>>> " ".isspace()
True
>>> "abc1".isalpha()     # the 1 is not a letter
False
```

## in and len

```pycon
>>> "box" in "learnbox"
True
>>> len("learnbox")
8
```

`in` checks whether one string appears anywhere inside another, and gives
`True` or `False`. `len()` gives the number of characters. Since positions
start at 0, the last valid index is always `len(word) - 1`.

::drill 5

## Joining and repeating

`+` sticks strings together end to end, and `*` repeats a string a number of
times:

```pycon
>>> "learn" + "box"
'learnbox'
>>> "ab" * 3
'ababab'
>>> "=" * 20
'===================='
```

`+` only joins a string to another string. Joining a number to text is an
error until you convert the number with `str()`, or use an f-string:

```pycon
>>> "Level " + 3
Traceback (most recent call last):
  ...
TypeError: can only concatenate str (not "int") to str
>>> "Level " + str(3)
'Level 3'
```

::drill 6

## Looping over characters

```python
for ch in "abc":
    print(ch)
```

```output
a
b
c
```

The loop runs its indented body once for each character, with `ch` set to
that character each time. `for` works the same way on the list that
`split()` gives you: once for each word. Lesson 6, *Loops*, covers `for`
properly; this is enough to go through a string or a list of words.

To keep only some of the characters, put an `if` inside the loop. The line
indented under `if` runs only when the test after `if` is `True`. Lesson 5,
*Making decisions*, covers `if` in full. Here it builds a new string from the
digits alone:

```python
digits = ""
for ch in "R2-D2":
    if ch.isdigit():
        digits += ch
print(digits)
```

```output
22
```

`digits` starts as an empty string, `""`, and `+=` adds one character to it
each time a digit turns up. The original string is not changed.

::drill 7

## Optional: formatting numbers inside f-strings

Inside an f-string's braces, a colon after the value starts a **format
specification**: instructions for how the value should be written out. The
value itself is not changed, only the text produced from it.

```pycon
>>> price = 3.5
>>> f"{price:.2f}"      # two decimals
'3.50'
>>> f"{42:>5}"          # right-aligned in 5 characters
'   42'
>>> f"{0.256:.0%}"      # as a percentage, no decimals
'26%'
```

Reading them: `.2f` means "a fixed-point number with 2 digits after the
decimal point" (it rounds, and pads with zeros when needed, so 3.5 becomes
`3.50`). `>5` means "right-align in a space 5 characters wide"; `<` would
align left and `^` would centre. `%` multiplies by 100 and adds a percent
sign, and `.0` before it asks for no decimal places.

## Your turn

In `strings.py`, write:

- `initials(full_name)` returns the first letter of each word, upper-cased
  and joined with nothing in between: `initials("ada lovelace")` returns
  `"AL"`. Extra spaces between the words make no difference.
- `is_palindrome(text)` returns `True` if the text reads the same
  backwards, **ignoring case, spaces and punctuation**, and `False`
  otherwise. `"Never odd or even"` is one: keep only its letters,
  lower-cased, and you get `neveroddoreven`, which is the same in both
  directions.
- `mask_card(number)` returns the same string with every character except
  the last four replaced by `*`, so the result is as long as the input:
  `mask_card("4111111111111111")` returns `"************1111"`.
- `slugify(title)` returns the words in lower case, joined by single
  hyphens, with no spaces left anywhere:
  `slugify("  Hello World  From Python ")` returns
  `"hello-world-from-python"`.

Press **Run** and try each function at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- `s[i]` is one character and `s[start:stop]` a slice; the start is
  included, the stop is not, and `s[::-1]` reverses.
- Strings never change. Methods such as `strip()`, `lower()` and `replace()`
  return a new string, so assign the result to keep it.
- `split()` cuts text into a list of words; `"glue".join(words)` puts them
  back together.
- A `for` loop with `+=` builds a new string one piece at a time, and an
  `if` inside it keeps only the pieces you want.

Next: lesson 5, *Making decisions*, chooses what runs with `if`, `elif` and
`else`.
