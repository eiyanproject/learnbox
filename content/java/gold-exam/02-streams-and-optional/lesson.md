---
title: "Paper 2: streams, lambdas and Optional"
summary: Lazy streams, the terminal operation that runs them, and the Optional habits that keep your code safe.
order: 2
files: [GoldPaper2.java]
run: javac GoldPaper2.java && java GoldPaper2
hints:
  - "`averageLength` gets an OptionalDouble from `mapToInt(String::length).average()`. Turn it into a double with orElse(0), not with get()."
  - "`namesByInitial` is `groupingBy(s -> s.charAt(0))`, which gives a Map<Character, List<String>>."
  - "`countLongerThan` can use `filter(...).count()`, which returns a long."
  - "`summarise` must return \"none\" for an empty list. Use reduce with an identity (a starting value), or findFirst and map. Do not call get() on an empty Optional."
---

## Chapter 0: the words in this lesson

Here are the words, commands and names that this paper uses. Read them first,
or come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **lazy** | nothing in a stream runs until the terminal operation (the last step, which gives the result) |
| **consumed once** | you can use a stream only one time |
| **primitive stream** | a stream of primitive values, such as `IntStream`; `Stream<Integer>` has no `sum()` |
| **`OptionalDouble`** | what `average()` returns, because an empty stream has no average |
| **eager vs lazy default** | `orElse` always works out its argument (eager); `orElseGet` only does so when the Optional is empty (lazy) |
| **mutability promise** | what a list says about change: `Collectors.toList()` promises nothing; `Stream.toList()` is unmodifiable |
| **`peek`** | for debugging only |
| **initial** | a name's first letter |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac GoldPaper2.java && java GoldPaper2` | builds and runs this paper's file |

### Java names

| Name | What it does |
|---|---|
| `mapToInt(String::length).average()` | the average length, as an `OptionalDouble` |
| `getAsDouble()`, `orElse(0.0)` | the value of an `OptionalDouble`; or a default |
| `Collectors.groupingBy(s -> s.charAt(0))` | a map from first letter to names |
| `filter(...).count()` | how many elements pass the filter |
| `sorted()`, `limit(n)` | sort; keep the first `n` |
| `findFirst()`, `anyMatch` | short-circuiting terminal operations: they can stop early |

### Errors

| Error | Means |
|---|---|
| `IllegalStateException` | a stream used twice |
| `UnsupportedOperationException` | adding to the list `Stream.toList()` returned |

---

This is the second Gold paper. It covers stream pipelines (a source, then
steps, then a terminal operation) and missing values.

## Worth re-reading

- **Nothing runs until the terminal operation.** A pipeline with no terminal
  operation does no work at all. A pipeline with one may not touch every element:
  `findFirst` after a `filter` stops early.
- **A stream is consumed once.** Using it again throws `IllegalStateException`.
- **`Stream<Integer>` has no `sum()`.** `mapToInt` gives an `IntStream`, which
  has `sum`, `average` and `summaryStatistics`.
- **`average()` returns an `OptionalDouble`.** The average of nothing is not
  zero: it does not exist.
- **`orElse` always evaluates its argument. `orElseGet` does not.** If the
  default value is expensive to make, using `orElse` is a bug, not a style choice.
- **`Collectors.toList()` makes no promise about mutability** (whether you can
  change the list). `Stream.toList()` (Java 16+) is unmodifiable, and its
  documentation says so.
- **`peek` is for debugging.** Do not use it for side effects, such as saving
  elements, on a pipeline that may short-circuit. The results then depend on the
  terminal operation.

The next program shows several of these rules as lines of output. Use it as a practice question. Cover the output, write down each line that you expect, then compare.

```java
import java.util.ArrayList;
import java.util.List;
import java.util.OptionalDouble;
import java.util.stream.IntStream;
import java.util.stream.Stream;

public class GoldStreams {
    public static void main(String[] args) {
        OptionalDouble none = IntStream.empty().average();
        System.out.println(none.isPresent());
        System.out.println(IntStream.of(2, 4).average().getAsDouble());

        List<Integer> fixed = Stream.of(3, 1).toList();
        try {
            fixed.add(2);
        } catch (UnsupportedOperationException e) {
            System.out.println("toList() is unmodifiable");
        }

        List<String> seen = new ArrayList<>();
        Stream.of("a", "b", "c").peek(seen::add).anyMatch(s -> s.equals("b"));
        System.out.println(seen);               // "c" was never reached
    }
}
```

```output
false
3.0
toList() is unmodifiable
[a, b]
```

Here is how the output comes about:

- The average of an empty stream is an empty `OptionalDouble`, not 0.
- The average of 2 and 4 is present, and `getAsDouble()` takes it out. That is
  safe here only because the stream was not empty.
- `Stream.toList()` refused `add`.
- `anyMatch` stopped as soon as `"b"` matched, so `peek` never saw `"c"`. A
  `peek` that collected every element "for later" would miss one, with no error.

## Your turn

In `GoldPaper2.java`:

- `public static double averageLength(List<String> items)`: the average length
  of the strings (`"ada"` and `"grace"` give 4.0). An empty list gives 0, with no
  exception.
- `public static Map<Character, List<String>> namesByInitial(List<String> items)`:
  the items grouped by their first character. Each group keeps the original
  order. An empty list gives an empty map.
- `public static long countLongerThan(List<String> items, int n)`: how many
  items are strictly longer than `n`. A string of exactly `n` characters does not
  count.
- `public static String summarise(List<String> items)`: the first item, two
  dots, the last item, and the count in brackets. `{"a", "b", "c"}` gives
  `"a..c (3)"` and `{"a"}` gives `"a..a (1)"`. An empty list gives `"none"`.
- `public static List<String> topN(List<String> items, int n)`: the `n` longest
  items, longest first. Items of equal length go in alphabetical order. If `n` is
  larger than the list, return all of them (`limit(n)` handles that).
