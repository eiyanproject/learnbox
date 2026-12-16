# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return the length of the long side of a right-angled triangle with sides `a` and `b`, using the `math` module. Example: `hypotenuse(3, 4)` returns `5.0`.
# Uses: `import math`, `math.sqrt` or `math.hypot`
import math


def hypotenuse(a, b):
    return math.sqrt(a * a + b * b)


# Drill 2: Return the `__name__` of the module object `module`. Example: `module_name(math)` returns `"math"`.
# Uses: a module's `__name__`
def module_name(module):
    # A running file's __name__ is "__main__"; an imported one's is its name.
    return module.__name__
