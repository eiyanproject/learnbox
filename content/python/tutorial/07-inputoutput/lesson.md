---
title: "7. Input and output"
summary: "Fancier output formatting; Reading and writing files"
order: 7
files: ["try.py"]
run: "python -i try.py"
source: "[7. Input and output](https://docs.python.org/3/tutorial/inputoutput.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **output** | what a program shows or writes |
| **human-readable** | written so that people can read it |
| **expression statement** | an expression on a line by itself; at the prompt, Python shows its value |
| **expression** | code that produces a value, such as `2 + 3` |
| **file object** | the value `open()` gives you, through which you read or write a file |
| **standard output** | where a program's normal output goes: the screen, unless you send it elsewhere |
| **formatting**, **formatted** | choosing how a value looks as text: its width, its decimals, its side |
| **formatted string literal**, **f-string** | text with `f` before the first quote; code inside `{}` is replaced by its value |
| **literal** | a value written directly in the code |
| **substituted**, **substitute** | put in the place of something else |
| **formatting directive**, **format specifier** | the short code after `:` that says how a value should look, such as `.3f` |
| **padded**, **padding**, **pads** | filled up with spaces or zeros to reach a width |
| **slicing**, **slice** | taking a part of a text by its start and end positions |
| **concatenation** | joining end to end |
| **debugging** | finding and fixing mistakes in a program |
| **representation** | a value written as text |
| **syntax** | the rules for how code must be written |
| **templating** | filling values into a ready-made text with gaps |
| **regular expression** | a small language for describing patterns in text |
| **placeholder** | a mark in a text that a value will replace |
| **modifier** | an extra sign that changes how something is done |
| **self-documenting expression** | an f-string with `=` that shows the code and its value: `f'{n=}'` gives `n=3` |
| **format field** | a `{}` in the text, with whatever is written inside it |
| **positional** | matched by place: first value to first gap |
| **keyword argument** | an argument given by name |
| **dict** | short for dictionary: a store that finds a value by its key |
| **local variable** | a variable made inside the current function |
| **right-justifies** | moves to the right side of its column |
| **truncate**, **truncation** | cut off what does not fit |
| **modulo** | the `%` sign; between numbers it gives the remainder of a division |
| **conversion specification** | a code such as `%5.3f` that says which kind of value goes there and how it looks |
| **string interpolation** | putting values into the gaps of a text |
| **appending** | adding to the end |
| **text mode** | the file is read and written as characters |
| **binary mode** | the file is read and written as raw bytes, with nothing translated |
| **binary data** | bytes that are not text, such as a picture or a program |
| **bytes object** | a row of raw bytes, written with a `b`: `b'abc'` |
| **bytes** | a byte is a number from 0 to 255; files are stored as bytes |
| **encoding**, **encoded** | the rule for storing characters as bytes in a file |
| **UTF-8** | the most common encoding; it can store the characters of every language |
| **line ending** | the invisible characters that end each line of a file |
| **platform-specific** | different from one operating system to another |
| **corrupt** | damage so that it can no longer be used |
| **suite** | the indented lines that belong to a statement such as `with` |
| **exception** | an error that happens while a program runs, which the program can deal with |
| **raised** | an exception is raised when an error is reported while the program runs |
| **system resources** | what the operating system lends a program, such as memory and open files |
| **newline character**, **newline** | the invisible character that ends a line, written `\n` |
| **unambiguous** | possible to understand in only one way |
| **memory efficient** | using little memory, because only one line is held at a time |
| **opaque number** | a number you can hand back later but should not read any meaning into |
| **offset** | how far to move from the reference point |
| **reference point** | the place the distance is measured from |
| **undefined behaviour** | anything may happen; the result cannot be relied on |
| **nested** | placed one inside another |
| **parsing** | reading text and splitting it into meaningful parts |
| **serializing**, **serialization** | turning a value into text or bytes, so it can be saved or sent |
| **deserializing** | turning that text or those bytes back into a value |
| **JSON** | a common text format for saving and sending data; it looks like Python lists and dictionaries |
| **data interchange format** | a way of writing data that different programs can all read |
| **data hierarchies** | data inside data, such as lists of dictionaries |
| **interoperability** | working together with other programs |
| **decode** | turn back from the stored form into a value |
| **text file** | a file opened to be read or written as characters |
| **binary file** | a file opened to be read or written as raw bytes |
| **instance** | one object made from a class |
| **protocol** | an agreed set of rules, here for saving objects |
| **arbitrary**, **arbitrarily** | any at all |
| **untrusted source** | someone, or somewhere, you have no reason to trust |

### Names and signs

| Name | What it means |
|---|---|
| `print()` | writes values to the screen |
| `write()`, `f.write(string)` | writes text to a file and gives back how many characters it wrote |
| `sys.stdout` | the standard output as a file object: writing to it shows text on the screen |
| `f`, `F` | before a quote mark, starts an f-string. In the part about files, `f` is the example's file object |
| `{` | starts a gap in the text for a value |
| `}` | ends the gap |
| `str.format()` | fills values into the `{}` gaps of a text |
| `str()` | turns a value into text for people to read |
| `repr()` | turns a value into text as you would write it in code, with quotes around strings |
| `ascii()` | like `repr()`, with every character outside plain English letters and signs written as a code |
| `'!a'`, `'!s'`, `'!r'` | in an f-string, convert the value first, with `ascii()`, `str()` or `repr()` |
| `':'` | in a `{}` gap, comes before the code for how the value should look |
| `=` | after a name in an f-string gap, shows the name as well as its value |
| `string` | a module with extra tools for text |
| `string.Template` | a kind of text with gaps marked by `$` |
| `$x` | a gap in a template, to be filled with the value of `x` |
| `'[]'` | square brackets, used here to look up a key |
| `**` | before a dictionary in a call, hands over its pairs as keyword arguments |
| `vars()` | a dictionary of the variables that exist at this place |
| `str.rjust()` | puts spaces on the left, so the text ends at the right side |
| `str.ljust()`, `x.ljust(n)[:n]` | puts spaces on the right, so the text starts at the left side |
| `str.center()` | puts spaces on both sides |
| `str.zfill()` | puts zeros in front of a number written as text |
| `%`, `format % values` | the older way to fill values into a text |
| `open()`, `open(filename, mode)` | opens a file and gives you a file object |
| `'r'` | open for reading; the default |
| `'w'` | open for writing; everything already in the file is erased |
| `'a'` | open for adding at the end; "a" stands for "append" |
| `'r+'` | open for both reading and writing |
| `'b'` | added to the mode, opens the file as raw bytes: `'rb'`, `'wb'` |
| `bytes` | the type for raw bytes |
| `\n` | the newline character, which ends a line |
| `\r\n` | the two characters that end a line on Windows |
| `with` | closes the file for you when its indented lines end, even after an error |
| `try` | runs code that may go wrong |
| `finally` | runs its lines at the end, whether or not an error happened |
| `f.close()` | closes the file and makes sure everything is written to it |
| `f.read(size)`, `f.read()`, `read()` | reads the whole file, or at most `size` characters |
| `f.readline()` | reads one line |
| `f.readlines()`, `list(f)` | reads all lines into a list |
| `f.tell()` | says how far into the file you are |
| `f.seek(offset, whence)` | moves to another place in the file; "whence" means "from where" |
| `isatty()` | says whether the file object is a terminal, with a person at it |
| `truncate()` | cuts the file off at a given size |
| `int()` | turns text such as `'123'` into the number 123 |
| `json` | the module that reads and writes JSON |
| `dumps()` | turns a value into JSON text; the "s" stands for "string" |
| `dump()` | writes a value to a file as JSON |
| `pickle` | a module that saves almost any Python object. Never open a pickle from someone you do not trust: it can run harmful code |
| `SyntaxError` | the error when text is not valid Python code |

---

There are several ways to present the output of a program; data can be printed in a human-readable form, or written to a file for future use. This chapter will discuss some of the possibilities.

## 7.1. Fancier output formatting

So far we’ve encountered two ways of writing values: *expression statements* and the [`print()`](<https://docs.python.org/3/builtins/functions.html#print>) function.  (A third way is using the [`write()`](<https://docs.python.org/3/library/io.html#io.TextIOBase.write>) method of file objects; the standard output file can be referenced as `sys.stdout`. See the Library Reference for more information on this.)

Often you’ll want more control over the formatting of your output than simply printing space-separated values. There are several ways to format output.

- To use formatted string literals, begin a string with `f` or `F` before the opening quotation mark or triple quotation mark. Inside this string, you can write a Python expression between `{` and `}` characters that can refer to variables or literal values.

  ```pycon
  >>> year = 2016
  >>> event = 'Referendum'
  >>> f'Results of the {year} {event}'
  'Results of the 2016 Referendum'
  ```

- The [`str.format()`](<https://docs.python.org/3/builtins/stdtypes.html#str.format>) method of strings requires more manual effort.  You’ll still use `{` and `}` to mark where a variable will be substituted and can provide detailed formatting directives, but you’ll also need to provide the information to be formatted. In the following code block there are two examples of how to format variables:

  ```pycon
  >>> yes_votes = 42_572_654
  >>> total_votes = 85_705_149
  >>> percentage = yes_votes / total_votes
  >>> '{:-9} YES votes  {:2.2%}'.format(yes_votes, percentage)
  ' 42572654 YES votes  49.67%'
  ```

  Notice how the `yes_votes` are padded with spaces and a negative sign only for negative numbers. The example also prints `percentage` multiplied by 100, with 2 decimal places and followed by a percent sign (see [Format specification mini-language](<https://docs.python.org/3/library/string.html#formatspec>) for details).

- Finally, you can do all the string handling yourself by using string slicing and concatenation operations to create any layout you can imagine.  The string type has some methods that perform useful operations for padding strings to a given column width.

When you don’t need fancy output but just want a quick display of some variables for debugging purposes, you can convert any value to a string with the [`repr()`](<https://docs.python.org/3/builtins/functions.html#repr>) or [`str()`](<https://docs.python.org/3/builtins/stdtypes.html#str>) functions.

The [`str()`](<https://docs.python.org/3/builtins/stdtypes.html#str>) function is meant to return representations of values which are fairly human-readable, while [`repr()`](<https://docs.python.org/3/builtins/functions.html#repr>) is meant to generate representations which can be read by the interpreter (or will force a [`SyntaxError`](<https://docs.python.org/3/builtins/exceptions.html#SyntaxError>) if there is no equivalent syntax).  For objects which don’t have a particular representation for human consumption, [`str()`](<https://docs.python.org/3/builtins/stdtypes.html#str>) will return the same value as [`repr()`](<https://docs.python.org/3/builtins/functions.html#repr>).  Many values, such as numbers or structures like lists and dictionaries, have the same representation using either function.  Strings, in particular, have two distinct representations.

Some examples:

```pycon
>>> s = 'Hello, world.'
>>> str(s)
'Hello, world.'
>>> repr(s)
"'Hello, world.'"
>>> str(1/7)
'0.14285714285714285'
>>> x = 10 * 3.25
>>> y = 200 * 200
>>> s = 'The value of x is ' + repr(x) + ', and y is ' + repr(y) + '...'
>>> print(s)
The value of x is 32.5, and y is 40000...
>>> # The repr() of a string adds string quotes and backslashes:
>>> hello = 'hello, world\n'
>>> hellos = repr(hello)
>>> print(hellos)
'hello, world\n'
>>> # The argument to repr() may be any Python object:
>>> repr((x, y, ('spam', 'eggs')))
"(32.5, 40000, ('spam', 'eggs'))"
```

The [`string`](<https://docs.python.org/3/library/string.html#module-string>) module contains support for a simple templating approach based upon regular expressions, via [`string.Template`](<https://docs.python.org/3/library/string.html#string.Template>). This offers yet another way to substitute values into strings, using placeholders like `$x` and replacing them with values from a dictionary. This syntax is easy to use, although it offers much less control for formatting.

### 7.1.1. Formatted string literals

[Formatted string literals](<https://docs.python.org/3/reference/lexical_analysis.html#f-strings>) (also called f-strings for short) let you include the value of Python expressions inside a string by prefixing the string with `f` or `F` and writing expressions as `{expression}`.

An optional format specifier can follow the expression. This allows greater control over how the value is formatted. The following example rounds pi to three places after the decimal:

```pycon
>>> import math
>>> print(f'The value of pi is approximately {math.pi:.3f}.')
The value of pi is approximately 3.142.
```

Passing an integer after the `':'` will cause that field to be a minimum number of characters wide.  This is useful for making columns line up.

```pycon
>>> table = {'Sjoerd': 4127, 'Jack': 4098, 'Dcab': 7678}
>>> for name, phone in table.items():
...     print(f'{name:10} ==> {phone:10d}')
...
Sjoerd     ==>       4127
Jack       ==>       4098
Dcab       ==>       7678
```

Other modifiers can be used to convert the value before it is formatted. `'!a'` applies [`ascii()`](<https://docs.python.org/3/builtins/functions.html#ascii>), `'!s'` applies [`str()`](<https://docs.python.org/3/builtins/stdtypes.html#str>), and `'!r'` applies [`repr()`](<https://docs.python.org/3/builtins/functions.html#repr>):

```pycon
>>> animals = 'eels'
>>> print(f'My hovercraft is full of {animals}.')
My hovercraft is full of eels.
>>> print(f'My hovercraft is full of {animals!r}.')
My hovercraft is full of 'eels'.
```

The `=` specifier can be used to expand an expression to the text of the expression, an equal sign, then the representation of the evaluated expression:

```pycon
>>> bugs = 'roaches'
>>> count = 13
>>> area = 'living room'
>>> print(f'Debugging {bugs=} {count=} {area=}')
Debugging bugs='roaches' count=13 area='living room'
```

See [self-documenting expressions](<https://docs.python.org/3/whatsnew/3.8.html#bpo-36817-whatsnew>) for more information on the `=` specifier. For a reference on these format specifications, see the reference guide for the [Format specification mini-language](<https://docs.python.org/3/library/string.html#formatspec>).

### 7.1.2. The string format() method

Basic usage of the [`str.format()`](<https://docs.python.org/3/builtins/stdtypes.html#str.format>) method looks like this:

```pycon
>>> print('We are the {} who say "{}!"'.format('knights', 'Ni'))
We are the knights who say "Ni!"
```

The brackets and characters within them (called format fields) are replaced with the objects passed into the [`str.format()`](<https://docs.python.org/3/builtins/stdtypes.html#str.format>) method.  A number in the brackets can be used to refer to the position of the object passed into the [`str.format()`](<https://docs.python.org/3/builtins/stdtypes.html#str.format>) method.

```pycon
>>> print('{0} and {1}'.format('spam', 'eggs'))
spam and eggs
>>> print('{1} and {0}'.format('spam', 'eggs'))
eggs and spam
```

If keyword arguments are used in the [`str.format()`](<https://docs.python.org/3/builtins/stdtypes.html#str.format>) method, their values are referred to by using the name of the argument.

```pycon
>>> print('This {food} is {adjective}.'.format(
...       food='spam', adjective='absolutely horrible'))
This spam is absolutely horrible.
```

Positional and keyword arguments can be arbitrarily combined:

```pycon
>>> print('The story of {0}, {1}, and {other}.'.format('Bill', 'Manfred',
...                                                    other='Georg'))
The story of Bill, Manfred, and Georg.
```

If you have a really long format string that you don’t want to split up, it would be nice if you could reference the variables to be formatted by name instead of by position.  This can be done by simply passing the dict and using square brackets `'[]'` to access the keys.

```pycon
>>> table = {'Sjoerd': 4127, 'Jack': 4098, 'Dcab': 8637678}
>>> print('Jack: {0[Jack]:d}; Sjoerd: {0[Sjoerd]:d}; '
...       'Dcab: {0[Dcab]:d}'.format(table))
Jack: 4098; Sjoerd: 4127; Dcab: 8637678
```

This could also be done by passing the `table` dictionary as keyword arguments with the `**` notation.

```pycon
>>> table = {'Sjoerd': 4127, 'Jack': 4098, 'Dcab': 8637678}
>>> print('Jack: {Jack:d}; Sjoerd: {Sjoerd:d}; Dcab: {Dcab:d}'.format(**table))
Jack: 4098; Sjoerd: 4127; Dcab: 8637678
```

This is particularly useful in combination with the built-in function [`vars()`](<https://docs.python.org/3/builtins/functions.html#vars>), which returns a dictionary containing all local variables:

```pycon
>>> table = {k: str(v) for k, v in vars().items()}
>>> message = " ".join([f'{k}: ' + '{' + k +'};' for k in table.keys()])
>>> print(message.format(**table))
__name__: __main__; __doc__: None; __package__: None; __loader__: ...
```

As an example, the following lines produce a tidily aligned set of columns giving integers and their squares and cubes:

```pycon
>>> for x in range(1, 11):
...     print('{0:2d} {1:3d} {2:4d}'.format(x, x*x, x*x*x))
...
 1   1    1
 2   4    8
 3   9   27
 4  16   64
 5  25  125
 6  36  216
 7  49  343
 8  64  512
 9  81  729
10 100 1000
```

For a complete overview of string formatting with [`str.format()`](<https://docs.python.org/3/builtins/stdtypes.html#str.format>), see [Format string syntax](<https://docs.python.org/3/library/string.html#formatstrings>).

### 7.1.3. Manual string formatting

Here’s the same table of squares and cubes, formatted manually:

```pycon
>>> for x in range(1, 11):
...     print(repr(x).rjust(2), repr(x*x).rjust(3), end=' ')
...     # Note use of 'end' on previous line
...     print(repr(x*x*x).rjust(4))
...
 1   1    1
 2   4    8
 3   9   27
 4  16   64
 5  25  125
 6  36  216
 7  49  343
 8  64  512
 9  81  729
10 100 1000
```

(Note that the one space between each column was added by the way [`print()`](<https://docs.python.org/3/builtins/functions.html#print>) works: it always adds spaces between its arguments.)

The [`str.rjust()`](<https://docs.python.org/3/builtins/stdtypes.html#str.rjust>) method of string objects right-justifies a string in a field of a given width by padding it with spaces on the left. There are similar methods [`str.ljust()`](<https://docs.python.org/3/builtins/stdtypes.html#str.ljust>) and [`str.center()`](<https://docs.python.org/3/builtins/stdtypes.html#str.center>). These methods do not write anything, they just return a new string. If the input string is too long, they don’t truncate it, but return it unchanged; this will mess up your column lay-out but that’s usually better than the alternative, which would be lying about a value. (If you really want truncation you can always add a slice operation, as in `x.ljust(n)[:n]`.)

There is another method, [`str.zfill()`](<https://docs.python.org/3/builtins/stdtypes.html#str.zfill>), which pads a numeric string on the left with zeros.  It understands about plus and minus signs:

```pycon
>>> '12'.zfill(5)
'00012'
>>> '-3.14'.zfill(7)
'-003.14'
>>> '3.14159265359'.zfill(5)
'3.14159265359'
```

### 7.1.4. Old string formatting

The % operator (modulo) can also be used for string formatting. Given `format % values` (where *format* is a string), `%` conversion specifications in *format* are replaced with zero or more elements of *values*. This operation is commonly known as string interpolation. For example:

```pycon
>>> import math
>>> print('The value of pi is approximately %5.3f.' % math.pi)
The value of pi is approximately 3.142.
```

More information can be found in the [printf-style String Formatting](<https://docs.python.org/3/builtins/stdtypes.html#old-string-formatting>) section.

## 7.2. Reading and writing files

[`open()`](<https://docs.python.org/3/builtins/functions.html#open>) returns a [file object](<https://docs.python.org/3/glossary.html#term-file-object>), and is most commonly used with two positional arguments: `open(filename, mode)`

```pycon
>>> f = open('workfile', 'w')
```

The first argument is a string containing the filename.  The second argument is another string containing a few characters describing the way in which the file will be used.  *mode* can be `'r'` when the file will only be read, `'w'` for only writing (an existing file with the same name will be erased), and `'a'` opens the file for appending; any data written to the file is automatically added to the end.  `'r+'` opens the file for both reading and writing. The *mode* argument is optional; `'r'` will be assumed if it’s omitted.

Normally, files are opened in *text mode*, that means, you read and write strings from and to the file, which are encoded in a specific *encoding*. If *encoding* is not specified, the default is UTF-8 (see [`open()`](<https://docs.python.org/3/builtins/functions.html#open>)). Appending a `'b'` to the mode opens the file in *binary mode*. Binary mode data is read and written as [`bytes`](<https://docs.python.org/3/builtins/stdtypes.html#bytes>) objects. You can not specify *encoding* when opening file in binary mode.

In text mode, the default when reading is to convert platform-specific line endings (`\n` on Unix, `\r\n` on Windows) to just `\n`.  When writing in text mode, the default is to convert occurrences of `\n` back to platform-specific line endings.  This behind-the-scenes modification to file data is fine for text files, but will corrupt binary data like that in `JPEG` or `EXE` files.  Be very careful to use binary mode when reading and writing such files.

It is good practice to use the [`with`](<https://docs.python.org/3/reference/compound_stmts.html#with>) keyword when dealing with file objects.  The advantage is that the file is properly closed after its suite finishes, even if an exception is raised at some point.  Using `with` is also much shorter than writing equivalent [`try`](<https://docs.python.org/3/reference/compound_stmts.html#try>)-[`finally`](<https://docs.python.org/3/reference/compound_stmts.html#finally>) blocks:

```pycon
>>> with open('workfile') as f:
...     read_data = f.read()

>>> # We can check that the file has been automatically closed.
>>> f.closed
True
```

If you’re not using the [`with`](<https://docs.python.org/3/reference/compound_stmts.html#with>) keyword, then you should call `f.close()` to close the file and immediately free up any system resources used by it.

> **Warning**
>
> Calling `f.write()` without using the `with` keyword or calling `f.close()` **might** result in the arguments of `f.write()` not being completely written to the disk, even if the program exits successfully.

After a file object is closed, either by a [`with`](<https://docs.python.org/3/reference/compound_stmts.html#with>) statement or by calling `f.close()`, attempts to use the file object will automatically fail.

```pycon
>>> f.close()
>>> f.read()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: I/O operation on closed file.
```

### 7.2.1. Methods of file objects

The rest of the examples in this section will assume that a file object called `f` has already been created.

To read a file’s contents, call `f.read(size)`, which reads some quantity of data and returns it as a string (in text mode) or bytes object (in binary mode). *size* is an optional numeric argument.  When *size* is omitted or negative, the entire contents of the file will be read and returned; it’s your problem if the file is twice as large as your machine’s memory. Otherwise, at most *size* characters (in text mode) or *size* bytes (in binary mode) are read and returned. If the end of the file has been reached, `f.read()` will return an empty string (`''`).

```pycon
>>> f.read()
'This is the entire file.\n'
>>> f.read()
''
```

`f.readline()` reads a single line from the file; a newline character (`\n`) is left at the end of the string, and is only omitted on the last line of the file if the file doesn’t end in a newline.  This makes the return value unambiguous; if `f.readline()` returns an empty string, the end of the file has been reached, while a blank line is represented by `'\n'`, a string containing only a single newline.

```pycon
>>> f.readline()
'This is the first line of the file.\n'
>>> f.readline()
'Second line of the file\n'
>>> f.readline()
''
```

For reading lines from a file, you can loop over the file object. This is memory efficient, fast, and leads to simple code:

```pycon
>>> for line in f:
...     print(line, end='')
...
This is the first line of the file.
Second line of the file
```

If you want to read all the lines of a file in a list you can also use `list(f)` or `f.readlines()`.

`f.write(string)` writes the contents of *string* to the file, returning the number of characters written.

```pycon
>>> f.write('This is a test\n')
15
```

Other types of objects need to be converted – either to a string (in text mode) or a bytes object (in binary mode) – before writing them:

```pycon
>>> value = ('the answer', 42)
>>> s = str(value)  # convert the tuple to string
>>> f.write(s)
18
```

`f.tell()` returns an integer giving the file object’s current position in the file represented as number of bytes from the beginning of the file when in binary mode and an opaque number when in text mode.

To change the file object’s position, use `f.seek(offset, whence)`.  The position is computed from adding *offset* to a reference point; the reference point is selected by the *whence* argument.  A *whence* value of 0 measures from the beginning of the file, 1 uses the current file position, and 2 uses the end of the file as the reference point.  *whence* can be omitted and defaults to 0, using the beginning of the file as the reference point.

```pycon
>>> f = open('workfile', 'rb+')
>>> f.write(b'0123456789abcdef')
16
>>> f.seek(5)      # Go to the 6th byte in the file
5
>>> f.read(1)
b'5'
>>> f.seek(-3, 2)  # Go to the 3rd byte before the end
13
>>> f.read(1)
b'd'
```

In text files (those opened without a `b` in the mode string), only seeks relative to the beginning of the file are allowed (the exception being seeking to the very file end with `seek(0, 2)`) and the only valid *offset* values are those returned from the `f.tell()`, or zero. Any other *offset* value produces undefined behaviour.

File objects have some additional methods, such as [`isatty()`](<https://docs.python.org/3/library/io.html#io.IOBase.isatty>) and [`truncate()`](<https://docs.python.org/3/library/io.html#io.IOBase.truncate>) which are less frequently used; consult the Library Reference for a complete guide to file objects.

### 7.2.2. Saving structured data with [`json`](<https://docs.python.org/3/library/json.html#module-json>)

Strings can easily be written to and read from a file.  Numbers take a bit more effort, since the [`read()`](<https://docs.python.org/3/library/io.html#io.TextIOBase.read>) method only returns strings, which will have to be passed to a function like [`int()`](<https://docs.python.org/3/builtins/functions.html#int>), which takes a string like `'123'` and returns its numeric value 123.  When you want to save more complex data types like nested lists and dictionaries, parsing and serializing by hand becomes complicated.

Rather than having users constantly writing and debugging code to save complicated data types to files, Python allows you to use the popular data interchange format called [JSON (JavaScript Object Notation)](<https://json.org>).  The standard module called [`json`](<https://docs.python.org/3/library/json.html#module-json>) can take Python data hierarchies, and convert them to string representations; this process is called *serializing*.  Reconstructing the data from the string representation is called *deserializing*.  Between serializing and deserializing, the string representing the object may have been stored in a file or data, or sent over a network connection to some distant machine.

> **Note**
>
> The JSON format is commonly used by modern applications to allow for data exchange.  Many programmers are already familiar with it, which makes it a good choice for interoperability.

If you have an object `x`, you can view its JSON string representation with a simple line of code:

```pycon
>>> import json
>>> x = [1, 'simple', 'list']
>>> json.dumps(x)
'[1, "simple", "list"]'
```

Another variant of the [`dumps()`](<https://docs.python.org/3/library/json.html#json.dumps>) function, called [`dump()`](<https://docs.python.org/3/library/json.html#json.dump>), simply serializes the object to a [text file](<https://docs.python.org/3/glossary.html#term-text-file>).  So if `f` is a [text file](<https://docs.python.org/3/glossary.html#term-text-file>) object opened for writing, we can do this:

```python
json.dump(x, f)
```

To decode the object again, if `f` is a [binary file](<https://docs.python.org/3/glossary.html#term-binary-file>) or [text file](<https://docs.python.org/3/glossary.html#term-text-file>) object which has been opened for reading:

```python
x = json.load(f)
```

> **Note**
>
> JSON files must be encoded in UTF-8, the default encoding for [text files](<https://docs.python.org/3/glossary.html#term-text-file>).

This simple serialization technique can handle lists and dictionaries, but serializing arbitrary class instances in JSON requires a bit of extra effort. The reference for the [`json`](<https://docs.python.org/3/library/json.html#module-json>) module contains an explanation of this.

> **See also**
>
> [`pickle`](<https://docs.python.org/3/library/pickle.html#module-pickle>) - the pickle module
>
> Contrary to JSON, *pickle* is a protocol which allows the serialization of arbitrarily complex Python objects.  As such, it is specific to Python and cannot be used to communicate with applications written in other languages.  It is also insecure by default: deserializing pickle data coming from an untrusted source can execute arbitrary code, if the data was crafted by a skilled attacker.
