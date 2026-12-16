# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Define `ShopError`, a subclass of `Exception`, and `OutOfStock`, a subclass of `ShopError` that keeps the item name as `.item`. Example: `OutOfStock("tea").item` is `"tea"`.
# Uses: an exception hierarchy, `super().__init__`
class ShopError(Exception):
    pass


class OutOfStock(ShopError):
    def __init__(self, item):
        super().__init__(f"{item} is out of stock")
        self.item = item


# Drill 2: Return `int(text)`; when that fails, raise `RuntimeError("bad port")` chained to the original `ValueError`. Example: `parse_port("x")` raises `RuntimeError` whose `__cause__` is a `ValueError`.
# Uses: `raise ... from e`
def parse_port(text):
    try:
        return int(text)
    except ValueError as e:
        # from e records the cause, so the traceback shows both.
        raise RuntimeError("bad port") from e


# Drill 3: Return `int(text)`; when that raises `ValueError`, add the note `"field: <field>"` and re-raise the same error. Example: `checked_int("x", "age")` raises `ValueError` with the note `"field: age"`.
# Uses: `add_note`, bare `raise`
def checked_int(text, field):
    try:
        return int(text)
    except ValueError as e:
        e.add_note(f"field: {field}")
        raise  # the same exception, now with the note


# Drill 4: Call every function in `funcs` and return their results. If any raised, raise one `ExceptionGroup("failures", errors)` holding all their exceptions instead. Example: two failing functions give a group of two.
# Uses: `ExceptionGroup`
def run_all(funcs):
    results, errors = [], []
    for f in funcs:
        try:
            results.append(f())
        except Exception as e:
            errors.append(e)  # keep going: report every failure at once
    if errors:
        raise ExceptionGroup("failures", errors)
    return results
