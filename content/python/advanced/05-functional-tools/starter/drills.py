# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import operator
from functools import cached_property, partial, reduce, singledispatch


# Drill 1: Return a `functools.partial` of `pow` with the exponent fixed at `exp`. Example: `make_power(3)(2)` returns `8`.
# Uses: `partial`
def make_power(exp):
    pass


# Drill 2: Return all the numbers in `numbers` multiplied together, with `reduce`, and 1 when it is empty. Example: `product([2, 3, 4])` returns `24`.
# Uses: `reduce` with a start value
def product(numbers):
    pass


# Drill 3: Return the tuples in `pairs` sorted by their second item, using `operator.itemgetter`. Example: `by_second([("a", 3), ("b", 1)])` returns `[("b", 1), ("a", 3)]`.
# Uses: `operator.itemgetter`
def by_second(pairs):
    pass


# Drill 4: Write a `singledispatch` function `kind` that returns `"text"` for a `str`, `"number"` for an `int` and `"other"` for anything else. Example: `kind(5)` returns `"number"`.
# Uses: `@singledispatch`, `@kind.register`
def kind(value):
    pass


# Drill 5: Define `Document(text)` with a `cached_property` `words`, the text split on spaces, worked out only once. Count each computation in `self.computed`. Example: reading `doc.words` twice leaves `doc.computed` at 1.
# Uses: `@cached_property`
class Document:
    def __init__(self, text):
        self.text = text
        self.computed = 0
