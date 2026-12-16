# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

from abc import ABC, abstractmethod


class Animal:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"{self.name} makes a sound"


class Greeter(ABC):
    @abstractmethod
    def greet(self, name):
        ...


# Drill 1: Define `Cat`, a subclass of `Animal`, taking `name` and `indoor`. Its `describe()` adds `" (indoor)"` to `Animal`'s text when `indoor` is true. Example: `Cat("Tom", True).describe()` returns `"Tom makes a sound (indoor)"`.
# Uses: `super().__init__`, `super().describe()`
class Cat(Animal):
    def __init__(self, name, indoor):
        super().__init__(name)  # let Animal set name
        self.indoor = indoor

    def describe(self):
        text = super().describe()
        return text + " (indoor)" if self.indoor else text


# Drill 2: Define `Temperature(celsius)` with a `celsius` property whose setter raises `ValueError` below -273.15, also when the object is made. Example: `Temperature(20).celsius` is `20`; `Temperature(-300)` raises.
# Uses: `@property`, `@celsius.setter`
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius  # goes through the setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError(f"{value} is below absolute zero")
        self._celsius = value


# Drill 3: Define `Colour(red, green, blue)` with a classmethod `from_hex(text)` that builds one from `"#rrggbb"`. Example: `Colour.from_hex("#ff8000").green` is `128`.
# Uses: `@classmethod`, `cls(...)`, `int(text, 16)`
class Colour:
    def __init__(self, red, green, blue):
        self.red, self.green, self.blue = red, green, blue

    @classmethod
    def from_hex(cls, text):
        # cls, not Colour, so a subclass gets an object of its own type.
        return cls(int(text[1:3], 16), int(text[3:5], 16), int(text[5:7], 16))


# Drill 4: Define `Polite`, a concrete subclass of the abstract `Greeter`, whose `greet(name)` returns `"Good day, <name>."`. Example: `Polite().greet("Ana")` returns `"Good day, Ana."`.
# Uses: implementing an abstract method
class Polite(Greeter):
    def greet(self, name):
        return f"Good day, {name}."
