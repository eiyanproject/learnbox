# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Define a descriptor `Constant(value)`: reading the attribute it is put on gives `value`. Example: with `class C: x = Constant(5)`, `C().x` is `5`.
# Uses: `__get__`
class Constant:
    def __init__(self, value):
        self.value = value

    def __get__(self, obj, owner):
        # obj is the instance read through, or None when read on the class.
        return self.value


# Drill 2: Define a descriptor `OwnName` that remembers the attribute name it was given and returns that name when read. Example: with `class C: colour = OwnName()`, `C().colour` is `"colour"`.
# Uses: `__set_name__`
class OwnName:
    def __set_name__(self, owner, name):
        # Python calls this once, when the class body is built.
        self.name = name

    def __get__(self, obj, owner):
        return self.name


# Drill 3: Define a descriptor `NotEmpty` that stores a string on each object and raises `ValueError` when set to `""`. Example: with `title = NotEmpty()` on a class, setting `obj.title = ""` raises.
# Uses: `__set_name__`, `__get__`, `__set__`
class NotEmpty:
    def __set_name__(self, owner, name):
        self.private = "_" + name

    def __get__(self, obj, owner):
        if obj is None:
            return self
        return getattr(obj, self.private)

    def __set__(self, obj, value):
        if value == "":
            raise ValueError(f"{self.private[1:]} must not be empty")
        # Stored on the object, so every object keeps its own value.
        setattr(obj, self.private, value)


# Drill 4: Define `Pixel(x, y)` using `__slots__`, so objects hold only `x` and `y` and adding any other attribute fails. Example: `Pixel(1, 2).z = 3` raises `AttributeError`.
# Uses: `__slots__`
class Pixel:
    __slots__ = ("x", "y")  # no __dict__, so no other attributes

    def __init__(self, x, y):
        self.x, self.y = x, y
