# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import functools


# Drill 1: Write a decorator that makes a function return twice its usual result. Example: a decorated `lambda: 4` returns `8`.
# Uses: a wrapper function
def double_result(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs) * 2
    return wrapper


# Drill 2: Write a decorator that returns minus the function's result, and keeps the function's own `__name__`. Example: a decorated `five()` returns `-5` and is still named `"five"`.
# Uses: `functools.wraps`
def negate(func):
    @functools.wraps(func)  # copies __name__ and __doc__ onto wrapper
    def wrapper(*args, **kwargs):
        return -func(*args, **kwargs)
    return wrapper


# Drill 3: Write a decorator that stores the function's latest result on the wrapper as `.last`, which starts as `None`. Example: after `sq(3)`, `sq.last` is `9`.
# Uses: an attribute on the wrapper
def remember_last(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.last = func(*args, **kwargs)
        return wrapper.last
    wrapper.last = None
    return wrapper


# Drill 4: Write a decorator with an argument: `@add_suffix(text)` adds `text` to the end of the function's string result. Example: with `@add_suffix("!")`, a function returning `"hi"` returns `"hi!"`.
# Uses: three levels: arguments, decorator, wrapper
def add_suffix(text):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs) + text
        return wrapper
    return decorator
