---
title: Streams
summary: A pipeline has a source, intermediate operations and one terminal operation. Nothing happens until the terminal operation runs.
order: 4
files: [Pipe.java]
run: javac Pipe.java && java Pipe
hints:
  - "`longNames` is filter then map then collect: `items.stream().filter(s -> s.length() > n).map(String::toUpperCase).collect(Collectors.toList())`."
  - "`total` uses mapToInt(String::length).sum() - mapToInt gives an IntStream, which has sum() where a Stream<Integer> does not."
  - "`groupByLength` is `Collectors.groupingBy(String::length)`, which returns a Map<Integer, List<String>>."
  - "`firstMatching` returns an Optional: `stream().filter(test).findFirst()`. Do not call .get() on it - return the Optional itself."
---

## What you'll learn

Much code filters, changes and collects the items of a list. A stream writes
that as named steps, and the exam asks what runs, and when.

After this lesson you can:

- build a pipeline with intermediate operations and one terminal operation;
- say why a stream is lazy and can be used only once;
- use primitive streams to add up numbers;
- group and join results with collectors.

Builds on: lesson 3, *Lambdas and functional interfaces*, and lesson 2,
*The collections framework* (lists and maps).

This lesson covers streams and collectors. It does not cover `Optional` in
detail (lesson 5, *Optional, and the absence of a value*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **stream** | a pipeline of steps over a source; it holds no data of its own |
| **source** | where a stream's elements come from, such as a list |
| **pipeline** | a source, any number of intermediate operations, and one terminal operation |
| **intermediate operation** | returns a new stream: `filter`, `map`, `sorted`... |
| **terminal operation** | produces the result and ends the stream: `collect`, `count`, `forEach`... |
| **lazy** | nothing happens until a terminal operation runs |
| **short-circuit** | stop as soon as the answer is known, as `findFirst` does |
| **one at a time** | usually, each element goes through every step before the next element starts |
| **consumed once** | a stream cannot be used again after its terminal operation |
| **external iteration** | your loop pulls each element out itself |
| **internal iteration** | you hand the operations to the library and it does the looping |
| **side effect** | a change outside the pipeline, such as printing |
| **flatten** | turn a stream of streams into one stream (`flatMap`) |
| **reduce** (fold) | combine all elements into one value, starting from a first value |
| **identity** | the starting value of a reduce, such as 0 for adding |
| **primitive stream** | `IntStream`, `LongStream`, `DoubleStream`: hold plain numbers and have `sum()` |
| **boxing** | wrapping `int`s as `Integer` objects; primitive streams avoid it |
| **`Optional`** | a box holding one value or nothing, instead of `null` (Gold lesson 5) |
| **collector** | how to gather a stream's elements into a final result |
| **downstream collector** | what to do with each group in `groupingBy`, such as count it |
| **partition** | split into exactly two groups, `true` and `false` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Pipe.java && java Pipe` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `items.stream()` | starts a stream over a collection |
| `filter(Predicate)` | keeps the elements that pass |
| `map(Function)` | transforms each element |
| `flatMap(Function)` | maps each element to a stream and joins them |
| `distinct()`, `sorted()`, `limit(n)`, `skip(n)` | remove repeats; sort; take the first `n`; drop the first `n` |
| `peek(Consumer)` | looks at each element as it passes, for debugging |
| `collect(Collectors...)` | gathers into a collection, map or string |
| `forEach(Consumer)` | does something with each element |
| `reduce(identity, op)` | folds to one value |
| `count()`, `anyMatch`, `allMatch`, `noneMatch` | how many; does any / every / no element pass |
| `findFirst()`, `findAny()`, `min`, `max` | return an `Optional` |
| `mapToInt(String::length)` | an `IntStream` of lengths |
| `sum()`, `average()`, `summaryStatistics()` | on primitive streams; `average()` gives an `OptionalDouble` |
| `Collectors.toList()`, `toSet()` | into a list; into a set |
| `Collectors.joining(", ")` | joins strings with that separator |
| `Collectors.groupingBy(String::length)` | a `Map<Integer, List<String>>` of length to words |
| `groupingBy(f, TreeMap::new, Collectors.counting())` | the same into a `TreeMap`, counting each group |
| `Collectors.partitioningBy(p)` | a `Map<Boolean, List<...>>` |
| `optional.orElse("none")` | the value, or `"none"` if empty |

### Errors

| Error | Means |
|---|---|
| `IllegalStateException: stream has already been operated upon or closed` | a stream was used twice |
| `cannot find symbol: method sum()` | `sum()` called on a `Stream<Integer>`; use `mapToInt` first |
| *(no error at all)* | a pipeline with no terminal operation does nothing |

---

Most loops over a collection do a few things. They keep some elements, change
each one, and collect or add up the results. In a loop, the *how* (an empty
list, an `if`, an `add`) hides the *what*:

```java
List<String> result = new ArrayList<>();
for (String s : items) {
    if (s.length() > 3) {
        result.add(s.toUpperCase());
    }
}
```

A **stream** states only the what, as a chain of named steps:

```java
List<String> result = items.stream()      // source
    .filter(s -> s.length() > 3)          // intermediate - lazy
    .map(String::toUpperCase)             // intermediate - lazy
    .collect(Collectors.toList());        // terminal - runs everything
```

These are fragments, where `items` is a `List<String>`. Both versions make the
same list. Each part of the loop has a stream step: the `if` is `filter`,
`s.toUpperCase()` is `map`, and the empty list with `add` is `collect`. Read
the stream from top to bottom as a sentence. Take the items, keep those longer
than 3, change them to upper case, and collect them into a list.

The loop works, so why use a stream? Because the stream version:

1. **states the intent**: "filter, map, collect" are named steps. A loop makes
   you work out its purpose from the `if` and the `add`;
2. **has less to get wrong**: no empty list to remember, no counter, and no
   value that changes on each round;
3. **does not change the source**: `items` stays as it was;
4. **gives shared words**: two people who say "filter" mean the same operation.

The loop is **external iteration**: your code controls the loop and takes each
element out. The stream is **internal iteration**: you give the library the
operations, and it does the looping. This also lets the library run the steps
lazily, or in parallel.

A stream is a pipeline of steps, not a collection. It holds no data. It
describes work to do on a **source**, here the list. Each step takes a function
(a lambda or a method reference, from lesson 3) that says what to do with each
element.

## Lazy until the terminal operation

There are two kinds of operation. **Intermediate operations**, such as `filter`
and `map`, return a new stream. **Terminal operations**, such as `collect`,
`count` or `forEach`, give a result (or a side effect) and end the stream. A
**pipeline** is a source, any number of intermediate operations, and exactly one
terminal operation.

An intermediate operation only returns a new stream. Until a terminal operation
runs, no element is touched. This is called being **lazy**. This is why:

```java
items.stream().map(String::toUpperCase);    // does absolutely nothing
```

Laziness also lets a pipeline **short-circuit**, which means stopping as soon
as the answer is known. `findFirst` after a `filter` stops at the first match
and does not filter the whole list. Elements also go through the pipeline **one
at a time**. The first element goes through `filter` and `map` before the
second is looked at. Java does not filter the whole list first and then map it.
An operation such as `sorted` is the exception: it must see every element
before it passes any on.

A stream can be **consumed once**. If you use it again, it throws
`IllegalStateException` ("stream has already been operated upon or closed").
For a second pipeline, call `items.stream()` again.

## The operations worth knowing

| Intermediate | |
|---|---|
| `filter(Predicate)` | keep matches |
| `map(Function)` | transform |
| `flatMap(Function)` | flatten nested streams |
| `distinct()`, `sorted()`, `limit(n)`, `skip(n)` | |
| `peek(Consumer)` | look without consuming — for debugging |

| Terminal | |
|---|---|
| `collect(Collectors...)` | into a collection or map |
| `forEach(Consumer)` | side effects |
| `reduce(identity, op)` | fold to one value |
| `count()`, `anyMatch`, `allMatch`, `noneMatch` | |
| `findFirst()`, `findAny()` | an `Optional` |
| `min`, `max` | an `Optional` |

## Primitive streams

`mapToInt`, `mapToLong` and `mapToDouble` give you a **primitive stream**, such
as `IntStream`. A primitive stream adds `sum()`, `average()` and
`summaryStatistics()`, and avoids boxing. A plain `Stream<Integer>` has no
`sum()`, and the exam asks exactly this. The reason is that `Stream<T>` works
for any `T`, and "sum" means nothing for a stream of `File`s. Only a stream
that is known to hold numbers can offer it. `average()` returns an
`OptionalDouble`, because an empty stream has no average.

`findFirst`, `min` and `max` return an `Optional<T>`. It is a box that holds one
value or nothing. It means "there may be no answer", and replaces returning
`null`. The next lesson covers it in detail. In the program in *Run*,
`orElse("none")` takes the value out, or gives `"none"` if there is no value.

## Collectors

```java
Collectors.toList()
Collectors.toSet()
Collectors.joining(", ")
Collectors.groupingBy(String::length)          // Map<Integer, List<String>>
Collectors.partitioningBy(s -> s.isEmpty())    // Map<Boolean, List<String>>
Collectors.counting()
```

A **collector** says how to gather the elements of a stream into a final
result. `groupingBy(f)` puts each element into a list under the key that `f`
gives for it. `partitioningBy(p)` splits the elements into exactly two groups,
with the keys `true` and `false`. `joining(", ")` joins strings with that
separator between them, with none before the first or after the last.

`groupingBy` also accepts a second collector:
`groupingBy(String::length, Collectors.counting())`. This **downstream
collector** says what to do with each group instead of making a list. Here it
counts the group. The result is a `Map<Integer, Long>` from each length to the
number of words with that length.

## Run

```java
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;
import java.util.stream.Stream;

public class Streams {
    public static void main(String[] args) {
        List<String> items = List.of("ab", "abcd", "xyz", "hello");

        Stream<String> lazy = items.stream().peek(s -> System.out.println("saw " + s));
        System.out.println("nothing yet");
        System.out.println(lazy.filter(s -> s.length() > 3).findFirst().orElse("none"));

        Stream<String> once = items.stream();
        once.count();
        try {
            once.count();
        } catch (IllegalStateException e) {
            System.out.println("reused: IllegalStateException");
        }

        Map<Integer, Long> byLength = items.stream()
            .collect(Collectors.groupingBy(String::length, TreeMap::new, Collectors.counting()));
        System.out.println(byLength);
        System.out.println(items.stream().mapToInt(String::length).sum());
        System.out.println(items.stream().collect(Collectors.joining(", ")));
    }
}
```

```output
nothing yet
saw ab
saw abcd
abcd
reused: IllegalStateException
{2=1, 3=1, 4=1, 5=1}
14
ab, abcd, xyz, hello
```

`xyz` and `hello` were never seen, because `findFirst` stopped the pipeline.

Here is how each output line comes about:

- Creating `lazy` with a `peek` printed nothing, so "nothing yet" came first.
  Only the terminal operation `findFirst` started the work.
- The elements went through one at a time. `ab` was seen and failed the filter.
  `abcd` was seen and passed, so `findFirst` had its answer.
- The second `count()` on `once` threw an exception.
- `groupingBy` got `TreeMap::new`, so it collected into a `TreeMap` and the
  lengths print in sorted order. `counting()` counted each group.
- `mapToInt` turned the strings into their lengths, `2 + 4 + 3 + 5`, and
  `sum()` added them to 14.

## Your turn

In `Pipe.java`:

Write each method as one stream pipeline:

- `public static List<String> longNames(List<String> items, int n)`, which
  returns the items longer than `n`, in upper case and in order. An item with
  exactly `n` characters does not count. `{"ada", "grace", "alan"}` with 3
  gives `["GRACE", "ALAN"]`.
- `public static int total(List<String> items)`, which returns the sum of their
  lengths, or `0` for an empty list.
- `public static Map<Integer, List<String>> groupByLength(List<String> items)`,
  which returns a map from each length to the items of that length, in their
  original order. Only lengths that occur are keys.
- `public static Optional<String> firstMatching(List<String> items, Predicate<String> test)`,
  which returns the first item that passes `test`, as an `Optional`. When
  nothing matches, it returns an empty `Optional`, never `null`.
- `public static String joined(List<String> items)`, which returns the items
  separated by a comma with **no space**, such as `"a,b,c"`. One item gives
  `"a"`, and no items give `""`.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- A pipeline has a source, intermediate operations and exactly one terminal
  operation.
- A stream is lazy until the terminal operation, and it can be consumed once.
- `mapToInt` and its relatives give primitive streams, which have `sum()`.
- Collectors build lists, maps and strings, and `groupingBy` can take a
  downstream collector.

Next: lesson 5, *Optional, and the absence of a value*, covers the box that
`findFirst` returns.
