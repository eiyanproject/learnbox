# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return a new class named `name`, made with `type()`, whose class attribute `value` is `value`. Example: `make_class("Box", 3).value` is `3`, and its `__name__` is `"Box"`.
# Uses: `type(name, bases, namespace)`
def make_class(name, value):
    # type with three arguments builds a class, as a class statement does.
    return type(name, (), {"value": value})


# Drill 2: Define a base class `Plugin` whose list `registry` collects the name of every class that subclasses it, at any depth. Example: after `class A(Plugin)` and `class B(A)`, `Plugin.registry` is `["A", "B"]`.
# Uses: `__init_subclass__`
class Plugin:
    registry = []

    def __init_subclass__(cls, **kwargs):
        # Runs for every subclass, including subclasses of subclasses.
        super().__init_subclass__(**kwargs)
        Plugin.registry.append(cls.__name__)


# Drill 3: Write a class decorator that gives the class a method `describe()` returning `"I am a <class name>"`, and returns the class. Example: on `class Cup`, `Cup().describe()` returns `"I am a Cup"`.
# Uses: a class decorator, `setattr`
def add_describe(cls):
    def describe(self):
        return f"I am a {type(self).__name__}"
    cls.describe = describe
    return cls  # a class decorator must hand the class back
