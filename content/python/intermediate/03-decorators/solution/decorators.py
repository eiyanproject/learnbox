import functools


def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1  # an attribute, so no nonlocal is needed
        return func(*args, **kwargs)

    wrapper.calls = 0  # runs once, when the decorator is applied
    return wrapper


def retry(times):
    # Three levels: retry takes the argument, decorator takes the function,
    # wrapper takes each call's arguments.
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)  # success ends the loop at once
                except Exception as e:
                    last = e  # keep it, and try again
            raise last  # every call failed: pass the last error on

        return wrapper

    return decorator


def memoize(func):
    cache = {}  # one cache per decorated function, kept alive by the closure

    @functools.wraps(func)
    def wrapper(*args):
        # args is a tuple, so it can be a dict key.
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    return wrapper


def uppercase_result(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()

    return wrapper
