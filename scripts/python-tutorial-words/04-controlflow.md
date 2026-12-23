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
