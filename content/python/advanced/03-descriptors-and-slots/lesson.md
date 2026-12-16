---
title: Descriptors and __slots__
summary: The mechanism behind properties and methods, reusable validated fields with __set_name__, and slimmer objects with __slots__.
order: 3
files: [drills.py, fields.py]
run: python -i fields.py
hints:
  - "Put all the storing in `Field`, once. Each subclass only writes `validate(self, value)`, which raises for a bad value and does nothing for a good one."
  - "`__set_name__(self, owner, name)` stores `self.name = name` and a private storage name such as `\"_\" + name`."
  - "`__get__(self, obj, objtype=None)`: `if obj is None: return self` (accessed on the class), else `return getattr(obj, self.storage)`."
  - "`__set__` calls `self.validate(value)` then `setattr(obj, self.storage, value)`. Check `isinstance(value, bool)` first in `Positive` and `NonNegativeInt`, because `True` is an `int`."
  - "`Product` uses `__slots__ = (\"_name\", \"_price\", \"_quantity\")`: the descriptors store into those slots, so no `__dict__` is needed."
---

## What you'll learn

A property checks one attribute of one class. A descriptor writes that
check once and reuses it for every attribute of its kind, in any class. It
is also the machinery behind properties and methods.

After this lesson you can:

- say what happens when an attribute that is a descriptor is read or
  assigned;
- write a descriptor that learns its own name with `__set_name__`;
- build reusable validated fields from one base descriptor;
- use `__slots__` to fix an object's attributes, alongside descriptors.

Builds on: lesson 1, *Inheritance, properties and ABCs*, and lesson 2,
*The data model*.

This lesson covers descriptors and `__slots__`. It does not cover classes
that create classes (Pro lesson 1, *Metaprogramming*) or measuring memory
(Pro lesson 6, *Memory and weak references*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **descriptor** | an object stored as a class attribute that defines `__get__`, `__set__` or `__delete__`; Python calls those instead of handing it over |
| **owner** | the class a descriptor is stored on |
| **instance `__dict__`** | the dictionary of an object's own attributes |
| **bound method** | `obj.method`: a function with `self` already filled in, made by the function's `__get__` |
| **`__set_name__(owner, name)`** | called on each descriptor when the class is created, telling it its attribute name |
| **storage name** | where a descriptor keeps the value on the instance, such as `_price` |
| **validation** | checking a value before storing it |
| **ORM** (object-relational mapper) | a library mapping classes to database tables, defining fields with descriptors |
| **data descriptor** | has `__set__` (or `__delete__`); wins over the instance `__dict__` |
| **non-data descriptor** | only `__get__`; an instance attribute of the same name hides it (functions are these) |
| **shadow** | hide a class attribute with an instance attribute of the same name |
| **`__slots__`** | a class attribute listing the only allowed attributes, replacing `__dict__` with fixed storage |
| **slot** | the storage for one listed name, itself a descriptor on the class |
| **`bool` is an `int`** | `isinstance(True, int)` is `True`, so validators reject `bool` explicitly |

### Python names and functions

| Name | What it does |
|---|---|
| `__get__(self, obj, objtype=None)` | runs on reading `obj.attr`; `obj` is `None` when read on the class |
| `__set__(self, obj, value)` | runs on `obj.attr = value` |
| `__delete__(self, obj)` | runs on `del obj.attr` |
| `getattr(obj, name)`, `setattr(obj, name, value)` | read or set an attribute whose name is in a string |
| `hasattr(obj, name)` | `True` if the attribute exists |
| `Class.__dict__["name"]` | the raw class attribute, without calling `__get__` |
| `isinstance(value, (int, float))` | checks against several types |
| `property` | a built-in data descriptor |

### Errors

| Error | Means |
|---|---|
| `TypeError` | a value of the wrong type, including a `bool` where a number is wanted |
| `ValueError` | a value out of range (with the field's name); also a slot name clashing with a class variable |
| `AttributeError` | an attribute not in `__slots__`, or assigning to a property with no setter |

---

In lesson 1, a property validated one attribute. But suppose ten classes
each have several prices that must be positive. Writing a property, getter
and setter, for every one of them is a lot of copied code. A
**descriptor** lets you write that validation once, as a class, and reuse
it for every such attribute.

## What a descriptor is

A **descriptor** is an object, stored as a **class** attribute, that
defines any of the methods `__get__`, `__set__` or `__delete__`. When you
access that attribute through an instance, Python does not hand you the
descriptor object. It calls those methods instead, and you get whatever
they return:

- reading `obj.attr` calls `__get__(self, obj, objtype)`, where `self` is the
  descriptor, `obj` the instance, and `objtype` the instance's class;
- assigning `obj.attr = value` calls `__set__(self, obj, value)`;
- `del obj.attr` calls `__delete__(self, obj)`.

You have used descriptors all along: `property` is one, and every function
defined in a class is one too. That is how `obj.method` becomes a bound
method with `self` filled in. A function's `__get__` returns a new object
that remembers which instance it came from.

```pycon
>>> class Loud:
...     def __get__(self, obj, objtype=None):
...         if obj is None:
...             return self                 # accessed on the class: Thing.word
...         return obj._word.upper()
...
...     def __set__(self, obj, value):
...         obj._word = value
...
>>> class Thing:
...     word = Loud()
...
>>> t = Thing()
>>> t.word = "hi"      # Loud.__set__(t, "hi")
>>> t.word             # Loud.__get__(t, Thing)
'HI'
>>> t.__dict__         # the stored value is the one __set__ wrote
{'_word': 'hi'}
```

Step by step:

1. `word = Loud()` puts one `Loud` object on the class `Thing`. It is shared
   by every `Thing`; it does not store any values itself.
2. `t.word = "hi"` finds that `word` on the class is a descriptor with
   `__set__`. So instead of storing `"hi"` under `word`, it calls
   `Loud.__set__(descriptor, t, "hi")`. That stores the value on the
   instance under a different name, `_word`.
3. `t.word` calls `Loud.__get__(descriptor, t, Thing)`, which reads `_word`
   from the instance and returns it upper-cased.
4. `t.__dict__` holds an instance's own attributes. It has `_word`, not
   `word`: the descriptor decided where the data lives.

The `if obj is None` check handles access through the class, `Thing.word`,
where there is no instance. Returning the descriptor itself there is the
usual choice, and it lets you inspect the descriptor:

```pycon
>>> Thing.word
<__main__.Loud object at 0x...>
```

> Try it: make a second `Thing`, set its `word` to `"bye"`, and predict both
> objects' `word` and `__dict__`. Is anything stored on the `Loud` object?

::drill 1

## __set_name__

A descriptor object has a problem: it is created by `Loud()` before it is
assigned to a name, so it does not know which attribute it is. Python
solves this by calling `__set_name__(self, owner, name)` on each descriptor
when the class is created. It passes the class (`owner`) and the attribute
name. So the same descriptor class can back many fields, each storing under
its own name:

```python
class Field:
    def __set_name__(self, owner, name):
        self.name = name
        self.storage = f"_{name}"
```

This is only the naming part of a `Field`; the full one, with `__get__`
and `__set__`, is this lesson's exercise.

```pycon
>>> class Named:
...     def __set_name__(self, owner, name):
...         self.name = name
...
>>> class Order:
...     price = Named()
...     quantity = Named()
...
>>> Order.__dict__["price"].name, Order.__dict__["quantity"].name
('price', 'quantity')
```

(`Order.__dict__["price"]` reaches the descriptor object directly, without
going through `__get__`.)

::drill 2

## Reusable validation

A property handles one attribute. A descriptor class handles a **kind** of
attribute, everywhere. Put the storing logic in a base class once, and each
subclass only says what counts as valid. This is a fragment, built on the
full `Field` from the exercise:

```python
class Positive(Field):
    def validate(self, value):
        if value <= 0:
            raise ValueError(f"{self.name} must be positive")

class Order:
    quantity = Positive()
    price = Positive()
```

`Order` now validates both attributes with two short lines, and any other
class can reuse `Positive` the same way. Because `__set_name__` gave each
descriptor its name, the error message says *which* field was wrong:
`price must be positive`.

This is how ORMs and form libraries define their fields. An ORM is a
library that maps classes to database tables, with fields like
`Column(Integer)`; you build one in Pro lesson 7, *Build a mini ORM*.

> Try it: predict the message from `Order().price = -1` with the
> `Positive` from the exercise. Where does the word `price` come from?

::drill 3

## Optional: data and non-data descriptors

Python looks for an attribute in two places: the instance's own `__dict__`,
and the class. Descriptors come in two kinds, and the kind decides which
place wins:

- A descriptor with `__set__` (or `__delete__`) is a **data descriptor**. It
  wins over the instance `__dict__`: even if the instance has an entry of
  the same name, the descriptor's `__get__` runs.
- One with only `__get__` is a **non-data descriptor**. An instance attribute
  of the same name hides it.

Functions are non-data descriptors, and `property` is a data descriptor.
That is why you can hide a method on one object by assigning to
`obj.method`. Assigning to a property always goes through its setter, or
fails if it has none:

```pycon
>>> class Demo:
...     def hello(self):
...         return "method"
...     @property
...     def size(self):
...         return 1
...
>>> d = Demo()
>>> d.hello = lambda: "replaced"    # the instance attribute hides the method
>>> d.hello()
'replaced'
>>> d.size = 5                      # a property with no setter refuses
Traceback (most recent call last):
  ...
AttributeError: property 'size' of 'Demo' object has no setter
```

## __slots__

Normally every instance carries its own `__dict__`, a full dictionary, so
that any attribute can be added to it at any time. That flexibility costs
memory, which adds up across millions of small objects. A class attribute
called `__slots__` lists the allowed attributes. It replaces the dict with
fixed storage for exactly those names:

```pycon
>>> class Point:
...     __slots__ = ("x", "y")
...     def __init__(self, x, y):
...         self.x, self.y = x, y
...
>>> p = Point(1, 2)
>>> p.x
1
>>> p.z = 3          # no __dict__ to put it in
Traceback (most recent call last):
  ...
AttributeError: 'Point' object has no attribute 'z'...
>>> hasattr(p, "__dict__")
False
```

Slotted instances are smaller and attribute access is slightly faster. The
price is flexibility: no attributes beyond the listed ones. Use them for
classes with very many instances, or when a fixed set of attributes is a
feature in itself. A typo like `p.xx = 1` then becomes an error instead of
silently creating a new attribute. Slots are themselves descriptors on the
class, one per name.

### Slots and descriptors together

Because a slot *is* a class attribute (a descriptor named after the slot),
a slot cannot share its name with anything else defined on the class. That
includes one of your descriptors:

```python
class Product:
    __slots__ = ("name",)
    name = String(40)        # ValueError: 'name' in __slots__ conflicts
                             # with class variable
```

That fails when the class is **defined**, before any of your code runs.
The fix is the one the exercise uses. The descriptor keeps the public name,
and the slot holds the private storage name it writes to:

```python
class Product:
    __slots__ = ("_name",)   # where the value lives
    name = String(40)        # the descriptor, writing into _name
```

`p.name = "tea"` then runs `String.__set__`, which validates and stores
into the slot `_name`. No `__dict__` is ever needed.

::drill 4

## Your turn

In `fields.py`, write five classes:

- `Field` is a base descriptor. `__set_name__` records the name and a
  storage name `_<name>`. `__get__` returns the descriptor itself on the
  class, and the stored value on instances. `__set__` calls
  `self.validate(value)`, then stores. `validate` does nothing by default.
  The same descriptor class must work for several attributes of one class
  independently.
- `String(max_length)` accepts a `str` (else `TypeError`) of at most
  `max_length` characters (else `ValueError`).
- `Positive` accepts an `int` or `float` (else `TypeError`) that is `> 0`
  (else `ValueError`). `True` and `False` count as `int`s in Python, so
  reject `bool` explicitly with `TypeError`.
- `NonNegativeInt` accepts an `int`, again not a `bool`, that is `>= 0`. A
  float such as `2.5` is a `TypeError`; `-1` is a `ValueError`.
- `Product(name, price, quantity)` has `name = String(40)`,
  `price = Positive()` and `quantity = NonNegativeInt()`. It uses
  `__slots__`, so no other attributes can be added and instances have no
  `__dict__`. `total()` returns `price * quantity`. Every `ValueError`
  message includes the field's name, such as `"price must be positive"`. A
  rejected value leaves the old one in place.

Press **Run** and try your code at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- A descriptor is a class attribute with `__get__`, `__set__` or
  `__delete__`; reading or assigning it through an instance calls them.
- `__set_name__` tells each descriptor the attribute name it was given,
  so one class can back many fields.
- A base descriptor does the storing; each subclass only writes
  `validate`.
- `__slots__` replaces the instance `__dict__` with fixed storage; a
  descriptor then writes into a slot with a private name.

Next: lesson 4, *Type hints and protocols*, describes what your functions
accept and return, so a type checker can catch mistakes before you run.
