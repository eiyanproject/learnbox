# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Write a coroutine that, once primed with `next()`, answers each `send(text)` with the text in upper case. Example: after `g = shouter()` and `next(g)`, `g.send("hi")` returns `"HI"`.
# Uses: `x = yield y`, `send`
def shouter():
    pass


# Drill 2: Write a generator that yields 1, 2, 3 and appends `"closed"` to the list `log` when it ends, also when it is closed early. Example: `close()` after the first value leaves `log` as `["closed"]`.
# Uses: `try`/`finally` around `yield`, `close`
def numbers_with_cleanup(log):
    pass


# Drill 3: Write a generator that yields every item of `items` and then returns how many there were. Example: for `"ab"`, it yields `"a"` and `"b"`, then the `StopIteration` that ends it carries `2` as `.value`.
# Uses: `return` in a generator
def each_and_count(items):
    pass


# Drill 4: Write a generator that yields every item of each iterable passed, in order, using `yield from`. Example: `list(chain_all([1, 2], "ab"))` returns `[1, 2, "a", "b"]`.
# Uses: `yield from`
def chain_all(*iterables):
    pass
