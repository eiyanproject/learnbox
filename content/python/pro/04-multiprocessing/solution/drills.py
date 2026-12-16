# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import pickle


# Drill 1: Return `True` if `obj` can be pickled, and so sent to a worker process, and `False` if not. Example: `is_picklable([1, 2])` returns `True`; a `lambda` gives `False`.
# Uses: `pickle.dumps`, catching its errors
def is_picklable(obj):
    try:
        pickle.dumps(obj)
    except Exception:  # PicklingError, TypeError or AttributeError
        return False
    return True


# Drill 2: Split `items` into `n` lists whose lengths differ by at most one, keeping the order. Example: `split_evenly([1, 2, 3, 4, 5], 2)` returns `[[1, 2, 3], [4, 5]]`.
# Uses: `divmod`, slicing
def split_evenly(items, n):
    size, extra = divmod(len(items), n)
    chunks, start = [], 0
    for i in range(n):
        # The first `extra` chunks take one item more.
        end = start + size + (1 if i < extra else 0)
        chunks.append(items[start:end])
        start = end
    return chunks
