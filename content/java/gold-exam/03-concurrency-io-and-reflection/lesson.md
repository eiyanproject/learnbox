---
title: "Paper 3: concurrency, I/O and metadata"
summary: Threads, files and annotations, with the failures that appear only under load or at run time.
order: 3
files: [GoldPaper3.java]
run: javac GoldPaper3.java && java GoldPaper3
hints:
  - "`parallelSum` must be correct when it runs in parallel. Use an AtomicLong, or `values.parallelStream().mapToLong(...).sum()`, which needs no shared data at all."
  - "`wordCount` must close the stream from Files.lines, so put it in try-with-resources."
  - "`annotatedNames` works only if the annotation is kept at RUNTIME. Otherwise reflection (code that inspects classes while the program runs) sees nothing."
  - "`safely` catches Exception and returns the fallback. This pattern stops one failed task from breaking the thread pool."
---

## Chapter 0: the words in this lesson

Here are the words, commands and names that this paper uses. Read them first,
or come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **atomic** | done in one step that no other thread can interrupt; `count++` is not atomic |
| **shared mutable state** | data that several threads change; a stream without it is safe to run in parallel |
| **parallel stream** | a stream run on several threads |
| **shut down** | you must shut down an executor (an object that runs tasks on threads), in a `finally`, or the program never exits |
| **open file** | `Files.lines` keeps the file open until the stream is closed |
| **checked `IOException`** | handle it, declare it, or wrap it in `UncheckedIOException` |
| **retention** | how long an annotation is kept; the default is `CLASS`, and reflection needs `RUNTIME` |
| **no defined order** | `getDeclaredMethods` returns methods in any order: sort them |
| **fallback** | the value that is returned when a task fails |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac GoldPaper3.java && java GoldPaper3` | builds and runs this paper's file |

### Java names

| Name | What it does |
|---|---|
| `values.parallelStream().mapToLong(Integer::longValue).sum()` | a parallel sum |
| `AtomicInteger`, `synchronized`, `volatile` | an atomic counter; a lock; visibility only (other threads see the new value) |
| `try (Stream<String> lines = Files.lines(path)) { }` | reads lines and closes the file |
| `line.split("\\s+")` | the words on a line |
| `@Retention(RetentionPolicy.RUNTIME) @interface Checked {}` | an annotation reflection can see |
| `m.isAnnotationPresent(Checked.class)` | whether the method has that annotation |
| `Callable<T>`, `task.call()` | a task that returns a value; the call runs it |
| `e.getCause()` | the exception inside a wrapper |

### Errors

| Error | Means |
|---|---|
| `IOException`, `UncheckedIOException` | a file problem; the unchecked exception that wraps it |
| `Exception` | caught broadly in `safely`, which returns the fallback for any failure |

---

This is the last paper. It covers threads, files and reflection (code that
inspects classes while the program runs). In these three areas, a program can
compile with no error and still behave differently. The difference comes from
timing, from the file system, or from what the class file kept.

## Worth re-reading

- **`count++` is not atomic.** It is three operations, and another thread can run
  between them. Use `AtomicInteger` or `synchronized`. `volatile` alone is not
  enough: it gives visibility, not atomicity.
- **A stream with no shared mutable state is safe to run in parallel.** A running
  total that threads share is "racy" (the result depends on timing). The best fix
  is usually to have no shared total.
- **Shut executors down**, in a `finally`. Their threads are non-daemon (they
  keep the JVM running), so a forgotten pool stops the program from exiting.
- **`Files.lines` keeps the file open.** Use try-with-resources. Without it,
  each call leaks an open file.
- **`IOException` is checked.** A functional interface such as `Consumer` does
  not allow checked exceptions. Wrap it in `UncheckedIOException` there.
- **Annotations default to `CLASS` retention**, which reflection cannot see.
- **`getDeclaredMethods` has no defined order.** Sort the names before you
  compare them.

The next program shows two of these rules as output. Use it as a practice question. Cover the output, write down each line that you expect, then compare.

```java
import java.io.IOException;
import java.io.UncheckedIOException;
import java.util.stream.LongStream;
import java.util.stream.Stream;

public class GoldConcurrency {
    public static void main(String[] args) {
        // no shared state, so parallel is safe and exact
        System.out.println(LongStream.rangeClosed(1, 1_000_000).parallel().sum());

        try {
            Stream.of("x").forEach(s -> {
                try {
                    throw new IOException("disk");
                } catch (IOException e) {
                    throw new UncheckedIOException(e);   // forEach forbids checked
                }
            });
        } catch (UncheckedIOException e) {
            System.out.println("wrapped: " + e.getCause().getMessage());
        }
    }
}
```

```output
500000500000
wrapped: disk
```

Here is how the output comes about:

- The parallel stream splits the range across threads. Each part is added on its
  own, and the parts are combined at the end. No two threads ever update the same
  variable, so the total is exactly `1 + 2 + ... + 1,000,000`.
- The lambda given to `forEach` is a `Consumer`. Its `accept` method declares no
  checked exceptions, so the `IOException` cannot leave the lambda as it is.
- Wrapped in `UncheckedIOException`, it can leave. The caller gets the original
  exception back with `getCause()`.

## Your turn

In `GoldPaper3.java`:

- `public static long parallelSum(List<Integer> values)`: the total, computed
  with a parallel stream. It must be exact under load. An empty list gives 0.
- `public static long wordCount(Path path)`: the number of words in the file.
  Read it with `Files.lines` and close the stream. Any amount of whitespace
  separates words, and blank lines contain no words.
- `@interface Checked`, kept at run time, and a nested
  `public static class Sample`. The methods `alpha()` and `beta()` of `Sample`
  carry `@Checked`, and the method `gamma()` does not.
- `public static List<String> annotatedNames(Class<?> type)`: the names of the
  type's declared methods that carry `@Checked`, sorted. For `Sample`, that is
  `["alpha", "beta"]`.
- `public static <T> T safely(Callable<T> task, T fallback)`: the result of the
  task. If the task throws any exception, checked or unchecked, return the
  fallback.
