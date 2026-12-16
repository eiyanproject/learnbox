# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import operator
from functools import cached_property, partial, reduce, singledispatch


# Drill 1: Return a `functools.partial` of `pow` with the exponent fixed at `exp`. Example: `make_power(3)(2)` returns `8`.
# Uses: `partial`
def make_power(exp):
    # pow(base, exp): the keyword fixes the second argument.
    return partial(pow, exp=exp)


# Drill 2: Return all the numbers in `numbers` multiplied together, with `reduce`, and 1 when it is empty. Example: `product([2, 3, 4])` returns `24`.
# Uses: `reduce` with a start value
def product(numbers):
    # The 1 is where the fold starts, and the answer for no numbers.
    return reduce(operator.mul, numbers, 1)


# Drill 3: Return the tuples in `pairs` sorted by their second item, using `operator.itemgetter`. Example: `by_second([("a", 3), ("b", 1)])` returns `[("b", 1), ("a", 3)]`.
# Uses: `operator.itemgetter`
def by_second(pairs):
    return sorted(pairs, key=operator.itemgetter(1))


# Drill 4: Write a `singledispatch` function `kind` that returns `"text"` for a `str`, `"number"` for an `int` and `"other"` for anything else. Example: `kind(5)` returns `"number"`.
# Uses: `@singledispatch`, `@kind.register`
@singledispatch
def kind(value):
    return "other"


@kind.register
def _(value: str):
    return "text"


@kind.register
def _(value: int):
    return "number"


# Drill 5: Define `Document(text)` with a `cached_property` `words`, the text split on spaces, worked out only once. Count each computation in `self.computed`. Example: reading `doc.words` twice leaves `doc.computed` at 1.
# Uses: `@cached_property`
class Document:
    def __init__(self, text):
        self.text = text
        self.computed = 0

    @cached_property
    def words(self):
        # Runs on the first read; the result is then stored on the object.
        self.computed += 1
        return self.text.split()
