---
title: Wrappers, autoboxing and dates
summary: The object versions of the primitives, the cache that makes == give wrong answers, var, records, and the immutable date API.
order: 8
files: [Core.java]
run: javac Core.java && java Core
hints:
  - "`boxedEquals` must use `.equals()`. Java caches Integer values from -128 to 127, so == is true in that range and false outside it. The test uses 1000 on purpose."
  - "`safeUnbox` takes an Integer that may be null. Returning `value` directly throws NullPointerException on unboxing, so check for null first."
  - "`daysBetween` uses `java.time.temporal.ChronoUnit.DAYS.between(a, b)`."
  - "`Point` is a record. `record Point(int x, int y) {}` gives you the constructor, the accessors `x()` and `y()`, `equals`, `hashCode` and `toString`."
---

## What you'll learn

Every Java program uses a few core library types, and each one hides a trap
that compiles but fails later. The Silver exam tests them.

After this lesson you can:

- explain autoboxing and compare wrapper objects correctly;
- use `var` for local variables;
- declare a record and add checks to it;
- create and change dates with `java.time`.

Builds on: lesson 2, *Strings, immutability and StringBuilder* (`equals` and
immutability), and lesson 7, *Exceptions, finally and try-with-resources*.

This lesson covers wrappers, `var`, records and dates. It does not cover
collections such as `ArrayList` and `HashMap` in depth (Gold lesson 2,
*Collections*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **core library** (API) | the classes that every Java program can use |
| **wrapper class** | the object form of a primitive: `Integer`, `Double`, `Character`, `Boolean` |
| **autoboxing** / **unboxing** | Java converts a primitive to a wrapper / back by itself |
| **integer cache** | boxed values from -128 to 127 are shared objects, so `==` seems to work |
| **identity** vs **content** | the same object (`==`) vs the same value (`equals`) |
| **`null`** | no object. Unboxing it throws an exception |
| **`var`** | tells the compiler to work out the type of a local variable from its value |
| **type inference** | the compiler works out a type. The type is still fixed at compile time |
| **dynamic typing** | the type of a variable changes at run time. Java does not do this, even with `var` |
| **initialiser** | the value that a variable is declared with |
| **record** | a short class that holds data: fields, constructor, accessors, `equals`, `hashCode`, `toString` |
| **component** | one of the values that a record holds, such as `x` in `Point(int x, int y)` |
| **canonical constructor** | the constructor that takes every component, in order |
| **accessor** | the method that reads a component: `x()`, with no `get` prefix |
| **`hashCode`** | the number that hash collections use to find an object. Equal objects must have the same one |
| **compact constructor** | a record constructor without a parameter list, used for checks |
| **immutable** | cannot change. `java.time` methods return new values |
| **`java.time`** | the modern date and time API |
| **local date/time** | a date or time as on a wall clock, with no time zone |
| **`Duration`** / **`Period`** | an amount of time in seconds / in years, months and days |
| **ISO 8601** | the date format `2026-09-24`. `PT2H` and `P1M` are its durations |
| **1-based months** | in `java.time`, January is 1. The old `Calendar` used 0 |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `jshell` | try one line, such as `Integer a = 1000, b = 1000; a == b` |
| `javac Core.java && java Core` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `Integer boxed = 5;`, `int back = boxed;` | autoboxing and unboxing |
| `a.equals(b)` | compares the values of two `Integer`s |
| `maybe.intValue()` | what unboxing calls behind the scenes |
| `map.get(key)` | returns `null` for a missing key, which then fails to unbox |
| `var names = new ArrayList<String>();` | `names` is an `ArrayList<String>` |
| `record Point(int x, int y) {}` | declares a record |
| `p.x()`, `new Point(1, 2)` | an accessor; the canonical constructor |
| `Point { if (x < 0) throw ...; }` | a compact constructor |
| `LocalDate.of(2026, 9, 24)` | a date |
| `d.plusDays(10)`, `plusWeeks(n)` | a new, later date |
| `d.getDayOfWeek()` | the weekday, such as `THURSDAY` |
| `LocalTime`, `LocalDateTime` | a time of day; a date and time |
| `ChronoUnit.DAYS.between(a, b)` | days from `a` to `b`, negative if `b` is earlier |
| `Math.sqrt(x)` | the square root |

### Errors

| Error | Means |
|---|---|
| `NullPointerException` | unboxing `null`, or calling any method on `null` |
| `incompatible types: int cannot be converted to ArrayList<String>` | a `var` variable is still its inferred type |
| `IllegalArgumentException` | thrown by a compact constructor to reject invalid values |

---

This lesson covers four parts of the core library that every Java program uses
and the Silver exam tests:

- the wrapper classes, and the automatic conversions that make `==` behave
  badly;
- `var`, for shorter declarations;
- records, for small data classes;
- the `java.time` date API.

Each one hides a trap, so each section includes its trap.

## The wrappers

Every primitive has a matching object type: `int`/`Integer`, `double`/`Double`,
`char`/`Character`, `boolean`/`Boolean`, and so on. These are the **wrapper
classes**. Collections hold objects and not primitives, so a wrapper is how an
`int` goes into a `List`.

**Autoboxing** converts a primitive into its wrapper by itself, and
**unboxing** converts back:

```java
Integer boxed = 5;       // autoboxing
int back = boxed;        // unboxing
```

The exam tests two traps here:

```java
Integer a = 127, b = 127;
a == b          // true

Integer c = 1000, d = 1000;
c == d          // false
```

These are fragments. The comments give the value of each expression, and the
last program in this lesson prints them.

An `Integer` is an object, so `==` compares references, as it does with
`String` (lesson 2). Java caches boxed integers from -128 to 127. Boxing any
value in this range gives the same shared object every time, so `==` seems to
work for small numbers. Above the range, each boxing creates a new object, and
`==` gives false. Use `equals`, which compares the values.

```java
Integer maybe = null;
int n = maybe;           // NullPointerException, on the unboxing
```

Unboxing `null` throws an exception, although the line looks like a plain
assignment. The compiler adds a method call, `maybe.intValue()`, to unbox. A
method call on `null` is what `NullPointerException` means. Any arithmetic on
an `Integer` that may be `null` has this risk. So does
`int count = map.get(key);` when the key is missing, because `get` then returns
`null`. Check for `null` before you unbox.

## var

```java
var names = new ArrayList<String>();    // inferred as ArrayList<String>
```

`var` (Java 10) lets the compiler work out the type of a local variable from
the value you give it. So you do not write the type twice. This is **type
inference**, not dynamic typing. The type is fixed at compile time, as if you
had written it. To assign a different type later is still an error.
`var names = ...` in the preceding line *is* an `ArrayList<String>`. So
`names = 5;` fails with
`incompatible types: int cannot be converted to ArrayList<String>`.

You can use `var` only for a local variable that has an initialiser. You cannot
use it for fields, method parameters or return types. You cannot write
`var x = null`, because `null` gives no type to infer. You cannot write `var x;`
with no value. Use `var` where the type is clear from the right-hand side. Where
it is not clear, write the type, to help the reader.

## Records

```java
record Point(int x, int y) {}
```

A **record** (Java 16) is a class whose job is to hold some data. Compare the
one line with the ordinary class that does about the same job:

```java
final class Point {
    private final int x;
    private final int y;

    Point(int x, int y) { this.x = x; this.y = y; }

    int x() { return x; }
    int y() { return y; }

    @Override public boolean equals(Object o) {
        return o instanceof Point p && p.x == x && p.y == y;
    }
    @Override public int hashCode() { return 31 * x + y; }
    @Override public String toString() { return "Point[x=" + x + ", y=" + y + "]"; }
}
```

That one line gives you a final class with:

- private final fields;
- a canonical constructor, which takes every component in order:
  `new Point(1, 2)`;
- accessors named `x()` and `y()`, with no `get` prefix;
- `equals`, `hashCode` and `toString`.

Records are immutable and cannot extend a class. They can implement interfaces
and can have extra methods of their own. `hashCode` is the number that hash
collections such as `HashMap` use to find an object. Equal objects must have
equal hash codes, and the record guarantees this.

To add checks, use a compact constructor:

```java
record Point(int x, int y) {
    Point {
        if (x < 0) throw new IllegalArgumentException();
    }
}
```

A **compact constructor** has no parameter list. Its body runs before Java
assigns the fields, and you can already use the parameters by their component
names. Java does the assignments by itself afterwards. Put your checks here, so
that an invalid `Point` can never exist.

## java.time

```java
LocalDate d = LocalDate.of(2026, 9, 24);
LocalDate later = d.plusDays(10);       // a NEW date; d is unchanged
```

This is a fragment. The `java.time` package (Java 8) is the modern date and time
API. Every type in it is **immutable**, so every method returns a new value. If
you ignore the return value, you make the same mistake as with `String`. The
exam expects these types:

| Type | Holds | Example |
|---|---|---|
| `LocalDate` | a date, no time or time zone | `2026-09-24` |
| `LocalTime` | a time of day | `14:30` |
| `LocalDateTime` | both | `2026-09-24T14:30` |
| `Duration` | an amount of time in seconds and nanoseconds | `PT2H` (2 hours) |
| `Period` | an amount of time in years, months and days | `P1M` (1 month) |

"Local" means no time zone: a date or time as on a wall clock.
`ChronoUnit.DAYS.between(a, b)` counts the days from `a` to `b`. The result is
negative if `b` is earlier than `a`.

Months start at 1, unlike the old `Calendar` API, where January was month 0. So
`LocalDate.of(2026, 9, 24)` really is 24 September.

## All four traps in one program

Predict each line, and then check. You can also try one line in `jshell`, for
example `Integer a = 1000, b = 1000; a == b`.

```java
import java.time.LocalDate;

public class CoreApis {
    record Point(int x, int y) {}

    public static void main(String[] args) {
        Integer a = 127, b = 127, c = 1000, d = 1000;
        System.out.println((a == b) + " " + (c == d) + " " + c.equals(d));

        Integer maybe = null;
        try {
            int n = maybe;
        } catch (NullPointerException e) {
            System.out.println("unboxing null threw");
        }

        Point p = new Point(1, 2);
        System.out.println(p + " " + p.x() + " " + p.equals(new Point(1, 2)));

        LocalDate day = LocalDate.of(2026, 9, 24);
        day.plusDays(10);                        // result ignored: day is unchanged
        System.out.println(day + " " + day.plusDays(10) + " " + day.getDayOfWeek());
    }
}
```

```output
true false true
unboxing null threw
Point[x=1, y=2] 1 true
2026-09-24 2026-10-04 THURSDAY
```

Here is what each line of output shows:

1. `127` is in the cache, so `a == b` is true. `1000` is not, so `c == d` is
   false, but `equals` is true.
2. Unboxing `null` threw an exception.
3. The record printed itself with the generated `toString`, and `equals`
   compared the values.
4. `day.plusDays(10)` on its own line did nothing to `day`. Only the second
   call, whose result is printed, shows the later date.

## Your turn

In `Core.java`, write:

- `public static boolean boxedEquals(Integer a, Integer b)`, which compares the
  content and not the identity. The tests use 1000, outside the cache.
- `public static int safeUnbox(Integer value, int fallback)`, which returns the
  value, or the fallback when the value is `null`.
- `public static long daysBetween(LocalDate a, LocalDate b)`, which returns the
  number of days from `a` to `b`. From 1 September to 11 September is `10`, the
  reverse is `-10`, and from 1 January to 1 February is `31`.
- `public static LocalDate addWeeks(LocalDate date, int weeks)`, which returns a
  new date that many weeks later. `date` itself must not change.
- a `record Point(int x, int y)` declared **inside** the `Core` class (the
  tests use it as `Core.Point`). It has a `double distanceFromOrigin()` method
  that returns the square root of `x * x + y * y`. So `new Point(3, 4)` gives
  `5.0`. `Math.sqrt` calculates square roots.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- Autoboxing converts between primitives and wrappers. Compare wrappers with
  `equals`, and check for `null` before you unbox.
- `var` infers the type of a local variable with an initialiser, and the type
  stays fixed.
- A record gives a constructor, accessors, `equals`, `hashCode` and `toString`.
  A compact constructor adds checks.
- `java.time` values are immutable, and months start at 1.

Next: the first Silver practice paper, *Paper 1: types, operators and flow*.
