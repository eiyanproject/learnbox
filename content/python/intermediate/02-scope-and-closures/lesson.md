---
title: Scope and closures
summary: How Python finds a name, nonlocal, and functions that remember their surroundings.
order: 2
files: [drills.py, closures.py]
run: python -i closures.py
hints:
  - "Every function here defines an inner function and returns it, without brackets. The inner function keeps using the outer function's variables after the outer one has returned."
  - "`make_counter`: set `count = start`, then an inner `def increment(): nonlocal count; count += 1; return count`, and return `increment`."
  - "`make_multiplier(n)` returns `lambda x: x * n`. The lambda remembers `n`."
  - "`make_accumulator`: keep a list outside the inner function; appending to it needs no `nonlocal` because you never reassign the name."
  - "`make_adders`: the loop-variable trap. Bind the current value with a default argument, `lambda x, i=i: x + i`."
---

## What you'll learn

A function can remember values between calls without a class or a global
variable. That depends on exactly how Python finds a name, which also
explains some of its most confusing errors.

After this lesson you can:

- say which variable a name refers to, using the LEGB order;
- explain an `UnboundLocalError` and fix it;
- write a closure, using `nonlocal` when it reassigns a variable;
- avoid the late-binding trap when making functions in a loop.

Builds on: lesson 1, *Functions in depth* (functions as values, defaults),
and Beginner lesson 9, *Comprehensions*.

This lesson covers scope and closures. It does not cover functions that
wrap other functions (lesson 3, *Decorators*) or classes (Advanced lesson 1,
*Inheritance, properties and ABCs*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **scope** | the region of a program where a name can be seen |
| **LEGB** | the order Python searches for a name: Local, Enclosing, Global, Built-in |
| **local scope** | inside the current function |
| **enclosing scope** | inside a function that contains this one |
| **global scope** | the module's top level |
| **built-in scope** | names Python always has: `len`, `print`, `range` |
| **module** | one Python file; its top level is the global scope |
| **shadow** | an inner name hiding an outer one of the same name |
| **unbound** | has no value yet |
| **state** | data a program keeps and changes over time |
| **reassign** | point a name at a new value (`=`, `+=`); needs `nonlocal` or `global` for an outer name |
| **mutate** | change the object a name points at (`items.append(x)`); needs no `nonlocal` |
| **inner function** | a function defined inside another |
| **closure** | a function bundled with the variables it uses from where it was defined, kept alive after the outer function returns |
| **late binding** | a closure looks a name up when it is **called**, not when it is made |
| **default-argument capture** | `lambda i=i: i` freezes the current value, because defaults are worked out once |
| **average** | the total of the values divided by how many there are |

### Python keywords

| Name | What it does |
|---|---|
| `global name` | in a function, makes `name` mean the module-level variable |
| `nonlocal name` | in an inner function, makes `name` mean the enclosing function's variable |
| `return inner` | returns the inner function itself (no brackets, so it is not called) |
| `lambda x: x * n` | a small function; it remembers `n` from where it was made |
| `+=` | counts as an assignment, so it makes the name local |

### Errors

| Error | Means |
|---|---|
| `UnboundLocalError` | a local variable was read before it was given a value, typically `count += 1` on a global without `global` |

---

A name's **scope** is the region of a program where that name can be seen.
A variable created inside a function exists only inside that function, so two
functions can each have their own `total` without interfering. This lesson
shows how Python decides which variable a name refers to. A powerful thing
falls out of the rules: functions that remember values from the place where
they were created.

## Where Python looks for a name: LEGB

When code uses a name, Python searches four scopes in order, and uses the
first one where the name exists:

1. **L**ocal: inside the current function
2. **E**nclosing: inside any function that contains this one
3. **G**lobal: the module's top level
4. **B**uilt-in: `len`, `print`, `range`...

```pycon
>>> x = "global"
>>> def outer():
...     x = "enclosing"
...     def inner():
...         return x          # finds the enclosing x
...     return inner()
...
>>> outer()
'enclosing'
```

There are three different variables called `x` here. `inner` has no `x` of
its own (no local), so Python looks in the enclosing function, `outer`. It
finds `x = "enclosing"` there and stops. The global `x` is never reached. When an
inner name hides an outer one like this, the inner one is said to
**shadow** it.

The built-in scope is why `len` and `print` work everywhere without being
imported. It is also why naming your own variable `list` or `str` is a bad
idea. Your global `list` would shadow the built-in one, and `list(...)`
would stop working in that module.

> Try it: delete the line `x = "enclosing"` and predict what `outer()`
> returns now. Then type `list = [1]` and try `list("ab")`. What happens?
> (`del list` brings the built-in back.)

## Assigning makes a name local

Reading a global variable from inside a function works fine. Assigning to
one does not do what you might expect. Python reads a function's definition
before running any of it. Any name assigned anywhere in its body is treated
as local for the **whole** function, even on lines before the assignment.
That includes `=`, `+=` and a loop variable. That gives this confusing error:

```pycon
>>> count = 0
>>> def bump():
...     count += 1        # makes count local to bump - but it has no value yet
...
>>> bump()
Traceback (most recent call last):
  ...
UnboundLocalError: cannot access local variable 'count'...
```

`count += 1` means `count = count + 1`, so it is an assignment, so `count`
is local to `bump`. The right-hand side then tries to read the *local*
`count`, which has no value yet. Python stops with `UnboundLocalError`
("unbound" means "has no value"). The global `count = 0`
is never even considered.

Writing `global count` as the first line of `bump` would fix it: it tells
Python that `count` in this function means the module-level variable. But
module-level state changed from inside functions is hard to follow, because
any function anywhere might be the one that changed it. There is almost
always a better design: pass the value in as an argument and return the new
one, or keep the state in an object.

## nonlocal

`nonlocal` is the same idea one level in. It lets an inner function
reassign a variable of the function enclosing it, instead of creating a new
local one:

```pycon
>>> def make_counter():
...     count = 0
...     def increment():
...         nonlocal count
...         count += 1
...         return count
...     return increment
...
>>> c = make_counter()
>>> c(), c(), c()
(1, 2, 3)
>>> d = make_counter()
>>> d()                  # each call to make_counter has its own count
1
```

`make_counter` does not return a number; it returns the `increment` function
itself (no brackets, so it is not called). `c` is now that function, and
each `c()` adds one to `count` and returns it. Without `nonlocal`,
`count += 1` would make a new local `count` inside `increment`. It would
fail exactly as `bump` did.

You only need `nonlocal` to **reassign** a name. Mutating an object the name
refers to, such as `items.append(x)`, does not assign to `items`. It changes
the list `items` already points at, so it works without `nonlocal`:

```pycon
>>> def make_log():
...     items = []
...     def log(x):
...         items.append(x)      # no assignment to items, no nonlocal needed
...         return items
...     return log
...
>>> log = make_log()
>>> log("a")
['a']
>>> log("b")
['a', 'b']
```

## Closures

`increment` in `make_counter` is a **closure**: a function bundled with the variables it
uses from where it was defined. Normally a function's local variables vanish
when it returns. Here, though, `increment` still needs `count`, so Python
keeps `count` alive for as long as `increment` exists, even after
`make_counter` has returned. Each call of `make_counter` creates a new
`count` and a new `increment` that uses it. That is why `d` started again
from 1 instead of carrying on from `c`'s 3.

Closures are a lightweight alternative to a class with one method. The
outer function's arguments play the part of `__init__`, and the inner
function is the method:

```pycon
>>> def make_greeter(greeting):
...     def greet(name):
...         return f"{greeting}, {name}!"
...     return greet
...
>>> hello = make_greeter("Hello")
>>> hello("Ana")
'Hello, Ana!'
```

> Try it: make `hi = make_greeter("Hi")` as well, and predict `hi("Bo")`
> and `hello("Bo")`. Then remove the `nonlocal` line from `make_counter`
> and predict what `c()` does.

::drill 1 2

## The late-binding trap

A closure captures the **variable**, not the value it held at the time the
function was created. Usually the difference does not show, but in a loop it
does:

```pycon
>>> funcs = [lambda: i for i in range(3)]
>>> [f() for f in funcs]      # not [0, 1, 2]
[2, 2, 2]
```

The comprehension creates three separate lambdas, but they all refer to the
same single variable `i`. None of them looks at `i` until it is **called**.
By then the loop has finished, leaving `i` at its last value, 2. So all
three return 2. This is called **late binding**: the name is looked up late,
at call time.

The usual fix is to capture the current value with a default argument:

```pycon
>>> funcs = [lambda i=i: i for i in range(3)]
>>> [f() for f in funcs]
[0, 1, 2]
```

`i=i` looks odd, but it reads as "a parameter called `i`, whose default is
the current value of the loop's `i`". It uses the rule from lesson 1 that
made mutable defaults a trap: a default is worked out once, when the
function is created. Here that is exactly what we want. Each lambda gets
its own copy of the value at the moment it was made.

::drill 3

## Your turn

In `closures.py`, every function returns a function (or a list of them):

- `make_counter(start=0)` returns a function that gives the next number
  after `start` each time it is called. With `count = make_counter(5)`, the
  first `count()` returns `6` and the second returns `7`.
- `make_multiplier(n)` returns a function that multiplies its argument by
  `n`: `make_multiplier(3)(5)` is `15`.
- `make_accumulator()` returns a function `add(x)` that remembers every
  value it has been given, across calls. It returns the average of all of
  them so far. With `add = make_accumulator()`, `add(10)` returns `10.0`,
  then `add(20)` returns `15.0`, then `add(60)` returns `30.0`.
- `make_adders(n)` returns a list of `n` functions, where the one at index
  `i` adds `i` to its argument. Calling each function of `make_adders(3)`
  with `10` gives `10`, `11` and `12`. The starter has the late-binding
  bug, so it gives `12`, `12`, `12`: fix it.

Each call of a `make_...` function must start fresh: two counters do not
share a count. Press **Run** and try them at the `>>>` prompt, then
**Check**. You pass when every test passes.

## Key points

- Python looks a name up in four scopes, in order: local, enclosing,
  global, built-in (LEGB).
- Assigning to a name anywhere in a function makes it local for the whole
  function; reading it before then is an `UnboundLocalError`.
- A closure is an inner function that keeps the outer function's
  variables; it needs `nonlocal` only to reassign one, not to change a list.
- Functions made in a loop all see the loop variable's last value; capture
  each value with a default, `lambda x, i=i: ...`.

Next: lesson 3, *Decorators*, uses closures to wrap a function in extra
behaviour without changing its code.
