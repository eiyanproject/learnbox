### Terms

| Term | Meaning |
|---|---|
| **floating-point number**, **floating-point**, **floating point** | a number with a decimal point, as computers store it: a fixed count of digits, and where the point goes |
| **float** | Python's type for these numbers, such as `0.1` |
| **hardware** | the machine itself, here the processor that does the calculating |
| **base 2** | writing numbers with only the digits 0 and 1 |
| **base 10** | writing numbers with the digits 0 to 9, as people do |
| **binary fraction** | a fraction made of halves, quarters, eighths and so on |
| **decimal fraction** | a fraction made of tenths, hundredths and so on |
| **binary** | in base 2, with only 0 and 1 |
| **decimal** | in base 10, with the digits 0 to 9 |
| **notation** | a way of writing |
| **represented**, **representable** | written down or stored in a given form |
| **approximated**, **approximate**, **approximation** | a value that is close but not exact |
| **infinitely repeating fraction** | digits that go on for ever in a pattern, as 1/3 is 0.333... |
| **finite** | having an end |
| **bits** | binary digits; each one is 0 or 1 |
| **most significant bit** | the first bit, which counts for the most |
| **numerator** | the top number of a fraction |
| **denominator** | the bottom number of a fraction |
| **power of two** | 2 multiplied by itself some number of times: 2, 4, 8, 16 |
| **rounded value** | a near value with fewer digits |
| **rounding**, **rounded** | replacing a number by a near one with fewer digits |
| **rounding error** | the small difference that rounding leaves |
| **invariant** | something that always stays true |
| **significant digits** | the digits that count, starting from the first one that is not zero |
| **arithmetic** | calculating: adding, subtracting, multiplying, dividing |
| **string formatting** | choosing how a value looks as text |
| **pathological case**, **pathological cases** | a rare example in which everything goes wrong |
| **format specifier** | the short code that says how a value should look, such as `.2f` |
| **module** | a Python file whose functions and values other files can use |
| **high-precision** | keeping many digits |
| **rational number** | a number that can be written as one whole number divided by another |
| **losslessly** | without losing anything |
| **hexadecimal** | base 16: the digits 0 to 9, then a to f |
| **platform independence** | giving the same result on every kind of computer |
| **C99** | the version of the language C from 1999 |
| **loss-of-precision** | digits getting lost while calculating |
| **extended precision** | extra digits kept while calculating |
| **intermediate** | in between, before the final result |
| **magnitude** | size, whether positive or negative |
| **representation error** | the difference between the number you wrote and the nearest one the computer can store |
| **IEEE 754** | the standard that says how almost all computers store numbers with a decimal point |
| **binary64**, **double precision** | the 64-bit form in that standard, which Python uses; it keeps 53 binary digits |
| **precision** | how many digits are kept |
| **quotient** | the result of a division |
| **remainder** | what is left over after dividing |
| **NumPy**, **SciPy** | two widely used packages for calculating with many numbers |

### Names

| Name | What it means |
|---|---|
| `3602879701896397 / 2 ** 55` | a whole number divided by 2 multiplied by itself 55 times: the closest a float can get to 0.1 |
| `**` | to the power of: `2 ** 3` is `8` |
| `repr()` | turns a value into text as you would write it in code |
| `eval(repr(x)) == x` | turning a float into text and back gives the same float |
| `round()` | rounds to the number of decimals you ask for |
| `math.isclose()` | checks whether two numbers are nearly equal; use it for floats instead of `==` |
| `str()` | turns a value into text for people to read |
| `str.format()` | fills values into the `{}` gaps of a text |
| `decimal` | the module for exact decimal numbers |
| `fractions` | the module for exact fractions such as 1/3 |
| `float.as_integer_ratio()` | gives the float as two whole numbers, top and bottom of a fraction |
| `float.hex()` | writes the float's exact value in base 16 |
| `sum()` | adds up numbers, keeping extra digits on the way |
| `math.fsum()` | adds up numbers even more exactly, rounding only once |
| `>= 2**52` | at least 2 multiplied by itself 52 times |
| `< 2**53` | less than 2 multiplied by itself 53 times |
