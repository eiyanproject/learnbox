# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Define a class `Counter` whose objects start with `count` at 0, and whose `add()` method adds 1 to it. Example: after `c = Counter()` and `c.add()` twice, `c.count` is `2`.
# Uses: `__init__`, `self`, a method
class Counter:
    pass


# Drill 2: Define a class `Wallet` that takes a starting `amount`, and a method `spend(n)` that takes `n` away from that wallet only. Example: `Wallet(10)` after `spend(3)` has `amount` 7.
# Uses: one object's own data
class Wallet:
    pass


# Drill 3: Define a class `Money` holding `yen`, whose `repr` is `"Money(<yen>)"` and whose objects are equal when they hold the same amount. Example: `repr(Money(5))` is `"Money(5)"` and `Money(5) == Money(5)` is `True`.
# Uses: `__repr__`, `__eq__`
class Money:
    def __init__(self, yen):
        self.yen = yen
