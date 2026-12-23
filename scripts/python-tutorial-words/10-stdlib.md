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
