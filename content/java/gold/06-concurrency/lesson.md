---
title: Threads, executors and safe sharing
summary: Why two threads that add to one counter lose updates, what an ExecutorService offers over raw threads, and which collections are safe to share.
order: 6
files: [Concurrent.java]
run: javac Concurrent.java && java Concurrent
hints:
  - "`racyCount` is meant to be wrong sometimes: a plain int++ from several threads loses updates. Use a plain field and no synchronisation."
  - "`safeCount` should use AtomicInteger's incrementAndGet, or a synchronized block - either fixes it."
  - "`runAll` submits each task to an ExecutorService, waits for all of them, and shuts it down. `invokeAll` does the waiting for you."
  - "Always shut an executor down in a finally block, or the JVM keeps its non-daemon threads alive and the program never exits."
---

## What you'll learn

A program that does several things at once can give wrong answers only
sometimes. You need to know why, and the exam asks which tool fixes it.

After this lesson you can:

- explain a race condition and a lost update;
- make shared data safe with `synchronized` or an atomic class;
- run tasks on an executor, get their results and shut it down;
- choose a thread-safe collection.

Builds on: lesson 3, *Lambdas and functional interfaces*, lesson 2, *The
collections framework*, and lesson 4, *Streams* (parallel streams).

This lesson covers threads and safe sharing. It does not cover files (lesson 7,
*Files, paths and NIO.2*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **thread** | a separate line of execution inside one program; threads share memory |
| **concurrency** | several tasks in progress at the same time |
| **core** | one processing unit of the CPU; each runs one thing at a time |
| **atomic** | one indivisible step that no other thread can interrupt; `count++` is not |
| **interleave** | the steps of two threads mix in time |
| **lost update** | two threads read the same value and one write overwrites the other |
| **race condition** | a result that depends on the exact timing of threads |
| **mutual exclusion** | only one thread at a time may run a piece of code |
| **lock** / **mutex** | the object that enforces mutual exclusion |
| **visibility** | whether one thread's write is seen by another; `synchronized` guarantees it |
| **stale value** | an old copy a thread keeps using instead of the latest write |
| **`volatile`** | gives visibility only, not atomicity |
| **compare-and-set** | "set to 6 only if it is still 5", tried again if it fails. Atomic classes use it instead of locks |
| **contention** | many threads competing for the same thing |
| **executor** | runs tasks for you, on a pool of threads |
| **thread pool** | a fixed set of reusable threads; extra tasks queue |
| **task** | a unit of work: a `Runnable` (no result) or a `Callable` (returns one) |
| **`Future`** | a handle to a result that may not exist yet |
| **daemon thread** | one the JVM does not wait for; pool threads are not daemons, so pools must be shut down |
| **platform thread** | an ordinary thread supplied by the operating system; costly |
| **virtual thread** | a cheap thread managed by the JVM (Java 21); good for tasks that mostly wait |
| **block** (a thread) | wait for the network, a file or `sleep` |
| **thread safe** | correct when used by several threads at once |
| **check-then-act** | two calls that must happen together; another thread can act in between |
| **parallel stream** | a stream whose work is split across threads automatically |
| **join** | wait for a thread to finish |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Concurrent.java && java Concurrent` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `synchronized (lock) { count++; }` | one thread at a time in the block |
| `synchronized` method | locks on the object itself |
| `AtomicInteger`, `incrementAndGet()`, `get()` | a thread-safe counter; add one and return it; read it |
| `LongAdder` | a counter that is faster under heavy contention |
| `new Thread(runnable).start()`, `thread.join()` | start a raw thread; wait for it |
| `Executors.newFixedThreadPool(4)` | a pool of four threads |
| `pool.submit(task)`, `pool.invokeAll(tasks)` | run one task; run all and wait, results in task order |
| `future.get()` | waits for and returns the result |
| `pool.shutdown()`, `shutdownNow()` | finish queued work and stop; try to interrupt running tasks |
| `Executors.newVirtualThreadPerTaskExecutor()` | a new virtual thread for each task |
| `Thread.sleep(1000)` | pauses the thread for one second |
| `ConcurrentHashMap` | a thread-safe map; `merge` and `compute` are atomic |
| `CopyOnWriteArrayList` | a thread-safe list for many reads and rare writes |
| `Collections.synchronizedList(...)` | wraps a list in one coarse lock |
| `words.parallelStream()` | a stream processed on several threads |
| `int id = t;` | a fresh effectively-final copy for a lambda to capture |
| `throws Exception` | lets `main` pass checked exceptions on |

### Errors

| Error | Means |
|---|---|
| `InterruptedException` | a waiting thread was interrupted; checked |
| `ExecutionException` | thrown by `future.get()`, wrapping what the task threw |
| `ConcurrentModificationException` | a collection was changed while being iterated |
| *(no error at all)* | a race condition: wrong totals that differ from run to run |

---

A **thread** is a separate line of execution inside one program. With several
threads, a program can do several things at once. This is **concurrency**. It
can serve many users, or use every core of the processor.

All the threads share the program's memory. That sharing makes threads both
useful and dangerous. The smallest example shows it: two threads that add to the same `int` lose updates.
This is not only a theory. With enough repeats, it happens reliably.

```java
count++;     // read, add, write: three steps, and another thread can interleave
```

`++` is not **atomic**: it is not one indivisible step. The steps of two threads
can **interleave**, which means they mix in time. Two threads can both read 5,
both compute 6, and both write 6. One increment is gone. This is a **lost
update**:

```text
thread A: reads 5
thread B: reads 5
thread A: writes 6
thread B: writes 6      two increments, but count only went up by one
```

This is a **race condition**: the result depends on the exact timing of the
threads. So the same code gives different answers on different runs, and it
often works in small tests.

## Making it safe

There are three tools. The later ones are usually preferred:

```java
synchronized (lock) { count++; }          // a mutex you manage
AtomicInteger count = new AtomicInteger(); count.incrementAndGet();
LongAdder adder;                          // better under heavy contention
```

These are three alternatives, one per line.

`synchronized (lock) { ... }` lets only one thread at a time run the block for a
given `lock` object. Any other thread that arrives waits until the first one
leaves. That is **mutual exclusion**, and a lock used this way is a **mutex**.
A method can also be declared `synchronized`, which locks on the object itself.

`synchronized` gives mutual exclusion **and** **visibility**. Changes made
inside the block are visible to the next thread that enters with the same lock.
Visibility is the less obvious half. Without it, a thread may keep using a
**stale value**: an old copy cached by its own processor core. It may never see
the write of another thread.

`volatile` on a field gives visibility only, not
atomicity. So a `volatile int` counter is still wrong. Every thread sees the
latest value, but two threads can still read it before either one writes.

The atomic classes in `java.util.concurrent.atomic` use a **compare-and-set**
loop in hardware. It means "set it to 6, but only if it is still 5". If another
thread got there first, it tries again. There is no lock and no waiting on one,
and the result is correct. `incrementAndGet()` adds one and returns the new
value. `LongAdder` spreads the count over several cells and adds them up when
you read it. This is faster under heavy **contention**, when very many threads
update at once.

## Executors, not raw threads

```java
ExecutorService pool = Executors.newFixedThreadPool(4);
try {
    List<Future<Integer>> results = pool.invokeAll(tasks);
} finally {
    pool.shutdown();
}
```

This is a fragment, where `tasks` is a `List<Callable<Integer>>`. An
**executor** runs tasks for you on a **thread pool**, a fixed set of threads
that are used again for task after task. A **task** is a unit of work.
`newFixedThreadPool(4)` makes a pool with four threads. If you give it a hundred
tasks, it runs four at a time and queues the rest.

`new Thread(...).start()` gives you no pool and no queue, and the task returns
no result. An `ExecutorService` gives you pooling and queueing, results and a
way to wait. A `Callable<T>` returns a value, but a `Runnable` cannot. Starting
a thread is expensive, so reusing a few pays off quickly.

When you submit a task, you get a `Future<T>`, a handle to a result that may
not exist yet. `future.get()` waits until the task has finished and returns its
result. If the task threw, `get()` throws an `ExecutionException` that wraps
that exception. `invokeAll(tasks)` submits every task and waits for all of
them. It returns their futures in the same order as the tasks.

**Always shut it down.** By default, the threads of a pool are not daemon
threads. A **daemon thread** is one that the JVM does not wait for. The JVM
exits only when every non-daemon thread has finished, and idle pool threads
never finish by themselves. So a program that forgets to shut down never exits.
`shutdown()` finishes the queued work and then stops the threads.
`shutdownNow()` tries to interrupt the running tasks. The `try` / `finally` in
the fragment makes sure that the pool is shut down even if something throws.

## Virtual threads (Java 21)

Each ordinary Java thread runs on a **platform thread** from the operating
system. Platform threads are expensive: each reserves about a megabyte for its stack,
and takes real work to start. A server that gives every request its own thread runs out
of threads long before it runs out of processor. That is why pools exist. But a
pool of 200 threads can only *wait* on 200 network calls at once.

Java 21 made **virtual threads** a standard feature. The JVM manages them, not
the operating system. They are so cheap that you can have a million. Many of
them share a few platform threads. When a virtual thread **blocks** (waits for
the network, a file or `sleep`), the JVM parks it. Then it runs another one on
the same platform thread. So blocking, which made threads expensive, becomes
cheap.

```java
try (ExecutorService pool = Executors.newVirtualThreadPerTaskExecutor()) {
    for (int i = 0; i < 10_000; i++) {
        pool.submit(() -> {
            Thread.sleep(1000);        // stands in for waiting on the network
            return null;
        });
    }
}                                       // close() waits for every task
```

This is a fragment from a `main` that declares `throws Exception`. It starts a
new virtual thread for each of 10,000 tasks, and each task waits one second.
The whole run takes about one second, because all 10,000 waits overlap. A fixed
pool of four platform threads would take about 2,500 seconds. Since Java 19, an
`ExecutorService` is `AutoCloseable`. So try-with-resources shuts it down and
waits for its tasks, in place of `finally` with `shutdown()`.

Virtual threads help when there are many tasks that mostly **wait**. They do
nothing for tasks that mostly **compute**, because a CPU **core** runs one thing
at a time, however many threads you have. For computation, use a pool with as
many threads as cores, or a parallel stream. Everything else in this lesson
(races, atomics, locks and concurrent collections) applies to virtual threads
in the same way as to platform threads.

## Sharing collections

`ArrayList` and `HashMap` are not **thread safe**, which means they are not
correct when several threads use them at once. Changing one from several
threads can damage it, not only give old reads. These are the safe choices:

| | |
|---|---|
| `ConcurrentHashMap` | a properly concurrent map |
| `CopyOnWriteArrayList` | many readers, rare writes |
| `Collections.synchronizedList(...)` | a coarse lock around everything |

A **check-then-act** sequence is two calls that must happen together, such as
"if the key is missing, put it". With `Collections.synchronizedMap`, each call
is safe on its own. But another thread can act between two separate calls, so
you must add your own lock around both. `ConcurrentHashMap` has `putIfAbsent`,
`merge` and `compute`, which each do the check and the change as one atomic call.
`merge(w, 1, Integer::sum)` on a `ConcurrentHashMap` does the whole
read-add-write as one atomic step.

`parallelStream()` gives a **parallel stream**, whose work is split across
several threads automatically. It easily creates exactly this kind of shared
access. That is why the tally exercise in this lesson uses one.

## Run

Four threads, ten thousand increments each, and nothing lost:

```java
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Counting {
    public static void main(String[] args) throws Exception {
        AtomicInteger count = new AtomicInteger();
        ExecutorService pool = Executors.newFixedThreadPool(4);
        try {
            List<Callable<Integer>> tasks = new ArrayList<>();
            for (int t = 0; t < 4; t++) {
                int id = t;
                tasks.add(() -> {
                    for (int i = 0; i < 10_000; i++) count.incrementAndGet();
                    return id;
                });
            }
            int ids = 0;
            for (Future<Integer> f : pool.invokeAll(tasks)) ids += f.get();
            System.out.println(count.get() + " increments, ids summed to " + ids);
        } finally {
            pool.shutdown();
        }

        ConcurrentHashMap<String, Integer> words = new ConcurrentHashMap<>();
        for (String w : "a b a".split(" ")) words.merge(w, 1, Integer::sum);
        System.out.println(words.get("a"));
    }
}
```

```output
40000 increments, ids summed to 6
2
```

With a plain `int` and `count++`, the total is usually less than 40000, by a
different amount on each run. That is why it cannot be shown as fixed output.

Two details in the program need a note. A lambda can capture only an
effectively final local, and `t` changes. So `int id = t;` copies the loop
variable into a new variable on each round. Also, `main` declares
`throws Exception`, because `invokeAll` and `get` throw checked exceptions
(`InterruptedException`, `ExecutionException`). This small example does not
handle them.

## Your turn

In `Concurrent.java`:

The tests call `racyCount` and `safeCount` without handling exceptions. So
catch `InterruptedException` from `join()` inside those methods.

- `public static int racyCount(int threads, int perThread)`, which starts
  `threads` threads. Each one adds 1 to a shared plain `int` field `perThread`
  times. Wait for them all (`thread.join()`) and return the total. It is
  unsynchronised on purpose. The tests check that the result is more than zero,
  never more than `threads * perThread`, and exact with one thread.
- `public static int safeCount(int threads, int perThread)`, which does the same
  but always returns exactly `threads * perThread` (0 when there is no work).
- `public static List<Integer> runAll(List<Callable<Integer>> tasks)`, which
  runs every task on an executor and returns their results in task order. Shut
  the pool down in a `finally`. An empty list of tasks gives an empty list. Add
  `throws Exception` to this method.
- `public static Map<String, Integer> concurrentTally(List<String> words)`,
  which returns how many times each word appears. Count into a
  `ConcurrentHashMap` from a `parallelStream()` with `merge`. A test gives it
  20,000 words and expects every one to be counted.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- A race condition gives results that depend on timing. `count++` can lose an
  update because it is not atomic.
- `synchronized` gives mutual exclusion and visibility, atomic classes need no
  lock, and `volatile` gives visibility only.
- An executor runs tasks on a pool, `Future.get()` gives each result, and you
  must shut the pool down.
- Use `ConcurrentHashMap` and its `merge` for a shared map.

Next: lesson 7, *Files, paths and NIO.2*, covers reading and writing files.
