### Terms

| Term | Meaning |
|---|---|
| **class**, **classes** | a design for your own kind of object: the data it holds and what it can do |
| **bundling** | keeping together as one thing |
| **functionality** | what something can do |
| **type** | the kind of an object; making a class makes a new type |
| **object** | any value in Python: a number, a text, a list, a function, even a class |
| **for instance** | for example; nothing to do with an instance of a class |
| **instance** | one object made from a class |
| **attribute** | any name after a dot: in `z.real`, `real` is an attribute of `z` |
| **state** | the data an object holds at this moment |
| **method** | a function that belongs to an object, called with a dot: `x.f()` |
| **syntax** | the rules for how code must be written |
| **semantics** | what code means and does, as opposed to how it is written |
| **C++**, **Modula-3**, **Smalltalk** | older languages with classes, whose ideas and words Python borrowed |
| **Object Oriented Programming**, **object-oriented** | organising a program around objects: values that carry their own data and functions |
| **class inheritance**, **inheritance** | building a class on another one, so that it gets everything the other has |
| **multiple inheritance** | building one class on several others |
| **base class**, **parent class** | the class that another one is built on |
| **derived class** | a class built on another one |
| **subclass**, **subclasses**, **subclassed** | a class built on another one |
| **override**, **overrides**, **overriding** | write a method again in a derived class, so the new version is used instead |
| **dynamic nature** | the way things are made and changed while the program runs |
| **runtime**, **run time** | the time while the program runs |
| **class member**, **member function**, **data member** | C++ words: a class's members are its data and its functions |
| **public** | usable from anywhere |
| **virtual** | a C++ word: a derived class can replace the method, and the new version is the one used |
| **explicit** | written out where you can see it |
| **implicitly** | without being written; Python does it for you |
| **subscripting** | picking out an item with square brackets: `x[0]` |
| **aliasing**, **alias**, **aliases** | two or more names for the same object |
| **immutable** | cannot be changed after it is made |
| **mutable** | can be changed in place, as a list can |
| **pointer** | a link that says where an object is, instead of a copy of it |
| **implementation** | the code that makes something work, here Python itself |
| **argument passing** | handing values to a function |
| **namespace** | a set of names and what each one refers to; the same name can exist in two of them without a clash |
| **mapping from names to objects** | a link from each name to one thing |
| **scope** | the part of the program text where a name can be used without a dot |
| **local scope** | the names inside the current function or class body |
| **global scope** | the names at the top level of the file |
| **enclosing scope** | the names of the function around this one |
| **innermost scope** | the closest one: the names of the current function |
| **outermost scope** | the last place Python looks: the names it always has, such as `print` |
| **function invocation**, **invocation** | one call of a function |
| **module** | a Python file whose functions and values other files can use |
| **module object** | an imported module as a value |
| **read-only** | can be looked at but not changed |
| **writable** | can be changed |
| **lifetime** | how long something exists |
| **top-level** | not inside any function or class |
| **recursive invocation** | a function calling itself |
| **recursively** | using the same rule again on the next level |
| **textual region**, **textually** | a part of the code as it is written in the file |
| **unqualified reference** | a name used by itself, without a dot |
| **determined statically**, **statically**, **static** | settled from the text of the code, before it runs |
| **dynamically**, **dynamic** | settled while the program runs |
| **name resolution** | finding out what a name refers to |
| **nested** | placed one inside another |
| **global names** | names made at the top level of the file |
| **built-in names** | names Python always has, such as `print` and `len` |
| **rebind**, **rebound** | make an existing name refer to something else |
| **bind**, **binding**, **bound** | make a name refer to something; the binding is that link |
| **class definition** | the `class` line and the indented lines under it |
| **function definition** | the `def` line and the indented lines under it |
| **calling convention** | the agreed way to hand values over |
| **class object** | the class itself as a value; calling it makes an instance |
| **function object** | a function as a value, which you can store or hand over |
| **method object** | a method already joined to its instance, so you can store it and call it later |
| **instance object** | an object made from a class |
| **wrapper** | a thin layer around something else |
| **reinstated** | put back as it was |
| **class definition header** | the first line: `class ClassName:` |
| **attribute reference** | using a name after a dot: `obj.name` |
| **instantiation** | making an object from a class: `x = MyClass()` |
| **instantiation operator** | the round brackets after a class name |
| **docstring** | a text on the first line of a class or function that says what it does |
| **parameterless** | needing no values |
| **initial state** | the data an object starts with |
| **initialized** | set up with starting values |
| **data attribute** | a value stored in an object, as opposed to a method |
| **instance variable** | a value stored in one object only |
| **class variable** | a value stored in the class and shared by all its objects |
| **declared** | announced before it is used |
| **attribute lookup** | how Python finds the thing behind `x.name`: in the object first, then in its class |
| **client** | code that uses the class from outside |
| **abstract data type** | a type described only by what you can do with it, with its inner workings hidden |
| **data hiding** | keeping code outside from reaching an object's inner data |
| **convention** | a habit people agree on; Python does not enforce it |
| **extension** | a module written in C and added to Python |
| **invariant** | something that must always stay true, for example that a total matches its items |
| **class browser** | a tool that shows the classes in a program and what is in them |
| **depth-first** | follows one branch to its end before trying the next |
| **method resolution order** | the order in which Python searches the classes for a method |
| **call-next-method** | another language's name for calling the next class's version of a method |
| **single-inheritance** | allowing each class only one base class |
| **diamond relationship** | two parents that share the same grandparent, so there are two ways to reach it |
| **linearizes** | puts into one line, one class after another |
| **monotonic** | keeps the order: adding a subclass does not change the order of the classes it is built on |
| **private**, **class-private** | meant for use only inside the class |
| **non-public** | not meant for use from outside |
| **API** | application programming interface: the names other people's code may use |
| **implementation detail** | something that works this way now and may change without warning |
| **name clash** | two things with the same name getting in each other's way |
| **name mangling**, **mangling** | Python adds the class name to a name that starts with two underscores, so a subclass cannot replace it by accident |
| **identifier** | a name in code |
| **syntactic position** | the place in the code where the name stands |
| **intraclass** | inside the same class |
| **debugger** | a tool for pausing a program and looking inside it |
| **byte-compiled** | translated into the form Python runs |
| **record**, **struct** | other languages' names for a few named values kept together |
| **idiomatic** | the way experienced Python users usually write it |
| **emulates** | behaves in the same way as |
| **string buffer** | a text held in memory and read as if it were a file |
| **container object**, **container** | an object that holds others, such as a list or a dictionary |
| **iterator** | an object that hands out items one at a time and remembers where it is |
| **iterator protocol** | the agreement that makes a `for` loop work: the methods `__iter__()` and `__next__()` |
| **exception** | an error or signal raised while a program runs |
| **terminate** | end |
| **generator** | a function that hands out values one at a time with `yield` and pauses in between |
| **generator expression** | a generator in one line, in round brackets: `(x*x for x in data)` |
| **list comprehension** | a list built in one line from a loop, in square brackets |
| **execution state** | where in the function Python is, and what its variables hold |
| **succinctly** | in few words |
| **memory friendly** | using little memory, because the items are not all kept at once |
| **violates the abstraction** | uses inner workings that you are not meant to rely on |
| **post-mortem debugger** | a tool for looking at a program after it has crashed |

### Names

| Name | What it means |
|---|---|
| `self` | the object the method was called on; you write it as the first parameter and Python fills it in |
| `__init__()` | the method that runs when an object is made, to give it its starting data |
| `__doc__` | the docstring of a class, function or module |
| `__main__` | the name Python gives the file you started |
| `builtins` | the module that holds the names Python always has |
| `__class__`, `object.__class__` | the class an object was made from |
| `global` | makes a name inside a function mean the variable at the top level of the file |
| `nonlocal` | makes a name mean the variable of the function around this one |
| `del`, `del x` | removes a name or an attribute |
| `def` | starts a function definition |
| `import` | loads a module so you can use what is in it |
| `obj.name` | the thing called `name` that belongs to `obj` |
| `modname.funcname` | the function `funcname` inside the module `modname` |
| `BaseClassName.methodname(self, arguments)` | calls the base class's own version of a method, handing the object over yourself |
| `isinstance()`, `isinstance(obj, int)` | checks whether an object is of a class, or of a class built on it |
| `issubclass()`, `issubclass(bool, int)`, `issubclass(float, int)` | checks whether one class is built on another |
| `bool` | the type of `True` and `False` |
| `object` | the class that every other class is built on |
| `super()` | reaches the next class's version of a method |
| `_spam` | one underscore in front: "please do not use this from outside" |
| `__spam` | two underscores in front: Python adds the class name to it |
| `_classname__spam` | what `__spam` becomes after Python adds the class name |
| `exec()` | runs a text as Python code |
| `eval()` | works out a text as a Python expression and gives its value |
| `abs()` | gives a number without its minus sign |
| `getattr()` | reads an attribute whose name you have as text |
| `setattr()` | sets an attribute whose name you have as text |
| `delattr()` | deletes an attribute whose name you have as text |
| `__dict__` | the dictionary in which an object or module keeps its attributes |
| `dataclasses` | a module that writes the routine methods of a data-holding class for you |
| `m.__self__` | the object a method is joined to |
| `m.__func__` | the plain function behind a method |
| `read()`, `readline()` | the methods that read a whole file, or one line of it |
| `for` | runs its lines once for each item |
| `iter()` | asks an object for its iterator |
| `next()` | asks an iterator for its next item |
| `__iter__()` | the method that `iter()` calls; it gives back an iterator |
| `__next__()` | the method that `next()` calls; it gives back the next item |
| `StopIteration` | the signal that no items are left; a `for` loop ends on it without showing an error |
| `yield` | hands out one value and pauses the function until the next one is wanted |
