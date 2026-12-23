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
