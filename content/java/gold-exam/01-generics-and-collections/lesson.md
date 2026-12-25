---
title: "Paper 1: generics and collections"
summary: Mixed questions on wildcards, type erasure and the equals/hashCode contract, with no topic labels.
order: 1
files: [GoldPaper1.java]
run: javac GoldPaper1.java && java GoldPaper1
hints:
  - "`copy(List<? extends T> src, List<? super T> dst)` is PECS (Producer Extends, Consumer Super) in one signature. You read from the producer and write to the consumer."
  - "`Pair<A, B>` needs equals and hashCode that agree. `Objects.equals` and `Objects.hash` do each one correctly in one line."
  - "`frequency` counts how many times each item appears, in a Map. The usual code for this is `merge(item, 1, Integer::sum)`."
  - "`intersection` keeps the items that are in both lists, each once, in first-seen order. Use a LinkedHashSet and a contains check."
---

## Chapter 0: the words in this lesson

Here are the words, commands and names that this paper uses. Read them first,
or come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **PECS** | Producer Extends, Consumer Super: a rule for choosing a wildcard (Gold lesson 1) |
| **`? extends T`** | read `T`s out; you cannot add (except `null`) |
| **`? super T`** | write `T`s in; what you read is only an `Object` |
| **invariance** | generic types do not follow their type arguments: `List<Integer>` is not a `List<Number>` |
| **erasure** | type arguments are removed before run time: no `new T()`, no `new T[]`, no `instanceof List<String>` |
| **equals/hashCode contract** | equal objects must have equal hash codes, or hash collections lose them |
| **immutable list** | a list that cannot change: `List.of(...)` throws on `add` |
| **generic class with two parameters** | `Pair<A, B>` |
| **frequency** | how many times each item appears |
| **intersection** | the items in both lists |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac GoldPaper1.java && java GoldPaper1` | builds and runs this paper's file |

### Java names

| Name | What it does |
|---|---|
| `static <T> void copy(List<? extends T> src, List<? super T> dst)` | PECS in one method header |
| `public static class Pair<A, B>` | a nested generic class |
| `Objects.equals(a, b)` | an equality check that is safe when either value is `null` |
| `Objects.hash(a, b)` | a hash code built from several fields |
| `map.merge(item, 1, Integer::sum)` | the usual way to count items |
| `map.computeIfAbsent(k, f)` | the usual way to group items |
| `HashSet`, `LinkedHashSet` | sets: no order / first-seen order |

### Errors

| Error | Means |
|---|---|
| `UnsupportedOperationException` | changing an immutable collection |

---

This is the first Gold paper. It covers type parameters, wildcards (the `?` in a
type) and the collection contracts (the rules that collections expect your
classes to follow).

## Worth re-reading

- **PECS.** A `? extends` type produces values that you read. A `? super` type
  consumes values that you write. You cannot add to a `List<? extends T>`
  (except `null`). Anything that you read from a `List<? super T>` is only an
  `Object`.
- **`List<Integer>` is not a `List<Number>`.** Generics are invariant, and that
  is why wildcards exist.
- **Erasure** (Java removes type arguments before run time) means no `new T()`,
  no `new T[]`, and no `instanceof List<String>`.
- **equals and hashCode must agree.** Equal objects must have equal hash codes,
  or hash-based collections lose them. A `record` generates both methods.
- **`Map.merge` and `computeIfAbsent`** replace the steps "check the key, then
  put". On a `ConcurrentHashMap` they are atomic (they happen as one step). The
  version that you write by hand is not.
- **`List.of(...)` is immutable.** Adding to it throws
  `UnsupportedOperationException`. The exam likes this question, because the code
  compiles with no error.

The next program shows several of these rules as lines of output. Use it as a practice question. Cover the output, write down each line that you expect, then compare.

```java
import java.util.ArrayList;
import java.util.List;

public class GoldRules {
    public static void main(String[] args) {
        List<Integer> fixed = List.of(1, 2);
        try {
            fixed.add(3);
        } catch (UnsupportedOperationException e) {
            System.out.println("List.of is immutable");
        }

        List<? extends Number> producer = new ArrayList<Integer>(List.of(1, 2));
        Number first = producer.get(0);
        producer.add(null);                     // the only thing you may add
        System.out.println(first + " " + producer.size());

        List<? super Integer> consumer = new ArrayList<Number>();
        consumer.add(5);
        Object back = consumer.get(0);          // only known to be an Object
        System.out.println(back);
    }
}
```

```output
List.of is immutable
1 3
5
```

Here is how the output comes about:

- `List.of` rejected `add` at run time, although the code compiled.
- Through `? extends Number`, reading gives a `Number`. The only value that you
  can add is `null`, because `null` belongs to every type. The list now has three
  entries.
- Through `? super Integer`, you can add an `Integer`. Reading back only promises
  an `Object`. So you cannot declare `back` as an `Integer` without a cast.

## Your turn

In `GoldPaper1.java`:

- `public static <T> void copy(List<? extends T> src, List<? super T> dst)`:
  add every element of `src`, in order, to the **end** of `dst`. Keep what `dst`
  already held. `dst` may be a wider list, such as a `List<Number>` for
  `Integer`s.
- `public static class Pair<A, B>`, nested in `GoldPaper1`, with a constructor
  that takes both values, `getFirst`, `getSecond`, and a correct
  `equals`/`hashCode`:
  - pairs with equal parts are equal and share a hash code;
  - a pair never equals something that is not a pair;
  - two equal pairs added to a `HashSet` count once.

  `Objects.equals(a, b)` compares two values safely, even when one is `null`.
  `Objects.hash(a, b)` combines hash codes.
- `public static <T> Map<T, Integer> frequency(List<T> items)`: how many times
  each item appears. An empty list gives an empty map.
- `public static <T> List<T> intersection(List<T> a, List<T> b)`: the items of
  `a` that are also in `b`. Include each item once, in the order of its first
  appearance in `a`. For example, `{1, 2, 3}` and `{3, 2, 9}` give `[2, 3]`.
