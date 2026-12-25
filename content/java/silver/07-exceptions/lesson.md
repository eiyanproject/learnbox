---
title: Exceptions, finally and try-with-resources
summary: Checked and unchecked exceptions, the order of catch blocks, what finally really guarantees, and try-with-resources, which often replaces it.
order: 7
files: [Safe.java]
run: javac Safe.java && java Safe
hints:
  - "`parseOrDefault` catches NumberFormatException. It is unchecked, so the compiler does not force you to catch it, but here you should."
  - "`divide` should throw ArithmeticException when the divisor is zero. Integer division by zero already throws it, so you may let that happen."
  - "`describe` must catch the more specific exception FIRST. A catch for Exception before one for IllegalArgumentException does not compile."
  - "`closeOrder` uses try-with-resources with two resources. Java closes them in REVERSE order of declaration, which is what the test checks."
---

## What you'll learn

Programs fail: a file is missing, or a text is not a number. You need to
report the failure, handle it, and clean up, and the exam tests all three.

After this lesson you can:

- tell checked exceptions from unchecked ones, and declare a checked one;
- catch exceptions with `try` and `catch` in the correct order;
- say what `finally` does, including after a `return`;
- close resources with try-with-resources.

Builds on: lesson 6, *Inheritance, overriding and interfaces* (subclasses and
interfaces), and lesson 5, *Methods, overloading and objects*.

This lesson covers exceptions and clean-up. It does not cover records in detail
(lesson 8, *Wrappers, autoboxing and dates*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **exception** | an object that describes a problem, thrown where the problem happens |
| **throw** | stop the method and send the exception back up the calls |
| **catch** | handle an exception so that the program continues |
| **propagate** | an exception that nothing caught moves on to the caller |
| **stack trace** | the exception and the calls that led to it, printed if nothing catches it |
| **`Throwable`** | the top class of every exception |
| **`Error`** | a problem with the JVM itself, such as running out of memory. Do not catch it |
| **checked exception** | under `Exception` but not under `RuntimeException`. You must catch it or declare it |
| **unchecked exception** | under `RuntimeException` (or `Error`). The compiler does not force you |
| **declare** (`throws`) | list a checked exception in the header of a method, to warn every caller |
| **compile-time** vs **run-time** | found by `javac` vs seen only when the line runs |
| **`try` block** | the code that might throw |
| **`catch` block** | runs if a matching exception is thrown. Java checks them in order, and the first match wins |
| **unreachable catch** | a narrower catch after a broader one, which is a compile error |
| **multi-catch** | one `catch` for several unrelated types: `A \| B e` |
| **effectively final** | never given a new value, even without the word `final` |
| **`finally`** | runs last in every case: after success, after a catch, and even after `return` |
| **resource** | something from the operating system, such as a file or a connection, that you must close |
| **try-with-resources** | `try (...)`: Java closes the resources declared there by itself |
| **`AutoCloseable`** | the interface with `close()`. Any class that implements it can go in `try (...)` |
| **reverse order** | the resource opened last closes first |
| **suppressed exception** | an exception from `close()` while another one was already on its way. Java attaches it to that one |
| **record** | a short class that only holds values (Silver lesson 8) |
| **`Runnable`** | an interface for "code to run", with one method `run()` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `java Age.java` | runs a single-file program without a separate `javac` step |
| `javac Safe.java && java Safe` | builds and runs this lesson's file |

### Java keywords, classes and methods

| Name | What it does |
|---|---|
| `try { } catch (NumberFormatException e) { } finally { }` | the full form |
| `catch (NumberFormatException \| ArithmeticException e)` | multi-catch |
| `String firstLine(Path file) throws IOException` | declares a checked exception |
| `throw new RuntimeException("lost");` | throws an exception |
| `e.getMessage()` | the exception's message |
| `e.getSuppressed()` | exceptions suppressed while closing resources |
| `try (Scanner in = ...; PrintWriter out = ...) { }` | try-with-resources with two resources |
| `public void close()` | the method `AutoCloseable` requires |
| `Integer.parseInt(s)` | text to `int`; throws `NumberFormatException` |
| `Files.readAllLines(file)` | reads a file's lines; can throw `IOException` |
| `action.run()` | runs a `Runnable` |
| `@SuppressWarnings("finally")` | silences the compiler's warning about returning from `finally` |
| `System.exit()` | ends the program at once, so a `finally` that has not run yet is skipped |

### Errors

| Error | Means |
|---|---|
| `NumberFormatException` | text that is not a number, such as `"forty"`; a kind of `IllegalArgumentException` |
| `ArithmeticException` | integer division by zero |
| `IllegalArgumentException` | an argument that makes no sense |
| `IllegalStateException` | the object is not in a state where the call makes sense |
| `NullPointerException` | used a reference that is `null` |
| `IOException`, `FileNotFoundException` | checked: an input/output problem; a missing file (a subclass) |
| `SQLException` | checked: a database problem |
| `OutOfMemoryError`, `StackOverflowError` | the JVM ran out of memory; calls went too deep |
| `unreported exception IOException; must be caught or declared to be thrown` | a checked exception neither caught nor declared |
| `exception FileNotFoundException has already been caught` | a narrower catch after a broader one |

---

Sometimes a method cannot do its job: a file is missing, a number does not
parse, or an argument makes no sense. It needs a way to say so that the caller
cannot miss. Java's answer is the **exception**, an object that describes the
problem. The code **throws** it where the failure happens. The method stops
there, and the exception travels back up through the calls until some code
**catches** it. If none does, the program stops and prints a **stack trace**, the
list of method calls that led to the failure.

Java is unusual because the compiler checks some of this. That is the "checked"
in checked exceptions. This lesson covers which exceptions are checked, the
rules for catching them, and how `finally` and try-with-resources clean up.

## The exception hierarchy

Every exception is an object of a class under `Throwable`. Its position in this
tree decides the rules:

```text
Throwable
 ├── Error                    (OutOfMemoryError, StackOverflowError - do not catch)
 └── Exception
      ├── RuntimeException    unchecked: NullPointer, IllegalArgument, Arithmetic...
      └── everything else     checked: IOException, SQLException...
```

**Checked** exceptions must be caught or declared with `throws`, and the
compiler checks this. **Unchecked** exceptions, which are everything under
`RuntimeException` plus `Error`, need neither.

To **declare** an exception means to write it in the header of the method. This
warns every caller:

```java
String firstLine(Path file) throws IOException {   // callers must deal with it
    return Files.readAllLines(file).get(0);
}
```

This is a sketch of one method. `Files.readAllLines` can throw the checked
`IOException`. `firstLine` does not catch it, so it must list it after
`throws`. Every method that calls `firstLine` then has the same choice: catch
it, or declare it too. If a method does neither, the code does not compile:

```text
error: unreported exception IOException; must be caught or declared to be thrown
```

That is a **compile-time** error. Unchecked exceptions, in contrast, appear only
at **run time**, when the bad line runs.

The two kinds have different purposes. Checked means "this can fail for reasons
outside your control, so handle it". Unchecked means "this is a bug, so fix the
code". A missing file is not the programmer's fault, so `IOException` is
checked. A `null` where an object was needed is the programmer's fault, so
`NullPointerException` is not checked. An `Error`, such as running out of
memory, is a problem with the JVM itself. A program cannot sensibly recover from
it.

## try, catch, finally

First, see what happens with no handling. This program reads an age that is not
a number:

```text
$ java Age.java
Exception in thread "main" java.lang.NumberFormatException: For input string: "forty"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
	at java.base/java.lang.Integer.parseInt(Integer.java:529)
	...
	at Age.main(Age.java:3)
```

`parseInt` threw the exception, and nothing caught it. So the program stopped
there and printed a stack trace (Environment lesson 1 shows how to read one).
The next line, which prints "next year", never ran.

Put the risky call in `try` and say what to do in `catch`. Then the program can
continue. A print after the risky line, inside the `try`, shows exactly what is
skipped:

```java
public class Age {
    static void read(String text) {
        try {
            int age = Integer.parseInt(text);
            System.out.println("parsed " + age);      // skipped if parseInt throws
        } catch (NumberFormatException e) {
            System.out.println("not a number: " + e.getMessage());
        }
        System.out.println("carrying on");
    }

    public static void main(String[] args) {
        read("41");
        read("forty");
    }
}
```

```output
parsed 41
carrying on
not a number: For input string: "forty"
carrying on
```

With `"41"`, the whole `try` block ran and Java skipped the `catch`. With
`"forty"`, `parseInt` threw, so Java skipped the rest of the `try` block (the
"parsed" line) and ran the `catch`. In both cases, the program then continued
after the whole statement.

The full form has several catches and a `finally`:

```java
try {
    risky();
} catch (FileNotFoundException e) {   // most specific first
    ...
} catch (IOException e) {
    ...
} finally {
    cleanup();                        // runs either way
}
```

In this sketch, `...` stands for handling code. The steps are:

1. Java runs the `try` block.
2. If it throws, Java skips the rest of the `try` block and checks the `catch`
   blocks from the top. The first one whose type matches the exception (the same
   class or a parent of it) runs, and only that one.
3. If no `catch` matches, the exception goes on to the caller.
4. `finally`, if it exists, runs last in every case. It runs after a normal
   finish, after a `catch`, and even when nothing catches the exception.

Inside a `catch`, `e` is the exception object, and `e.getMessage()` gives its
message.

Java checks `catch` blocks **in order**. A broader type before a narrower one is
a compile error, because the second block is unreachable code.
`FileNotFoundException` is a subclass of `IOException`. So a
`catch (IOException e)` placed first catches every `FileNotFoundException` too,
and the block after it could never run:

```text
error: exception FileNotFoundException has already been caught
```

The compiler checks this, so it is a common exam question.

**Multi-catch** handles unrelated types together:

```java
catch (NumberFormatException | ArithmeticException e)
```

The variable is effectively final there, so you cannot give it a new value. The
types may not overlap. If you list a class together with its own parent, you get
a compile error, because the parent alone already covers both.

## What finally guarantees

`finally` runs whether or not an exception was thrown, **even if the `try` block
returns**. A `return` inside `finally` replaces the `return` from the `try`
block. It also drops any exception that was on its way. For this reason, it is a
mistake and not a technique. Code can skip `finally` only by ending the whole
program first, usually with `System.exit()`. A crash of the JVM skips it too. `f()` and `g()` in the next program
show both cases.

## try-with-resources

```java
try (Scanner in = new Scanner(file); PrintWriter out = new PrintWriter(dest)) {
    ...
}
```

In this sketch, `file` and `dest` stand for real files. Files, network
connections and database connections are **resources**. They hold something from
the operating system, and you must give it back with `close()`, even when the
code fails. Java closes the objects created in the brackets after `try` when the
block ends, however it ends.

Java closes anything that implements `AutoCloseable` (an interface with one
method, `close()`) in this way, **in reverse order of declaration**. This happens
before any `catch` or `finally` runs. The reverse order is on purpose: `out` was
opened last and may depend on `in`, so it closes first. Resources are
automatically `final`.

This is better than closing in `finally`. There, an exception from `close()` can
hide the real one. Here, the exception from `close()` is **suppressed** and
attached to the real one, and `getSuppressed()` returns it. You see the real
failure, not a second one.

## The closing order in one program

```java
public class Finally {
    static int f() {
        try {
            return 1;
        } finally {
            System.out.println("finally runs before the return completes");
        }
    }

    @SuppressWarnings("finally")
    static int g() {
        try {
            throw new RuntimeException("lost");
        } finally {
            return 2;                       // the exception is discarded
        }
    }

    record Res(String name) implements AutoCloseable {
        public void close() { System.out.println("close " + name); }
    }

    public static void main(String[] args) {
        System.out.println(f());
        System.out.println(g());
        try (Res a = new Res("a"); Res b = new Res("b")) {
            System.out.println("body");
            throw new IllegalStateException("boom");
        } catch (IllegalStateException e) {
            System.out.println("catch " + e.getMessage());
        } finally {
            System.out.println("finally");
        }
    }
}
```

```output
finally runs before the return completes
1
2
body
close b
close a
catch boom
finally
```

Here is what each part of the output shows:

- `f()` reaches `return 1`. Before the method really returns, `finally` runs and
  prints its line. Then the 1 comes back and is printed.
- `g()` throws, then `finally` runs, and its `return 2` replaces the exception.
  `"lost"` is never seen. `@SuppressWarnings("finally")` turns off the compiler
  warning about exactly this.
- In try-with-resources, the body prints and then throws. Before the `catch`
  runs, Java closes both resources, `b` first because it was declared last. Then
  the `catch` handles the exception, and `finally` runs last.

`record Res(String name)` is a short way to declare a small class that holds a
`name` (the next lesson covers records). Here it is the smallest possible
`AutoCloseable`.

## Your turn

In `Safe.java`, write:

- `public static int parseOrDefault(String s, int fallback)`, which returns the
  parsed int (`Integer.parseInt(s)`), or the fallback if it will not parse.
  `"twelve"`, an empty string and `null` all give the fallback, because
  `parseInt` throws `NumberFormatException` for each of them.
- `public static int divide(int a, int b)`, which returns `a / b` with integer
  division (`divide(7, 2)` is 3). It throws `ArithmeticException` when `b` is
  zero.
- `public static String describe(Runnable action)`, which runs the action
  (`action.run()`). It returns `"ok"` if nothing is thrown, `"bad argument"` for
  an `IllegalArgumentException`, and `"failed"` for any other exception.
  A `Runnable` is an interface for "a piece of code to run", with one method,
  `run()`. The tests pass lambdas such as `() -> Integer.parseInt("x")`.
  `NumberFormatException` is a subclass of `IllegalArgumentException`, so it
  counts as `"bad argument"`.
- `public static String closeOrder()`, which uses try-with-resources with two
  `AutoCloseable` objects, named A and B, declared in that order. It returns the
  order in which they closed, which should be `"B,A"`. The `close()` method of
  each one can record its name, for example in a `StringBuilder` or a list that
  the method reads afterwards.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- Checked exceptions must be caught or declared, and `RuntimeException` and
  `Error` need neither.
- Java checks `catch` blocks in order, and a broader one before a narrower one
  does not compile.
- `finally` runs even after `return`, and a `return` inside it drops the
  exception.
- try-with-resources closes resources in reverse order and keeps the real
  exception.

Next: lesson 8, *Wrappers, autoboxing and dates*, covers core library types.
