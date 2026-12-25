---
title: javac, java and the classpath
summary: What the JDK does with your source code, why a public class must match its file name, and where Java looks for other classes.
order: 1
files: [Greeter.java]
run: javac Greeter.java && java Greeter
hints:
  - "The file is Greeter.java, so the public class in it must be called exactly `Greeter`. The compiler checks that the two names match."
  - "`greet(String name)` returns a String and does not print. A test can check a returned value, so do not print inside `greet`."
  - "`main` has a fixed signature: `public static void main(String[] args)`. On Java 21, a different signature still compiles, but Java cannot start the program from it."
  - "Join the text with `+`, or use `String.format(\"Hello, %s!\", name)`. Both work here."
---

## What you'll learn

You write Java in a file, but the machine cannot run that file as it is. When
you know what each tool does, you can tell which one is reporting a problem.

After this lesson you can:

- compile a Java file with `javac` and run its class with `java`;
- tell a compile-time error from a run-time error, and read a stack trace;
- write a public class with a `main` method that Java can start;
- use the classpath to say where Java looks for classes.

Builds on: no earlier Java lesson. You need to be able to edit a file and type
a command in a terminal.

This lesson covers compiling and running Java. It does not cover packages,
imports or access modifiers (Environment lesson 2, *Packages, imports and
structure*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **source code** | the program as you write it, in a `.java` file |
| **compile** | translate the whole source code into bytecode, before the program runs |
| **compiler** | the program that compiles: `javac` |
| **bytecode** | the compiled form, in a `.class` file: instructions for the JVM, not for one kind of processor |
| **Java Virtual Machine** (JVM) | the program that runs bytecode. The same `.class` file runs on every computer that has a JVM |
| **class** | the unit that Java programs are built from. For now, think of a named group of methods |
| **public class** | a class that other code may use. Its file must have exactly the same name |
| **method** | a named block of statements, such as `greet` or `main` |
| **class name** vs **file name** | `Greeter` vs `Greeter.java`. `javac` takes the file, `java` takes the class |
| **single-file launch** | `java Greeter.java`: compile in memory and run, without writing a `.class` file |
| **compile-time error** | `javac` refused the file, so nothing ran |
| **run-time error** (exception) | the program compiled and started, then failed while it was running |
| **launcher** | the `java` command, which starts the JVM and finds your class |
| **stack trace** | the error and the method calls that led to it, with the most recent call first |
| **caret** (`^`) | in a compiler message, the mark under the exact place that is wrong |
| **case-sensitive** | capital letters matter: `Greeter` and `greeter` are different names |
| **entry point** | the method that the launcher calls to start the program: `main` |
| **signature** | here, a method's name, parameters and modifiers: `public static void main(String[] args)` |
| **`public`** | code outside the class may use it |
| **`static`** | belongs to the class itself, so it runs without an object |
| **`void`** | the method returns nothing |
| **instance** (object) | one value made from a class. `main` starts before your code makes any |
| **array** | a row of values of one type, with a fixed length, such as `String[]` |
| **command-line arguments** | the words you type after the class name. Java puts them in `args` |
| **varargs** (`String...`) | a parameter that takes any number of values, as an array |
| **exit status** | the number that a program gives back to the shell when it ends. 0 means success |
| **return** vs **print** | give a value back to the caller, or show text on the screen. Tests can check a returned value |
| **classpath** | the list of folders and jar files where `javac` and `java` look for classes |
| **jar** | a zip archive of `.class` files. Libraries are usually shipped this way |
| **reflective lookup** | code asks for a class by its name, given as a string |
| **JRE** | the JVM and the standard library: enough to run Java |
| **JDK** | the JRE, `javac` and other tools: enough to build Java programs |
| **standard library** | the ready-made classes that every program can use, such as `String`, `List` and `Files` |
| **`jshell`** | a prompt that runs Java one line at a time |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Greeter.java` | compiles the file into `Greeter.class` |
| `java Greeter` | starts the JVM and runs the class `Greeter` |
| `java Greeter.java` | compiles in memory and runs, for quick single-file experiments |
| `java Greeter Ada Bo` | runs it with two command-line arguments |
| `javac -cp lib/junit.jar:. Greeter.java` | compiles with a classpath of that jar and the current folder (`.`); `:` separates entries on Linux |
| `java -cp . Greeter` | runs with the current folder as the classpath |
| `java -version`, `javac -version` | show which Java is installed |
| `jshell` | starts the interactive prompt; `/exit` (or Ctrl+D) leaves |
| `a && b` | runs `b` only if `a` succeeded |
| `#` | in the lesson's command examples, starts a comment: do not type it |
| `$` | stands for the terminal's prompt: do not type it |

### Java keywords, classes and methods

| Name | What it does |
|---|---|
| `public class Greeter { ... }` | declares the public class `Greeter` |
| `public static void main(String[] args)` | the entry point; all four words are required on Java 21 |
| `static String greet(String name)` | a method that takes a `String` and returns a `String` |
| `return value;` | ends the method and hands `value` back |
| `String` | the type for text |
| `"Hello, " + name + "!"` | joins strings with `+` |
| `String.format("Hello, %s!", name)` | builds a string, putting `name` where `%s` is |
| `name.substring(0, 1)` | the characters from position 0 up to (not including) 1 |
| `"Greeter".length()` | the number of characters |
| `System.out.println(x)` | prints `x` and a new line |
| `System.exit(code)` | ends the program with that exit status |
| `args[0]` | the first command-line argument |
| `Integer.MAX_VALUE` | the largest `int`, 2147483647 |
| `Class.forName("Helper")` | looks a class up by its name, at run time |

### Errors

| Error | Means |
|---|---|
| `Greeter.java:3: error: ...` | a compile-time error on line 3 of that file |
| `class Greeter is public, should be declared in a file named Greeter.java` | the public class and the file name do not match |
| `Error: Could not find or load main class ...` | the launcher could not find the class: wrong name, or not on the classpath |
| `Error: Main method not found in class ...` | the class has no `main` with the exact signature |
| `Exception in thread "main" ...` | a run-time error; a stack trace follows |
| `StringIndexOutOfBoundsException` | asked for characters of a string that are not there |
| `NoClassDefFoundError` | the class compiled against is missing at run time: a classpath problem |
| `ClassNotFoundException` | a class asked for by name (or by the launcher) was not found |

---

In Python or JavaScript, you run the source file directly. Java has one more
step. First a program called the **compiler** translates your source code into
a compact form that the machine can run quickly. This step is called
**compiling**. Then you **run** the result. The two steps use different tools,
and they fail in different ways. Many early mistakes are confusing because you
do not know which tool is reporting them.

```bash
javac Greeter.java     # source  -> Greeter.class  (bytecode)
java Greeter           # run the class, by NAME, not by filename
```

In command examples like this one, type only the command. The `#` and the text
after it are a comment for you to read. Some examples start with `$`. Do not
type the `$`, because it stands for the terminal's prompt.

The two commands do different jobs:

- `javac` (Java compiler) reads `Greeter.java`. If the code is valid, it
  writes `Greeter.class`. That file holds **bytecode**: instructions for the
  Java Virtual Machine, not for one kind of processor. For this reason, the
  same `.class` file runs on Linux, macOS and Windows.
- `java` starts the **Java Virtual Machine** (JVM), loads the class that you
  name, and runs its `main` method.

Notice the difference: `javac` takes a **file name**, but `java` takes a
**class name**. A common first mistake is to type `java Greeter.class`. It
does not work. The **launcher** (the `java` command) looks for a class called
`Greeter.class`, finds none, and reports it:

```text
$ java Greeter.class
Error: Could not find or load main class Greeter.class
Caused by: java.lang.ClassNotFoundException: Greeter.class
```

Since Java 11, a program in a single file can also run in one step, called a
**single-file launch**. `java Greeter.java` compiles the file in memory and
runs it at once, without writing a `.class` file. It is useful for quick
experiments. Real projects, and this lesson's tests, use the two steps.

## Compile-time and run-time errors

### Which tool is complaining?

The start of a message tells you which tool is complaining:

- A `javac` message that starts with `Greeter.java:3: error:` is a
  **compile-time error**. Nothing ran, because the file was not valid Java.
  `javac` wrote no new `.class` file, so an old one stays as it was.
- A `java` message such as `Exception in thread "main" ...` is a **run-time
  error**, also called an exception. The code compiled and started, and then
  failed while it was running.
- A `java` message that starts `Error: Could not find or load main class`
  means that the program never started. The class name is wrong, or the class
  is not on the classpath (see the section *The classpath*).

### Reading a stack trace

A run-time error prints a **stack trace**. It shows the error first, then the
method calls that led to it, with the most recent call first. The following
version of `Greeter` has a bug. It takes the first letter of a name, but it
does not check that the name has a letter.

```java
public class Greeter {
    static String initial(String name) {
        return name.substring(0, 1);
    }

    static String greet(String name) {
        return "Hello, " + initial(name) + "!";
    }

    public static void main(String[] args) {
        System.out.println(greet("Ada"));
        System.out.println(greet(""));
    }
}
```

Before you read on, predict what happens on the second `greet` call. Here is
the run. Nine lines from inside the JDK are cut down to two:

```text
$ java Greeter
Hello, A!
Exception in thread "main" java.lang.StringIndexOutOfBoundsException: Range [0, 1) out of bounds for length 0
	at java.base/jdk.internal.util.Preconditions$1.apply(Preconditions.java:55)
	... (eight more lines starting java.base/)
	at Greeter.initial(Greeter.java:3)
	at Greeter.greet(Greeter.java:7)
	at Greeter.main(Greeter.java:12)
```

Read a stack trace in these steps:

1. Read **the first line**. It names the exception and says what went wrong:
   the code asked for characters 0 to 1 of a string of length 0.
2. **Skip the lines that start `java.base/`.** They are inside the JDK's own
   code, and the bug is almost never there. The problem is in what your code
   asked for. The exact internal lines depend on the Java version.
3. Find **the first line from your own file**. It shows where the program
   failed: `Greeter.initial(Greeter.java:3)` is method `initial`, line 3 of
   `Greeter.java`. That line is the `substring` call.
4. **Read downwards to see how you got there.** `greet` called `initial` on
   line 7, and `main` called `greet` on line 12. That was the `greet("")`
   call.

The line that threw is not always the line to fix. Fix the code where the bad
value came from, or where the code should have checked it. Here, `initial`
should handle an empty name.

Try to break a working program on purpose. Delete a semicolon, or pass an
empty string, and read what Java says. You learn the messages quickly this
way, before you meet them in real work.

## Trying things out in jshell

The JDK includes **`jshell`**, a prompt that runs Java one line at a time. You
do not need a class or a `main` method. Use it to check how something behaves
before you rely on it:

```text
$ jshell
jshell> Integer.MAX_VALUE
$1 ==> 2147483647
jshell> 7 / 2
$2 ==> 3
jshell> "Greeter".length()
$3 ==> 7
jshell> /exit
```

`jshell` shows each result after `==>`. The names `$1`, `$2` and so on hold the
results, so you can use them again. To leave, type `/exit` or press Ctrl+D.
`jshell` is available in this lesson's terminal. Use it whenever a lesson says
"try it".

## The filename rule

A public class must live in a file with exactly the same name. `class Greeter`
must be in `Greeter.java`, not in `greeter.java` or `Main.java`. The compiler
checks this rule, and its message is direct:

```text
$ javac Main.java
Main.java:1: error: class Greeter is public, should be declared in a file named Greeter.java
public class Greeter {
       ^
1 error
```

The caret `^` marks the exact place that the compiler objects to, here the
class name. Capital letters count. Linux file names are **case-sensitive**, so
`greeter.java` is a different name.

Because of this rule, the compiler can find a class from its name without
reading every file. Packages map to folders for the same reason (next lesson).
A file can also hold other classes that are not public, but at most one public
class.

## The main method

```java
public static void main(String[] args)
```

`main` is the **entry point**: the launcher calls this method to start the
program. Each word in its signature is required:

- `public` lets the launcher call it, because the launcher is outside your
  class;
- `static` lets it run without an object. When the program starts, no
  `Greeter` object exists yet;
- `void` means that it returns nothing. To set the program's **exit status**
  (the number given back to the shell), call `System.exit(code)`;
- `String[] args` is an array of strings. It holds the words that you type
  after the class name, so `java Greeter Ada Bo` gives `args[0]` = `"Ada"` and
  `args[1]` = `"Bo"`.

If you change any of these, the class still compiles. `javac` does not check
which method you plan to start from. But the method is no longer an entry
point, and the launcher refuses to start:
```text
$ java Greeter
Error: Main method not found in class Greeter, please define the main method as:
   public static void main(String[] args)
```

`String... args` is also accepted, because varargs *are* an array.

A note about versions. Java 21, which this machine runs, enforces the strict
rule, and the certification exams test it. From Java 25 the rule is relaxed:
`main` may leave out `public`, `static` and even the `args` parameter. Older
code and the exam use the full form, so learn the full form.

## The classpath

When your code uses another class, the compiler and the JVM must both find
that class's `.class` file. The **classpath** is the list of places where they
look. It can hold folders and `.jar` files. A **jar** is a zip archive of
`.class` files, and libraries are usually shipped this way. By default, the
classpath is the current folder. For this reason, the earlier commands work
without any options.

The following commands set the classpath:

```bash
javac -cp lib/junit.jar:. Greeter.java
java -cp . Greeter
```

`-cp` (short for `-classpath`) replaces the default. The first line compiles
with two places to look: the JUnit library jar, and `.`, the current folder. If
you leave out the `.`, Java no longer finds your own classes in the current
folder.

On Linux and macOS, `:` separates the entries. On Windows, `;` separates them.
`NoClassDefFoundError` means that the code compiled, but Java cannot find the
class **now**. It is a classpath problem, not a code problem:

```text
$ java Uses
Exception in thread "main" java.lang.NoClassDefFoundError: Helper
	at Uses.main(Uses.java:2)
Caused by: java.lang.ClassNotFoundException: Helper
```

Here `Uses` was compiled while `Helper.class` existed. Then `Helper.class` was
deleted. The code is correct, but the class is not where the JVM looks.
`ClassNotFoundException` is the same idea for a **reflective lookup**, where
code asks for a class by its name as a string, such as
`Class.forName("Helper")`.

## JDK, JRE, JVM

You will see three short names. The table shows what each one contains:

| Name | What it holds |
|---|---|
| **JVM** (Java Virtual Machine) | runs bytecode |
| **JRE** (Java Runtime Environment) | the JVM and the standard library: enough to *run* Java |
| **JDK** (Java Development Kit) | the JRE, `javac` and other tools: enough to *build* Java programs |

Each row contains everything in the row before it. The **standard library** is
the large set of ready-made classes that every Java program can use, such as
`String`, `List` and `Files`. In the past, you could download the JRE alone,
for computers that only run Java programs. Today, many Java distributions offer
only the JDK.

This machine has a JDK: `java -version` and `javac -version` both answer.

## Your turn

In `Greeter.java`, write:

- a public class `Greeter`;
- `public static String greet(String name)`, which **returns** `Hello, <name>!`
  and does not print it. `greet("Ada")` is `"Hello, Ada!"`, and `greet("")` is
  `"Hello, !"`;
- `public static void main(String[] args)`, which prints the result of
  `greet("world")`.

The tests call `greet` directly and compare the returned value. A printed
value cannot be compared this way. The tests also check the signature of
`main`, so write all of its words.

To try your program yourself, run `javac Greeter.java && java Greeter`. The
`&&` runs the second command only if the first one succeeded. Press **Run** to
do the same, then **Check**. You pass when every test passes.

## Key points

- `javac` takes a file name and writes bytecode. `java` takes a class name and
  runs it on the JVM.
- `javac` reports compile-time errors. A run-time error prints a stack trace,
  so look for the first line from your own file.
- A public class lives in a file with the same name, and Java 21 starts it from
  `public static void main(String[] args)`.
- The classpath lists the folders and jar files where Java looks for classes.

Next: lesson 2, *Packages, imports and structure*, groups classes into packages
and controls who can use them.
