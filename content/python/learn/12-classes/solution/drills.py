# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Define a class `Counter` whose objects start with `count` at 0, and whose `add()` method adds 1 to it. Example: after `c = Counter()` and `c.add()` twice, `c.count` is `2`.
# Uses: `__init__`, `self`, a method
class Counter:
    def __init__(self):
        self.count = 0

    def add(self):
        # self is the object add was called on.
        self.count += 1


# Drill 2: Define a class `Wallet` that takes a starting `amount`, and a method `spend(n)` that takes `n` away from that wallet only. Example: `Wallet(10)` after `spend(3)` has `amount` 7.
# Uses: one object's own data
class Wallet:
    def __init__(self, amount):
        self.amount = amount

    def spend(self, n):
        self.amount -= n


# Drill 3: Define a class `Money` holding `yen`, whose `repr` is `"Money(<yen>)"` and whose objects are equal when they hold the same amount. Example: `repr(Money(5))` is `"Money(5)"` and `Money(5) == Money(5)` is `True`.
# Uses: `__repr__`, `__eq__`
class Money:
    def __init__(self, yen):
        self.yen = yen

    def __repr__(self):
        return f"Money({self.yen})"

    def __eq__(self, other):
        # Only another Money can be equal to a Money.
        return isinstance(other, Money) and self.yen == other.yen
