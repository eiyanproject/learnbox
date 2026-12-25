---
title: "Capstone: a command line tool"
summary: Read the arguments into a record, keep the logic away from the console, and print errors that tell the user what to do.
order: 4
files: [Tool.java]
run: javac Tool.java && java Tool count --file notes.txt
hints:
  - "`parse(String[] args)` returns an Options record. Walk through the array: the first word that is not an option is the command, `--file X` sets the file, and `--verbose` sets a boolean."
  - "An unknown flag must throw IllegalArgumentException with a message that names the flag. That is what makes a command line tool usable."
  - "`run(Options, List<String> lines)` takes the lines instead of reading a file, so you can test the logic without using the disk."
  - "`count` returns the number of lines, `words` the number of words, and `find` the lines that contain options.pattern()."
---

## What you'll learn

Many real tools run from the terminal. You can test a good one without a
terminal, and it tells you what you did wrong.

After this lesson you can:

- parse command-line arguments into a record;
- separate the logic from input and output;
- report errors with a clear message and an exit status.

Builds on: lesson 1, *Modelling a domain with types*, lesson 3, *Tests that let
you change things*, and Environment lesson 1, *javac, java and the classpath*.

This lesson covers a small command line tool. It does not cover files and paths
in detail (Gold lesson 7, *Files, paths and NIO.2*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **command-line tool** (CLI) | a program you run in the terminal with words after its name |
| **command** | the first plain word, which says what to do, such as `count` |
| **option** | a word that starts with `--` and changes how the command works |
| **value** (of an option) | the word that follows it, as in `--file notes.txt` |
| **flag** | an option with no value, such as `--verbose` |
| **arguments** (`args`) | the words after the class name, already split by the shell |
| **parse** | turn the raw words into a structure, and reject input that makes no sense |
| **I/O** | input and output: reading files, printing |
| **at the edge** | keeping I/O in `main`, so you can test the logic without it |
| **fixture file** | a file written to disk only for a test; this design avoids it |
| **usage line** | the one-line summary of how to call the tool |
| **`<a\|b>`**, **`<path>`**, **`[...]`** | in a usage line: one of these; a value you supply; optional |
| **exit status** | a number the program ends with: 0 for success, another number for failure; 2 means "used wrongly" |
| **stdout** / **stderr** | the output for results / the output for diagnostics (error messages) |
| **redirect** (`>`) | sends stdout to a file, while stderr still shows on screen |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `java Tool count --file notes.txt` | counts the lines of `notes.txt` |
| `java Tool find --file notes.txt --pattern cat` | prints the lines containing `cat` |
| `tool find ... > results.txt` | saves the results in a file |
| `javac Tool.java && java Tool ...` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `record Options(String command, String file, String pattern, boolean verbose)` | the parsed arguments |
| `static Options parse(String[] args)` | words in, `Options` out |
| `static String run(Options options, List<String> lines)` | does the work on the lines it is given |
| `args[i]`, `args[i + 1]` | the current word; the option's value |
| `arg.startsWith("--")` | the word is an option |
| `line.contains(pattern)` | the line holds the pattern |
| `String.join("\n", lines)` | joins lines with newlines |
| `Files.readAllLines(Path.of(file))` | reads the file named in the options |
| `System.out.println`, `System.err.println` | print to stdout; to stderr |
| `System.exit(2)` | ends the program with exit status 2 |

### Errors

| Error | Means |
|---|---|
| `IllegalArgumentException` | an unknown option, a missing value, no command, `find` without `--pattern`, or an unknown command |
| `Unknown option: --fil` | the tool's own message, printed with the usage line |

---

This lesson brings the earlier ones together: types that model the input, a part
that does the work, and tests that need no terminal. The program is a small text
tool, which you run like this:

```text
$ java Tool count --file notes.txt
3
$ java Tool find --file notes.txt --pattern cat
the cat sat
$ java Tool find --fil notes.txt
Unknown option: --fil
Usage: tool <count|words|find> --file <path> [--pattern <text>] [--verbose]
```

Type each command without the `$`. The first word after `Tool` is the
**command**: what to do. The words that start with `--` are **options**, which
change how it works. Some options take a **value**: the word that follows them.

## Separate parsing from doing

```java
record Options(String command, String file, String pattern, boolean verbose) {}

Options parse(String[] args)                    // strings in, structure out
String run(Options options, List<String> lines) // structure in, result out
void main(String[] args)                        // the only part that does I/O
```

These lines show only the method signatures. There are three pieces, and you can
test each one alone:

- `parse` turns the raw words into an `Options` record, and rejects input that
  makes no sense. It does not read the file or print anything.
- `run` does the real work on the lines it is *given*. It never reads a file,
  never prints, and never calls `System.exit`.
- `main` is the thin layer that connects them to the outside world. It calls
  `parse`, reads the file named in the options, calls `run` and prints the
  result. On an error it prints a message and exits.

The middle piece holds all the logic. You can test it in milliseconds by passing
a `List.of("...")` of lines. You do not need to write fixture files to disk or
capture the console output.

A first program usually has a `main` that does everything, and so nobody can
test it. The separation here is the same as between the service and its store in
lesson 2. Here the console and the file system are the parts kept at the edge.

## Arguments

`String[] args` holds what came after the class name. The shell (the program
that reads your command) has already split it into words:
`java Tool count --file notes.txt` gives `{"count", "--file", "notes.txt"}`.
There is no program name at index 0. In this, Java is unlike C and unlike
Python's `sys.argv`.

Parse the array into a meaningful structure at once. If you pass a raw
`String[]` deeper into the program, every layer has to know the argument format.

To parse, you walk along the array with an index:

1. Look at `args[i]`.
2. If it is an option that takes a value (`--file`, `--pattern`), the value is
   `args[i + 1]`. Check that there *is* one, then move on two places.
3. If it is a flag, which has no value (`--verbose`), set it and move on one
   place.
4. If it starts with `--` but is none of those, it is unknown. Reject it, and
   name it in the message.
5. Otherwise it is a plain word: the command. Move on one place.

At the end, if you saw no command, reject that too.

## Failing usefully

```text
Unknown option: --fil
Usage: tool <count|words|find> --file <path> [--pattern <text>] [--verbose]
```

A good error does three things:

- it says what was wrong;
- it says what was expected;
- it exits with a non-zero status, so that a script can tell.

A stack trace does none of these. It is a report for the author, not the user.
So `main` catches the `IllegalArgumentException` from `parse` or `run`. It
prints the message and the usage line, and exits with a non-zero status. It does
not let the exception crash the program.

In the usage line, `<count|words|find>` means "one of these", `<path>` means "a
value you supply", and square brackets mean "optional".

By convention, a program exits with 0 for success and another number for
failure. Results go to stdout, and diagnostics go to stderr
(`System.err.println`). So `tool find ... > results.txt` saves only the results,
and you still see the errors on screen. `System.exit(2)` ends the program with
exit status 2, a common choice for "you used the command wrongly".

## Your turn

In `Tool.java`:

- `record Options(String command, String file, String pattern, boolean verbose)`,
  declared inside the `Tool` class (the tests write `Tool.Options`).
- `static Options parse(String[] args)`. The first plain word is the command.
  `--file` and `--pattern` each take the next word as their value, and
  `--verbose` is a flag. Options may come in any order, before or after the
  command. An option that is not given is `null`, and `verbose` is `false`.

  Throw `IllegalArgumentException` in these cases:

  - an unknown option, with a message that contains it, such as
    `"Unknown option: --fil"`;
  - `--file` or `--pattern` with no value after it;
  - no command at all.

- `static String run(Options options, List<String> lines)`, which returns a
  string:
  - `count` gives the number of lines, such as `"3"`. An empty list gives `"0"`.
  - `words` gives the number of words, split on whitespace.
  - `find` gives the lines that contain the pattern, joined by newlines.

  `find` without a `--pattern` throws `IllegalArgumentException`, and so does
  an unknown command. `run` checks the command, not `parse`.
- `static String usage()`, which returns the usage line, naming all three
  commands.
- a `main` that puts them together. It parses, reads the file with
  `Files.readAllLines`, runs and prints. On an `IllegalArgumentException`, it
  prints the message and the usage to stderr and exits with status 2.

Press **Run**, then **Check**. **Run** uses
`java Tool count --file notes.txt`. There is no `notes.txt` unless you make one,
so expect an error about that file. You pass when every test passes.

## Key points

- Parse the arguments into a record at once.
- Keep I/O in `main`, so that `parse` and `run` can be tested alone.
- Report a wrong use with a clear message on stderr and a non-zero exit status.

Next: the Arena, where you solve timed challenges.
