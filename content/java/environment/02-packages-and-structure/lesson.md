---
title: Packages, imports and structure
summary: How a package name becomes a folder, what import really does, and the access levels that decide who can see what.
order: 2
files: [Temperature.java]
run: javac Temperature.java && java Temperature
hints:
  - "This lesson uses the default package, so you need no `package` line. The exercise is about access modifiers, not folders."
  - "Encapsulation means a `private` field and `public` methods. Code outside the class cannot reach the field, but it can call the methods. The exam asks about this."
  - "`toFahrenheit` is `celsius * 9.0 / 5.0 + 32`. Write 9.0, not 9, because integer division drops the fraction."
  - "A constant is `static final`, and its name is in capitals by convention: `public static final double ABSOLUTE_ZERO = -273.15;`"
---

## What you'll learn

Large programs need two things: names that do not clash, and a way to keep
internal parts private. Java gives you packages and access modifiers for
these jobs.

After this lesson you can:

- place a class in a package and run it by its full name;
- use `import` to shorten a class name, and say what a star import includes;
- choose between `private`, package-private, `protected` and `public`;
- use `static` and `final`, and keep a field private behind methods.

Builds on: lesson 1, *javac, java and the classpath* (compiling, running and
the classpath).

This lesson covers packages, imports and access. It does not cover how a
subclass extends a class (Silver lesson 6, *Inheritance and interfaces*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **package** | a named group of classes, such as `java.util`. It is part of each class's full name |
| **namespace** | a space in which each name must be unique, so two packages can both have a `List` |
| **reversed domain name** | the usual way to name a package: `example.com` gives `com.example` |
| **fully qualified name** | a class name with its package: `java.util.List`, `com.example.app.Main` |
| **default package** | the package without a name, for a file that has no `package` line |
| **import** | lets you write `List` instead of `java.util.List`. It does not include any code |
| **star import** | `import java.util.*`: every class in that one package, but not in its subpackages |
| **subpackage** | a package whose name continues another name, such as `java.util.concurrent`. It is a separate package |
| **`java.lang`** | the package that is imported automatically: `String`, `System`, `Integer`, `Math`, `Object` |
| **symbol** | a name that the compiler must find: a class, variable or method |
| **member** | a field, method or constructor of a class |
| **field** | a variable that belongs to a class or an object |
| **constructor** | the special method that sets up a new object |
| **access modifier** | `private`, `protected`, `public`, or none: it says who may use a member |
| **access level** | who can see a member, as a result of its modifier |
| **`private`** | only the same class |
| **package-private** | no modifier: only the same package. It is not public |
| **`protected`** | the same package, and also subclasses in other packages |
| **subclass** | a class that extends another class (Silver lesson 6) |
| **encapsulation** | keep fields private and give outside code methods instead |
| **getter** / **setter** | a method that reads / changes a private field: `getCelsius`, `setCelsius` |
| **instance** | one object made from a class |
| **`static`** | belongs to the class: one shared copy, usable without an object |
| **`final`** | cannot be given a new value after the first one |
| **constant** | a `static final` value, with a name in `UPPER_SNAKE_CASE` |
| **reassignment** vs **mutation** | point a variable at a new object, or change the object that it points at. `final` stops only the first |
| **integer division** | dividing two whole numbers drops the fraction: `9 / 5` is 1 |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac -d out src/com/example/app/Main.java ...` | compiles, writing `.class` files under `out/` in package folders |
| `java -cp out com.example.app.Main` | runs a class by its fully qualified name, looking in `out/` |
| `javac Temperature.java && java Temperature` | builds and runs this lesson's file |

### Java keywords, classes and methods

| Name | What it does |
|---|---|
| `package com.example.util;` | puts the file's classes in that package; must be the first statement |
| `import java.util.List;` | lets you write `List` for `java.util.List` |
| `import java.util.*;` | every class in `java.util`, but not in `java.util.concurrent` |
| `private double celsius;` | a private field holding a decimal number |
| `double` | the type for decimal numbers |
| `public double getCelsius()` | a getter |
| `public void setCelsius(double c)` | a setter |
| `public static final double ABSOLUTE_ZERO = -273.15;` | a public constant |
| `Math.max(1, 2)`, `Math.PI` | a static method and a constant of the class `Math` |
| `Integer.MAX_VALUE` | the largest `int` |
| `final List<String> names = new ArrayList<>();` | a final variable holding a list that can still change |
| `names.add("Ada")` | adds to the list |
| `ConcurrentHashMap` | a map from `java.util.concurrent`, used to show the star-import trap |

### Errors

| Error | Means |
|---|---|
| `error: cannot find symbol` | the compiler does not know that name: a missing import or a typo |
| `error: celsius has private access in T` | code outside the class tried to use a private member |
| `error: cannot assign a value to final variable names` | a `final` variable was reassigned |

---

A real program has hundreds of classes, and the standard library has thousands
more. This causes two problems. First, names collide: your `List` and Java's
`List` cannot both be called only `List`. Second, some classes and fields are
internal details, and other code must not depend on them. **Packages** solve
the first problem, and **access modifiers** solve the second.

## Packages and directories

A **package** is a namespace: a named group of classes. The package is part of
each class's full name. The standard library's `List` is really
`java.util.List`, and yours could be `com.example.app.List`, with no clash. By
convention, a package name is your organisation's domain name reversed. This
keeps names unique all over the world.

Java ties packages to folders: package `com.example.app` lives in the folder
`com/example/app/`. The tools depend on this rule, because the compiler and the
launcher use it to find a class from its name:

```text
src/
  com/example/app/Main.java        package com.example.app;
  com/example/util/Strings.java    package com.example.util;
```

```bash
javac -d out src/com/example/app/Main.java src/com/example/util/Strings.java
java -cp out com.example.app.Main
```

`-d out` tells `javac` to write the `.class` files under `out/`, in matching
folders. To run a class, give the launcher its **fully qualified name**, which
includes the package. The launcher turns the dots back into folders and finds
`out/com/example/app/Main.class`.

The `package` line and the imports go at the top of the file:

```java
package com.example.util;     // must be the first statement in the file

import java.util.List;        // one class
import java.util.*;           // everything in that package, but NOT subpackages
```

This is only the start of a file, without its class. A file with no `package`
line is in the **default package**, which has no name. That is fine for small
programs like the exercises in this course. Real code always declares a
package.

The exam likes to test two rules about imports:

- **`import java.util.*` does not import `java.util.concurrent`.** The star
  covers one level only. Subpackages are separate packages, although their
  names contain dots. With only that import, `ConcurrentHashMap` does not
  compile:

  ```text
  Star.java:3: error: cannot find symbol
    symbol:   class ConcurrentHashMap
    location: class Star
  ```

- **`java.lang` is imported automatically.** `String`, `System`, `Integer`,
  `Math` and `Object` need no import. For this reason, they can seem special.

An `import` never *includes* code, as `#include` does in C. It only lets you
write `List` instead of `java.util.List`. Java finds the class on the classpath
in both cases, and a fully qualified name works without any import. The
compiler says "cannot find symbol" for a name that it does not know. The cause
can be a missing import or a typing mistake.

## Access levels

Every class, field, method and constructor has an **access level**. It decides
which other code may use it. The table shows who can see a member with each
modifier:

| Modifier | Same class | Same package | Subclass | Anywhere |
|---|---|---|---|---|
| `private` | yes | no | no | no |
| *(none)*: package-private | yes | yes | no | no |
| `protected` | yes | yes | yes | no |
| `public` | yes | yes | yes | yes |

Each row allows everything that the row before it allows, and more.

With no modifier, a member is **package-private**, not public. This surprises
people who expect "no modifier" to mean "open to everyone".

`protected` is the unusual one. It means package-private **plus** subclasses,
even subclasses in other packages. So `protected` is not "more private than
package-private", as the table shows.

The compiler checks access. If you break an access rule, you get a
compile-time error, not a failure while the program runs:

```text
$ javac Peek.java
Peek.java:3: error: celsius has private access in T
    System.out.println(t.celsius);
                        ^
1 error
```

### Encapsulation

To make fields `private` and give outside code methods instead is called
**encapsulation**. Other code calls `getCelsius()` and `setCelsius(...)`, and
does not touch the field. The class stays in control of its own data. Later, a
setter can reject impossible values. The class can also change how it stores
the temperature, and no caller has to change. Methods named `getX` and `setX`
are called **getters** and **setters**.

## static and final

The two keywords do different jobs:

- `static` means that it belongs to the class, not to one object. There is one
  copy, shared by all objects, and you can use it without an object.
  `Math.max(1, 2)` calls a static method on the class `Math` itself.
- `final` means that it cannot be given a new value after the first one.
- `static final` makes a **constant**. By convention, its name is in
  `UPPER_SNAKE_CASE`, such as `Math.PI` or `Integer.MAX_VALUE`.

A variable of a reference type holds a link to an object. For such a variable,
`final` stops **reassignment** (pointing it at a new object). It does not stop
**mutation** (changing the object). You can still add items to a `final List`.
The variable always points at the same list, but the list itself can change.
The exam often tests this difference:

```java
import java.util.ArrayList;
import java.util.List;

public class FinalList {
    public static void main(String[] args) {
        final List<String> names = new ArrayList<>();
        names.add("Ada");            // fine: changes the list
        names.add("Bo");
        System.out.println(names);
        // names = new ArrayList<>();   would not compile: reassigns a final
    }
}
```

```output
[Ada, Bo]
```

If you remove the `//` from the last line, the compiler reports
`error: cannot assign a value to final variable names`.

## Your turn

In `Temperature.java`, write a class that shows encapsulation. It is in the
default package, so write no `package` line. The class needs:

- a `private double celsius` field (a test checks that it is private);
- a constructor that takes the celsius value;
- `public double getCelsius()` and `public void setCelsius(double)`;
- `public double toFahrenheit()`, which returns `celsius * 9.0 / 5.0 + 32`.
  So 0 °C gives 32.0, 100 °C gives 212.0, and 37 °C gives 98.6. Write `9.0`,
  not `9`, because Java drops the fraction when it divides two whole numbers
  (Silver lesson 1);
- `public static final double ABSOLUTE_ZERO = -273.15;`
- a `main` method that prints something with them. You choose what it prints.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- A package gives a class its full name and its folder: `com.example.app.Main`
  lives in `com/example/app/`.
- `import` only shortens a name, a star import covers one package, and
  `java.lang` needs no import.
- No modifier means package-private; `protected` adds subclasses in other
  packages.
- `static` belongs to the class, and `final` stops reassignment, not mutation.
  Private fields with methods give encapsulation.

Next: the Silver section starts with *Primitives, casting and operator traps*.
