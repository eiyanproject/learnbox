---
title: "11. Brief tour of the standard library — part II"
summary: "Output formatting; Templating; Working with binary data record layouts; Multi-threading; Logging; Weak references; Tools for working with lists; Decimal floating-point arithmetic"
order: 11
files: ["try.py"]
run: "python -i try.py"
source: "[11. Brief tour of the standard library — part II](https://docs.python.org/3/tutorial/stdlib2.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **module** | a Python file whose functions and values other files can use |
| **abbreviated** | shortened |
| **nested** | placed one inside another |
| **container** | a value that holds other values, such as a list or a dictionary |
| **interpreter** | the program that reads Python code and runs it |
| **pretty printer** | a tool that lays data out over several lines so people can read it |
| **data structure** | a way to organise values, such as a list or a dictionary |
| **culture specific** | different from country to country |
| **attribute** | a value that belongs to something, reached with a dot |
| **group separator** | the sign between groups of digits, as in 1,234,567 |
| **templating**, **template** | filling values into a ready-made text with gaps |
| **syntax** | the rules for how something must be written |
| **end-user** | the person who uses the program, as opposed to its programmer |
| **placeholder** | a mark in a text that a value will replace |
| **identifier** | a name you choose in code |
| **alphanumeric** | letters and digits |
| **braces** | the signs `{` and `}` |
| **escaped** | written so that it stands for the sign itself, not for its special meaning |
| **dictionary** | a store that finds a value by its key |
| **keyword argument** | an argument given by name |
| **mail-merge** | sending one letter to many people, each with their own name filled in |
| **subclass**, **subclasses** | a class built on another one |
| **delimiter** | the sign that marks where something starts or ends |
| **batch** | many at once |
| **program logic** | the part that decides and calculates, as opposed to how results look |
| **binary**, **binary record** | stored as raw bytes, not as text |
| **variable length** | not always the same size |
| **header information** | the first bytes of a file, which describe what follows |
| **pack code** | a letter that says how a number is stored as bytes |
| **unsigned number**, **unsigned** | a number that cannot be negative |
| **little-endian** | stored with the smallest part of the number first |
| **byte order** | which end of a number is stored first |
| **byte**, **bytes** | the unit of memory: one byte is a number from 0 to 255 |
| **threading** | running several parts of a program at the same time |
| **thread** | one line of work inside a program; several can run side by side |
| **multi-threading**, **multi-threaded** | using several threads |
| **decoupling** | separating, so that one need not wait for the other |
| **sequentially dependent** | needing to run one after another |
| **responsiveness** | how quickly a program reacts to you |
| **in the background** | while the main program carries on |
| **I/O** | input/output: reading and writing, for example files or the network |
| **in parallel** | at the same time |
| **synchronization primitive** | a basic tool that makes threads wait for each other |
| **lock** | lets only one thread at a time go past |
| **event** | a signal that one thread sends and others wait for |
| **condition variable** | lets a thread wait until something has become true |
| **semaphore** | lets a fixed number of threads go past at once |
| **resource** | something threads share, such as a file |
| **inter-thread communication** | threads handing data to each other |
| **logging** | writing down what a program does while it runs |
| **suppressed** | left out, not shown |
| **standard error** | the separate way out for warnings and errors, usually the screen |
| **routing** | sending each message to the right place |
| **datagram** | a small message sent over a network without checking that it arrives |
| **socket** | one end of a network connection between two programs |
| **HTTP Server** | a program that answers web requests |
| **priority** | how important a message is |
| **configuration file** | a file of settings that a program reads when it starts |
| **weak reference** | a link to an object that does not keep the object alive |
| **reference** | a link to an object, for example from a variable |
| **automatic memory management** | Python frees memory by itself when nothing uses it |
| **reference counting** | counting the links to each object and freeing it when none are left |
| **garbage collection** | finding and freeing objects that only refer to each other |
| **cycle** | objects that refer to each other in a ring |
| **freed** | given back, so it can be used again |
| **callback** | a function you hand over to be called later, when something happens |
| **caching** | keeping a finished result so the work need not be repeated |
| **trade-off** | gaining one thing by giving up another |
| **homogeneous** | all of the same kind |
| **typecode** | a letter that says which kind of number an array holds |
| **array** | a row of numbers of one kind, stored close together |
| **lookup** | finding an item by its position |
| **queue** | a waiting line: the first item in is the first out |
| **breadth first tree search**, **breadth first tree searches** | a search that looks at everything near the start before going deeper |
| **heap** | a list arranged so that the smallest item is always first |
| **sort** | put in order |
| **decimal floating-point** | numbers stored in tenths, as people write them, so 0.1 is exact |
| **binary floating point** | numbers stored in halves, as computers do, so 0.1 is only very close |
| **precision** | how many digits are kept |
| **rounding** | replacing a number by a near one with fewer digits |
| **regulatory requirement** | a rule set by law or an authority |
| **significant decimal places** | digits that carry information, including zeros at the end such as in 0.70 |
| **multiplicand** | a number that is being multiplied |
| **modulo** | the remainder of a division |
| **equality test** | checking whether two values are equal |

### Names and signs

| Name | What it means |
|---|---|
| `repr()` | turns a value into text as you would write it in code |
| `reprlib` | a module whose `repr()` shortens long values |
| `pprint` | the module that prints large data over several tidy lines |
| `textwrap` | the module that breaks text into lines of a given width |
| `locale` | the module for each country's way of writing numbers and dates |
| `string` | a module with extra tools for text |
| `Template` | a kind of text with gaps marked by `$` |
| `$` | starts a gap in a template |
| `$$` | stands for one ordinary dollar sign |
| `substitute()` | fills the gaps, and stops with an error if a value is missing |
| `safe_substitute()` | fills the gaps it can and leaves the others as they are |
| `struct` | the module that turns numbers into raw bytes and back |
| `pack()` | turns values into bytes |
| `unpack()` | turns bytes back into values |
| `zipfile` | the module for reading and making `.zip` files |
| `"H"` | a whole number stored in two bytes, 0 to 65535 |
| `"I"` | a whole number stored in four bytes, 0 to about 4.3 billion |
| `"<"` | smallest part first, in standard sizes |
| `threading` | the module for running several threads |
| `queue` | the module with safe waiting lines for handing work between threads |
| `Queue` | one such waiting line |
| `sys.stderr` | the standard error output as a file object |
| `DEBUG` | the lowest level: details for finding mistakes |
| `INFO` | normal progress |
| `WARNING` | something unexpected, but the program goes on |
| `ERROR` | something failed |
| `CRITICAL` | the program may not be able to go on |
| `weakref` | the module for weak references |
| `collections` | a module with more container types |
| `deque` | a list-like type that is fast at both ends; say "deck" |
| `bisect` | the module for finding and inserting in a list that is already in order |
| `heapq` | the module that keeps the smallest item of a list first |
| `decimal` | the module for exact decimal numbers |
| `Decimal` | a number that stores decimals such as 0.1 exactly |
| `float` | Python's usual type for numbers with a decimal point |
| `KeyError` | the error when a key is not in the dictionary |

---

This second tour covers more advanced modules that support professional programming needs.  These modules rarely occur in small scripts.

## 11.1. Output formatting

The [`reprlib`](<https://docs.python.org/3/library/reprlib.html#module-reprlib>) module provides a version of [`repr()`](<https://docs.python.org/3/builtins/functions.html#repr>) customized for abbreviated displays of large or deeply nested containers:

```pycon
>>> import reprlib
>>> reprlib.repr(set('supercalifragilisticexpialidocious'))
"{'a', 'c', 'd', 'e', 'f', 'g', ...}"
```

The [`pprint`](<https://docs.python.org/3/library/pprint.html#module-pprint>) module offers more sophisticated control over printing both built-in and user defined objects in a way that is readable by the interpreter. When the result is longer than one line, the “pretty printer” adds line breaks and indentation to more clearly reveal data structure:

```pycon
>>> import pprint
>>> t = [[[['black', 'cyan'], 'white', ['green', 'red']], [['magenta',
...     'yellow'], 'blue']]]
...
>>> pprint.pprint(t, width=30)
[[[['black', 'cyan'],
   'white',
   ['green', 'red']],
  [['magenta', 'yellow'],
   'blue']]]
```

The [`textwrap`](<https://docs.python.org/3/library/textwrap.html#module-textwrap>) module formats paragraphs of text to fit a given screen width:

```pycon
>>> import textwrap
>>> doc = """The wrap() method is just like fill() except that it returns
... a list of strings instead of one big string with newlines to separate
... the wrapped lines."""
...
>>> print(textwrap.fill(doc, width=40))
The wrap() method is just like fill()
except that it returns a list of strings
instead of one big string with newlines
to separate the wrapped lines.
```

The [`locale`](<https://docs.python.org/3/library/locale.html#module-locale>) module accesses a database of culture specific data formats. The grouping attribute of locale’s format function provides a direct way of formatting numbers with group separators:

```pycon
>>> import locale
>>> locale.setlocale(locale.LC_ALL, 'English_United States.1252')
'English_United States.1252'
>>> conv = locale.localeconv()          # get a mapping of conventions
>>> x = 1234567.8
>>> locale.format_string("%d", x, grouping=True)
'1,234,567'
>>> locale.format_string("%s%.*f", (conv['currency_symbol'],
...                      conv['frac_digits'], x), grouping=True)
'$1,234,567.80'
```

## 11.2. Templating

The [`string`](<https://docs.python.org/3/library/string.html#module-string>) module includes a versatile [`Template`](<https://docs.python.org/3/library/string.html#string.Template>) class with a simplified syntax suitable for editing by end-users.  This allows users to customize their applications without having to alter the application.

The format uses placeholder names formed by `$` with valid Python identifiers (alphanumeric characters and underscores).  Surrounding the placeholder with braces allows it to be followed by more alphanumeric letters with no intervening spaces.  Writing `$$` creates a single escaped `$`:

```pycon
>>> from string import Template
>>> t = Template('${village}folk send $$10 to $cause.')
>>> t.substitute(village='Nottingham', cause='the ditch fund')
'Nottinghamfolk send $10 to the ditch fund.'
```

The [`substitute()`](<https://docs.python.org/3/library/string.html#string.Template.substitute>) method raises a [`KeyError`](<https://docs.python.org/3/builtins/exceptions.html#KeyError>) when a placeholder is not supplied in a dictionary or a keyword argument.  For mail-merge style applications, user supplied data may be incomplete and the [`safe_substitute()`](<https://docs.python.org/3/library/string.html#string.Template.safe_substitute>) method may be more appropriate — it will leave placeholders unchanged if data is missing:

```pycon
>>> t = Template('Return the $item to $owner.')
>>> d = dict(item='unladen swallow')
>>> t.substitute(d)
Traceback (most recent call last):
  ...
KeyError: 'owner'
>>> t.safe_substitute(d)
'Return the unladen swallow to $owner.'
```

Template subclasses can specify a custom delimiter.  For example, a batch renaming utility for a photo browser may elect to use percent signs for placeholders such as the current date, image sequence number, or file format:

```pycon
>>> import time, os.path
>>> photofiles = ['img_1074.jpg', 'img_1076.jpg', 'img_1077.jpg']
>>> class BatchRename(Template):
...     delimiter = '%'
...
>>> fmt = input('Enter rename style (%d-date %n-seqnum %f-format):  ')
Enter rename style (%d-date %n-seqnum %f-format):  Ashley_%n%f

>>> t = BatchRename(fmt)
>>> date = time.strftime('%d%b%y')
>>> for i, filename in enumerate(photofiles):
...     base, ext = os.path.splitext(filename)
...     newname = t.substitute(d=date, n=i, f=ext)
...     print('{0} --> {1}'.format(filename, newname))

img_1074.jpg --> Ashley_0.jpg
img_1076.jpg --> Ashley_1.jpg
img_1077.jpg --> Ashley_2.jpg
```

Another application for templating is separating program logic from the details of multiple output formats.  This makes it possible to substitute custom templates for XML files, plain text reports, and HTML web reports.

## 11.3. Working with binary data record layouts

The [`struct`](<https://docs.python.org/3/library/struct.html#module-struct>) module provides [`pack()`](<https://docs.python.org/3/library/struct.html#struct.pack>) and [`unpack()`](<https://docs.python.org/3/library/struct.html#struct.unpack>) functions for working with variable length binary record formats.  The following example shows how to loop through header information in a ZIP file without using the [`zipfile`](<https://docs.python.org/3/library/zipfile.html#module-zipfile>) module.  Pack codes `"H"` and `"I"` represent two and four byte unsigned numbers respectively.  The `"<"` indicates that they are standard size and in little-endian byte order:

```python
import struct

with open('myfile.zip', 'rb') as f:
    data = f.read()

start = 0
for i in range(3):                      # show the first 3 file headers
    start += 14
    fields = struct.unpack('<IIIHH', data[start:start+16])
    crc32, comp_size, uncomp_size, filenamesize, extra_size = fields

    start += 16
    filename = data[start:start+filenamesize]
    start += filenamesize
    extra = data[start:start+extra_size]
    print(filename, hex(crc32), comp_size, uncomp_size)

    start += extra_size + comp_size     # skip to the next header
```

## 11.4. Multi-threading

Threading is a technique for decoupling tasks which are not sequentially dependent.  Threads can be used to improve the responsiveness of applications that accept user input while other tasks run in the background.  A related use case is running I/O in parallel with computations in another thread.

The following code shows how the high level [`threading`](<https://docs.python.org/3/library/threading.html#module-threading>) module can run tasks in the background while the main program continues to run:

```python
import threading, zipfile

class AsyncZip(threading.Thread):
    def __init__(self, infile, outfile):
        super().__init__()
        self.infile = infile
        self.outfile = outfile

    def run(self):
        with zipfile.ZipFile(self.outfile, 'w', zipfile.ZIP_DEFLATED) as f:
            f.write(self.infile)
        print('Finished background zip of:', self.infile)

background = AsyncZip('mydata.txt', 'myarchive.zip')
background.start()
print('The main program continues to run in the foreground.')

background.join()    # Wait for the background task to finish
print('Main program waited until the background task was done.')
```

The principal challenge of multi-threaded applications is coordinating threads that share data or other resources.  To that end, the threading module provides a number of synchronization primitives including locks, events, condition variables, and semaphores.

While those tools are powerful, minor design errors can result in problems that are difficult to reproduce.  So, the preferred approach to task coordination is to concentrate all access to a resource in a single thread and then use the [`queue`](<https://docs.python.org/3/library/queue.html#module-queue>) module to feed that thread with requests from other threads. Applications using [`Queue`](<https://docs.python.org/3/library/queue.html#queue.Queue>) objects for inter-thread communication and coordination are easier to design, more readable, and more reliable.

## 11.5. Logging

The [`logging`](<https://docs.python.org/3/library/logging.html#module-logging>) module offers a full featured and flexible logging system. At its simplest, log messages are sent to a file or to `sys.stderr`:

```python
import logging
logging.debug('Debugging information')
logging.info('Informational message')
logging.warning('Warning:config file %s not found', 'server.conf')
logging.error('Error occurred')
logging.critical('Critical error -- shutting down')
```

This produces the following output:

```text
WARNING:root:Warning:config file server.conf not found
ERROR:root:Error occurred
CRITICAL:root:Critical error -- shutting down
```

By default, informational and debugging messages are suppressed and the output is sent to standard error.  Other output options include routing messages through email, datagrams, sockets, or to an HTTP Server.  New filters can select different routing based on message priority: [`DEBUG`](<https://docs.python.org/3/library/logging.html#logging.DEBUG>), [`INFO`](<https://docs.python.org/3/library/logging.html#logging.INFO>), [`WARNING`](<https://docs.python.org/3/library/logging.html#logging.WARNING>), [`ERROR`](<https://docs.python.org/3/library/logging.html#logging.ERROR>), and [`CRITICAL`](<https://docs.python.org/3/library/logging.html#logging.CRITICAL>).

The logging system can be configured directly from Python or can be loaded from a user editable configuration file for customized logging without altering the application.

## 11.6. Weak references

Python does automatic memory management (reference counting for most objects and [garbage collection](<https://docs.python.org/3/glossary.html#term-garbage-collection>) to eliminate cycles).  The memory is freed shortly after the last reference to it has been eliminated.

This approach works fine for most applications but occasionally there is a need to track objects only as long as they are being used by something else. Unfortunately, just tracking them creates a reference that makes them permanent. The [`weakref`](<https://docs.python.org/3/library/weakref.html#module-weakref>) module provides tools for tracking objects without creating a reference.  When the object is no longer needed, it is automatically removed from a weakref table and a callback is triggered for weakref objects.  Typical applications include caching objects that are expensive to create:

```pycon
>>> import weakref, gc
>>> class A:
...     def __init__(self, value):
...         self.value = value
...     def __repr__(self):
...         return str(self.value)
...
>>> a = A(10)                   # create a reference
>>> d = weakref.WeakValueDictionary()
>>> d['primary'] = a            # does not create a reference
>>> d['primary']                # fetch the object if it is still alive
10
>>> del a                       # remove the one reference
>>> gc.collect()                # run garbage collection right away
0
>>> d['primary']                # entry was automatically removed
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    d['primary']                # entry was automatically removed
  File "C:/python315/lib/weakref.py", line 46, in __getitem__
    o = self.data[key]()
KeyError: 'primary'
```

## 11.7. Tools for working with lists

Many data structure needs can be met with the built-in list type. However, sometimes there is a need for alternative implementations with different performance trade-offs.

The [`array`](<https://docs.python.org/3/library/array.html#module-array>) module provides an [`array`](<https://docs.python.org/3/library/array.html#array.array>) object that is like a list that stores only homogeneous data and stores it more compactly.  The following example shows an array of numbers stored as two byte unsigned binary numbers (typecode `"H"`) rather than the usual 16 bytes per entry for regular lists of Python int objects:

```pycon
>>> from array import array
>>> a = array('H', [4000, 10, 700, 22222])
>>> sum(a)
26932
>>> a[1:3]
array('H', [10, 700])
```

The [`collections`](<https://docs.python.org/3/library/collections.html#module-collections>) module provides a [`deque`](<https://docs.python.org/3/library/collections.html#collections.deque>) object that is like a list with faster appends and pops from the left side but slower lookups in the middle. These objects are well suited for implementing queues and breadth first tree searches:

```pycon
>>> from collections import deque
>>> d = deque(["task1", "task2", "task3"])
>>> d.append("task4")
>>> print("Handling", d.popleft())
Handling task1
```

```python
def breadth_first_search(starting_node):
    unsearched = deque([starting_node])
    while unsearched:
        node = unsearched.popleft()
        if is_goal(node):
            return node
        unsearched.extend(gen_moves(node))
```

In addition to alternative list implementations, the library also offers other tools such as the [`bisect`](<https://docs.python.org/3/library/bisect.html#module-bisect>) module with functions for manipulating sorted lists:

```pycon
>>> import bisect
>>> scores = [(100, 'perl'), (200, 'tcl'), (400, 'lua'), (500, 'python')]
>>> bisect.insort(scores, (300, 'ruby'))
>>> scores
[(100, 'perl'), (200, 'tcl'), (300, 'ruby'), (400, 'lua'), (500, 'python')]
```

The [`heapq`](<https://docs.python.org/3/library/heapq.html#module-heapq>) module provides functions for implementing heaps based on regular lists.  The lowest valued entry is always kept at position zero.  This is useful for applications which repeatedly access the smallest element but do not want to run a full list sort:

```pycon
>>> from heapq import heapify, heappop, heappush
>>> data = [1, 3, 5, 7, 9, 2, 4, 6, 8, 0]
>>> heapify(data)                      # rearrange the list into heap order
>>> heappush(data, -5)                 # add a new entry
>>> [heappop(data) for i in range(3)]  # fetch the three smallest entries
[-5, 0, 1]
```

## 11.8. Decimal floating-point arithmetic

The [`decimal`](<https://docs.python.org/3/library/decimal.html#module-decimal>) module offers a [`Decimal`](<https://docs.python.org/3/library/decimal.html#decimal.Decimal>) datatype for decimal floating-point arithmetic.  Compared to the built-in [`float`](<https://docs.python.org/3/builtins/functions.html#float>) implementation of binary floating point, the class is especially helpful for

- financial applications and other uses which require exact decimal representation,

- control over precision,

- control over rounding to meet legal or regulatory requirements,

- tracking of significant decimal places, or

- applications where the user expects the results to match calculations done by hand.

For example, calculating a 5% tax on a 70 cent phone charge gives different results in decimal floating point and binary floating point. The difference becomes significant if the results are rounded to the nearest cent:

```pycon
>>> from decimal import *
>>> round(Decimal('0.70') * Decimal('1.05'), 2)
Decimal('0.74')
>>> round(.70 * 1.05, 2)
0.73
```

The [`Decimal`](<https://docs.python.org/3/library/decimal.html#decimal.Decimal>) result keeps a trailing zero, automatically inferring four place significance from multiplicands with two place significance.  Decimal reproduces mathematics as done by hand and avoids issues that can arise when binary floating point cannot exactly represent decimal quantities.

Exact representation enables the [`Decimal`](<https://docs.python.org/3/library/decimal.html#decimal.Decimal>) class to perform modulo calculations and equality tests that are unsuitable for binary floating point:

```pycon
>>> Decimal('1.00') % Decimal('.10')
Decimal('0.00')
>>> 1.00 % 0.10
0.09999999999999995

>>> sum([Decimal('0.1')]*10) == Decimal('1.0')
True
>>> 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 == 1.0
False
```

The [`decimal`](<https://docs.python.org/3/library/decimal.html#module-decimal>) module provides arithmetic with as much precision as needed:

```pycon
>>> getcontext().prec = 36
>>> Decimal(1) / Decimal(7)
Decimal('0.142857142857142857142857142857142857')
```
