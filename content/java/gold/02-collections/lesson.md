---
title: The collections framework
summary: List, Set, Map and Deque, which implementation to choose, and the equals and hashCode contract that makes them work.
order: 2
files: [Store.java]
run: javac Store.java && java Store
hints:
  - "`countWords` lowercases, splits on whitespace, and counts with `map.merge(word, 1, Integer::sum)` - the cleanest form of the count idiom."
  - "`firstUnique` needs insertion order preserved, so count with a LinkedHashMap and then find the first entry with a count of 1."
  - "`sortedByValue` returns a List<Map.Entry<String,Integer>> sorted by value descending, then key ascending - a Comparator with thenComparing."
  - "`dedupe` keeps first-seen order: a LinkedHashSet does it in one line."
---

## What you'll learn

Real programs need groups of objects that grow, refuse duplicates, or find a
value by key. Java has ready classes for this, and the exam asks which to use.

After this lesson you can:

- tell `List`, `Set`, `Map`, `Queue` and `Deque` apart;
- choose an implementation for a need;
- say why `equals` and `hashCode` must agree;
- count and group with `merge` and `computeIfAbsent`.

Builds on: lesson 1, *Generics and wildcards* (type arguments such as
`List<String>`).

This lesson covers the collection classes. It does not cover streams (lesson 4,
*Streams*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **collections framework** | the interfaces and classes in `java.util` for groups of objects |
| **interface** vs **implementation** | what a collection can do (`List`) vs how it does it (`ArrayList`) |
| **`List`** | ordered, duplicates allowed, reached by index |
| **`Set`** | no duplicates; asks "is it in?" |
| **`Map`** | key to value; looks up by key; not a `Collection` |
| **`Queue`** | first in, first out |
| **`Deque`** ("deck") | add and remove at both ends; also works as a stack |
| **stack** | last in, first out |
| **view** | a collection that shows the data of a map, such as `keySet()`, `values()` or `entrySet()` |
| **entry** | one key-value pair, a `Map.Entry` |
| **immutable collection** | made by `List.of` and friends; adding throws |
| **Big-O** | how the cost grows with the size `n`: O(1) stays the same, O(log n) grows very slowly, O(n) grows with `n` |
| **cache locality** | elements side by side in memory, which processors read fast; why `ArrayList` usually wins |
| **hash** | the number `hashCode()` turns an object into |
| **bucket** | the slot a hash leads to inside a `HashSet` or `HashMap` |
| **equals/hashCode contract** | equal objects must have equal hash codes |
| **collision** | unequal objects with the same hash; allowed and handled |
| **mutable key** | a key that can change after you add it. It gets lost, so use immutable keys |
| **insertion order** | the order items were first added; kept by `LinkedHash...` |
| **sorted order** | kept by `Tree...`, which needs `Comparable` elements or a `Comparator` |
| **`Comparator`** | an object that says how to order two values |
| **method reference** | `Integer::sum`: a method passed as a function (Gold lesson 3) |
| **idiom** | the usual way to write something, such as counting with `merge` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Store.java && java Store` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `ArrayList`, `LinkedList`, `ArrayDeque` | lists and deques |
| `HashSet`, `LinkedHashSet`, `TreeSet` | sets: no order / insertion order / sorted |
| `HashMap`, `LinkedHashMap`, `TreeMap` | maps: no order / insertion order / sorted keys |
| `Stack` | the old, legacy stack class; use `ArrayDeque` |
| `List.of(...)`, `Set.of(...)`, `Map.of(...)` | small immutable collections |
| `map.getOrDefault(k, 0)` | the value, or 0 if there is none |
| `map.putIfAbsent(k, v)` | stores `v` only if `k` has no value |
| `map.computeIfAbsent(k, key -> new ArrayList<>())` | the value. If there is none, it creates one and stores it first |
| `map.merge(k, 1, Integer::sum)` | the counting idiom: stores 1 for a new key, otherwise old + 1 |
| `entry.getKey()`, `entry.getValue()` | the two halves of an entry |
| `Map.Entry.comparingByValue()`, `comparingByKey()` | ready-made comparators for entries |
| `.reversed()`, `.thenComparing(...)` | reverse a comparator; break ties with another |
| `set.contains(x)` | `true` if `x` is in the set |
| `text.split("\\s+")` | words separated by any run of whitespace |
| `record GoodKey(String id) {}` | a key with correct `equals` and `hashCode` for free |

### Errors

| Error | Means |
|---|---|
| `UnsupportedOperationException` | tried to change an immutable collection such as `List.of(...)` |
| *(no error at all)* | `equals` without `hashCode`: the set says an object is missing when it is there |

---

Arrays have a fixed length and almost no methods. Real programs need
collections that grow, refuse duplicates, find things by key, or stay sorted.
The **collections framework** in `java.util` provides all of these. It has a
small set of interfaces, which say what a collection can do. Several classes
implement each interface and say how it is done, with different speed
trade-offs. Declare your variable with the interface, such as `List`. Name the
class, such as `ArrayList`, in one place, so that you can change it later.

Three interfaces cover nearly everything:

| | Holds | |
|---|---|---|
| `List` | ordered, duplicates allowed | index access |
| `Set` | no duplicates | membership |
| `Map` | key to value | lookup by key |

`Queue` and `Deque` add access at the ends. A **queue** gives items back in the
order they arrived (first in, first out). A **deque** ("deck", double-ended
queue) adds and removes at both ends. So it can also work as a **stack** (last
in, first out).

`Collection` is the parent interface of `List`, `Set` and `Queue`. `Map` is
**not** a `Collection`, on purpose, because it holds pairs and not single
elements. A map offers **views** that are collections: `keySet()`, `values()`
and `entrySet()`. The last is a set of `Map.Entry` objects, each with
`getKey()` and `getValue()`.

`List.of(...)`, `Set.of(...)` and `Map.of(...)` (Java 9) make small
**immutable** collections in one call. If you try to add to one, it throws
`UnsupportedOperationException` at run time. To change the contents, first copy
them into an `ArrayList` or `HashMap`.

## Choosing an implementation

| Need | Use | Why |
|---|---|---|
| a general list | `ArrayList` | O(1) index, cheap iteration |
| lots of insertion at the ends | `LinkedList` / `ArrayDeque` | no shifting |
| a plain set | `HashSet` | O(1), no order |
| insertion order kept | `LinkedHashSet` / `LinkedHashMap` | predictable output |
| sorted order | `TreeSet` / `TreeMap` | O(log n), needs ordering |
| a stack or queue | `ArrayDeque` | faster than `Stack`, which is legacy |

The table uses **Big-O** notation, which shows how the cost grows with the
number of elements `n`. O(1) stays the same however big the collection is.
O(log n) grows very slowly, and O(n) grows with `n`. A `HashSet` finds an
element in about the same time with ten elements or ten million.

`ArrayList` is faster than `LinkedList` in almost every real case, even for
removal. The reason is **cache locality**. The elements of an `ArrayList` sit
side by side in memory, which the processor reads very quickly. The nodes of a
`LinkedList` are spread around, and following each link is slow. That speed
difference matters more than the cost of moving elements. `LinkedList` appears
on the exam far more often than it should appear in your code.

A `TreeSet` or `TreeMap` keeps its elements in sorted order, so it needs a way
to compare them. Either the elements implement `Comparable`, or you pass a
`Comparator` to the constructor.

## equals and hashCode

A `HashSet` or `HashMap` is fast because it does not compare a new element with
every stored element. It calls `hashCode()`, which turns the object into a
number called the **hash**. The number leads straight to one small group, a
**bucket**. Then it calls `equals` only on the few objects in that bucket. This
works only if equal objects always give the same hash, and so go to the same
bucket. This rule is the **equals/hashCode contract**:

> If `a.equals(b)`, then `a.hashCode() == b.hashCode()`.

If you break the contract, objects get lost. They are stored under one hash and
searched for under another. Always override the two methods together, or use a
`record`, which generates both correctly for you.

The reverse is not required. Unequal objects may have the same hash. This is a
**collision**, which is allowed and handled.

A key that changes after you add it, so that its hash changes, is lost in the
same way. For this reason, use immutable keys.

## Useful Map methods

```java
map.getOrDefault(k, 0)
map.putIfAbsent(k, v)
map.computeIfAbsent(k, key -> new ArrayList<>()).add(item)
map.merge(k, 1, Integer::sum)        // the counting idiom
```

These are calls on some `map`. Here is what each one does:

- `getOrDefault(k, 0)` returns the value for `k`, or `0` if there is none,
  instead of `null`.
- `putIfAbsent(k, v)` stores `v` only if `k` has no value yet.
- `computeIfAbsent(k, f)` returns the value for `k`. If there is none, it first
  calls `f` to make one and stores it. A common use is grouping items into
  lists: the list is created the first time a key appears.
- `merge(k, 1, Integer::sum)` stores `1` if `k` is new. Otherwise it replaces
  the old value with `Integer.sum(old, 1)`. `Integer::sum` is a **method
  reference**, a short way to pass the method `Integer.sum` as a function
  (lesson 3, *Lambdas and functional interfaces*).

Use `computeIfAbsent` for grouping and `merge` for counting. They replace most
of the "if missing, then put" code that people still write. This is counting
the old way:

```java
Integer old = counts.get(word);
if (old == null) {
    counts.put(word, 1);
} else {
    counts.put(word, old + 1);
}
```

The one `merge` line does the same with much less code, and it cannot get the
`null` case wrong.

## Run

```java
import java.util.*;

public class CollectionsDemo {
    static class BadKey {
        final String id;
        BadKey(String id) { this.id = id; }
        @Override public boolean equals(Object o) { return o instanceof BadKey b && b.id.equals(id); }
        // no hashCode: equal keys get different hashes
    }

    record GoodKey(String id) {}

    public static void main(String[] args) {
        Set<BadKey> bad = new HashSet<>();
        bad.add(new BadKey("a"));
        Set<GoodKey> good = new HashSet<>();
        good.add(new GoodKey("a"));
        System.out.println(bad.contains(new BadKey("a")) + " " + good.contains(new GoodKey("a")));

        Map<String, Integer> counts = new TreeMap<>();
        for (String w : "b a b c b".split(" ")) counts.merge(w, 1, Integer::sum);
        System.out.println(counts);

        Map<Integer, List<String>> byLength = new LinkedHashMap<>();
        for (String w : List.of("kiwi", "fig", "pear")) {
            byLength.computeIfAbsent(w.length(), k -> new ArrayList<>()).add(w);
        }
        System.out.println(byLength);
    }
}
```

```output
false true
{a=1, b=3, c=1}
{4=[kiwi, pear], 3=[fig]}
```

`BadKey` overrides `equals` but not `hashCode`. The default `hashCode` depends
on which object it is, so two equal keys get different hashes. The set looks in
the wrong bucket and answers `false`, although an equal key is there. The
record generates both methods, so `GoodKey` works. The `TreeMap` prints its
keys in sorted order, whatever order they were counted in. The `LinkedHashMap`
keeps **insertion order**, the order in which keys were first added. So 4 (from
`kiwi`) comes before 3 (from `fig`).

## Your turn

In `Store.java`:

- `public static Map<String, Integer> countWords(String text)`, which returns
  how many times each word appears. Lowercase the words, and split on any run
  of whitespace. `"The the THE"` gives `{the=3}`, and extra spaces make no
  difference. An empty string gives an empty map. (`"".split(...)` gives one
  empty string, which you must not count as a word.)
- `public static String firstUnique(String text)`, which returns the first
  word, in text order, that appears exactly once, or `null` if every word
  repeats. In `"the cat the dog"` it is `"cat"`.
- `public static List<Map.Entry<String, Integer>> sortedByValue(Map<String, Integer> counts)`,
  which returns the entries of the map as a list. Sort by count from high to
  low. Sort equal counts by key in ascending order.
  `Map.Entry.comparingByValue()` and `comparingByKey()` give ready comparators,
  and `reversed()` and `thenComparing(...)` combine them.
- `public static List<String> dedupe(List<String> items)`, which returns the
  items without duplicates, in the order first seen. `{b, a, b, c, a}` gives
  `[b, a, c]`.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- `List` keeps order and duplicates, `Set` has no duplicates, `Map` finds a
  value by key, and a `Deque` works at both ends.
- `ArrayList`, `HashSet`, `HashMap` and `ArrayDeque` are the usual choices.
  `LinkedHash...` keeps insertion order and `Tree...` keeps sorted order.
- Equal objects must have equal hash codes, or a hash collection loses them.
- `merge` counts, and `computeIfAbsent` groups.

Next: lesson 3, *Lambdas and functional interfaces*, covers passing behaviour
to a method.
