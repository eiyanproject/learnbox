---
title: Generics and wildcards
summary: Type parameters, erasure and its limits, and the PECS rule that tells you which wildcard to write.
order: 1
files: [Boxes.java]
run: javac Boxes.java && java Boxes
hints:
  - "`Box<T>` holds one value: a constructor, `get()`, and `set(T)`. The type parameter goes after the class name."
  - "`sumAll(List<? extends Number> values)` - `? extends` lets you READ Numbers out of a list of Integer or Double. You cannot add to it."
  - "`addNumbers(List<? super Integer> target)` - `? super` lets you WRITE Integers into a list of Integer, Number or Object."
  - "`firstOrDefault` is a generic METHOD: the `<T>` goes before the return type, as in `public static <T> T firstOrDefault(List<T> list, T fallback)`."
---

## What you'll learn

A list should hold one kind of thing, such as only names. Generics let the
compiler check that for you, and the exam tests where the checks stop.

After this lesson you can:

- write a generic class and a generic method;
- say what erasure removes, and what you cannot do because of it;
- choose between `? extends` and `? super` with the PECS rule;
- use a bound to call methods on a type parameter.

Builds on: Silver lesson 6, *Inheritance, overriding and interfaces* (subtypes
and interfaces), and Silver lesson 8, *Wrappers, autoboxing and dates* (boxing).

This lesson covers generic types, wildcards and bounds. It does not cover the
collection classes (lesson 2, *The collections framework*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **generics** | classes and methods with type parameters, checked by the compiler |
| **raw type** | a generic class used without its type parameter, such as plain `List`; unsafe |
| **generic class** | a class with a type parameter: `class Box<T>` |
| **type parameter** | the placeholder in angle brackets, such as `T`, `E`, `K`, `V` |
| **type argument** | the real type filled in at each use: the `String` in `Box<String>` |
| **diamond** (`<>`) | `new Box<>()`: let the compiler fill in the type argument |
| **erasure** | type arguments exist only at compile time. At run time `Box<String>` and `Box<Integer>` are one class |
| **reified** | keeps its type arguments at run time, as in C#. Java generics are not reified |
| **call site** | the place in code where a method is called; erased casts are inserted there |
| **subtype** | `Integer` is a subtype of `Number` |
| **invariance** | `List<Integer>` is not a `List<Number>`, even though `Integer` is a `Number` |
| **wildcard** (`?`) | "some unknown type" |
| **upper-bounded wildcard** | `? extends Number`: `Number` or any subclass; you can read elements but not add them |
| **lower-bounded wildcard** | `? super Integer`: `Integer` or any parent; write `Integer`s in |
| **PECS** | Producer Extends, Consumer Super: which wildcard to use |
| **producer** / **consumer** | a parameter you read values from / write values into |
| **capture** (`CAP#1`) | the compiler's name for the unknown type a `?` stands for |
| **generic method** | a method with its own type parameter, written before the return type |
| **bound** | `T extends Comparable<T>`: what `T` must be, and so what you may call on it |
| **`Comparable`** | the interface for things with a natural order, via `compareTo` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Boxes.java && java Boxes` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `class Box<T> { T get(); void set(T v); }` | a generic class |
| `Boxes.Box<String>` | a nested generic class used from outside |
| `List<String> names` | a list that can only hold strings |
| `List<? extends Number> values` | read `Number`s from any list of numbers |
| `List<? super Integer> target` | add `Integer`s to a list of `Integer`, `Number` or `Object` |
| `static <T> T firstOrDefault(List<T> list, T fallback)` | a generic method |
| `<T extends Comparable<T>> T max(List<T> list)` | a bounded generic method |
| `<T extends Number & Comparable<T>>` | two bounds |
| `a.compareTo(b)` | negative if `a` comes first, 0 if equal, positive if after |
| `n.doubleValue()` | any `Number` as a `double` |
| `List.of(1, 2.5, 3L)` | an unchangeable list of those values |
| `Collections.copy(dest, src)` | PECS in the standard library |
| `@SuppressWarnings({"rawtypes", "unchecked"})` | hides the warnings about raw types |
| `getClass()` | the object's run-time class |

### Errors

| Error | Means |
|---|---|
| `ClassCastException` | a cast failed at run time, the problem generics prevent |
| `incompatible types: List<Integer> cannot be converted to List<Number>` | invariance |
| `incompatible types: int cannot be converted to CAP#1` | tried to add to a `? extends` list |
| `IllegalArgumentException` | `largest` on an empty list |

---

**Generics** let the compiler find type errors before the program runs. Before
Java 5 added them, every collection held `Object`. Every read needed a cast,
and the cast might fail. That old style still compiles today. It is called a
**raw type**: a generic class used without its type parameter.

```java
import java.util.*;

public class Raw {
    @SuppressWarnings({"rawtypes", "unchecked"})
    public static void main(String[] args) {
        List names = new ArrayList();      // no type parameter: holds Object
        names.add("Ada");
        names.add(42);                     // nothing stops this
        for (Object o : names) {
            try {
                String s = (String) o;     // the cast that every read needed
                System.out.println(s.toUpperCase());
            } catch (ClassCastException e) {
                System.out.println("ClassCastException at run time");
            }
        }
    }
}
```

```output
ADA
ClassCastException at run time
```

The mistake was putting a number into a list of names. It happened on one line,
but it showed up later, on a different line, while the program ran. With
`List<String> names`, the line `names.add(42)` does not compile. So the error
is on the line that is really wrong, and reading needs no cast. That is the
main purpose of generics. (`@SuppressWarnings` hides the compiler's warnings
about raw types. The warnings exist because raw types are unsafe.)

A **generic class** has a **type parameter**, written in angle brackets after
the class name. It stands for a type that the user of the class chooses:

```java
class Box<T> {
    private T value;
    T get() { return value; }
    void set(T value) { this.value = value; }
}
```

`T` is a placeholder. Each use fills it in with a **type argument**, as in
`Box<String>` or `Box<Integer>`. In a `Box<String>`, `get()` returns a `String`
and `set` accepts only a `String`. To read a generic class, replace `T` with
the type argument in your head. For `Box<String>`, the compiler checks your
code as if you had written:

```java
class Box {                    // Box<String>, as the compiler checks it
    private String value;
    String get() { return value; }
    void set(String value) { this.value = value; }
}
```

This is only the compile-time view. At run time there is one `Box` class, and
it holds an `Object` (the next section explains why). By convention, a type
parameter is one capital letter: `T` for type, `E` for element, `K` and `V`
for key and value. A type argument must be a reference type, so you write
`Box<Integer>` and never `Box<int>`. Boxing converts each `int` to an
`Integer` for you.

In `new Box<>()`, the empty angle brackets are the **diamond**. The compiler
fills in the type argument from the declared type of the variable.

## Erasure, and what it costs

Generics exist only at compile time. The compiler checks your types and then
**erases** them, which is called **erasure**. At run time, `Box<String>` and
`Box<Integer>` are the same class. The exam asks about three results of this:

- `new T()` is impossible, because there is no `T` at run time.
- `new T[10]` is impossible for the same reason.
- `obj instanceof List<String>` does not compile when `obj` is an `Object`.
  `obj instanceof List<?>` does.

Erasure lets generic code work with older code that has no generics. It is
also why Java generics cannot do everything that **reified** generics can.
Reified generics keep the type arguments at run time, as in C#. With erasure,
the `T` inside `Box` is compiled as `Object`. At each **call site** (the place
that calls the method), the compiler inserts the casts for you. They are the
casts that the raw-type program wrote by hand. The difference is that the
compiler has already proved that they cannot fail.

## Wildcards, and PECS

An `Integer` is a subtype of `Number`, but a `List<Integer>` is **not** a
`List<Number>`. If it were, you could add a `Double` through the `List<Number>`
variable, and the original list would be broken:

```java
List<Integer> ints = new ArrayList<>();
List<Number> nums = ints;      // if this compiled...
nums.add(2.5);                 // ...a Double would now be in ints
```

So the compiler refuses the second line:
`incompatible types: List<Integer> cannot be converted to List<Number>`. This
rule is called **invariance**. Two versions of a generic type with different
type arguments are unrelated. This is true even when one argument is a subtype
of the other.

That is safe, but too strict for a method that only *reads* numbers from any
list of numbers. A **wildcard**, written `?`, means "some unknown type". It
gives back that freedom safely:

```java
double sum(List<? extends Number> values)   // read Numbers out
void fill(List<? super Integer> target)     // write Integers in
```

These are two method headers. `? extends Number` is an **upper-bounded
wildcard**, and `? super Integer` is a **lower-bounded wildcard**.
`List<? extends Number>` means "a list of some type that is `Number` or a
subclass of it". `List<Integer>`, `List<Double>` and `List<Number>` all match.
`List<? super Integer>` means "a list of some type that is `Integer` or a parent
of it". `List<Integer>`, `List<Number>` and `List<Object>` all match.

**PECS** means Producer Extends, Consumer Super. A parameter that *produces*
values for you to read is a **producer**: use `extends`. A parameter that
*consumes* values that you put in is a **consumer**: use `super`.

The limits follow from the same reason. With `? extends Number`, the list might
be a `List<Double>`. So the compiler must refuse an `Integer`: you can read but
not write. With `? super Integer`, the list might be a `List<Object>`. So the
only type you can be sure of when you read is `Object`.

The compiler's message for the refused write is hard to read, so learn to
recognise it. `values.add(1)` on a `List<? extends Number>` gives:

```text
error: incompatible types: int cannot be converted to CAP#1
```

`CAP#1` is the compiler's name for the unknown type that the `?` stands for.
This is called **capture**. The compiler cannot prove that `1` belongs in a
list of that unknown type, so it refuses.

The standard library shows PECS in one line:
`Collections.copy(List<? super T> dest, List<? extends T> src)`. It reads from
`src` (the producer) and writes into `dest` (the consumer).

## Bounded type parameters

```java
<T extends Comparable<T>> T max(List<T> list)
```

This is a **generic method**. It has its own type parameter, `<T ...>`, written
before the return type. The compiler works out `T` from the arguments at each
call. `max(List.of(3, 9))` makes `T` an `Integer`, and
`max(List.of("a", "b"))` makes it a `String`.

The **bound**, `extends Comparable<T>`, says what you may *do* with a `T`. Here
you may call `compareTo`, the method of `Comparable` that orders two objects.
It returns a negative number if this object comes first, zero if the two are
equal, and positive if it comes after. Without the bound, `T` is only an
`Object`, and `t.compareTo(...)` does not compile. A bound uses the word
`extends` for interfaces as well as classes. A type parameter can have several
bounds joined with `&`, such as `<T extends Number & Comparable<T>>`.

## Run

```java
import java.util.ArrayList;
import java.util.List;

public class Generics {
    static class Box<T> { T value; }

    static double sum(List<? extends Number> values) {
        double total = 0;
        for (Number n : values) total += n.doubleValue();
        return total;
    }

    static void fill(List<? super Integer> target) {
        for (int i = 1; i <= 3; i++) target.add(i);
    }

    static <T extends Comparable<T>> T max(List<T> list) {
        T best = list.get(0);
        for (T t : list) if (t.compareTo(best) > 0) best = t;
        return best;
    }

    public static void main(String[] args) {
        // erased: one class at run time
        System.out.println(new Box<String>().getClass() == new Box<Integer>().getClass());
        System.out.println(sum(List.of(1, 2.5, 3L)));
        List<Object> sink = new ArrayList<>();
        fill(sink);                                 // a List<Object> consumes Integers
        System.out.println(sink);
        System.out.println(max(List.of("pear", "apple", "plum")));
    }
}
```

```output
true
6.5
[1, 2, 3]
plum
```

Here is what the output shows:

- The two `Box` objects have different type arguments but one class at run
  time. That is erasure, so the first line is `true`.
- `List.of(1, 2.5, 3L)` holds an `Integer`, a `Double` and a `Long`. All are
  `Number`s, so `sum` reads each one and calls `doubleValue()`.
- A `List<Object>` can take `Integer`s, so `fill` writes into it through
  `? super Integer`.
- Strings compare in alphabetical order, so `plum` is the largest of the three.

## Your turn

In `Boxes.java`:

- `public static class Box<T>`, nested inside `Boxes` (the tests write
  `Boxes.Box<String>`). Its constructor takes the starting value. `get()`
  returns the value, and `set(T)` replaces it.
- `public static double sumAll(List<? extends Number> values)`, which returns
  the total of the values as a `double`, or `0.0` for an empty list. It must
  accept a `List<Integer>` and a `List<Double>`.
- `public static void addNumbers(List<? super Integer> target, int count)`,
  which adds the whole numbers 1 to `count`, in order, to the end of `target`.
  It must accept a `List<Integer>` and wider lists such as a `List<Number>`.
- `public static <T> T firstOrDefault(List<T> list, T fallback)`, which returns
  the first element, or `fallback` for an empty list.
- `public static <T extends Comparable<T>> T largest(List<T> list)`, which
  returns the largest element by `compareTo`. It works for any comparable type:
  `{3, 9, 4}` gives `9`, and `{"apple", "pear", "fig"}` gives `"pear"`. An
  empty list throws `IllegalArgumentException`.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- A generic class or method has a type parameter, and each use fills it with a
  reference type.
- Erasure removes type arguments at run time, so `new T()` and `new T[10]` are
  impossible.
- Generic types are invariant. Use `? extends` to read from a producer, and
  `? super` to write to a consumer.
- A bound such as `T extends Comparable<T>` lets you call its methods on a `T`.

Next: lesson 2, *The collections framework*, covers lists, sets and maps.
