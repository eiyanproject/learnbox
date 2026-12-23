---
title: "10. Brief tour of the standard library"
summary: "Operating system interface; File wildcards; Command-line arguments; Error output redirection and program termination; String pattern matching; Mathematics; Internet access; Dates and times; Data compression; Performance measurement; Quality control; Batteries included"
order: 10
files: ["try.py"]
run: "python -i try.py"
source: "[10. Brief tour of the standard library](https://docs.python.org/3/tutorial/stdlib.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **standard library** | the large set of modules that comes with Python |
| **module** | a Python file whose functions and values other files can use |
| **package** | a folder of modules that is imported as one unit |
| **operating system** | the software that runs the computer: Windows, macOS, Linux |
| **interface** | the way one thing is used by another |
| **shadowing** | hiding something by giving another thing the same name |
| **built-in** | always available in Python, with nothing to import |
| **interactive** | used line by line at the Python prompt |
| **higher-level** | doing more for you, with fewer details to think about |
| **directory** | a folder |
| **wildcard** | a sign that stands for any text: `*.py` means every name ending in `.py` |
| **utility script**, **utility scripts** | a small program for one everyday job |
| **command-line argument** | a word typed after the script's name when you start it |
| **command line** | the line in the terminal where you type a command |
| **attribute** | a value that belongs to something, reached with a dot |
| **redirected**, **redirection** | sent somewhere else, for example to a file instead of the screen |
| **termination**, **terminate** | ending |
| **regular expression** | a small language for describing patterns in text |
| **string processing** | working with text: searching, cutting, replacing |
| **string method** | a function that belongs to a text: `'tea'.replace('a', 'o')` |
| **debug** | find and fix mistakes in a program |
| **C library functions** | functions written in the language C that come with the operating system |
| **floating-point** | the way computers store numbers with a decimal point |
| **mean** | the average: the total divided by how many there are |
| **median** | the middle value when the numbers are put in order |
| **variance** | how far the numbers are spread out around their average |
| **numerical computation** | calculating with numbers |
| **internet protocol** | the rules two computers follow when they talk over the internet |
| **URL** | a web address |
| **mailserver** | a program that accepts and delivers email |
| **localhost** | this computer itself, as a network address |
| **class**, **classes** | a design for a kind of object: the data it holds and what it can do |
| **member extraction** | taking out one part, such as the year of a date |
| **timezone aware** | knowing which time zone it belongs to |
| **archiving** | packing several files into one |
| **compression** | making data smaller |
| **tuple packing and unpacking** | putting values into a group and taking them out again, as in `a, b = b, a` |
| **swapping arguments** | letting two variables trade their values |
| **granularity** | how small the measured pieces are |
| **time critical section**, **time critical sections** | a part of the program where most of the time goes |
| **docstring** | a text on the first line of a function, class or module that says what it does |
| **validating** | checking that something is right |
| **batteries included** | ready to use as it comes, with nothing extra to get |
| **robust** | working well even when things go wrong |
| **remote procedure call** | calling a function that runs on another computer |
| **XML** | a text format for data that marks each part with tags, such as `<name>Ada</name>` |
| **MIME** | the standard for putting pictures, files and other languages into email |
| **RFC 5322** | the numbered document that defines what an email message looks like |
| **encoding** | writing something in another agreed form |
| **header** | the lines at the top of a message, such as From, To and Subject |
| **parsing** | reading text and splitting it into meaningful parts |
| **data interchange format** | a way of writing data that different programs can all read |
| **Comma-Separated Value** | a text format for tables: one row per line, with commas between the columns |
| **wrapper** | a layer that lets you use something from Python |
| **persistent** | still there after the program ends |
| **SQLite** | a small database that keeps everything in one file |
| **SQL** | the language for asking a database questions |
| **database** | an organised store of data |
| **nonstandard** | a little different from the usual rules |
| **internationalization** | preparing a program for other languages and countries |

### Names

| Name | What it means |
|---|---|
| `os` | the module for working with folders, files and other operating system features |
| `import os` | loads the module under its own name, so you write `os.open()` |
| `from os import *` | copies every public name of `os` into your file, where one may hide another |
| `os.open()` | a low-level way to open a file; not the same as `open()` |
| `open()` | opens a file and gives you a file object |
| `dir()` | lists the names in a module or object |
| `help()` | shows the documentation of a module, function or object |
| `shutil` | the module for copying, moving and deleting files and folders |
| `glob` | the module that finds files by a wildcard, such as `*.py` |
| `sys` | a module about Python itself: its settings, the arguments it was given, its input and output |
| `argparse` | the module that reads command-line arguments, checks them and writes a help text |
| `sys.exit()` | ends the program |
| `re` | the module for regular expressions |
| `math` | the module for mathematics, such as square roots and cosines |
| `random` | the module for random choices and numbers |
| `statistics` | the module for averages and similar figures |
| `urllib.request` | the module for fetching web pages |
| `smtplib` | the module for sending email |
| `datetime` | the module for dates and times |
| `zlib`, `gzip`, `bz2`, `lzma` | modules that make data smaller, each in its own format |
| `zipfile`, `tarfile` | modules for reading and making `.zip` and `.tar` files |
| `timeit` | the module that measures how long a small piece of code takes |
| `profile`, `pstats` | modules that show which functions of a program take the most time |
| `doctest` | the module that runs the examples in docstrings and checks their results |
| `unittest` | the standard library's module for writing tests in their own file |
| `xmlrpc.client`, `xmlrpc.server` | modules for calling functions on another computer, and for answering such calls |
| `email` | the package for building and reading email messages |
| `poplib` | the module for fetching email from a mailbox |
| `json` | the package that reads and writes JSON, a common text format for data |
| `csv` | the module that reads and writes tables in comma-separated files |
| `xml.etree.ElementTree`, `xml.dom`, `xml.sax` | three packages for reading XML, each working in a different way |
| `sqlite3` | the module for using an SQLite database |
| `gettext` | the module for translating a program's messages |
| `locale` | the module for each country's way of writing numbers and dates |
| `codecs` | the module that knows the ways to store characters as bytes |

### Input and output

| Name | What it means |
|---|---|
| **argv** | the list of words typed on the command line, starting with the script's name. For `python demo.py one two` it is `['demo.py', 'one', 'two']` |
| **stdin** | standard input: where a program reads from, usually the keyboard |
| **stdout** | standard output: where normal results go, usually the screen |
| **stderr** | standard error: a separate way out for warnings and errors, so they still show when stdout goes to a file |

---

## 10.1. Operating system interface

The [`os`](<https://docs.python.org/3/library/os.html#module-os>) module provides dozens of functions for interacting with the operating system:

```pycon
>>> import os
>>> os.getcwd()      # Return the current working directory
'C:\\Python315'
>>> os.chdir('/server/accesslogs')   # Change current working directory
>>> os.system('mkdir today')   # Run the command mkdir in the system shell
0
```

Be sure to use the `import os` style instead of `from os import *`.  This will keep [`os.open()`](<https://docs.python.org/3/library/os.html#os.open>) from shadowing the built-in [`open()`](<https://docs.python.org/3/builtins/functions.html#open>) function which operates much differently.

The built-in [`dir()`](<https://docs.python.org/3/builtins/functions.html#dir>) and [`help()`](<https://docs.python.org/3/builtins/functions.html#help>) functions are useful as interactive aids for working with large modules like [`os`](<https://docs.python.org/3/library/os.html#module-os>):

```pycon
>>> import os
>>> dir(os)
<returns a list of all module functions>
>>> help(os)
<returns an extensive manual page created from the module's docstrings>
```

For daily file and directory management tasks, the [`shutil`](<https://docs.python.org/3/library/shutil.html#module-shutil>) module provides a higher-level interface that is easier to use:

```pycon
>>> import shutil
>>> shutil.copyfile('data.db', 'archive.db')
'archive.db'
>>> shutil.move('/build/executables', 'installdir')
'installdir'
```

## 10.2. File wildcards

The [`glob`](<https://docs.python.org/3/library/glob.html#module-glob>) module provides a function for making file lists from directory wildcard searches:

```pycon
>>> import glob
>>> glob.glob('*.py')
['primes.py', 'random.py', 'quote.py']
```

## 10.3. Command-line arguments

Common utility scripts often need to process command-line arguments. These arguments are stored in the [`sys`](<https://docs.python.org/3/library/sys.html#module-sys>) module’s *argv* attribute as a list.  For instance, let’s take the following `demo.py` file:

```python
# File demo.py
import sys
print(sys.argv)
```

Here is the output from running `python demo.py one two three` at the command line:

```python
['demo.py', 'one', 'two', 'three']
```

The [`argparse`](<https://docs.python.org/3/library/argparse.html#module-argparse>) module provides a more sophisticated mechanism to process command-line arguments.  The following script extracts one or more filenames and an optional number of lines to be displayed:

```python
import argparse

parser = argparse.ArgumentParser(
    prog='top',
    description='Show top lines from each file')
parser.add_argument('filenames', nargs='+')
parser.add_argument('-l', '--lines', type=int, default=10)
args = parser.parse_args()
print(args)
```

When run at the command line with `python top.py --lines=5 alpha.txt beta.txt`, the script sets `args.lines` to `5` and `args.filenames` to `['alpha.txt', 'beta.txt']`.

## 10.4. Error output redirection and program termination

The [`sys`](<https://docs.python.org/3/library/sys.html#module-sys>) module also has attributes for *stdin*, *stdout*, and *stderr*. The latter is useful for emitting warnings and error messages to make them visible even when *stdout* has been redirected:

```pycon
>>> sys.stderr.write('Warning, log file not found starting a new one\n')
Warning, log file not found starting a new one
```

The most direct way to terminate a script is to use `sys.exit()`.

## 10.5. String pattern matching

The [`re`](<https://docs.python.org/3/library/re.html#module-re>) module provides regular expression tools for advanced string processing. For complex matching and manipulation, regular expressions offer succinct, optimized solutions:

```pycon
>>> import re
>>> re.findall(r'\bf[a-z]*', 'which foot or hand fell fastest')
['foot', 'fell', 'fastest']
>>> re.sub(r'(\b[a-z]+) \1', r'\1', 'cat in the the hat')
'cat in the hat'
```

When only simple capabilities are needed, string methods are preferred because they are easier to read and debug:

```pycon
>>> 'tea for too'.replace('too', 'two')
'tea for two'
```

## 10.6. Mathematics

The [`math`](<https://docs.python.org/3/library/math.html#module-math>) module gives access to the underlying C library functions for floating-point math:

```pycon
>>> import math
>>> math.cos(math.pi / 4)
0.70710678118654757
>>> math.log(1024, 2)
10.0
```

The [`random`](<https://docs.python.org/3/library/random.html#module-random>) module provides tools for making random selections:

```pycon
>>> import random
>>> random.choice(['apple', 'pear', 'banana'])
'apple'
>>> random.sample(range(100), 10)   # sampling without replacement
[30, 83, 16, 4, 8, 81, 41, 50, 18, 33]
>>> random.random()    # random float from the interval [0.0, 1.0)
0.17970987693706186
>>> random.randrange(6)    # random integer chosen from range(6)
4
```

The [`statistics`](<https://docs.python.org/3/library/statistics.html#module-statistics>) module calculates basic statistical properties (the mean, median, variance, etc.) of numeric data:

```pycon
>>> import statistics
>>> data = [2.75, 1.75, 1.25, 0.25, 0.5, 1.25, 3.5]
>>> statistics.mean(data)
1.6071428571428572
>>> statistics.median(data)
1.25
>>> statistics.variance(data)
1.3720238095238095
```

The SciPy project \<[https://scipy.org](<https://scipy.org>)\> has many other modules for numerical computations.

## 10.7. Internet access

There are a number of modules for accessing the internet and processing internet protocols. Two of the simplest are [`urllib.request`](<https://docs.python.org/3/library/urllib.request.html#module-urllib.request>) for retrieving data from URLs and [`smtplib`](<https://docs.python.org/3/library/smtplib.html#module-smtplib>) for sending mail:

```pycon
>>> from urllib.request import urlopen
>>> with urlopen('https://docs.python.org/3/') as response:
...     for line in response:
...         line = line.decode()             # Convert bytes to a str
...         if 'updated' in line:
...             print(line.rstrip())         # Remove trailing newline
...
      Last updated on Nov 11, 2025 (20:11 UTC).

>>> import smtplib
>>> server = smtplib.SMTP('localhost')
>>> server.sendmail('soothsayer@example.org', 'jcaesar@example.org',
... """To: jcaesar@example.org
... From: soothsayer@example.org
...
... Beware the Ides of March.
... """)
>>> server.quit()
```

(Note that the second example needs a mailserver running on localhost.)

## 10.8. Dates and times

The [`datetime`](<https://docs.python.org/3/library/datetime.html#module-datetime>) module supplies classes for manipulating dates and times in both simple and complex ways. While date and time arithmetic is supported, the focus of the implementation is on efficient member extraction for output formatting and manipulation.  The module also supports objects that are timezone aware.

```pycon
>>> # dates are easily constructed and formatted
>>> import datetime as dt
>>> now = dt.date.today()
>>> now
datetime.date(2003, 12, 2)
>>> now.strftime("%m-%d-%y. %d %b %Y is a %A on the %d day of %B.")
'12-02-03. 02 Dec 2003 is a Tuesday on the 02 day of December.'

>>> # dates support calendar arithmetic
>>> birthday = dt.date(1964, 7, 31)
>>> age = now - birthday
>>> age.days
14368
```

## 10.9. Data compression

Common data archiving and compression formats are directly supported by modules including: [`zlib`](<https://docs.python.org/3/library/zlib.html#module-zlib>), [`gzip`](<https://docs.python.org/3/library/gzip.html#module-gzip>), [`bz2`](<https://docs.python.org/3/library/bz2.html#module-bz2>), [`lzma`](<https://docs.python.org/3/library/lzma.html#module-lzma>), [`zipfile`](<https://docs.python.org/3/library/zipfile.html#module-zipfile>) and [`tarfile`](<https://docs.python.org/3/library/tarfile.html#module-tarfile>).

```pycon
>>> import zlib
>>> s = b'witch which has which witches wrist watch'
>>> len(s)
41
>>> t = zlib.compress(s)
>>> len(t)
37
>>> zlib.decompress(t)
b'witch which has which witches wrist watch'
>>> zlib.crc32(s)
226805979
```

## 10.10. Performance measurement

Some Python users develop a deep interest in knowing the relative performance of different approaches to the same problem. Python provides a measurement tool that answers those questions immediately.

For example, it may be tempting to use the tuple packing and unpacking feature instead of the traditional approach to swapping arguments. The [`timeit`](<https://docs.python.org/3/library/timeit.html#module-timeit>) module quickly demonstrates a modest performance advantage:

```pycon
>>> from timeit import Timer
>>> Timer('t=a; a=b; b=t', 'a=1; b=2').timeit()
0.57535828626024577
>>> Timer('a,b = b,a', 'a=1; b=2').timeit()
0.54962537085770791
```

In contrast to [`timeit`](<https://docs.python.org/3/library/timeit.html#module-timeit>)’s fine level of granularity, the [`profile`](<https://docs.python.org/3/library/profile.html#module-profile>) and [`pstats`](<https://docs.python.org/3/library/pstats.html#module-pstats>) modules provide tools for identifying time critical sections in larger blocks of code.

## 10.11. Quality control

One approach for developing high quality software is to write tests for each function as it is developed and to run those tests frequently during the development process.

The [`doctest`](<https://docs.python.org/3/library/doctest.html#module-doctest>) module provides a tool for scanning a module and validating tests embedded in a program’s docstrings.  Test construction is as simple as cutting-and-pasting a typical call along with its results into the docstring. This improves the documentation by providing the user with an example and it allows the doctest module to make sure the code remains true to the documentation:

```pycon
def average(values):
    """Computes the arithmetic mean of a list of numbers.

    >>> print(average([20, 30, 70]))
    40.0
    """
    return sum(values) / len(values)

import doctest
doctest.testmod()   # automatically validate the embedded tests
```

The [`unittest`](<https://docs.python.org/3/library/unittest.html#module-unittest>) module is not as effortless as the [`doctest`](<https://docs.python.org/3/library/doctest.html#module-doctest>) module, but it allows a more comprehensive set of tests to be maintained in a separate file:

```python
import unittest

class TestStatisticalFunctions(unittest.TestCase):

    def test_average(self):
        self.assertEqual(average([20, 30, 70]), 40.0)
        self.assertEqual(round(average([1, 5, 7]), 1), 4.3)
        with self.assertRaises(ZeroDivisionError):
            average([])
        with self.assertRaises(TypeError):
            average(20, 30, 70)

unittest.main()  # Calling from the command line invokes all tests
```

## 10.12. Batteries included

Python has a “batteries included” philosophy.  This is best seen through the sophisticated and robust capabilities of its larger packages. For example:

- The [`xmlrpc.client`](<https://docs.python.org/3/library/xmlrpc.client.html#module-xmlrpc.client>) and [`xmlrpc.server`](<https://docs.python.org/3/library/xmlrpc.server.html#module-xmlrpc.server>) modules make implementing remote procedure calls into an almost trivial task.  Despite the modules’ names, no direct knowledge or handling of XML is needed.

- The [`email`](<https://docs.python.org/3/library/email.html#module-email>) package is a library for managing email messages, including MIME and other [**RFC 5322**](<https://datatracker.ietf.org/doc/html/rfc5322.html>)-based message documents. Unlike [`smtplib`](<https://docs.python.org/3/library/smtplib.html#module-smtplib>) and [`poplib`](<https://docs.python.org/3/library/poplib.html#module-poplib>) which actually send and receive messages, the email package has a complete toolset for building or decoding complex message structures (including attachments) and for implementing internet encoding and header protocols.

- The [`json`](<https://docs.python.org/3/library/json.html#module-json>) package provides robust support for parsing this popular data interchange format.  The [`csv`](<https://docs.python.org/3/library/csv.html#module-csv>) module supports direct reading and writing of files in Comma-Separated Value format, commonly supported by databases and spreadsheets.  XML processing is supported by the [`xml.etree.ElementTree`](<https://docs.python.org/3/library/xml.etree.elementtree.html#module-xml.etree.ElementTree>), [`xml.dom`](<https://docs.python.org/3/library/xml.dom.html#module-xml.dom>) and [`xml.sax`](<https://docs.python.org/3/library/xml.sax.html#module-xml.sax>) packages. Together, these modules and packages greatly simplify data interchange between Python applications and other tools.

- The [`sqlite3`](<https://docs.python.org/3/library/sqlite3.html#module-sqlite3>) module is a wrapper for the SQLite database library, providing a persistent database that can be updated and accessed using slightly nonstandard SQL syntax.

- Internationalization is supported by a number of modules including [`gettext`](<https://docs.python.org/3/library/gettext.html#module-gettext>), [`locale`](<https://docs.python.org/3/library/locale.html#module-locale>), and the [`codecs`](<https://docs.python.org/3/library/codecs.html#module-codecs>) package.
