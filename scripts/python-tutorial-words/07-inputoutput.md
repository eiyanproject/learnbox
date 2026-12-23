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
