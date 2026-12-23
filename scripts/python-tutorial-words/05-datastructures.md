### Terms

| Term | Meaning |
|---|---|
| **data structure** | a way to organise values, such as a list or a dictionary |
| **data type** | a kind of value, such as whole number, text or list |
| **method** | a function that belongs to a value, called with a dot: `a.sort()` |
| **object** | any value in Python: a number, a text, a list, a function |
| **iterable** | anything you can loop over: it hands out its items one at a time |
| **index** | the position number of an item, counted from 0 |
| **zero-based** | counted from 0, so the first item is number 0 |
| **slice**, **slice notation**, **slicing** | a part of a list, written with a start and an end: `a[2:4]` |
| **subsequence**, **sub-sequence** | a part of a sequence |
| **in place** | changing the list itself instead of making a new one |
| **shallow copy** | a new list with the same items in it; an inner list is shared, not copied |
| **return value** | what a function hands back when it ends |
| **mutable** | can be changed in place, as a list can |
| **immutable** | cannot be changed after it is made |
| **defined ordering relation** | a rule for which of two values comes first |
| **stack** | a pile: the last item put on is the first taken off |
| **last-in, first-out** | the newest item leaves first, as with a pile of plates |
| **queue** | a waiting line: the first item in is the first out |
| **first-in, first-out** | the oldest item leaves first, as with people waiting in line |
| **list comprehension**, **listcomp** | a list built in one line from a loop: `[x**2 for x in range(10)]` |
| **set comprehension**, **dict comprehension** | the same one-line form in curly braces, making a set or a dictionary |
| **concise** | short and clear |
| **sequence** | values kept in order, such as a list, a tuple or a text |
| **condition** | something that is either true or false |
| **side effect** | something a piece of code changes besides giving its result |
| **expression** | code that produces a value, such as `2 + 3` |
| **clause** | one part of a longer piece of code, such as `for x in vec` |
| **evaluated**, **evaluating** | worked out to a value |
| **parenthesized** | put between round brackets |
| **nested** | placed inside another of the same kind |
| **arbitrary** | any you like |
| **matrix** | a table of numbers in rows and columns |
| **transpose** | turn rows into columns and columns into rows |
| **flow statement** | a statement that chooses or repeats, such as `for` or `if` |
| **asterisk** | the star sign, `*` |
| **unpack**, **unpacked** | take a group of values apart into separate ones |
| **concatenation** | joining end to end |
| **exception** | an error that happens while a program runs, which the program can deal with |
| **tuple** | a fixed group of values, written with commas: `(1, 2)` |
| **heterogeneous** | of different kinds |
| **homogeneous** | all of the same kind |
| **attribute** | a value that belongs to an object, reached with a dot |
| **syntax** | the rules for how code must be written |
| **quirk** | an odd detail |
| **tuple packing** | several values with commas between them become one tuple |
| **sequence unpacking** | a group's values go to several names at once: `x, y, z = t` |
| **multiple assignment** | giving several names values in one line: `a, b = 0, 1` |
| **set** | a collection without order in which each value appears once |
| **membership testing**, **membership test** | checking whether a value is in a collection |
| **union** | everything that is in either set |
| **intersection** | only what is in both sets |
| **symmetric difference** | what is in one of the two sets but not in both |
| **difference** | what is in the first set but not in the second |
| **curly braces**, **braces** | the signs `{` and `}` |
| **dictionary**, **dictionaries** | a store that finds a value by its key |
| **associative memories**, **associative arrays** | other languages' names for a dictionary |
| **key: value**, **key:value**, **key-value** | an entry in a dictionary: the name you look up, and what you get |
| **key** | in a dictionary, the name you look a value up by |
| **subscripting** | picking out an item with square brackets: `d['name']` |
| **insertion order** | the order in which the entries were added |
| **constructor** | the call that makes a new object of a type: `dict(...)` |
| **keyword argument** | an argument given by name: `sape=4139` |
| **idiomatic** | the way experienced Python users usually write it |
| **container** | a value that holds other values, such as a list, set or dictionary |
| **operator** | a sign or word that does something with values, such as `<` or `and` |
| **comparison operator** | one that compares two values: `<`, `==`, `in`, `is` |
| **numerical operator** | one that calculates: `+`, `*` |
| **priority**, **priorities** | which operator goes first when several stand together |
| **chained** | written one after another: `a < b == c` checks both parts |
| **Boolean operator** | `and`, `or` and `not`, which combine true and false |
| **Boolean expression** | code whose result is true or false |
| **Boolean** | a value that is either `True` or `False` |
| **negated** | turned round: true becomes false and false becomes true |
| **short-circuit** | stopping as soon as the answer is certain |
| **walrus operator** | the `:=` sign, which gives a name a value in the middle of an expression |
| **lexicographical** | in dictionary order: compare the first items, then the second, and so on |
| **recursively** | using the same rule again on the inner parts |
| **exhausted** | used up: no items are left |
| **Unicode code point** | the number that Unicode, the worldwide list of characters, gives each character |
| **method chaining** | calling one method after another in one line |

### Names and signs

| Name | What it means |
|---|---|
| `list.append(value, /)`, `append()` | adds one item to the end. The `/` means the value cannot be given by name |
| `list.extend(iterable, /)`, `extend()` | adds every item of another list, or of anything you can loop over |
| `list.insert(index, value, /)`, `insert` | puts an item in before the given position |
| `list.remove(value, /)`, `remove` | takes out the first item equal to the value |
| `list.pop(index=-1, /)`, `pop()` | takes an item out and hands it to you; the last one, if you give no position |
| `list.clear()` | empties the list |
| `list.index(value[, start[, stop]])` | finds the position of a value. Square brackets in a heading like this one mean "optional" |
| `list.count(value, /)` | counts how often a value appears |
| `list.sort(*, key=None, reverse=False)`, `sort` | puts the list in order. After the `*`, arguments must be given by name |
| `list.reverse()` | turns the order of the list round |
| `list.copy()` | makes a shallow copy of the list |
| `a[len(a):] = [x]`, `a[len(a):] = iterable` | puts items in the empty place after the last item, which adds them to the end |
| `a[:]` | the whole list, as a new copy |
| `None` | the value that means "nothing here" |
| `collections.deque` | a list-like type that is fast at both ends; say "deck" |
| `zip()` | pairs up items: first with first, second with second |
| `*` | before a list or other iterable, takes its items out one by one |
| `**` | before a dictionary, takes its pairs out one by one |
| `del` | removes an item, a slice or a whole variable |
| `namedtuples` | tuples whose items also have names, so you can write `point.x` |
| `set()` | makes a set; the only way to write an empty one |
| `{}` | an empty dictionary |
| `d[key]` | the value stored under that key |
| `get()` | looks up a key and gives `None`, or a value you choose, when it is missing |
| `dict()` | makes a dictionary |
| `list(d)` | a list of the dictionary's keys |
| `items()` | hands out each key together with its value |
| `enumerate()` | hands out each item together with its position |
| `reversed()` | hands out the items from last to first |
| `sorted()`, `sorted(d)` | makes a new list in order and leaves the original alone |
| `in`, `not in` | check whether a value is, or is not, in a container |
| `is`, `is not` | check whether two names refer to the very same object |
| `and` | true when both sides are true |
| `or` | true when at least one side is true |
| `not` | turns true into false and false into true |
| `=` | gives a name a value; it does not compare |
| `==` | checks whether two values are equal |
| `:=` | gives a name a value in the middle of an expression |

### Errors

| Error | Means |
|---|---|
| `ValueError` | the value has the right kind but cannot be used here, such as removing an item that is not in the list |
| `IndexError` | the position does not exist |
| `KeyError` | the key is not in the dictionary |
| `TypeError` | the value is of the wrong kind for this operation |
