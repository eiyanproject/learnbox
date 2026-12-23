---
title: "3. An Informal Introduction to Python"
summary: "Using Python as a Calculator; First Steps Towards Programming"
order: 3
files: ["try.py"]
run: "python -i try.py"
source: "[3. An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **interpreter** | the program that reads Python code and runs it |
| **prompt** | the sign, `>>>` or `...`, that shows Python is waiting for you to type |
| **primary prompt** | the `>>>` Python shows when it is ready for a new command |
| **secondary prompt** | the `...` Python shows when a command needs more lines |
| **interactive mode** | Python runs each line as you type it and shows the result at once |
| **comment** | text after `#`, written for people; Python ignores it |
| **hash character** | the `#` sign |
| **physical line** | one line as you see it in the file |
| **whitespace** | spaces, tabs and line ends |
| **string literal**, **literal** | a value written directly in the code; a string literal is text between quotes |
| **expression** | code that produces a value, such as `2 + 3` |
| **operator** | a sign that does something with values, such as `+` or `<` |
| **operand** | a value an operator works on: in `2 + 3`, both `2` and `3` |
| **mixed type operands** | values of different kinds on the two sides of an operator, such as `4 * 3.75` |
| **syntax** | the rules for how code must be written |
| **parentheses** | round brackets: `(` and `)` |
| **integer** | a whole number, such as `20` |
| **fractional part** | the digits after the decimal point |
| **floating point**, **floating-point** | the way computers store numbers with a decimal point |
| **floor division** | division that rounds down to a whole number: `17 // 3` is `5` |
| **remainder** | what is left over after dividing: `17 % 3` is `2` |
| **variable** | a name that refers to a value |
| **assign**, **assignment** | give a name a value with `=` |
| **masking** | hiding: your own name is found first, so the original can no longer be reached |
| **read-only** | meant to be looked at, not changed |
| **built-in** | always available in Python, with nothing to import |
| **complex number** | a number with two parts, real and imaginary, used in mathematics and engineering |
| **imaginary part** | the part of a complex number marked with `j`; `1j * 1j` is `-1` |
| **string** | a piece of text, written between quotes |
| **escape**, **escaped** | put a backslash before a character to change how Python reads it: `\'` is a quote mark that does not end the text |
| **special character** | a character written with a backslash, such as `\n` for a new line |
| **raw string** | a string with `r` before the first quote, in which a backslash is an ordinary character |
| **triple-quotes** | three quote marks in a row, around a text that runs over several lines |
| **end-of-line character**, **newline** | the invisible character that ends a line, written `\n` |
| **concatenate**, **concatenated**, **concatenation** | join end to end: `'Py' + 'thon'` gives `'Python'` |
| **index**, **indices** | the position number of an item, counted from 0 |
| **indexed**, **indexing**, **subscripted** | picking out one item by its position: `word[0]` |
| **slicing**, **slice**, **sliced** | taking a part by its start and end positions: `word[0:2]` is the first two characters |
| **substring** | a part of a string |
| **within bounds** | inside the range of positions that exist |
| **immutable** | cannot be changed after it is made; you make a new one instead |
| **mutable** | can be changed in place, as a list can |
| **sequence** | values kept in order, which you can pick out by position: strings, lists and tuples |
| **sequence type** | a kind of value that keeps items in order, such as text or a list |
| **method** | a function that belongs to a value, called with a dot: `squares.append(4)` |
| **f-string** | text with `f` before the first quote; code inside `{}` is replaced by its value |
| **compound** | made of several parts |
| **list** | values in order between square brackets: `[1, 4, 9]` |
| **refer**, **refers** | point to: a variable does not hold a copy of a value, it points to it |
| **shallow copy** | a new list with the same items in it; an inner list is shared, not copied |
| **nest** | put one inside another, such as a list inside a list |
| **Fibonacci series** | numbers in which each one is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8 |
| **sub-sequence** | a part of a sequence |
| **multiple assignment** | giving several names values in one line: `a, b = 0, 1` |
| **evaluated** | worked out to a value |
| **loop** | code that runs again and again |
| **condition** | something that is either true or false, such as `a < 10` |
| **comparison** | a check of two values against each other, such as `a < 10` |
| **body** | the indented lines that belong to a loop, an `if` or a function |
| **indented**, **indentation** | moved right by spaces at the start of the line, to show what belongs together |
| **auto-indent** | the editor adds those spaces for you |
| **compound statement** | a statement with other statements inside it, such as `while` or `if` |
| **parser** | the part of Python that reads your code and works out its structure |
| **basic block** | a group of lines with the same indentation |
| **argument** | a value you hand to a function inside its brackets |
| **keyword argument** | an argument given by name, such as `end=','` |
| **precedence** | which operator goes first: in `2 + 3 * 4`, the `*` does |

### Names and signs

| Name | What it means |
|---|---|
| `>>>` | the primary prompt: type a new command here |
| `#` | starts a comment |
| `int` | the type of whole numbers |
| `float` | the type of numbers with a decimal point |
| `str` | the type of text |
| `/` | divides, and always gives a number with a decimal point: `8 / 5` is `1.6` |
| `//` | divides and rounds down to a whole number |
| `%` | gives the remainder of a division |
| `**` | to the power of: `5 ** 2` is `25` |
| `=` | gives a name a value; it does not compare |
| `==` | checks whether two values are equal |
| `!=` | checks whether two values are different |
| `_` | in interactive mode, the last result Python showed |
| `Decimal` | a number type that stores decimal numbers such as 0.1 exactly |
| `Fraction` | a number type that stores fractions such as 1/3 exactly |
| `j`, `J` | marks the imaginary part of a complex number |
| `\` | the backslash: it changes how the next character is read, and at the end of a line it joins that line to the next |
| `r` | before a quote mark, starts a raw string |
| `print()` | writes values to the screen |
| `len()` | the number of characters in a text, or of items in a list |
| `str.format()` | an older way to fill values into the `{}` places in a text |
| `s[:i]`, `s[:i] + s[i:]` | `s[:i]` is the start of `s` up to position `i`, and `s[i:]` is the rest |
| `list.append()` | adds one item to the end of a list |
| `while` | repeats its body as long as a condition is true |

---

In the following examples, input and output are distinguished by the presence or absence of prompts ([\>\>\>](<https://docs.python.org/3/glossary.html#term-0>) and […](<https://docs.python.org/3/glossary.html#term-...>)): to repeat the example, you must type everything after the prompt, when the prompt appears; lines that do not begin with a prompt are output from the interpreter. Note that a secondary prompt on a line by itself in an example means you must type a blank line; this is used to end a multi-line command.

You can use the “Copy” button (it appears in the upper-right corner when hovering over or tapping a code example), which strips prompts and omits output, to copy and paste the input lines into your interpreter.

Many of the examples in this manual, even those entered at the interactive prompt, include comments.  Comments in Python start with the hash character, `#`, and extend to the end of the physical line.  A comment may appear at the start of a line or following whitespace or code, but not within a string literal.  A hash character within a string literal is just a hash character. Since comments are to clarify code and are not interpreted by Python, they may be omitted when typing in examples.

Some examples:

```python
# this is the first comment
spam = 1  # and this is the second comment
          # ... and now a third!
text = "# This is not a comment because it's inside quotes."
```

## 3.1. Using Python as a Calculator

Let’s try some simple Python commands.  Start the interpreter and wait for the primary prompt, `>>>`.  (It shouldn’t take long.)

### 3.1.1. Numbers

The interpreter acts as a simple calculator: you can type an expression into it and it will write the value.  Expression syntax is straightforward: the operators `+`, `-`, `*` and `/` can be used to perform arithmetic; parentheses (`()`) can be used for grouping. For example:

```pycon
>>> 2 + 2
4
>>> 50 - 5*6
20
>>> (50 - 5*6) / 4
5.0
>>> 8 / 5  # division always returns a floating-point number
1.6
```

The integer numbers (e.g. `2`, `4`, `20`) have type [`int`](<https://docs.python.org/3/builtins/functions.html#int>), the ones with a fractional part (e.g. `5.0`, `1.6`) have type [`float`](<https://docs.python.org/3/builtins/functions.html#float>).  We will see more about numeric types later in the tutorial.

Division (`/`) always returns a float.  To do [floor division](<https://docs.python.org/3/glossary.html#term-floor-division>) and get an integer result you can use the `//` operator; to calculate the remainder you can use `%`:

```pycon
>>> 17 / 3  # classic division returns a float
5.666666666666667
>>>
>>> 17 // 3  # floor division discards the fractional part
5
>>> 17 % 3  # the % operator returns the remainder of the division
2
>>> 5 * 3 + 2  # floored quotient * divisor + remainder
17
```

With Python, it is possible to use the `**` operator to calculate powers  \[1\]:

```pycon
>>> 5 ** 2  # 5 squared
25
>>> 2 ** 7  # 2 to the power of 7
128
```

The equal sign (`=`) is used to assign a value to a variable. Afterwards, no result is displayed before the next interactive prompt:

```pycon
>>> width = 20
>>> height = 5 * 9
>>> width * height
900
```

If a variable is not “defined” (assigned a value), trying to use it will give you an error:

```pycon
>>> n  # try to access an undefined variable
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'n' is not defined
```

There is full support for floating point; operators with mixed type operands convert the integer operand to floating point:

```pycon
>>> 4 * 3.75 - 1
14.0
```

In interactive mode, the last printed expression is assigned to the variable `_`.  This means that when you are using Python as a desk calculator, it is somewhat easier to continue calculations, for example:

```pycon
>>> tax = 12.5 / 100
>>> price = 100.50
>>> price * tax
12.5625
>>> price + _
113.0625
>>> round(_, 2)
113.06
```

This variable should be treated as read-only by the user.  Don’t explicitly assign a value to it — you would create an independent local variable with the same name masking the built-in variable with its magic behavior.

In addition to [`int`](<https://docs.python.org/3/builtins/functions.html#int>) and [`float`](<https://docs.python.org/3/builtins/functions.html#float>), Python supports other types of numbers, such as [`Decimal`](<https://docs.python.org/3/library/decimal.html#decimal.Decimal>) and [`Fraction`](<https://docs.python.org/3/library/fractions.html#fractions.Fraction>). Python also has built-in support for [complex numbers](<https://docs.python.org/3/builtins/stdtypes.html#typesnumeric>), and uses the `j` or `J` suffix to indicate the imaginary part (e.g. `3+5j`).

### 3.1.2. Text

Python can manipulate text (represented by type [`str`](<https://docs.python.org/3/builtins/stdtypes.html#str>), so-called “strings”) as well as numbers.  This includes characters “`!`”, words “`rabbit`”, names “`Paris`”, sentences “`Got your back.`”, etc. “`Yay! :)`”. They can be enclosed in single quotes (`'...'`) or double quotes (`"..."`) with the same result  \[2\].

```pycon
>>> 'spam eggs'  # single quotes
'spam eggs'
>>> "Paris rabbit got your back :)! Yay!"  # double quotes
'Paris rabbit got your back :)! Yay!'
>>> '1975'  # digits and numerals enclosed in quotes are also strings
'1975'
```

To quote a quote, we need to “escape” it, by preceding it with `\`. Alternatively, we can use the other type of quotation marks:

```pycon
>>> 'doesn\'t'  # use \' to escape the single quote...
"doesn't"
>>> "doesn't"  # ...or use double quotes instead
"doesn't"
>>> '"Yes," they said.'
'"Yes," they said.'
>>> "\"Yes,\" they said."
'"Yes," they said.'
>>> '"Isn\'t," they said.'
'"Isn\'t," they said.'
```

In the Python shell, the string definition and output string can look different.  The [`print()`](<https://docs.python.org/3/builtins/functions.html#print>) function produces a more readable output, by omitting the enclosing quotes and by printing escaped and special characters:

```pycon
>>> s = 'First line.\nSecond line.'  # \n means newline
>>> s  # without print(), special characters are included in the string
'First line.\nSecond line.'
>>> print(s)  # with print(), special characters are interpreted, so \n produces new line
First line.
Second line.
```

If you don’t want characters prefaced by `\` to be interpreted as special characters, you can use *raw strings* by adding an `r` before the first quote:

```pycon
>>> print('C:\this\name')  # here \t means tab, \n means newline
C:      his
ame
>>> print(r'C:\this\name')  # note the r before the quote
C:\this\name
```

There is one subtle aspect to raw strings: a raw string may not end in an odd number of `\` characters; see [the FAQ entry](<https://docs.python.org/3/faq/programming.html#faq-programming-raw-string-backslash>) for more information and workarounds.

String literals can span multiple lines.  One way is using triple-quotes: `"""..."""` or `'''...'''`.  End-of-line characters are automatically included in the string, but it’s possible to prevent this by adding a `\` at the end of the line.  In the following example, the initial newline is not included:

```pycon
>>> print("""\
... Usage: thingy [OPTIONS]
...      -h                        Display this usage message
...      -H hostname               Hostname to connect to
... """)
Usage: thingy [OPTIONS]
     -h                        Display this usage message
     -H hostname               Hostname to connect to

>>>
```

Strings can be concatenated (glued together) with the `+` operator, and repeated with `*`:

```pycon
>>> # 3 times 'un', followed by 'ium'
>>> 3 * 'un' + 'ium'
'unununium'
```

Two or more *string literals* (i.e. the ones enclosed between quotes) next to each other are automatically concatenated.

```pycon
>>> 'Py' 'thon'
'Python'
```

This feature is particularly useful when you want to break long strings:

```pycon
>>> text = ('Put several strings within parentheses '
...         'to have them joined together.')
>>> text
'Put several strings within parentheses to have them joined together.'
```

This only works with two literals though, not with variables or expressions:

```pycon
>>> prefix = 'Py'
>>> prefix 'thon'  # can't concatenate a variable and a string literal
  File "<stdin>", line 1
    prefix 'thon'
           ^^^^^^
SyntaxError: invalid syntax
>>> ('un' * 3) 'ium'
  File "<stdin>", line 1
    ('un' * 3) 'ium'
               ^^^^^
SyntaxError: invalid syntax
```

If you want to concatenate variables or a variable and a literal, use `+`:

```pycon
>>> prefix + 'thon'
'Python'
```

Strings can be *indexed* (subscripted), with the first character having index 0. There is no separate character type; a character is simply a string of size one:

```pycon
>>> word = 'Python'
>>> word[0]  # character in position 0
'P'
>>> word[5]  # character in position 5
'n'
```

Indices may also be negative numbers, to start counting from the right:

```pycon
>>> word[-1]  # last character
'n'
>>> word[-2]  # second-last character
'o'
>>> word[-6]
'P'
```

Note that since -0 is the same as 0, negative indices start from -1.

In addition to indexing, *slicing* is also supported.  While indexing is used to obtain individual characters, *slicing* allows you to obtain a substring:

```pycon
>>> word[0:2]  # characters from position 0 (included) to 2 (excluded)
'Py'
>>> word[2:5]  # characters from position 2 (included) to 5 (excluded)
'tho'
```

Slice indices have useful defaults; an omitted first index defaults to zero, an omitted second index defaults to the size of the string being sliced.

```pycon
>>> word[:2]   # character from the beginning to position 2 (excluded)
'Py'
>>> word[4:]   # characters from position 4 (included) to the end
'on'
>>> word[-2:]  # characters from the second-last (included) to the end
'on'
```

Note how the start is always included, and the end always excluded.  This makes sure that `s[:i] + s[i:]` is always equal to `s`:

```pycon
>>> word[:2] + word[2:]
'Python'
>>> word[:4] + word[4:]
'Python'
```

One way to remember how slices work is to think of the indices as pointing *between* characters, with the left edge of the first character numbered 0. Then the right edge of the last character of a string of *n* characters has index *n*, for example:

```python
 +---+---+---+---+---+---+
 | P | y | t | h | o | n |
 +---+---+---+---+---+---+
 0   1   2   3   4   5   6
-6  -5  -4  -3  -2  -1
```

The first row of numbers gives the position of the indices 0…6 in the string; the second row gives the corresponding negative indices. The slice from *i* to *j* consists of all characters between the edges labeled *i* and *j*, respectively.

For non-negative indices, the length of a slice is the difference of the indices, if both are within bounds.  For example, the length of `word[1:3]` is 2.

Attempting to use an index that is too large will result in an error:

```pycon
>>> word[42]  # the word only has 6 characters
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: string index out of range
```

However, out of range slice indexes are handled gracefully when used for slicing:

```pycon
>>> word[4:42]
'on'
>>> word[42:]
''
```

Python strings cannot be changed — they are [immutable](<https://docs.python.org/3/glossary.html#term-immutable>). Therefore, assigning to an indexed position in the string results in an error:

```pycon
>>> word[0] = 'J'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'str' object does not support item assignment
>>> word[2:] = 'py'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'str' object does not support item assignment
```

If you need a different string, you should create a new one:

```pycon
>>> 'J' + word[1:]
'Jython'
>>> word[:2] + 'py'
'Pypy'
```

The built-in function [`len()`](<https://docs.python.org/3/builtins/functions.html#len>) returns the length of a string:

```pycon
>>> s = 'supercalifragilisticexpialidocious'
>>> len(s)
34
```

> **See also**
>
> - [Text Sequence Type — str](<https://docs.python.org/3/builtins/stdtypes.html#textseq>)
>
>   Strings are examples of *sequence types*, and support the common operations supported by such types.
>
> - [String Methods](<https://docs.python.org/3/builtins/stdtypes.html#string-methods>)
>
>   Strings support a large number of methods for basic transformations and searching.
>
> - [f-strings](<https://docs.python.org/3/reference/lexical_analysis.html#f-strings>)
>
>   String literals that have embedded expressions.
>
> - [Format string syntax](<https://docs.python.org/3/library/string.html#formatstrings>)
>
>   Information about string formatting with [`str.format()`](<https://docs.python.org/3/builtins/stdtypes.html#str.format>).
>
> - [printf-style String Formatting](<https://docs.python.org/3/builtins/stdtypes.html#old-string-formatting>)
>
>   The old formatting operations invoked when strings are the left operand of the `%` operator are described in more detail here.

### 3.1.3. Lists

Python knows a number of *compound* data types, used to group together other values.  The most versatile is the *list*, which can be written as a list of comma-separated values (items) between square brackets.  Lists might contain items of different types, but usually the items all have the same type.

```pycon
>>> squares = [1, 4, 9, 16, 25]
>>> squares
[1, 4, 9, 16, 25]
```

Like strings (and all other built-in [sequence](<https://docs.python.org/3/glossary.html#term-sequence>) types), lists can be indexed and sliced:

```pycon
>>> squares[0]  # indexing returns the item
1
>>> squares[-1]
25
>>> squares[-3:]  # slicing returns a new list
[9, 16, 25]
```

Lists also support operations like concatenation:

```pycon
>>> squares + [36, 49, 64, 81, 100]
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

Unlike strings, which are [immutable](<https://docs.python.org/3/glossary.html#term-immutable>), lists are a [mutable](<https://docs.python.org/3/glossary.html#term-mutable>) type, i.e. it is possible to change their content:

```pycon
>>> cubes = [1, 8, 27, 65, 125]  # something's wrong here
>>> 4 ** 3  # the cube of 4 is 64, not 65!
64
>>> cubes[3] = 64  # replace the wrong value
>>> cubes
[1, 8, 27, 64, 125]
```

You can also add new items at the end of the list, by using the [`list.append()`](<https://docs.python.org/3/builtins/stdtypes.html#list.append>) *method* (we will see more about methods later):

```pycon
>>> cubes.append(216)  # add the cube of 6
>>> cubes.append(7 ** 3)  # and the cube of 7
>>> cubes
[1, 8, 27, 64, 125, 216, 343]
```

Simple assignment in Python never copies data. When you assign a list to a variable, the variable refers to the *existing list*. Any changes you make to the list through one variable will be seen through all other variables that refer to it.:

```pycon
>>> rgb = ["Red", "Green", "Blue"]
>>> rgba = rgb
>>> id(rgb) == id(rgba)  # they reference the same object
True
>>> rgba.append("Alph")
>>> rgb
['Red', 'Green', 'Blue', 'Alph']
```

All slice operations return a new list containing the requested elements.  This means that the following slice returns a [shallow copy](<https://docs.python.org/3/library/copy.html#shallow-vs-deep-copy>) of the list:

```pycon
>>> correct_rgba = rgba[:]
>>> correct_rgba[-1] = "Alpha"
>>> correct_rgba
['Red', 'Green', 'Blue', 'Alpha']
>>> rgba
['Red', 'Green', 'Blue', 'Alph']
```

Assignment to slices is also possible, and this can even change the size of the list or clear it entirely:

```pycon
>>> letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
>>> letters
['a', 'b', 'c', 'd', 'e', 'f', 'g']
>>> # replace some values
>>> letters[2:5] = ['C', 'D', 'E']
>>> letters
['a', 'b', 'C', 'D', 'E', 'f', 'g']
>>> # now remove them
>>> letters[2:5] = []
>>> letters
['a', 'b', 'f', 'g']
>>> # clear the list by replacing all the elements with an empty list
>>> letters[:] = []
>>> letters
[]
```

The built-in function [`len()`](<https://docs.python.org/3/builtins/functions.html#len>) also applies to lists:

```pycon
>>> letters = ['a', 'b', 'c', 'd']
>>> len(letters)
4
```

It is possible to nest lists (create lists containing other lists), for example:

```pycon
>>> a = ['a', 'b', 'c']
>>> n = [1, 2, 3]
>>> x = [a, n]
>>> x
[['a', 'b', 'c'], [1, 2, 3]]
>>> x[0]
['a', 'b', 'c']
>>> x[0][1]
'b'
```

## 3.2. First Steps Towards Programming

Of course, we can use Python for more complicated tasks than adding two and two together.  For instance, we can write an initial sub-sequence of the [Fibonacci series](<https://en.wikipedia.org/wiki/Fibonacci_sequence>) as follows:

```pycon
>>> # Fibonacci series:
>>> # the sum of two elements defines the next
>>> a, b = 0, 1
>>> while a < 10:
...     print(a)
...     a, b = b, a+b
...
0
1
1
2
3
5
8
```

This example introduces several new features.

- The first line contains a *multiple assignment*: the variables `a` and `b` simultaneously get the new values 0 and 1.  On the last line this is used again, demonstrating that the expressions on the right-hand side are all evaluated first before any of the assignments take place.  The right-hand side expressions are evaluated  from the left to the right.

- The [`while`](<https://docs.python.org/3/reference/compound_stmts.html#while>) loop executes as long as the condition (here: `a < 10`) remains true.  In Python, like in C, any non-zero integer value is true; zero is false.  The condition may also be a string or list value, in fact any sequence; anything with a non-zero length is true, empty sequences are false.  The test used in the example is a simple comparison.  The standard comparison operators are written the same as in C: `<` (less than), `>` (greater than), `==` (equal to), `<=` (less than or equal to), `>=` (greater than or equal to) and `!=` (not equal to).

- The *body* of the loop is *indented*: indentation is Python’s way of grouping statements.  At the interactive prompt, you have to type a tab or space(s) for each indented line.  In practice you will prepare more complicated input for Python with a text editor; all decent text editors have an auto-indent facility.  When a compound statement is entered interactively, it must be followed by a blank line to indicate completion (since the parser cannot guess when you have typed the last line).  Note that each line within a basic block must be indented by the same amount.

- The [`print()`](<https://docs.python.org/3/builtins/functions.html#print>) function writes the value of the argument(s) it is given. It differs from just writing the expression you want to write (as we did earlier in the calculator examples) in the way it handles multiple arguments, floating-point quantities, and strings.  Strings are printed without quotes, and a space is inserted between items, so you can format things nicely, like this:

  ```pycon
  >>> i = 256*256
  >>> print('The value of i is', i)
  The value of i is 65536
  ```

  The keyword argument *end* can be used to avoid the newline after the output, or end the output with a different string:

  ```pycon
  >>> a, b = 0, 1
  >>> while a < 1000:
  ...     print(a, end=',')
  ...     a, b = b, a+b
  ...
  0,1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,
  ```

**Footnotes**

\[1\] Since `**` has higher precedence than `-`, `-3**2` will be interpreted as `-(3**2)` and thus result in `-9`.  To avoid this and get `9`, you can use `(-3)**2`.

\[2\] Unlike other languages, special characters such as `\n` have the same meaning with both single (`'...'`) and double (`"..."`) quotes. The only difference between the two is that within single quotes you don’t need to escape `"` (but you have to escape `\'`) and vice versa.
