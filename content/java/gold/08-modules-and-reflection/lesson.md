---
title: Modules, annotations and reflection
summary: What module-info declares, why an annotation needs a retention policy to be seen at run time, and the reflection that frameworks use.
order: 8
files: [Meta.java]
run: javac Meta.java && java Meta
hints:
  - "`@Retention(RetentionPolicy.RUNTIME)` is the whole lesson: without it the annotation is discarded and reflection cannot see it. The default is CLASS, which is not enough."
  - "`@Target(ElementType.METHOD)` restricts where it may be written; the test checks a method annotation is found."
  - "`methodsWith` loops over `type.getDeclaredMethods()` and keeps those where `m.isAnnotationPresent(Marked.class)`. Sort the names, because reflection does not promise an order."
  - "`describeAnnotation` reads an element from the annotation instance: `m.getAnnotation(Marked.class).value()`."
---

## What you'll learn

Tools such as JUnit find and call your methods by themselves. This lesson shows
how, and the exam asks about retention and module rules.

After this lesson you can:

- read a `module-info.java` with `requires`, `exports` and `opens`;
- declare an annotation with a retention policy and a target;
- find methods and annotations with reflection;
- say why an annotation can be invisible at run time.

Builds on: lesson 1, *Generics and wildcards* (`Class<?>`), and lesson 2, *The
collections framework* (lists).

This lesson covers modules, annotations and reflection. It does not cover file
access (lesson 7, *Files, paths and NIO.2*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **framework** | a library that calls your code, such as JUnit or Spring |
| **module** | a named group of packages, described by `module-info.java` (Java 9) |
| **`requires`** | a module this one depends on |
| **`exports`** | a package other modules may use, at compile and run time |
| **`opens`** | a package reflection may reach into |
| **strong encapsulation** | code outside the module cannot reach a public class in a package that is not exported |
| **unnamed module** | where code without `module-info.java` goes; it reads everything |
| **annotation** | metadata attached to code, such as `@Override`; does nothing by itself |
| **metadata** | data about the code rather than part of what it does |
| **element** | a value an annotation carries, declared like a method: `String value()` |
| **`value` element** | the one element that may be given without its name: `@Marked("first")` |
| **retention policy** | how long an annotation survives: `SOURCE`, `CLASS` (the default) or `RUNTIME` |
| **meta-annotation** | an annotation on an annotation's declaration, such as `@Retention` |
| **target** | where an annotation may be written, such as on methods |
| **reflection** | a program examining and calling its own classes by name while it runs |
| **`Class` object** | the run-time representation of a class |
| **`Class<?>`** | a class object for some unknown class |
| **declared** vs **public methods** | this class's own, private included / public ones, inherited included |
| **invoke** | call a method through reflection |
| **compile-time safety** | mistakes caught by `javac`; reflection gives this up |
| **flaky** | passes or fails depending on chance, such as an unpromised order |
| **serialiser** | a library that turns objects into text or bytes, such as Jackson |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Meta.java && java Meta` | builds and runs this lesson's file |

### Java keywords, classes and methods

| Name | What it does |
|---|---|
| `module com.example.app { requires ...; exports ...; opens ...; }` | a module declaration |
| `@interface Marked { String value() default ""; }` | declares an annotation |
| `@Retention(RetentionPolicy.RUNTIME)` | keeps the annotation for reflection |
| `@Target(ElementType.METHOD)` | allows it only on methods |
| `@Marked("first")`, `@Marked(label = "x")`, `@Marked` | set `value`; set a named element; use the defaults |
| `@Test` | JUnit's annotation for a test method |
| `obj.getClass()`, `SomeClass.class` | the `Class` object |
| `type.getDeclaredMethods()`, `type.getMethods()` | this class's methods; public ones, inherited too |
| `type.getDeclaredMethod("one")` | one method by name |
| `m.getName()` | the method's name |
| `m.isAnnotationPresent(Marked.class)` | `true` if it carries that annotation |
| `m.getAnnotation(Marked.class).value()` | reads the annotation's element |
| `m.invoke(obj, args)` | calls the method on `obj` |
| `Collections.sort(list)` | sorts a list, because reflection promises no order |

### Errors

| Error | Means |
|---|---|
| `NoSuchMethodException` | no method of that name, from `getDeclaredMethod` |
| *(no error at all)* | an annotation without `RUNTIME` retention is silently invisible to reflection |
| `annotation type not applicable to this kind of declaration` | an annotation used where its `@Target` forbids |

---

Frameworks use these three features much more than application code does. A
**framework** is a library that calls your code, such as JUnit or Spring. So
they explain what JUnit, Spring and serialisation libraries do to your classes.
**Modules** control which packages other code may see. **Annotations** attach
information to code. **Reflection** lets a program inspect and call classes it
has never seen.

## Modules

Java 9 added modules on top of packages. A **module** is a named group of
packages. A file called `module-info.java`, at the root of the source tree,
describes it. The module declares what it shows to others and what it needs:

```java
module com.example.app {
    requires java.net.http;          // what I depend on
    exports com.example.api;         // what others may use
    opens com.example.model;         // what reflection may reach
}
```

Three ideas are worth knowing:

- **Strong encapsulation.** Code outside the module cannot reach a public class
  in a package that is not listed in `exports`. Before modules, `public` meant
  public to everyone.
- **`exports` is for compile time and run time; `opens` is for reflection.**
  Frameworks that inspect your classes need `opens`. That is why adding modules
  to an old project breaks Jackson or Hibernate until you open the right
  packages.
- **The classpath still works.** Code without `module-info.java` goes into the
  *unnamed module*, which reads everything. So you can ignore modules
  completely, and most people do.

## Annotations

An **annotation** is **metadata**: data about the code, not part of what it
does. It does nothing by itself, but tools and frameworks can look for it. You
have written some already: `@Override` (for the compiler), `@Test` (for JUnit)
and `@FunctionalInterface`. You declare an annotation with `@interface`. Its
**elements** look like methods with no body, and may have a `default`. Here is a
declaration:

```java
@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.METHOD)
@interface Marked {
    String value() default "";
}
```

The **retention policy** decides how long it survives:

| | |
|---|---|
| `SOURCE` | discarded by the compiler — `@Override`, `@SuppressWarnings` |
| `CLASS` | in the class file, not loaded — **the default** |
| `RUNTIME` | visible to reflection |

The default is a trap. If you want to read an annotation at run time but forget
`RUNTIME`, the annotation is not there, and nothing warns you.

`@Retention` and `@Target` are annotations too, placed on the declaration of an
annotation. These are called **meta-annotations**. The **target**,
`@Target(ElementType.METHOD)`, says where `Marked` may be written. Putting it on
a class would be a compile error.

To use it, write `@Marked("first")`, which sets `value` to `"first"`. The
**`value` element** is special, because you may give it without its name. Any
other element is written by name, as in `@Marked(label = "x")`. `@Marked` alone
uses the default, here `""`.

## Reflection

**Reflection** means that a program looks at its own structure while it runs. It
asks a class for its methods and fields, reads their annotations, and calls
them. It does this by name, not through code written in advance.

```java
Class<?> type = obj.getClass();
type.getDeclaredMethods();
method.isAnnotationPresent(Marked.class);
method.invoke(obj, args);
```

These are calls in sequence. At run time, a `Class` object represents each
class. You get it with `obj.getClass()` or `SomeClass.class`. `Class<?>` means
"a class object for some unknown class". `getDeclaredMethods()` returns
`Method` objects. A `Method` can report its name (`getName()`) and annotations
(`isAnnotationPresent`, `getAnnotation`), and you can call it with `invoke`.
`getDeclaredMethod("one")` finds one by name and throws `NoSuchMethodException`
if there is none.

JUnit uses reflection to find your `@Test` methods. Spring uses it to connect
beans (the objects it manages), and serialisers use it to read fields.
Reflection costs speed and gives up **compile-time safety**: `javac` cannot
catch the mistakes. It is the right tool when your code must work on classes it
has never seen.

`getDeclaredMethods` returns the **declared methods**: this class's own,
including private ones. `getMethods` returns the **public methods**, including
inherited ones. Neither promises an order, so code that depends on one is
**flaky**: it passes or fails by chance.

## Run

```java
import java.lang.annotation.*;
import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Reflect {
    @Retention(RetentionPolicy.RUNTIME) @Target(ElementType.METHOD) @interface Kept {}
    @Target(ElementType.METHOD) @interface Dropped {}       // CLASS retention, the default

    static class Job {
        @Kept public void a() {}
        @Dropped public void b() {}
        private void c() {}
    }

    public static void main(String[] args) {
        List<String> seen = new ArrayList<>();
        for (Method m : Job.class.getDeclaredMethods()) {
            String name = m.getName();
            if (m.isAnnotationPresent(Kept.class)) name += "+Kept";
            if (m.isAnnotationPresent(Dropped.class)) name += "+Dropped";
            seen.add(name);
        }
        Collections.sort(seen);              // no promised order: sort first
        System.out.println(seen);
    }
}
```

```output
[a+Kept, b, c]
```

Here is how the output comes about:

- `@Kept` has `RUNTIME` retention, so it is found on `a`.
- `b` has `@Dropped` in the source, but reflection cannot see it. `@Dropped` has
  the default `CLASS` retention: it is stored in the class file but not loaded.
  So `isAnnotationPresent` returns `false`.
- The private `c` is listed, because `getDeclaredMethods` includes private
  methods.

## Your turn

In `Meta.java`:

Declare the following inside the `Meta` class. The tests use the names
`Meta.Marked` and `Meta.Sample`.

- `@interface Marked` with a `String value() default ""`, kept at run time and
  allowed on methods.
- `public static class Sample` with three public methods: `one()` marked
  `@Marked("first")`, `two()` marked `@Marked` with no value, and `three()` with
  no annotation.
- `public static List<String> methodsWith(Class<?> type)`, which returns the
  names of the declared methods of `type` that have `@Marked`, sorted
  alphabetically. For `Sample` that is `["one", "two"]`. A class with none, such
  as `String`, gives an empty list.
- `public static String describeAnnotation(Class<?> type, String methodName)`,
  which returns the annotation's value for that method. It returns `"none"` when
  the method has no `@Marked`, when the value is the empty default, or when no
  method has that name. If you use `getDeclaredMethod`, catch
  `NoSuchMethodException`.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- `requires` names a dependency, `exports` shares a package, and `opens` allows
  reflection.
- An annotation needs `RUNTIME` retention to be read at run time, and `@Target`
  limits where it goes.
- Reflection finds and calls methods by name through a `Class` object.
- The default retention, `CLASS`, is invisible to reflection.

Next: the Gold practice exam covers the whole section.
