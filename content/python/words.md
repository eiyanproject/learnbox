Words the Python lessons use again and again. Every lesson shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **program** | a set of instructions for the computer, saved in a file |
| **script** | a Python file that you run as a program |
| **statement** | one instruction in a program, usually one line |
| **expression** | code that produces a value, such as `2 + 3` |
| **variable** | a name that refers to a value |
| **local variable** | a variable made inside a function; it exists only while that call runs |
| **global variable** | a variable made at the top level of a file, outside every function |
| **assignment** | giving a name a value with `=` |
| **function** | a named piece of code that does a job when you call it |
| **inner function** | a function defined inside another |
| **call** | use a function: its name followed by brackets, `area(3, 4)` |
| **caller** | the code that called the function |
| **parameter** | a name in a function's definition that receives a value |
| **argument** | a value you hand to a function inside its brackets |
| **keyword argument** | an argument given by name: `area(width=3)` |
| **positional argument** | an argument matched by its place in the call |
| **default value** | what a parameter gets when the call leaves it out |
| **return value** | what a call hands back to the code that called it |
| **side effect** | anything a function does besides handing back a value, such as printing |
| **string** | a piece of text, written between quotes |
| **empty string** | a text with no characters in it: `""` |
| **f-string** | text with `f` before the first quote; code inside `{}` is replaced by its value |
| **whole number** | a number without a decimal point: `4`, not `1.5` |
| **integer** | a whole number, such as `42` or `-7` |
| **float** | a number with a decimal point, such as `1.5` |
| **data type** | a kind of value, such as whole number, text or list |
| **truthy** | counts as true in an `if`: most values that are not empty and not zero |
| **falsy** | counts as false in an `if`: `0`, `None`, `""` and empty collections |
| **dictionary**, **dict** | pairs of keys and values, in curly braces: `{"Ana": 31}` |
| **tuple** | a group of values that cannot change, in round brackets: `(3, 4)` |
| **frozenset** | a set that cannot change |
| **empty list** | a list with no items: `[]` |
| **collection** | a value holding several items, such as a list, a set or a dictionary |
| **sequence** | values kept in order, each with a numbered position: strings, lists and tuples |
| **index** | the position number of an item, counted from 0 |
| **slice** | a part of a list or text, picked by its start and end positions: `a[1:3]` |
| **loop** | code that runs the same lines several times |
| **iteration** | one pass through a loop |
| **condition** | something that is either true or false: `temperature > 30` |
| **indentation** | spaces at the start of a line, showing which lines belong together |
| **operator** | a sign that does something with values, such as `+` or `<` |
| **comprehension** | a list, dictionary or set built from a loop in one expression: `[n * 2 for n in nums]` |
| **list comprehension** | a list built from a loop in one expression: `[n * 2 for n in nums]` |
| **generator** | a function that hands out values one at a time with `yield` and pauses in between |
| **generator expression** | a generator in one line, in round brackets: `(n * 2 for n in nums)` |
| **iterable** | anything you can loop over |
| **iterator** | an object that hands out items one at a time and remembers where it is |
| **lazy** | working out each value only when it is asked for |
| **lambda** | a small function without a name: `lambda x: x * 2` |
| **closure** | a function that remembers variables from the place where it was made |
| **decorator** | a function that wraps another one, written as `@name` on the line before `def` |
| **recursion** | a function calling itself on a smaller part of the problem |
| **class** | a design for your own kind of object: the data it holds and what it can do |
| **object** | any value in Python: a number, a text, a list, a function |
| **instance** | one object made from a class |
| **method** | a function that belongs to an object, called with a dot: `text.upper()` |
| **attribute** | a value stored on an object, reached with a dot: `box.width` |
| **constructor** | the call that makes a new object from a class: `Box(3, 4)` |
| **inheritance** | building a class on another one, so that it gets everything the other has |
| **subclass** | a class built on another one |
| **base class**, **parent class** | the class that another one is built on |
| **metaclass** | the class of a class; it controls how classes are made |
| **descriptor** | an object, kept in a class, that decides what reading or setting an attribute does |
| **dataclass** | a class made mainly to hold named values; `@dataclass` writes its routine methods |
| **enum** | a fixed set of named choices |
| **type hint** | a note in the code saying which type a value should have; Python does not check it |
| **mutable** | can be changed in place, as a list can |
| **immutable** | cannot be changed after it is made, as a string or tuple |
| **in place** | changing the object itself instead of making a new one |
| **shallow copy** | a new list or dictionary that still shares the objects inside it |
| **scope** | the part of a program where a name can be used |
| **namespace** | a set of names and what each one refers to |
| **module** | a Python file whose functions and values other files can use |
| **package** | a folder of modules that is imported as one unit |
| **standard library** | the large set of modules that comes with Python |
| **virtual environment** | a folder with its own Python packages, separate from every other project |
| **built-in** | always available in Python, with nothing to import |
| **plugin** | code that adds a feature to a program without editing the program |
| **exception** | an error that happens while a program runs, which the program can deal with |
| **traceback** | the report Python prints for an unhandled error; read its last line first |
| **raise** | report an error, which stops the normal flow until something handles it |
| **context manager** | an object used with `with`, which sets something up and cleans it up afterwards |
| **edge case** | an unusual input at the limit of what is allowed, such as an empty list |
| **test case** | one input together with the result it should give |
| **mock** | a stand-in object used in a test instead of the real thing |
| **fixture** | something a test needs, prepared by a function whose name the test lists |
| **assertion** | a check in a test that fails when something is not true |
| **refactor** | change how code is written without changing what it does |
| **terminal** | the text window where you type commands |
| **standard output** | where a program's normal output goes, usually the screen |
| **standard input** | where a program reads its input from, usually the keyboard |
| **command line** | the line in the terminal where you type a command |
| **JSON** | a common text format for data; it looks like Python lists and dictionaries |
| **CSV** | a text format for tables: one row per line, with commas between the columns |
| **encoding** | the rule for storing characters as bytes in a file |
| **UTF-8** | the most common encoding; it can store the characters of every language |
| **newline** | the invisible character that ends a line, written `\n` |
| **whitespace** | spaces, tabs and line ends |
| **parse**, **parsing** | read text and turn it into values a program can use |
| **serialize**, **serializing** | turn a value into text or bytes, so it can be saved or sent |
| **regular expression**, **regex** | a small language for describing patterns in text |
| **database** | an organised store of data |
| **SQL** | the language for asking a database questions |
| **transaction** | several database changes that all happen, or none do |
| **processes** | running programs, each with its own memory |
| **thread** | one line of work inside a program; several run side by side and share its memory |
| **thread-safe** | gives right results even when several threads use it at once |
| **race condition** | a bug that depends on which of two threads gets there first |
| **deadlock** | two threads each waiting for the other, for ever |
| **GIL** | global interpreter lock: the rule that lets one thread at a time run Python code |
| **concurrency** | several jobs in progress at the same time |
| **asyncio** | the standard module for running many waiting jobs in one thread |
| **coroutine** | a function made with `async def`, which can pause while it waits |
| **event loop** | the part of `asyncio` that runs each job while the others wait |
| **socket** | one end of a network connection between two programs |
| **port** | a number that picks one service on a computer |
| **protocol** | an agreed set of rules, for messages or for the methods an object must have |
| **timeout** | the longest time a program waits before giving up |
| **cache** | stored results, kept so the work need not be repeated |
| **profiler** | a tool that shows which functions take the most time |
| **bytecode** | the compact form Python turns your code into before running it |
| **ORM** | object-relational mapper: code that lets you use database rows as objects |

| Name | What it does |
|---|---|
| `None` | the value that means "nothing here" |
| `True`, `False` | the two truth values |
| `int` | the type of whole numbers |
| `float` | the type of numbers with a decimal point |
| `str` | the type of text; `str(x)` turns `x` into text |
| `bool` | the type of `True` and `False` |
| `list` | the type of lists; `list(x)` makes a list from anything you can loop over |
| `dict` | the type of dictionaries |
| `set` | the type of sets: collections in which each value appears once |
| `tuple` | the type of tuples: groups of values that cannot change |
| `bytes` | the type of raw bytes, written `b"abc"` |
| `def` | starts a function definition |
| `return` | ends the function and hands back a value |
| `class` | starts a class definition |
| `self` | the object a method was called on; always the first parameter |
| `__init__` | the method that runs when an object is made, to give it its starting data |
| `if` | runs its lines only when a condition is true |
| `elif` | short for "else if": tried only when the conditions before it were false |
| `else` | runs when nothing before it did |
| `for` | runs its lines once for each item |
| `while` | repeats its lines as long as a condition is true |
| `break` | leaves the loop at once |
| `continue` | goes on with the next pass of the loop |
| `pass` | does nothing; it fills a place where Python needs a statement |
| `in` | checks whether a value is in a collection: `word in seen` |
| `import` | loads a module so you can use what is in it |
| `try` | runs code that may go wrong |
| `except` | says which error to catch and what to do then |
| `finally` | runs its lines at the end, whether or not an error happened |
| `raise` | reports an error on purpose |
| `with` | uses something, such as a file, and cleans it up at the end |
| `yield` | hands out one value and pauses the function until the next one is wanted |
| `lambda` | makes a small function without a name |
| `print()` | writes values to the screen |
| `len()` | the number of items in a collection, or of characters in a text |
| `range()` | hands out whole numbers in order: `range(3)` gives 0, 1, 2 |
| `sorted()` | makes a new list in order and leaves the original alone |
| `enumerate()` | hands out each item together with its position |
| `zip()` | pairs up items: first with first, second with second |
| `isinstance()` | checks whether an object is of a class, or of a class built on it |
| `open()` | opens a file |
| `operator` | the module with Python's operators as functions, such as `itemgetter` |
| `sys.argv` | the list of words typed on the command line, starting with the script's name |
| `*args` | collects the extra positional arguments into a tuple |
| `**kwargs` | collects the extra keyword arguments into a dictionary |

| Error | Means |
|---|---|
| `ValueError` | the value has the right type but cannot be used here |
| `TypeError` | the value is of the wrong type for this operation |
| `KeyError` | the key is not in the dictionary |
| `IndexError` | the position does not exist |
| `NameError` | a name was used that has no value yet; often a typing mistake |
| `AttributeError` | the object has nothing with that name after the dot |
| `ZeroDivisionError` | a number was divided by zero |
| `FileNotFoundError` | the file to open does not exist |
| `StopIteration` | the signal that an iterator has no items left |
| `NotImplementedError` | the code for this has not been written yet |
