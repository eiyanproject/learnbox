---
title: Memory and weak references
summary: Reference counting and the cycle collector, weakref caches that do not keep objects alive, finalizers, and measuring with tracemalloc.
order: 6
files: [drills.py, memory.py]
run: python -i memory.py
hints:
  - "The starter's cache and tree work but keep objects alive. Each fix swaps a strong reference for a weak one: the cache's dict, and the child's link to its parent. The other two functions are a few lines each with `weakref.finalize` and `tracemalloc`."
  - "`ImageCache` keeps a `weakref.WeakValueDictionary`. In `get(key)`, take `item = self._items.get(key)` once; if it is `None`, load, store and count it. Return the local `item`, which keeps the object alive while you return it."
  - "`Node` stores `self._parent = weakref.ref(node) if node is not None else None` in a `parent` setter, and the `parent` getter calls the reference: `self._parent() if self._parent is not None else None`. Set `self._parent = None` in `__init__` before assigning `self.parent = parent`."
  - "`track_cleanup(obj, log, label)` is one line: `weakref.finalize(obj, log.append, label)`. The callback and arguments must not mention `obj`."
  - "`peak_allocation(func)`: `tracemalloc.start()`, call `func()`, `_, peak = tracemalloc.get_traced_memory()`, `tracemalloc.stop()` in a `finally`, return `peak`."
---

## What you'll learn

A server whose memory creeps up day after day, or a cache that holds on
to every object it ever saw, is a real bug. Fixing it needs a picture of
when Python frees an object.

After this lesson you can:

- say when CPython frees an object, and why a reference cycle delays it;
- hold an object with a weak reference that does not keep it alive;
- build a cache with `WeakValueDictionary` and a tree with weak parent
  links;
- run cleanup when an object is freed with `weakref.finalize`, and measure
  peak memory with `tracemalloc`.

Builds on: Advanced lesson 1, *Inheritance, properties and ABCs*
(properties), Advanced lesson 3, *Descriptors and __slots__*, and
Intermediate lesson 7, *Context managers*.

This lesson covers how Python frees memory. It does not cover sharing
memory between processes (lesson 4, *Multiprocessing*) or speeding code up
(Advanced lesson 10, *Performance*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **reference** | a name, container slot or attribute that points at an object |
| **strong reference** | an ordinary reference, which keeps the object alive |
| **reference count** | how many references point at an object; at zero CPython frees it immediately |
| **CPython** / **PyPy** | the standard Python / another implementation that frees objects later |
| **reference cycle** | objects pointing at each other, so their counts never reach zero |
| **cycle collector** (`gc`) | finds unreachable cycles every so often and frees them |
| **unreachable** | nothing in the program can get to it any more |
| **back-reference** | a link from a child back up to its parent |
| **weak reference** | points at an object without keeping it alive; calling it returns the object or `None` |
| **`_`** (at the prompt) | the last value shown, which is a strong reference |
| **cache** | stored results handed out again instead of rebuilt |
| **listener registry** | a collection of objects to notify, best held weakly |
| **weak-referenceable** | can be weakly referenced; your own classes can, `int`, `str`, `list`, `dict` cannot |
| **finalizer** | cleanup that runs when an object is collected, or at interpreter exit |
| **interpreter shutdown** | when Python exits, tearing modules down |
| **allocation** | memory Python reserves for an object |
| **peak** | the most memory allocated at any one moment |
| **PEP 442** | the Python change (3.4) that lets cycles with `__del__` be collected |

### Python names and functions

| Name | What it does |
|---|---|
| `sys.getrefcount(obj)` | the reference count, plus one for the temporary argument |
| `del name` | removes a reference |
| `gc.collect()` | runs the cycle collector now, returning how many objects it found |
| `gc.disable()` | switches the cycle collector off (as a test does) |
| `weakref.ref(obj)`, `r()` | a weak reference; the object, or `None` if freed |
| `weakref.WeakValueDictionary()` | a dict whose values are held weakly; entries vanish when unused |
| `weakref.WeakSet()` | a set holding its items weakly |
| `weakref.finalize(obj, func, *args)` | calls `func(*args)` once when `obj` is collected; the callback must not refer to `obj` |
| `__del__` | a method called right before an object is freed; unreliable for cleanup |
| `shutil.rmtree(path)` | deletes a folder and everything in it |
| `tracemalloc.start()`, `tracemalloc.stop()` | begin and end recording allocations |
| `tracemalloc.get_traced_memory()` | `(current, peak)` in bytes |
| `tracemalloc.take_snapshot().statistics("lineno")` | which lines allocated the most |
| `sys.getsizeof(obj)` | one object's own size in bytes, not what it refers to |
| `@property` | the `parent` attribute backed by a weak reference |

---

Python frees memory for you, so most of the time you never think about it.
But "most of the time" is not always. Three real bugs:

- a long-running server whose memory creeps up day after day;
- a cache that quietly holds on to every object it ever saw;
- a tree whose nodes are never freed.

Fixing them needs a picture of when Python frees an object. This lesson
gives that picture. It also gives the tools: weak references, to hold on to
objects without keeping them alive, and `tracemalloc`, to measure what your
code allocates.

## How CPython frees memory

Every object has a **reference count**: how many names, containers and
attributes point at it. `x = []` makes one reference; `y = x` makes a
second; putting it in a list makes a third. Each time a reference goes
away, the count goes down. A name is reassigned or deleted, a function
returns and its local variables vanish, or a container drops the item. When
the count drops to zero, nothing can reach the object any more. It is freed
immediately: CPython does not wait for a collector to come round.

```pycon
>>> import sys
>>> x = []
>>> sys.getrefcount(x)       # `x` plus the temporary argument
2
>>> y = x                    # a second name for the same list
>>> sys.getrefcount(x)
3
>>> del y
>>> sys.getrefcount(x)
2
```

`sys.getrefcount` always reports one more than you might expect. Passing
the object to the function creates a temporary reference of its own.

That immediacy is a property of **CPython**, not of Python. PyPy and other
implementations free objects whenever they get to it. A file whose last
reference has gone may stay open, with its writes not yet saved. Never let
a resource's lifetime rest on reference counting: use `with` (Intermediate
lesson 7). Treat prompt freeing as a bonus, not a guarantee.

> Try it: put `x` in a list, `box = [x]`, and predict
> `sys.getrefcount(x)`. Then `box.clear()` and predict it again.

## Cycles

Reference counting cannot free objects that point at each other:

```python
a = {}; b = {"a": a}; a["b"] = b
del a, b                 # counts never reach zero
```

`a` contains `b` and `b` contains `a`. After `del a, b`, nothing in your
program can reach either dict. But each still has a reference from the
other, so neither count reaches zero. This is a **reference cycle**.

The **cycle collector**, the `gc` module, finds such unreachable groups
from time to time and frees them. It works, but it is delayed: it runs
every so often, not immediately. It also takes time, because it has to
examine the objects to find the cycles. `gc.collect()` runs it straight
away, which is useful in tests:

```pycon
>>> import gc
>>> a = {}; b = {"a": a}; a["b"] = b
>>> del a, b
>>> gc.collect() >= 2        # it found and freed the two dicts (and maybe more)
True
```

Avoid needless cycles, especially in caches and in parent-child links in
trees, where a parent lists its children and each child points back at its
parent. This lesson's `Node` exercise shows how.

You may meet older advice that a cycle containing an object with `__del__`
can never be collected at all. That was true until **Python 3.4**: such
groups were given up on and parked in `gc.garbage`. PEP 442 changed it, and
they are collected now. Cycles are still worth avoiding for the delay and
the time, but `__del__` no longer makes one permanent.

## Weak references

A **weak reference** points at an object without keeping it alive: it does
not count towards the reference count. You create one with
`weakref.ref(obj)`, and get the object back by *calling* the reference,
`r()`. If the object has been freed in the meantime, calling it returns
`None` instead:

```python
import weakref

class Big: ...

obj = Big()
r = weakref.ref(obj)
print(r() is obj)    # the weak reference reaches the object
del obj
print(r())           # None: it was collected
```

```output
True
None
```

`del obj` removed the only strong reference, so the count reached zero and
the object was freed, even though `r` still existed. A weak reference says
"I would like to use this object if it is still around, but I am not the
reason it should stay around."

Run this as a script. At the `>>>` prompt the result is different. The
prompt keeps the last value it displayed in the variable `_`: a strong
reference that keeps the object alive.

The standard use cases:

- **Back-references**: a child refers to its parent weakly, so the tree
  has no strong cycle. The parent's list of children is what keeps the tree
  alive. The child's link back up is only for finding its way.
- **Caches**: `weakref.WeakValueDictionary` is a dict whose values are held
  weakly. An entry disappears once nothing else uses its value. So a cache
  hands out objects while someone is using them, and forgets them
  afterwards.
- **Registries of listeners**: `WeakSet` is a set that holds its items
  weakly. An object that forgets to unsubscribe is still freed, instead of
  being kept alive forever by the registry.

```pycon
>>> import weakref
>>> class Image:
...     def __init__(self, name):
...         self.name = name
...
>>> cache = weakref.WeakValueDictionary()
>>> img = Image("logo")
>>> cache["logo"] = img
>>> "logo" in cache          # alive: img still refers to it
True
>>> del img                  # the last strong reference goes...
>>> "logo" in cache          # ...and so does the cache entry
False
```

Not everything is **weak-referenceable**: `int`, `str`, `tuple`, `list`
and `dict` instances are not. Your own classes can, unless they use `__slots__`
without including `"__weakref__"` in the slots.

> Try it: in the cache example, before `del img`, run `other = cache["logo"]`.
> Predict `"logo" in cache` after `del img` now.

::drill 1

## Finalizers

Sometimes something must happen when an object is freed: delete a
temporary directory, close a connection, release a lock. `__del__` is a
method Python calls right before freeing an object. But it runs at
unpredictable times, may run during interpreter shutdown when modules are
half torn down, and can bring the object back to life by accident.
`weakref.finalize` is the robust way to run cleanup when an object is
collected:

```python
weakref.finalize(obj, shutil.rmtree, temp_dir)
```

This registers "when `obj` is collected, call `shutil.rmtree(temp_dir)`".
The finalizer itself only holds a weak reference to `obj`. It runs exactly
once: when `obj` is freed, or at interpreter exit if that comes first.

```pycon
>>> log = []
>>> class Job: ...
...
>>> job = Job()
>>> _ = weakref.finalize(job, log.append, "job cleaned up")
>>> log
[]
>>> del job
>>> log
['job cleaned up']
```

`_ =` keeps the prompt from displaying the finalizer object, which would
otherwise sit in `_` harmlessly but confusingly.

The callback and its arguments must not refer to `obj` itself, or it would
keep `obj` alive forever. The finalizer holds its callback strongly. So a
callback that mentions `obj`, such as a lambda that uses it or a bound
method of it, is a strong reference. The object can then never be freed.

::drill 2

## Measuring

Before fixing a memory problem, measure it. `tracemalloc` records every
memory allocation Python makes while it is running:

```python
import tracemalloc

tracemalloc.start()
data = [str(i) for i in range(100_000)]
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
```

`get_traced_memory()` returns two numbers of bytes. `current` is what is
allocated now, and `peak` is the most that was allocated at any one moment
since `start()`. The peak is usually what matters. A function that briefly
builds a huge temporary list needs that much memory, even if it frees it
before returning.

```pycon
>>> import tracemalloc
>>> tracemalloc.start()
>>> data = [str(i) for i in range(100_000)]
>>> current, peak = tracemalloc.get_traced_memory()
>>> tracemalloc.stop()
>>> peak > 5_000_000         # a hundred thousand small strings: several MB
True
```

Two more tools:

- `sys.getsizeof(obj)` gives one object's own size in bytes, not what it
  references. For a list, that is the list's own array of pointers, not the
  items. A list of a million long strings and a list of a million small
  integers report the same size.
- `tracemalloc.take_snapshot().statistics("lineno")` shows which lines of
  your code allocated the most, sorted biggest first. That points straight
  at the line to look at.

> Try it: predict whether `sys.getsizeof([0] * 1000)` and
> `sys.getsizeof(["x" * 1000] * 1000)` differ. Then check, and say why.

## Your turn

In `memory.py`, fix the two classes and write two functions. The starter's
classes work, but keep objects alive.

- `ImageCache(loader)`: `get(key)` returns the cached object for `key` if
  one is still alive somewhere. Otherwise it calls `loader(key)`, stores the
  result and returns it. The cache must not keep images alive by itself:
  once the caller drops every reference to an image, the cache entry goes
  too. `loads` counts how many times the loader was called.
- `Node(name, parent=None)` has a `children` list. `add(child)` appends the
  child, sets its parent to this node, and returns the child. `parent` is a
  property backed by a weak reference: setting it stores a weak reference,
  and reading it returns the parent, or `None`. So a tree forms no strong
  cycles. Passing `parent=` to the constructor sets the parent too. A test
  switches the cycle collector off and checks that deleting the root frees
  it; the child's `parent` is then `None`.
- `track_cleanup(obj, log, label)` arranges for `label` to be appended to
  the list `log` when `obj` is collected, without keeping `obj` alive.
- `peak_allocation(func)` returns the peak bytes allocated while `func()`
  runs, measured with `tracemalloc`.

Press **Run** and try your code at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- CPython frees an object as soon as its reference count reaches zero;
  objects in a cycle wait for the `gc` cycle collector.
- `weakref.ref(obj)` does not keep `obj` alive; calling it returns the
  object, or `None` once it is freed.
- `WeakValueDictionary` makes a cache that forgets unused objects; a weak
  parent link stops a tree forming cycles.
- `weakref.finalize(obj, func, *args)` runs cleanup once when `obj` is
  freed; `tracemalloc` reports current and peak bytes.

Next: lesson 7, *Build a mini ORM*, uses descriptors and metaprogramming
to map classes to database tables.
