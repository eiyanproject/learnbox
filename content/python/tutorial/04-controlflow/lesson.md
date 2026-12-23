---
title: "4. More Control Flow Tools"
summary: "if Statements; for Statements; The range() Function; break and continue Statements; else Clauses on Loops; pass Statements; match Statements; Defining Functions; More on Defining Functions; Intermezzo: Coding Style"
order: 4
files: ["try.py"]
run: "python -i try.py"
source: "[4. More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **control flow** | the order in which a program's lines run, including choices and repeats |
| **statement** | one instruction in a program |
| **keyword** | a word that is part of the language, such as `if`; you cannot use it as a name |
| **indentation**, **indented** | spaces at the start of a line, showing what belongs together |
| **constant** | a value that does not change |
| **iterate**, **iterates**, **iterating** | go through items one at a time |
| **iteration** | one pass through a loop |
| **arithmetic progression** | numbers with the same distance between them: 0, 3, 6, 9 |
| **halting condition** | the check that ends a loop |
| **sequence** | values kept in order, such as a list, a tuple or a text |
| **collection** | a value that holds other values, such as a list or a dictionary |
| **built-in**, **builtin** | always available in Python, with nothing to import |
| **index**, **indices** | the position number of an item, counted from 0 |
| **increment** | the amount added at each step |
| **object** | any value in Python: a number, a text, a list, a function |
| **might object** | here a verb: might disagree |
| **iterable** | anything you can loop over: it hands out its items one at a time |
| **construct** | a piece of the language, such as a `for` loop |
| **exhausted** | used up: no items are left to hand out |
| **innermost enclosing** | the closest one around this line |
| **clause** | one part of a longer statement, such as the `else` part of an `if` |
| **terminated** | ended |
| **exception** | an error that happens while a program runs, which the program can deal with |
| **raised** | an exception is raised when an error is reported while the program runs |
| **prime number** | a whole number greater than 1 that divides evenly only by 1 and itself |
| **syntactically** | according to the rules for how code must be written |
| **place-holder**, **placeholder** | something that fills a spot until the real thing is written |
| **abstract level** | thinking about what the parts do, before how they do it |
| **ellipsis literal** | three dots, `...`, written as a value |
| **expression** | code that produces a value, such as `2 + 3` |
| **pattern** | in `match`, a shape that a value is compared with |
| **pattern matching** | comparing a value with several shapes and taking parts out of the one that fits |
| **case block** | one `case` line and the lines under it |
| **switch statement** | what other languages use to choose between many fixed values |
| **subject**, **subject value** | the value written after `match`, which every `case` is tested on |
| **literal** | a value written directly in the code, such as `404` or `"yes"` |
| **branch**, **branches** | one of the possible paths, of which only one runs |
| **wildcard** | a pattern that fits anything |
| **unpacking**, **unpacked**, **unpack** | taking a group of values apart into separate ones |
| **unpacking assignment** | giving several names values from one group: `x, y = point` |
| **bind**, **binds**, **binding** | make a name refer to a value |
| **class**, **classes** | a design for your own kind of object: the data it holds and what it can do |
| **constructor** | the call that makes a new object from a class: `Point(1, 2)` |
| **attribute** | a value that belongs to an object, reached with a dot: `point.x` |
| **dataclass**, **dataclasses** | a class made mainly to hold named values; Python writes its routine methods for you |
| **dotted name** | a name with a dot in it, such as `Color.RED` |
| **standalone name** | a name by itself, with no dot |
| **nested** | placed inside another of the same kind |
| **guard** | an extra `if` after a pattern; the case runs only when it is also true |
| **iterator** | an object that hands out items one at a time and remembers where it is |
| **mapping pattern** | a pattern that looks for certain keys in a dictionary |
| **dictionary** | a store that finds a value by its key |
| **redundant** | adding nothing, because it is already so |
| **subpattern** | a pattern inside a bigger pattern |
| **equality** | having the same value |
| **identity** | being the very same object, not only an equal one |
| **singleton** | a value that exists only once, such as `None` |
| **capture variable** | a name in a pattern that receives the matching value |
| **PEP 636**, **PEP 8**, **PEP 484**, **PEP 3107** | a numbered document that proposes or explains a part of Python; PEP stands for Python Enhancement Proposal |
| **Fibonacci series** | numbers in which each one is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8 |
| **arbitrary** | any you like |
| **parenthesized** | put between round brackets |
| **formal parameter** | a name in the brackets of a function definition, which receives a value at each call |
| **parameter** | a name in a function's definition that receives a value |
| **actual parameter** | the value you hand over when you call the function; also called an argument |
| **argument** | a value you hand to a function when you call it |
| **function body** | the indented lines that run when the function is called |
| **docstring**, **documentation string** | a text on the first line of a function, class or module that says what it does |
| **symbol table** | Python's list of names and the values they refer to |
| **local variable** | a variable made inside a function; it exists only during that call |
| **global variable** | a variable made at the top level of a file, outside every function |
| **enclosing function** | a function that contains this one |
| **referenced**, **reference** | using a name to reach its value; a reference is the link from a name to an object |
| **call by value** | the function receives the value itself, not your variable. In Python that value is a link to the object |
| **call by object reference** | the function receives a link to the same object, so changes made inside the object are seen outside |
| **recursively** | by calling itself |
| **user-defined function** | a function written by you, not one that comes with Python |
| **procedure** | another language's word for a function that gives nothing back |
| **suppressed** | left out, not shown |
| **interpreter** | the program that reads Python code and runs it |
| **method** | a function that belongs to an object, called with a dot: `result.append(a)` |
| **type** | the kind of an object, such as text, list or whole number |
| **ambiguity** | being possible to understand in two ways |
| **default value** | the value a parameter gets when the call leaves it out |
| **mandatory argument** | an argument every call must give |
| **optional argument** | an argument a call may leave out |
| **scope** | the part of a program where a name can be used |
| **evaluated** | worked out to a value |
| **mutable** | can be changed in place, as a list can |
| **for instance** | for example; nothing to do with an instance of a class |
| **instance** | one object made from a class |
| **accumulates** | collects more and more |
| **subsequent** | later |
| **keyword argument** | an argument given by name: `voltage=1000` |
| **positional argument** | an argument matched by its place in the call: first value to first parameter |
| **tuple** | a fixed group of values, written with commas: `(1, 2)` |
| **positional-only** | can be given by place only, never by name |
| **keyword-only** | can be given by name only |
| **positional-or-keyword** | can be given either way |
| **named parameter** | another word for a parameter you can give by name |
| **calling convention** | the agreed way to hand values to a function |
| **collision** | two things claiming the same name |
| **key features** | the most important features |
| **key** | in a dictionary, the name you look a value up by |
| **use case** | the situation something is made for |
| **API** | application programming interface: the functions and names other people's code may use |
| **breaking API change** | a change that stops other people's working code from working |
| **variadic** | taking any number of arguments |
| **anonymous function** | a function without a name |
| **lambda expression**, **lambda function**, **lambda form** | a small function written in one line: `lambda a, b: a + b` |
| **syntactic sugar** | a shorter way to write something the language can already do |
| **semantically** | in what it means and does, whatever it looks like |
| **function object** | the function itself as a value, which you can store or hand over |
| **sorting key function** | a function that says what to sort each item by |
| **convention** | a habit people agree on; Python does not enforce it |
| **side effect** | anything a function does besides giving back a value, such as printing or changing a list |
| **parser** | the part of Python that reads your code and works out its structure |
| **annotation**, **function annotation** | a note in the code saying which type a value should have; Python does not check it |
| **metadata** | information about something, here about the function |
| **coding style** | habits for laying out code so that people can read it |
| **operator** | a sign that does something with values, such as `+` |
| **encoding** | the rule for storing characters as bytes |
| **UTF-8** | the most common encoding; it can store the characters of every language |
| **ASCII** | an old, small set of 128 characters: English letters, digits and common signs |
| **identifier** | a name you choose in code |
| **caller** | the code that calls the function |
| **callee** | the function being called |

### Names and signs

| Name | What it means |
|---|---|
| `if` | runs its lines only when a condition is true |
| `elif` | short for "else if": tried only when the conditions before it were false |
| `else` | runs when nothing before it did; after a loop, runs when no `break` happened |
| `for` | runs its lines once for each item |
| `while` | repeats its lines as long as a condition is true |
| `break` | leaves the loop at once |
| `continue` | skips the rest of this pass and goes on with the next one |
| `return` | ends the function and hands back a value |
| `pass` | does nothing; it fills a place where Python needs a statement |
| `try` | runs code that may go wrong, so the error can be handled |
| `match` | compares a value with one pattern after another and runs the first that fits |
| `range()`, `range(10)` | hands out numbers in order: `range(10)` gives 0 to 9 |
| `enumerate()` | hands out each item together with its position |
| `sum()` | adds up the items it is given |
| `list()` | makes a list from anything you can loop over |
| `len()` | the number of items |
| `...` | three dots used as a "to be written" mark |
| `_` | as a pattern, fits anything and stores nothing |
| `\|` | between patterns, means "or" |
| `__match_args__` | names a class's attributes in order, so patterns can list them by position |
| `*rest`, `[x, y, *rest]` | the star collects all remaining items into `rest` |
| `(x, y, *_)` | the star collects the remaining items, and `_` throws them away |
| `**rest` | collects all remaining key and value pairs into a dictionary |
| `as` | gives the matched part a name |
| `None` | the value that means "nothing here" |
| `def` | starts a function definition |
| `global` | makes a name inside a function mean the variable at the top level of the file |
| `nonlocal` | makes a name mean the variable of the function around this one |
| `result.append(a)`, `append()` | adds `a` to the end of the list |
| `in` | checks whether a value is among the items: `'y' in ('y', 'yes')` |
| `kwarg=value` | an argument given by name; "kwarg" is short for "keyword argument" |
| `*name`, `*args` | in a definition, collects the extra positional arguments into a tuple |
| `**name`, `**kwds` | in a definition, collects the extra keyword arguments into a dictionary |
| `/` | in a parameter list, everything before it can be given by place only |
| `*` | in a parameter list, everything after it must be given by name. In a call, it hands over a list's items as separate arguments |
| `**` | in a call, hands over a dictionary's pairs as keyword arguments |
| `lambda` | makes a small function without a name |
| `list.sort()` | puts a list in order, changing the list itself |
| `__annotations__` | the dictionary in which a function keeps its annotations |
| `->` | in a definition, comes before the type the function gives back |
| `type` | in the `parrot` example, only the name of an argument |
| `self` | the usual name for a method's first parameter: the object the method was called on |
| `UpperCamelCase` | every word starts with a capital, with no spaces between |
| `lowercase_with_underscores` | small letters, with `_` between the words |

---

As well as the [`while`](<https://docs.python.org/3/reference/compound_stmts.html#while>) statement just introduced, Python uses a few more that we will encounter in this chapter.

## 4.1. `if` Statements

Perhaps the most well-known statement type is the [`if`](<https://docs.python.org/3/reference/compound_stmts.html#if>) statement.  For example:

```pycon
>>> x = int(input("Please enter an integer: "))
Please enter an integer: 42
>>> if x < 0:
...     x = 0
...     print('Negative changed to zero')
... elif x == 0:
...     print('Zero')
... elif x == 1:
...     print('Single')
... else:
...     print('More')
...
More
```

There can be zero or more [`elif`](<https://docs.python.org/3/reference/compound_stmts.html#elif>) parts, and the [`else`](<https://docs.python.org/3/reference/compound_stmts.html#else>) part is optional.  The keyword ‘`elif`’ is short for ‘else if’, and is useful to avoid excessive indentation.  An  `if` … `elif` … `elif` … sequence is a substitute for the `switch` or `case` statements found in other languages.

If you’re comparing the same value to several constants, or checking for specific types or attributes, you may also find the `match` statement useful. For more details see match Statements.

## 4.2. `for` Statements

The [`for`](<https://docs.python.org/3/reference/compound_stmts.html#for>) statement in Python differs a bit from what you may be used to in C or Pascal.  Rather than always iterating over an arithmetic progression of numbers (like in Pascal), or giving the user the ability to define both the iteration step and halting condition (as C), Python’s `for` statement iterates over the items of any sequence (a list or a string), in the order that they appear in the sequence.  For example (no pun intended):

```pycon
>>> # Measure some strings:
>>> words = ['cat', 'window', 'defenestrate']
>>> for w in words:
...     print(w, len(w))
...
cat 3
window 6
defenestrate 12
```

Code that modifies a collection while iterating over that same collection can be tricky to get right.  Instead, it is usually more straight-forward to loop over a copy of the collection or to create a new collection:

```python
# Create a sample collection
users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}

# Strategy:  Iterate over a copy
for user, status in users.copy().items():
    if status == 'inactive':
        del users[user]

# Strategy:  Create a new collection
active_users = {}
for user, status in users.items():
    if status == 'active':
        active_users[user] = status
```

## 4.3. The [`range()`](<https://docs.python.org/3/builtins/stdtypes.html#range>) Function

If you do need to iterate over a sequence of numbers, the built-in function [`range()`](<https://docs.python.org/3/builtins/stdtypes.html#range>) comes in handy.  It generates arithmetic progressions:

```pycon
>>> for i in range(5):
...     print(i)
...
0
1
2
3
4
```

The given end point is never part of the generated sequence; `range(10)` generates 10 values, the legal indices for items of a sequence of length 10.  It is possible to let the range start at another number, or to specify a different increment (even negative; sometimes this is called the ‘step’):

```pycon
>>> list(range(5, 10))
[5, 6, 7, 8, 9]

>>> list(range(0, 10, 3))
[0, 3, 6, 9]

>>> list(range(-10, -100, -30))
[-10, -40, -70]
```

To iterate over the indices of a sequence, you can combine [`range()`](<https://docs.python.org/3/builtins/stdtypes.html#range>) and [`len()`](<https://docs.python.org/3/builtins/functions.html#len>) as follows:

```pycon
>>> a = ['Mary', 'had', 'a', 'little', 'lamb']
>>> for i in range(len(a)):
...     print(i, a[i])
...
0 Mary
1 had
2 a
3 little
4 lamb
```

In most such cases, however, it is convenient to use the [`enumerate()`](<https://docs.python.org/3/builtins/functions.html#enumerate>) function, see [Looping Techniques](</learn/python/tutorial/05-datastructures>).

A strange thing happens if you just print a range:

```pycon
>>> range(10)
range(0, 10)
```

In many ways the object returned by [`range()`](<https://docs.python.org/3/builtins/stdtypes.html#range>) behaves as if it is a list, but in fact it isn’t. It is an object which returns the successive items of the desired sequence when you iterate over it, but it doesn’t really make the list, thus saving space.

We say such an object is [iterable](<https://docs.python.org/3/glossary.html#term-iterable>), that is, suitable as a target for functions and constructs that expect something from which they can obtain successive items until the supply is [exhausted](<https://docs.python.org/3/glossary.html#term-exhausted>).  We have seen that the [`for`](<https://docs.python.org/3/reference/compound_stmts.html#for>) statement is such a construct, while an example of a function that takes an iterable is [`sum()`](<https://docs.python.org/3/builtins/functions.html#sum>):

```pycon
>>> sum(range(4))  # 0 + 1 + 2 + 3
6
```

Later we will see more functions that return iterables and take iterables as arguments.  In chapter [Data Structures](</learn/python/tutorial/05-datastructures>), we will discuss [`list()`](<https://docs.python.org/3/builtins/stdtypes.html#list>) in more detail.

## 4.4. `break` and `continue` Statements

The [`break`](<https://docs.python.org/3/reference/simple_stmts.html#break>) statement breaks out of the innermost enclosing [`for`](<https://docs.python.org/3/reference/compound_stmts.html#for>) or [`while`](<https://docs.python.org/3/reference/compound_stmts.html#while>) loop:

```pycon
>>> for n in range(2, 10):
...     for x in range(2, n):
...         if n % x == 0:
...             print(f"{n} equals {x} * {n//x}")
...             break
...
4 equals 2 * 2
6 equals 2 * 3
8 equals 2 * 4
9 equals 3 * 3
```

The [`continue`](<https://docs.python.org/3/reference/simple_stmts.html#continue>) statement continues with the next iteration of the loop:

```pycon
>>> for num in range(2, 10):
...     if num % 2 == 0:
...         print(f"Found an even number {num}")
...         continue
...     print(f"Found an odd number {num}")
...
Found an even number 2
Found an odd number 3
Found an even number 4
Found an odd number 5
Found an even number 6
Found an odd number 7
Found an even number 8
Found an odd number 9
```

## 4.5. `else` Clauses on Loops

In a `for` or `while` loop the `break` statement may be paired with an `else` clause.  If the loop finishes without executing the `break`, the `else` clause executes.

In a [`for`](<https://docs.python.org/3/reference/compound_stmts.html#for>) loop, the `else` clause is executed after the loop finishes its final iteration, that is, if no break occurred.

In a [`while`](<https://docs.python.org/3/reference/compound_stmts.html#while>) loop, it’s executed after the loop’s condition becomes false.

In either kind of loop, the `else` clause is **not** executed if the loop was terminated by a [`break`](<https://docs.python.org/3/reference/simple_stmts.html#break>).  Of course, other ways of ending the loop early, such as a [`return`](<https://docs.python.org/3/reference/simple_stmts.html#return>) or a raised exception, will also skip execution of the [`else`](<https://docs.python.org/3/reference/compound_stmts.html#else>) clause.

This is exemplified in the following `for` loop, which searches for prime numbers:

```pycon
>>> for n in range(2, 10):
...     for x in range(2, n):
...         if n % x == 0:
...             print(n, 'equals', x, '*', n//x)
...             break
...     else:
...         # loop fell through without finding a factor
...         print(n, 'is a prime number')
...
2 is a prime number
3 is a prime number
4 equals 2 * 2
5 is a prime number
6 equals 2 * 3
7 is a prime number
8 equals 2 * 4
9 equals 3 * 3
```

(Yes, this is the correct code.  Look closely: the `else` clause belongs to the `for` loop, **not** the `if` statement.)

One way to think of the else clause is to imagine it paired with the `if` inside the loop.  As the loop executes, it will run a sequence like if/if/if/else. The `if` is inside the loop, encountered a number of times. If the condition is ever true, a `break` will happen. If the condition is never true, the `else` clause outside the loop will execute.

When used with a loop, the `else` clause has more in common with the `else` clause of a [`try`](<https://docs.python.org/3/reference/compound_stmts.html#try>) statement than it does with that of `if` statements: a `try` statement’s `else` clause runs when no exception occurs, and a loop’s `else` clause runs when no `break` occurs. For more on the `try` statement and exceptions, see [Handling Exceptions](</learn/python/tutorial/08-errors>).

## 4.6. `pass` Statements

The [`pass`](<https://docs.python.org/3/reference/simple_stmts.html#pass>) statement does nothing. It can be used when a statement is required syntactically but the program requires no action. For example:

```pycon
>>> while True:
...     pass  # Busy-wait for keyboard interrupt (Ctrl+C)
...
```

This is commonly used for creating minimal classes:

```pycon
>>> class MyEmptyClass:
...     pass
...
```

Another place [`pass`](<https://docs.python.org/3/reference/simple_stmts.html#pass>) can be used is as a place-holder for a function or conditional body when you are working on new code, allowing you to keep thinking at a more abstract level.  The `pass` is silently ignored:

```pycon
>>> def initlog(*args):
...     pass   # Remember to implement this!
...
```

For this last case, many people use the ellipsis literal `...` instead of `pass`. This use has no special meaning to Python, and is not part of the language definition (you could use any constant expression here), but `...` is used conventionally as a placeholder body as well. See [The Ellipsis Object](<https://docs.python.org/3/builtins/stdtypes.html#bltin-ellipsis-object>).

## 4.7. `match` Statements

A [`match`](<https://docs.python.org/3/reference/compound_stmts.html#match>) statement takes an expression and compares its value to successive patterns given as one or more case blocks.  This is superficially similar to a switch statement in C, Java or JavaScript (and many other languages), but it’s more similar to pattern matching in languages like Rust or Haskell. Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed.

The simplest form compares a subject value against one or more literals:

```python
def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:
            return "Not found"
        case 418:
            return "I'm a teapot"
        case _:
            return "Something's wrong with the internet"
```

Note the last block: the “variable name” `_` acts as a *wildcard* and never fails to match.

You can combine several literals in a single pattern using `|` (“or”):

```python
case 401 | 403 | 404:
    return "Not allowed"
```

Patterns can look like unpacking assignments, and can be used to bind variables:

```python
# point is an (x, y) tuple
match point:
    case (0, 0):
        print("Origin")
    case (0, y):
        print(f"Y={y}")
    case (x, 0):
        print(f"X={x}")
    case (x, y):
        print(f"X={x}, Y={y}")
    case _:
        raise ValueError("Not a point")
```

Study that one carefully!  The first pattern has two literals, and can be thought of as an extension of the literal pattern shown above.  But the next two patterns combine a literal and a variable, and the variable *binds* a value from the subject (`point`).  The fourth pattern captures two values, which makes it conceptually similar to the unpacking assignment `(x, y) = point`.

If you are using classes to structure your data you can use the class name followed by an argument list resembling a constructor, but with the ability to capture attributes into variables:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

def where_is(point):
    match point:
        case Point(x=0, y=0):
            print("Origin")
        case Point(x=0, y=y):
            print(f"Y={y}")
        case Point(x=x, y=0):
            print(f"X={x}")
        case Point():
            print("Somewhere else")
        case _:
            print("Not a point")
```

You can use positional parameters with some builtin classes that provide an ordering for their attributes (e.g. dataclasses). You can also define a specific position for attributes in patterns by setting the `__match_args__` special attribute in your classes. If it’s set to (“x”, “y”), the following patterns are all equivalent (and all bind the `y` attribute to the `var` variable):

```python
Point(1, var)
Point(1, y=var)
Point(x=1, y=var)
Point(y=var, x=1)
```

A recommended way to read patterns is to look at them as an extended form of what you would put on the left of an assignment, to understand which variables would be set to what. Only the standalone names (like `var` above) are assigned to by a match statement. Dotted names (like `foo.bar`), attribute names (the `x=` and `y=` above) or class names (recognized by the “(…)” next to them like `Point` above) are never assigned to.

Patterns can be arbitrarily nested.  For example, if we have a short list of Points, with `__match_args__` added, we could match it like this:

```python
class Point:
    __match_args__ = ('x', 'y')
    def __init__(self, x, y):
        self.x = x
        self.y = y

match points:
    case []:
        print("No points")
    case [Point(0, 0)]:
        print("The origin")
    case [Point(x, y)]:
        print(f"Single point {x}, {y}")
    case [Point(0, y1), Point(0, y2)]:
        print(f"Two on the Y axis at {y1}, {y2}")
    case _:
        print("Something else")
```

We can add an `if` clause to a pattern, known as a “guard”.  If the guard is false, `match` goes on to try the next case block.  Note that value capture happens before the guard is evaluated:

```python
match point:
    case Point(x, y) if x == y:
        print(f"Y=X at {x}")
    case Point(x, y):
        print(f"Not on the diagonal")
```

Several other key features of this statement:

- Like unpacking assignments, tuple and list patterns have exactly the same meaning and actually match arbitrary sequences.  An important exception is that they don’t match iterators or strings.

- Sequence patterns support extended unpacking: `[x, y, *rest]` and `(x, y, *rest)` work similar to unpacking assignments.  The name after `*` may also be `_`, so `(x, y, *_)` matches a sequence of at least two items without binding the remaining items.

- Mapping patterns: `{"bandwidth": b, "latency": l}` captures the `"bandwidth"` and `"latency"` values from a dictionary.  Unlike sequence patterns, extra keys are ignored.  An unpacking like `**rest` is also supported.  (But `**_` would be redundant, so it is not allowed.)

- Subpatterns may be captured using the `as` keyword:

  ```python
  case (Point(x1, y1), Point(x2, y2) as p2): ...
  ```

  will capture the second element of the input as `p2` (as long as the input is a sequence of two points)

- Most literals are compared by equality, however the singletons `True`, `False` and `None` are compared by identity.

- Patterns may use named constants.  These must be dotted names to prevent them from being interpreted as capture variables:

  ```python
  from enum import Enum
  class Color(Enum):
      RED = 'red'
      GREEN = 'green'
      BLUE = 'blue'

  color = Color(input("Enter your choice of 'red', 'blue' or 'green': "))

  match color:
      case Color.RED:
          print("I see red!")
      case Color.GREEN:
          print("Grass is green")
      case Color.BLUE:
          print("I'm feeling the blues :(")
  ```

For a more detailed explanation and additional examples, you can look into [**PEP 636**](<https://peps.python.org/pep-0636/>) which is written in a tutorial format.

## 4.8. Defining Functions

We can create a function that writes the Fibonacci series to an arbitrary boundary:

```pycon
>>> def fib(n):    # write Fibonacci series less than n
...     """Print a Fibonacci series less than n."""
...     a, b = 0, 1
...     while a < n:
...         print(a, end=' ')
...         a, b = b, a+b
...     print()
...
>>> # Now call the function we just defined:
>>> fib(2000)
0 1 1 2 3 5 8 13 21 34 55 89 144 233 377 610 987 1597
```

The keyword [`def`](<https://docs.python.org/3/reference/compound_stmts.html#def>) introduces a function *definition*.  It must be followed by the function name and the parenthesized list of formal parameters. The statements that form the body of the function start at the next line, and must be indented.

The first statement of the function body can optionally be a string literal; this string literal is the function’s documentation string, or *docstring*. (More about docstrings can be found in the section Documentation Strings.) There are tools which use docstrings to automatically produce online or printed documentation, or to let the user interactively browse through code; it’s good practice to include docstrings in code that you write, so make a habit of it.

The *execution* of a function introduces a new symbol table used for the local variables of the function.  More precisely, all variable assignments in a function store the value in the local symbol table; whereas variable references first look in the local symbol table, then in the local symbol tables of enclosing functions, then in the global symbol table, and finally in the table of built-in names. Thus, global variables and variables of enclosing functions cannot be directly assigned a value within a function (unless, for global variables, named in a [`global`](<https://docs.python.org/3/reference/simple_stmts.html#global>) statement, or, for variables of enclosing functions, named in a [`nonlocal`](<https://docs.python.org/3/reference/simple_stmts.html#nonlocal>) statement), although they may be referenced.

The actual parameters (arguments) to a function call are introduced in the local symbol table of the called function when it is called; thus, arguments are passed using *call by value* (where the *value* is always an object *reference*, not the value of the object).  \[1\] When a function calls another function, or calls itself recursively, a new local symbol table is created for that call.

A function definition associates the function name with the function object in the current symbol table.  The interpreter recognizes the object pointed to by that name as a user-defined function.  Other names can also point to that same function object and can also be used to access the function:

```pycon
>>> fib
<function fib at 10042ed0>
>>> f = fib
>>> f(100)
0 1 1 2 3 5 8 13 21 34 55 89
```

Coming from other languages, you might object that `fib` is not a function but a procedure since it doesn’t return a value.  In fact, even functions without a [`return`](<https://docs.python.org/3/reference/simple_stmts.html#return>) statement do return a value, albeit a rather boring one.  This value is called `None` (it’s a built-in name).  Writing the value `None` is normally suppressed by the interpreter if it would be the only value written. You can see it if you really want to using [`print()`](<https://docs.python.org/3/builtins/functions.html#print>):

```pycon
>>> fib(0)
>>> print(fib(0))
None
```

It is simple to write a function that returns a list of the numbers of the Fibonacci series, instead of printing it:

```pycon
>>> def fib2(n):  # return Fibonacci series up to n
...     """Return a list containing the Fibonacci series up to n."""
...     result = []
...     a, b = 0, 1
...     while a < n:
...         result.append(a)    # see below
...         a, b = b, a+b
...     return result
...
>>> f100 = fib2(100)    # call it
>>> f100                # write the result
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
```

This example, as usual, demonstrates some new Python features:

- The [`return`](<https://docs.python.org/3/reference/simple_stmts.html#return>) statement returns with a value from a function. `return` without an expression argument returns `None`. Falling off the end of a function also returns `None`.

- The statement `result.append(a)` calls a *method* of the list object `result`.  A method is a function that ‘belongs’ to an object and is named `obj.methodname`, where `obj` is some object (this may be an expression), and `methodname` is the name of a method that is defined by the object’s type. Different types define different methods.  Methods of different types may have the same name without causing ambiguity.  (It is possible to define your own object types and methods, using *classes*, see [Classes](</learn/python/tutorial/09-classes>)) The method [`append()`](<https://docs.python.org/3/builtins/stdtypes.html#list.append>) shown in the example is defined for list objects; it adds a new element at the end of the list.  In this example it is equivalent to `result = result + [a]`, but more efficient.

## 4.9. More on Defining Functions

It is also possible to define functions with a variable number of arguments. There are three forms, which can be combined.

### 4.9.1. Default Argument Values

The most useful form is to specify a default value for one or more arguments. This creates a function that can be called with fewer arguments than it is defined to allow.  For example:

```python
def ask_ok(prompt, retries=4, reminder='Please try again!'):
    while True:
        reply = input(prompt)
        if reply in {'y', 'ye', 'yes'}:
            return True
        if reply in {'n', 'no', 'nop', 'nope'}:
            return False
        retries = retries - 1
        if retries < 0:
            raise ValueError('invalid user response')
        print(reminder)
```

This function can be called in several ways:

- giving only the mandatory argument: `ask_ok('Do you really want to quit?')`

- giving one of the optional arguments: `ask_ok('OK to overwrite the file?', 2)`

- or even giving all arguments: `ask_ok('OK to overwrite the file?', 2, 'Come on, only yes or no!')`

This example also introduces the [`in`](<https://docs.python.org/3/reference/expressions.html#in>) keyword. This tests whether or not a sequence contains a certain value.

The default values are evaluated at the point of function definition in the *defining* scope, so that

```python
i = 5

def f(arg=i):
    print(arg)

i = 6
f()
```

will print `5`.

**Important warning:**  The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes.  For example, the following function accumulates the arguments passed to it on subsequent calls:

```python
def f(a, L=[]):
    L.append(a)
    return L

print(f(1))
print(f(2))
print(f(3))
```

This will print

```python
[1]
[1, 2]
[1, 2, 3]
```

If you don’t want the default to be shared between subsequent calls, you can write the function like this instead:

```python
def f(a, L=None):
    if L is None:
        L = []
    L.append(a)
    return L
```

### 4.9.2. Keyword Arguments

Functions can also be called using [keyword arguments](<https://docs.python.org/3/glossary.html#term-keyword-argument>) of the form `kwarg=value`.  For instance, the following function:

```python
def parrot(voltage, state='a stiff', action='voom', type='Norwegian Blue'):
    print("-- This parrot wouldn't", action, end=' ')
    print("if you put", voltage, "volts through it.")
    print("-- Lovely plumage, the", type)
    print("-- It's", state, "!")
```

accepts one required argument (`voltage`) and three optional arguments (`state`, `action`, and `type`).  This function can be called in any of the following ways:

```python
parrot(1000)                                          # 1 positional argument
parrot(voltage=1000)                                  # 1 keyword argument
parrot(voltage=1000000, action='VOOOOOM')             # 2 keyword arguments
parrot(action='VOOOOOM', voltage=1000000)             # 2 keyword arguments
parrot('a million', 'bereft of life', 'jump')         # 3 positional arguments
parrot('a thousand', state='pushing up the daisies')  # 1 positional, 1 keyword
```

but all the following calls would be invalid:

```python
parrot()                     # required argument missing
parrot(voltage=5.0, 'dead')  # non-keyword argument after a keyword argument
parrot(110, voltage=220)     # duplicate value for the same argument
parrot(actor='John Cleese')  # unknown keyword argument
```

In a function call, keyword arguments must follow positional arguments. All the keyword arguments passed must match one of the arguments accepted by the function (e.g. `actor` is not a valid argument for the `parrot` function), and their order is not important.  This also includes non-optional arguments (e.g. `parrot(voltage=1000)` is valid too). No argument may receive a value more than once. Here’s an example that fails due to this restriction:

```pycon
>>> def function(a):
...     pass
...
>>> function(0, a=0)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: function() got multiple values for argument 'a'
```

When a final formal parameter of the form `**name` is present, it receives a dictionary (see [Mapping types — dict, frozendict](<https://docs.python.org/3/builtins/stdtypes.html#typesmapping>)) containing all keyword arguments except for those corresponding to a formal parameter.  This may be combined with a formal parameter of the form `*name` (described in the next subsection) which receives a [tuple](</learn/python/tutorial/05-datastructures>) containing the positional arguments beyond the formal parameter list.  (`*name` must occur before `**name`.) For example, if we define a function like this:

```python
def cheeseshop(kind, *arguments, **keywords):
    print("-- Do you have any", kind, "?")
    print("-- I'm sorry, we're all out of", kind)
    for arg in arguments:
        print(arg)
    print("-" * 40)
    for kw in keywords:
        print(kw, ":", keywords[kw])
```

It could be called like this:

```python
cheeseshop("Limburger", "It's very runny, sir.",
           "It's really very, VERY runny, sir.",
           shopkeeper="Michael Palin",
           client="John Cleese",
           sketch="Cheese Shop Sketch")
```

and of course it would print:

```text
-- Do you have any Limburger ?
-- I'm sorry, we're all out of Limburger
It's very runny, sir.
It's really very, VERY runny, sir.
----------------------------------------
shopkeeper : Michael Palin
client : John Cleese
sketch : Cheese Shop Sketch
```

Note that the order in which the keyword arguments are printed is guaranteed to match the order in which they were provided in the function call.

### 4.9.3. Special parameters

By default, arguments may be passed to a Python function either by position or explicitly by keyword. For readability and performance, it makes sense to restrict the way arguments can be passed so that a developer need only look at the function definition to determine if items are passed by position, by position or keyword, or by keyword.

A function definition may look like:

```text
def f(pos1, pos2, /, pos_or_kwd, *, kwd1, kwd2):
      -----------    ----------     ----------
        |             |                  |
        |        Positional or keyword   |
        |                                - Keyword only
         -- Positional only
```

where `/` and `*` are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. Keyword parameters are also referred to as named parameters.

#### 4.9.3.1. Positional-or-Keyword Arguments

If `/` and `*` are not present in the function definition, arguments may be passed to a function by position or by keyword.

#### 4.9.3.2. Positional-Only Parameters

Looking at this in a bit more detail, it is possible to mark certain parameters as *positional-only*. If *positional-only*, the parameters’ order matters, and the parameters cannot be passed by keyword. Positional-only parameters are placed before a `/` (forward-slash). The `/` is used to logically separate the positional-only parameters from the rest of the parameters. If there is no `/` in the function definition, there are no positional-only parameters.

Parameters following the `/` may be *positional-or-keyword* or *keyword-only*.

#### 4.9.3.3. Keyword-Only Arguments

To mark parameters as *keyword-only*, indicating the parameters must be passed by keyword argument, place an `*` in the arguments list just before the first *keyword-only* parameter.

#### 4.9.3.4. Function Examples

Consider the following example function definitions paying close attention to the markers `/` and `*`:

```pycon
>>> def standard_arg(arg):
...     print(arg)
...
>>> def pos_only_arg(arg, /):
...     print(arg)
...
>>> def kwd_only_arg(*, arg):
...     print(arg)
...
>>> def combined_example(pos_only, /, standard, *, kwd_only):
...     print(pos_only, standard, kwd_only)
```

The first function definition, `standard_arg`, the most familiar form, places no restrictions on the calling convention and arguments may be passed by position or keyword:

```pycon
>>> standard_arg(2)
2

>>> standard_arg(arg=2)
2
```

The second function `pos_only_arg` is restricted to only use positional parameters as there is a `/` in the function definition:

```pycon
>>> pos_only_arg(1)
1

>>> pos_only_arg(arg=1)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: pos_only_arg() got some positional-only arguments passed as keyword arguments: 'arg'
```

The third function `kwd_only_arg` only allows keyword arguments as indicated by a `*` in the function definition:

```pycon
>>> kwd_only_arg(3)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: kwd_only_arg() takes 0 positional arguments but 1 was given

>>> kwd_only_arg(arg=3)
3
```

And the last uses all three calling conventions in the same function definition:

```pycon
>>> combined_example(1, 2, 3)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: combined_example() takes 2 positional arguments but 3 were given

>>> combined_example(1, 2, kwd_only=3)
1 2 3

>>> combined_example(1, standard=2, kwd_only=3)
1 2 3

>>> combined_example(pos_only=1, standard=2, kwd_only=3)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: combined_example() got some positional-only arguments passed as keyword arguments: 'pos_only'
```

Finally, consider this function definition which has a potential collision between the positional argument `name`  and `**kwds` which has `name` as a key:

```python
def foo(name, **kwds):
    return 'name' in kwds
```

There is no possible call that will make it return `True` as the keyword `'name'` will always bind to the first parameter. For example:

```pycon
>>> foo(1, **{'name': 2})
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: foo() got multiple values for argument 'name'
>>>
```

But using `/` (positional only arguments), it is possible since it allows `name` as a positional argument and `'name'` as a key in the keyword arguments:

```pycon
>>> def foo(name, /, **kwds):
...     return 'name' in kwds
...
>>> foo(1, **{'name': 2})
True
```

In other words, the names of positional-only parameters can be used in `**kwds` without ambiguity.

#### 4.9.3.5. Recap

The use case will determine which parameters to use in the function definition:

```python
def f(pos1, pos2, /, pos_or_kwd, *, kwd1, kwd2):
```

As guidance:

- Use positional-only if you want the name of the parameters to not be available to the user. This is useful when parameter names have no real meaning, if you want to enforce the order of the arguments when the function is called or if you need to take some positional parameters and arbitrary keywords.

- Use keyword-only when names have meaning and the function definition is more understandable by being explicit with names or you want to prevent users relying on the position of the argument being passed.

- For an API, use positional-only to prevent breaking API changes if the parameter’s name is modified in the future.

### 4.9.4. Arbitrary Argument Lists

Finally, the least frequently used option is to specify that a function can be called with an arbitrary number of arguments.  These arguments will be wrapped up in a tuple (see [Tuples and Sequences](</learn/python/tutorial/05-datastructures>)).  Before the variable number of arguments, zero or more normal arguments may occur.

```python
def write_multiple_items(file, separator, *args):
    file.write(separator.join(args))
```

Normally, these *variadic* arguments will be last in the list of formal parameters, because they scoop up all remaining input arguments that are passed to the function. Any formal parameters which occur after the `*args` parameter are ‘keyword-only’ arguments, meaning that they can only be used as keywords rather than positional arguments.

```pycon
>>> def concat(*args, sep="/"):
...     return sep.join(args)
...
>>> concat("earth", "mars", "venus")
'earth/mars/venus'
>>> concat("earth", "mars", "venus", sep=".")
'earth.mars.venus'
```

### 4.9.5. Unpacking Argument Lists

The reverse situation occurs when the arguments are already in a list or tuple but need to be unpacked for a function call requiring separate positional arguments.  For instance, the built-in [`range()`](<https://docs.python.org/3/builtins/stdtypes.html#range>) function expects separate *start* and *stop* arguments.  If they are not available separately, write the function call with the  `*`-operator to unpack the arguments out of a list or tuple:

```pycon
>>> list(range(3, 6))            # normal call with separate arguments
[3, 4, 5]
>>> args = [3, 6]
>>> list(range(*args))            # call with arguments unpacked from a list
[3, 4, 5]
```

In the same fashion, dictionaries can deliver keyword arguments with the `**`-operator:

```pycon
>>> def parrot(voltage, state='a stiff', action='voom'):
...     print("-- This parrot wouldn't", action, end=' ')
...     print("if you put", voltage, "volts through it.", end=' ')
...     print("E's", state, "!")
...
>>> d = {"voltage": "four million", "state": "bleedin' demised", "action": "VOOM"}
>>> parrot(**d)
-- This parrot wouldn't VOOM if you put four million volts through it. E's bleedin' demised !
```

### 4.9.6. Lambda Expressions

Small anonymous functions can be created with the [`lambda`](<https://docs.python.org/3/reference/expressions.html#lambda>) keyword. This function returns the sum of its two arguments: `lambda a, b: a+b`. Lambda functions can be used wherever function objects are required.  They are syntactically restricted to a single expression.  Semantically, they are just syntactic sugar for a normal function definition.  Like nested function definitions, lambda functions can reference variables from the containing scope:

```pycon
>>> def make_incrementor(n):
...     return lambda x: x + n
...
>>> f = make_incrementor(42)
>>> f(0)
42
>>> f(1)
43
```

The above example uses a lambda expression to return a function.  Another use is to pass a small function as an argument.  For instance, [`list.sort()`](<https://docs.python.org/3/builtins/stdtypes.html#list.sort>) takes a sorting key function *key* which can be a lambda function:

```pycon
>>> pairs = [(1, 'one'), (2, 'two'), (3, 'three'), (4, 'four')]
>>> pairs.sort(key=lambda pair: pair[1])
>>> pairs
[(4, 'four'), (1, 'one'), (3, 'three'), (2, 'two')]
```

### 4.9.7. Documentation Strings

Here are some conventions about the content and formatting of documentation strings.

The first line should always be a short, concise summary of the object’s purpose.  For brevity, it should not explicitly state the object’s name or type, since these are available by other means (except if the name happens to be a verb describing a function’s operation).  This line should begin with a capital letter and end with a period.

If there are more lines in the documentation string, the second line should be blank, visually separating the summary from the rest of the description.  The following lines should be one or more paragraphs describing the object’s calling conventions, its side effects, etc.

The Python parser strips indentation from multi-line string literals when they serve as module, class, or function docstrings.

Here is an example of a multi-line docstring:

```pycon
>>> def my_function():
...     """Do nothing, but document it.
...
...     No, really, it doesn't do anything:
...
...         >>> my_function()
...         >>>
...     """
...     pass
...
>>> print(my_function.__doc__)
Do nothing, but document it.

No, really, it doesn't do anything:

    >>> my_function()
    >>>
```

### 4.9.8. Function Annotations

[Function annotations](<https://docs.python.org/3/reference/compound_stmts.html#function>) are completely optional metadata information about the types used by user-defined functions (see [**PEP 3107**](<https://peps.python.org/pep-3107/>) and [**PEP 484**](<https://peps.python.org/pep-0484/>) for more information).

[Annotations](<https://docs.python.org/3/glossary.html#term-function-annotation>) are stored in the [`__annotations__`](<https://docs.python.org/3/reference/datamodel.html#object.__annotations__>) attribute of the function as a dictionary and have no effect on any other part of the function.  Parameter annotations are defined by a colon after the parameter name, followed by an expression evaluating to the value of the annotation.  Return annotations are defined by a literal `->`, followed by an expression, between the parameter list and the colon denoting the end of the [`def`](<https://docs.python.org/3/reference/compound_stmts.html#def>) statement.  The following example has a required argument, an optional argument, and the return value annotated:

```pycon
>>> def f(ham: str, eggs: str = 'eggs') -> str:
...     print("Annotations:", f.__annotations__)
...     print("Arguments:", ham, eggs)
...     return ham + ' and ' + eggs
...
>>> f('spam')
Annotations: {'ham': <class 'str'>, 'return': <class 'str'>, 'eggs': <class 'str'>}
Arguments: spam eggs
'spam and eggs'
```

## 4.10. Intermezzo: Coding Style

Now that you are about to write longer, more complex pieces of Python, it is a good time to talk about *coding style*.  Most languages can be written (or more concisely, *formatted*) in different styles; some are more readable than others. Making it easy for others to read your code is always a good idea, and adopting a nice coding style helps tremendously for that.

For Python, [**PEP 8**](<https://peps.python.org/pep-0008/>) has emerged as the style guide that most projects adhere to; it promotes a very readable and eye-pleasing coding style.  Every Python developer should read it at some point; here are the most important points extracted for you:

- Use 4-space indentation, and no tabs.

  4 spaces are a good compromise between small indentation (allows greater nesting depth) and large indentation (easier to read).  Tabs introduce confusion, and are best left out.

- Wrap lines so that they don’t exceed 79 characters.

  This helps users with small displays and makes it possible to have several code files side-by-side on larger displays.

- Use blank lines to separate functions and classes, and larger blocks of code inside functions.

- When possible, put comments on a line of their own.

- Use docstrings.

- Use spaces around operators and after commas, but not directly inside bracketing constructs: `a = f(1, 2) + g(3, 4)`.

- Name your classes and functions consistently; the convention is to use `UpperCamelCase` for classes and `lowercase_with_underscores` for functions and methods.  Always use `self` as the name for the first method argument (see [A First Look at Classes](</learn/python/tutorial/09-classes>) for more on classes and methods).

- Don’t use fancy encodings if your code is meant to be used in international environments.  Python’s default, UTF-8, or even plain ASCII work best in any case.

- Likewise, don’t use non-ASCII characters in identifiers if there is only the slightest chance people speaking a different language will read or maintain the code.

**Footnotes**

\[1\] Actually, *call by object reference* would be a better description, since if a mutable object is passed, the caller will see any changes the callee makes to it (items inserted into a list).
