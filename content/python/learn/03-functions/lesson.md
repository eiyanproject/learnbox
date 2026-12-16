---
title: Functions
summary: Package a calculation under a name, give it inputs, and return a result.
order: 3
files: [drills.py, functions.py]
run: python -i functions.py
hints:
  - "Every function here must hand its answer back with `return`. A function that only calls `print()` gives the test `None`."
  - "`def greet(name, greeting=\"Hello\"):` makes `greeting` optional. Build the text with an f-string: `f\"{greeting}, {name}!\"`."
  - "For `bmi`, the formula is `weight_kg / height_m ** 2`. `**` happens before `/`; then wrap it all in `round(..., 1)`."
  - "`split_bill` returns two values: work out the share first, then use it to work out the leftover, and `return share, leftover`."
  - "`share = round(total / people, 2)`, then `return share, round(total - share * people, 2)`."
---

## What you'll learn

The moment you need the same calculation twice, you want a function: write
it once, give it a name, and call it with new values. Every **Check** from
here on tests functions you write.

After this lesson you can:

- define a function with parameters, and call it with arguments;
- `return` a value instead of printing it;
- give a parameter a default value, and call a function with keyword
  arguments;
- return two values and unpack them into two names.

Builds on: lesson 2, *Variables and numbers*: variables, arithmetic and
`round()`.

This lesson covers defining and calling functions. It does not cover
functions that make decisions (lesson 5, *Making decisions*) or functions that
take any number of arguments (Intermediate lesson 1, *Functions in depth*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **function** | a named block of code you define once and call as often as you like |
| **define** | create a function with `def`; this does not run it yet |
| **call** | run a function: its name and brackets, `area(3, 4)` |
| **drill** | a small function to write in a box in the lesson text, with its own **Run** button |
| **parameter** | a name in the definition for an input the function will be given: `width` |
| **argument** | the actual value given in a call: the `3` in `area(3, 4)` |
| **colon** (`:`) | ends the line before a block; means "a block follows" |
| **block** | a group of lines that belong together, marked by indentation |
| **body** | the indented block under `def`: what runs on each call |
| **indentation** | spaces at the start of a line (4 by convention); in Python it is required, not decoration |
| **return value** | what a call hands back to the code that called it |
| **local variable** | a variable created inside a function; it exists only while that call runs |
| **`None`** | Python's value for "nothing here"; what a function gives back if it never reaches `return` |
| **`...` prompt** | the prompt waiting for the rest of a block; finish with Enter on an empty line |
| **default value** | the value a parameter gets when the caller leaves it out: `greeting="Hello"` |
| **positional argument** | an argument matched to a parameter by its position |
| **keyword argument** | an argument matched by name in the call: `greet(name="Ana")` |
| **f-string** (`f"..."`) | text where `{...}` is worked out as code and the result put in |
| **tuple** | a fixed group of values in brackets, `(3, 2)`; how a function returns several values |
| **unpacking** | giving each value of a group its own name: `whole, rest = divide(17, 5)` |
| **docstring** | a string as the first line of a function's body, describing what it does |
| **triple quotes** (`"""`) | a string that may run over several lines |

### Python keywords and functions

| Name | What it does |
|---|---|
| `def` | starts a function definition: `def area(width, height):` |
| `return` | hands a value back and ends the function at once |
| `print(...)` | shows something to a human; it does **not** give a value back to the code |
| `round(value, digits)` | rounds to that many decimal places |
| `help(function)` | shows a function's docstring and parameters; press `q` to leave |
| `function.__doc__` | where Python keeps the docstring |
| `pass` | a statement that does nothing; a placeholder for a body that cannot be empty |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python -i functions.py` | runs the file, then leaves you at the `>>>` prompt to try the functions |
| `q` | leaves the help screen |

---

A **function** is a named block of code. You define it once and then **call**
it, by name, as often as you like. Instead of writing the same calculation
in five places, you write it once, give it a name, and use the name. If the
calculation ever needs fixing, there is only one place to fix it.

```python
def area(width, height):
    return width * height

print(area(3, 4))
print(area(10, 2))
```

```output
12
20
```

Piece by piece:

- `def` (short for define) starts the definition. Then comes the function's
  name, `area`, and in brackets its **parameters**, `width` and `height`:
  the names the function uses for the inputs it will be given.
- The line ends with a colon, `:`. Python uses a colon to say "a block
  follows".
- The indented lines under it are the **body**: the code that runs each time
  the function is called. Many languages mark a block with curly braces;
  Python uses indentation instead, and the indentation is required, not
  decoration. The convention is 4 spaces. The body ends at the first line
  that is no longer indented.
- `return` hands a value back to the code that called the function, and
  ends the function at that point. Any lines after a `return` that runs are
  skipped.

Defining a function does not run it. Python only notes that `area` now
exists. The body runs when a call happens: `area(3, 4)` runs the body with
`width` set to `3` and `height` set to `4`, and the call itself then stands
for the returned value, `12`, which `print()` shows. The values given in a
call, `3` and `4` here, are called **arguments**; the parameters are the
names they arrive under.

Variables created inside a function exist only while that call runs. Code
outside the function cannot see them; it only gets what is returned.

> Try it: add `area` to `functions.py` for a moment, press Run, and at the
> `>>>` prompt predict `area(2, 5) + area(1, 1)` before you press Enter.

From this lesson on, small practice **drills** sit in the lesson text, each
under the part it practises. Write the function in the box, then press the
box's own **Run** to test that drill alone. **Check** runs every drill too:
the lesson passes when the drills and the task all pass.

::drill 1 2

## print is not return

This trips up almost everyone at least once. Both of the functions below seem
to "give you" 5 at the prompt, but only one of them hands 5 back to your code.

(At the `>>>` prompt, typing a line that ends in `:` switches the prompt to
`...`, meaning Python is waiting for the rest of the block. Type the indented
lines, then press Enter on an empty `...` line to finish it.)

```pycon
>>> def add_print(a, b):
...     print(a + b)
...
>>> def add_return(a, b):
...     return a + b
...
>>> x = add_print(2, 3)    # shows 5...
5
>>> print(x)               # ...but x is None
None
>>> y = add_return(2, 3)   # shows nothing...
>>> y                      # ...but y is 5
5
```

`print` shows something to a human. `return` gives a value to the code.
Tests, and other functions, can only use what you `return`.

> Try it: at the prompt, define `def double(n):` with the body
> `return n * 2`. Predict `double(double(3))`, then check. Would it still
> work if the body were `print(n * 2)`?

`None` is Python's value for "nothing here". A function that ends without
reaching a `return` gives back `None` automatically. That is why `x` above is
`None`: `add_print` showed 5 on the screen, then finished without returning
anything. The prompt does not display `None` on its own line, which is why
`x` had to be printed to see it.

::drill 3

## Default values and keyword arguments

```pycon
>>> def greet(name, greeting="Hello"):
...     return f"{greeting}, {name}!"
...
>>> greet("Ana")
'Hello, Ana!'
>>> greet("Ana", "Hi")
'Hi, Ana!'
>>> greet(greeting="Yo", name="Ana")    # by name, in any order
'Yo, Ana!'
```

`greeting="Hello"` gives the parameter a **default value**: if the caller
leaves that argument out, the parameter gets `"Hello"`. A parameter without a
default must always be given. Parameters with defaults have to come after the
ones without, which is why `greeting` is last.

Arguments are normally matched to parameters by position: the first argument
goes to the first parameter, and so on. Writing `name=value` in the call
instead matches by name, which is called a **keyword argument**. Keyword
arguments can come in any order, and they make a call easier to read when a
function takes several values.

> Try it: predict what `greet("Bo", greeting="Hey")` returns, then type
> the `greet` definition at the prompt and call it.

::drill 4

The `f"..."` is an **f-string** (f for formatted). Anything inside `{}` in
it is worked out as Python code, and the result is put into the text at that
point. Without the `f` in front, the braces are ordinary characters and
the name inside them is not replaced:

```pycon
>>> name = "Ana"
>>> f"Hi, {name}!"
'Hi, Ana!'
>>> "Hi, {name}!"
'Hi, {name}!'
```

::drill 5

## Returning more than one value

Separate the values with commas after `return`, and unpack them where you
call the function:

```pycon
>>> def divide(a, b):
...     return a // b, a % b
...
>>> whole, rest = divide(17, 5)
>>> whole
3
>>> rest
2
```

Strictly speaking the function still returns one value: `return a // b, a %
b` packs the two values into a **tuple**, a fixed group of values written in
brackets. `whole, rest = ...` then unpacks the tuple into two names, one
value each. You can see the tuple if you do not unpack it:

```pycon
>>> divide(17, 5)
(3, 2)
```

Tuples get a lesson of their own later. For now, "return several values with
commas, unpack them with commas" is all you need.

::drill 6

## Optional: docstrings

A string placed as the very first line of a function's body is its
**docstring**: a description of what the function does. Python stores it with
the function, and `help()` shows it. Try `help(area)` at the `>>>` prompt
(press `q` to leave the help screen). Triple quotes, `"""`, are used so the
description can run over several lines if it needs to.

```pycon
>>> def area(width, height):
...     """Area of a rectangle."""
...     return width * height
...
>>> area.__doc__
'Area of a rectangle.'
```

`area.__doc__` is where Python keeps the docstring; `help(area)` shows the
same text, laid out with the function's parameters before it. A function
without a docstring has `None` there.

## Your turn

Write the four functions in `functions.py`. Each one currently has `pass` as
its body. `pass` is a statement that does nothing; it is there because a
body cannot be empty. Replace it with your code.

- `square(n)` returns `n` multiplied by itself: `square(4)` is `16`.
- `greet(name, greeting="Hello")` returns a greeting for `name`, such as
  `"Hello, Ana!"`. A second argument replaces the word Hello:
  `greet("Ana", "Welcome")` is `"Welcome, Ana!"`.
- `bmi(weight_kg, height_m)` returns the weight divided by the height
  squared, **rounded to 1 decimal place**: `bmi(70, 1.75)` is `22.9`.
- `split_bill(total, people)` splits a bill evenly and returns **two
  values**:

  1. the **share**: what each person pays, which is `total / people`
     rounded to 2 decimals;
  2. the **leftover**: what is still unpaid after everyone has paid that
     share, which is `total - share * people`, also rounded to 2 decimals.

  The leftover exists because the share was rounded. Split 100 between 3
  people and each pays `33.33`. Three of those come to 99.99, so 0.01 of the
  bill is left: `split_bill(100, 3)` returns `(33.33, 0.01)`. When the bill
  divides exactly, nothing is left: `split_bill(90, 3)` returns `(30.0, 0.0)`.

Press **Run** and try each function at the `>>>` prompt, then **Check**. You
pass when every test passes, the drills' tests included.

## Key points

- `def name(parameters):` defines a function; the indented body runs only
  when the function is called with arguments.
- `return` hands a value back to the caller. `print()` only shows it, and a
  function with no `return` gives back `None`.
- A parameter with a default can be left out; keyword arguments
  (`greeting="Hi"`) match by name, in any order.
- `return a, b` returns a tuple; `x, y = f()` unpacks it.

Next: lesson 4, *Strings*, looks inside text: picking out characters,
changing case and formatting numbers.
