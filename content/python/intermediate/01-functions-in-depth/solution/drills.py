# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return the average of any number of numbers passed one by one, or `None` when none are passed. Example: `average(2, 4, 9)` returns `5.0`.
# Uses: `*args`
def average(*numbers):
    # numbers is a tuple of whatever was passed.
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


# Drill 2: Return a sorted list of the names of the keyword arguments passed. Example: `option_names(size=3, colour="red")` returns `["colour", "size"]`.
# Uses: `**kwargs`
def option_names(**options):
    # options is a dict; sorted() of a dict sorts its keys.
    return sorted(options)


# Drill 3: Return `"Hello, <name>"`, or `"HELLO, <NAME>!"` when `loud=True` is passed, where `loud` can only be passed by keyword. Example: `greet("Ana", loud=True)` returns `"HELLO, ANA!"`.
# Uses: a keyword-only parameter after `*`
def greet(name, *, loud=False):
    # Everything after the bare * must be passed by name.
    text = f"Hello, {name}"
    if loud:
        return text.upper() + "!"
    return text


# Drill 4: Call `func` with the items of the list `args` as its separate arguments, and return the result. Example: `call_with(max, [3, 9, 4])` returns `9`.
# Uses: `*` in a call
def call_with(func, args):
    # *args spreads the list into separate arguments.
    return func(*args)


# Drill 5: Return the words sorted by their last letter. Example: `by_last_letter(["bob", "ana", "cid"])` returns `["ana", "bob", "cid"]`.
# Uses: `sorted` with a `key` function or `lambda`
def by_last_letter(words):
    return sorted(words, key=lambda w: w[-1])


# Drill 6: Append `item` to `items` and return the list. When no list is passed, start a new empty one on every call. Example: `append_to(1)` then `append_to(2)` both return a one-item list.
# Uses: `None` as the default
def append_to(item, items=None):
    # A [] default would be one list shared by every call.
    if items is None:
        items = []
    items.append(item)
    return items
