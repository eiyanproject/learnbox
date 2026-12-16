# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Define `ShopError`, a subclass of `Exception`, and `OutOfStock`, a subclass of `ShopError` that keeps the item name as `.item`. Example: `OutOfStock("tea").item` is `"tea"`.
# Uses: an exception hierarchy, `super().__init__`
class ShopError:
    pass


# Drill 2: Return `int(text)`; when that fails, raise `RuntimeError("bad port")` chained to the original `ValueError`. Example: `parse_port("x")` raises `RuntimeError` whose `__cause__` is a `ValueError`.
# Uses: `raise ... from e`
def parse_port(text):
    pass


# Drill 3: Return `int(text)`; when that raises `ValueError`, add the note `"field: <field>"` and re-raise the same error. Example: `checked_int("x", "age")` raises `ValueError` with the note `"field: age"`.
# Uses: `add_note`, bare `raise`
def checked_int(text, field):
    pass


# Drill 4: Call every function in `funcs` and return their results. If any raised, raise one `ExceptionGroup("failures", errors)` holding all their exceptions instead. Example: two failing functions give a group of two.
# Uses: `ExceptionGroup`
def run_all(funcs):
    pass
