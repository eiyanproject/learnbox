---
title: Files, paths and NIO.2
summary: Path compared with File, reading a whole file or streaming it, and try-with-resources to close what you open.
order: 7
files: [Files2.java]
run: javac Files2.java && java Files2
hints:
  - "`Files.writeString(path, text)` and `Files.readString(path)` are the one-line forms for small files."
  - "`countLines` should stream rather than load everything: `try (Stream<String> lines = Files.lines(path)) { return lines.count(); }` - and that stream MUST be closed, which is why it needs try-with-resources."
  - "`Files.exists(path)` before reading, or catch NoSuchFileException - the test checks the missing-file case returns the fallback."
  - "`Path.of(\"a\", \"b\")` joins segments portably; do not concatenate with \"/\"."
---

## What you'll learn

Programs read settings, write logs, and save data, all in files. The exam asks
which file methods load everything, and which streams you must close.

After this lesson you can:

- build a `Path` and use `Files` to read and write it;
- choose between reading a whole file and streaming its lines;
- close a file stream with try-with-resources;
- handle `IOException`, or wrap it in `UncheckedIOException`.

Builds on: Silver lesson 7, *Exceptions, finally and try-with-resources*, and
lesson 4, *Streams*.

This lesson covers files. It does not cover modules (lesson 8, *Modules,
annotations and reflection*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **file API** | the classes a language gives you for working with files |
| **NIO.2** | the newer file API (Java 7), in `java.nio.file` |
| **`java.io.File`** | the old file API, still common in older code |
| **`Path`** | a location on disk; creating one touches nothing |
| **`Files`** | static methods that actually read, write, check and delete |
| **separator** | the character between folder names: `/` on Linux and macOS, `\` on Windows |
| **portable** | works on every operating system |
| **relative path** | one without a leading `/`, resolved against the current directory |
| **current directory** | the folder the program was started from |
| **encoding** | how characters map to bytes; UTF-8 is the default since Java 18 |
| **in memory** vs **streamed** | the whole file loaded at once, or one line at a time as needed |
| **file handle** | the operating system's record of an open file; a limited resource |
| **leak** | a handle that is never closed, so open handles pile up |
| **truncate** | empty a file before writing, so its old contents are replaced |
| **append** | add to the end of a file |
| **parent directory** | the folder that contains a path |
| **temporary directory** | a fresh folder for short-lived files |
| **checked exception** | `IOException`: must be caught or declared (Silver lesson 7) |
| **wrap and rethrow** | catch a checked exception and throw an unchecked one with it as the cause |
| **cause** | the original exception kept inside a wrapper, from `getCause()` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `mkdir -p a/b/c` | the shell's way to create every missing folder; `Files.createDirectories` does the same |
| `javac Files2.java && java Files2` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `Path.of("data", "notes.txt")` | the path `data/notes.txt`, with the right separator |
| `dir.resolve("notes.txt")`, `p.getParent()` | a path inside `dir`; the folder containing `p` |
| `Files.writeString(p, text)` | writes the file, replacing what was there |
| `Files.writeString(p, text, StandardOpenOption.APPEND)` | adds to the end; add `CREATE` to make the file if missing |
| `Files.readString(p)` | the whole file as one `String` |
| `Files.readAllLines(p)` | a `List<String>` of every line, all in memory |
| `Files.lines(p)` | a lazy `Stream<String>` backed by the open file; close it |
| `Files.newBufferedReader(p)` | a reader for line-by-line control |
| `Files.createDirectories(dir)` | creates every missing folder |
| `Files.createTempDirectory("lesson")` | a fresh temporary folder |
| `Files.exists`, `isDirectory`, `size` | checks |
| `Files.delete(p)`, `Files.deleteIfExists(p)` | delete, throwing if missing; delete if there |
| `try (Stream<String> lines = Files.lines(p)) { }` | closes the file when done |
| `StandardCharsets.UTF_8` | the UTF-8 encoding, passed explicitly in older code |
| `throw new UncheckedIOException(e);` | rethrows an `IOException` as unchecked |
| `FileReader`, `BufferedReader` | older reading classes |

### Errors

| Error | Means |
|---|---|
| `IOException` | checked: an input/output failure |
| `NoSuchFileException` | the file or folder does not exist (a subclass of `IOException`) |
| `FileNotFoundException` | the old API's version of a missing file |
| `UncheckedIOException` | an unchecked wrapper around an `IOException` |
| `OutOfMemoryError` | `readAllLines` on a file too big for memory |

---

Programs read settings, write logs, and load and save data, and all of that uses
files. Java has two **file APIs**. The old one, `java.io.File`, is still common
in existing code. The newer one, **NIO.2** (Java 7, in `java.nio.file`), splits
the job in two: `Path` for locations and `Files` for operations. The exam
expects you to know both and to prefer the new one. Its errors are clearer, and
its methods are much handier.

```java
Path p = Path.of("data", "notes.txt");     // portable joining, no separators
Files.writeString(p, "hello");
String text = Files.readString(p);
```

This is a fragment. `Path.of("data", "notes.txt")` builds the path
`data/notes.txt`. It puts in the right **separator** for the operating system
(`/` on Linux and macOS, `\` on Windows), so you never write one by hand. This
makes the code **portable**. A path without a leading `/` is a **relative
path**. It starts from the **current directory**, the folder that the program
was started from.

You will still see `java.io.File`, `FileReader` and `BufferedReader` in older
code and in search results. They work, but new code should not need the old
`File` and `FileReader`. `Files` does the same jobs in fewer lines, with clearer
exceptions. A missing file gives a `NoSuchFileException` that names it, not a
general `FileNotFoundException` or only `false`.

A file stores text as bytes, and an **encoding** says how characters map to
bytes. `Files.readString` and `Files.writeString` use UTF-8 when you give no
encoding. Since Java 18, the default for the rest of Java, such as
`FileReader`, is UTF-8 too. Before that, it depended on the operating system.
So older code passes `StandardCharsets.UTF_8` explicitly.

A `Path` is only a location. Creating one does not touch the disk, and a path to
a file that does not exist is allowed. `Files` is where the work happens. All of
its methods are static and take a `Path`. `dir.resolve("notes.txt")` gives the
path of `notes.txt` inside `dir`. `p.getParent()` gives the **parent
directory**, the folder that contains `p`.

## Reading

| | |
|---|---|
| `Files.readString(p)` | the whole file as one String |
| `Files.readAllLines(p)` | a `List<String>`, all in memory |
| `Files.lines(p)` | a lazy `Stream<String>` |
| `Files.newBufferedReader(p)` | a reader for manual control |

The difference matters. `readAllLines` on a 4 GB log can run out of memory.
`lines` does not, because it reads one line at a time when the stream asks for
it. This is the same laziness as in any stream. **`Files.lines` returns a stream
backed by an open file**, so you must close it:

```java
try (Stream<String> lines = Files.lines(path)) {
    return lines.count();
}
```

This is a fragment from inside a method. A stream is `AutoCloseable`, so
try-with-resources closes it, and the file with it, when the block ends. This
happens even if counting throws.

If you forget, every call **leaks** a **file handle**. The exam likes this,
because the code looks like ordinary stream code. A file handle is the operating
system's record of an open file. Each process may have only a limited number
open. On some systems, an open file can also cause trouble when you try to delete it.
Streams from collections hold nothing and need no closing. Only streams over an
I/O resource need it.

## Writing

```java
Files.writeString(p, text);                                  // truncates
Files.writeString(p, text, StandardOpenOption.APPEND);       // appends
Files.createDirectories(p.getParent());                      // mkdir -p
```

**Truncate** means empty the file first. The plain form creates the file if
needed and replaces what it held. `APPEND` adds to the end instead. It fails if
the file does not exist, unless you also pass `StandardOpenOption.CREATE`.
Writing into a folder that does not exist fails with `NoSuchFileException`.
`createDirectories` creates every missing folder on the path, like the shell's
`mkdir -p`. It does nothing if they already exist.

## Useful checks

`Files.exists`, `Files.isDirectory` and `Files.size` check things.
`Files.delete` throws if the file is missing, and `Files.deleteIfExists` does
not.

Most of these methods throw `IOException`, which is **checked**. So a method
that uses files either handles it or declares `throws IOException`. This is on
purpose: a file system problem is the kind of failure that checked exceptions
are for. `NoSuchFileException`, thrown for a missing file, is a subclass of
`IOException`.

There is a third option: **wrap and rethrow**. Catch the checked exception and
throw the unchecked `UncheckedIOException`, keeping the original as its
**cause**. This is common when a method must not declare `throws`, for example
inside a lambda, or when the caller cannot sensibly recover:

```java
public static String readOrFail(Path p) {
    try {
        return Files.readString(p);
    } catch (IOException e) {
        throw new UncheckedIOException(e);
    }
}
```

The error still stops the program if nobody handles it. `getCause()` returns the
original `IOException` with its message.

## Run

```java
import java.io.IOException;
import java.nio.file.*;
import java.util.stream.Stream;

public class FilesDemo {
    public static void main(String[] args) throws IOException {
        Path ghost = Path.of("no", "such", "file.txt");      // touches no disk
        System.out.println(ghost + " exists? " + Files.exists(ghost));

        Path dir = Files.createTempDirectory("lesson");
        Path p = dir.resolve("notes.txt");
        Files.writeString(p, "one\ntwo\n");
        Files.writeString(p, "three\n", StandardOpenOption.APPEND);
        try (Stream<String> lines = Files.lines(p)) {
            System.out.println(lines.count() + " lines");
        }
        System.out.println(Files.readAllLines(p));

        Files.delete(p);
        System.out.println(Files.deleteIfExists(p));
        try {
            Files.delete(p);
        } catch (NoSuchFileException e) {
            System.out.println("delete: NoSuchFileException");
        }
        Files.delete(dir);
    }
}
```

```output
no/such/file.txt exists? false
3 lines
[one, two, three]
false
delete: NoSuchFileException
```

Here is how the output comes about:

- The path to a file that does not exist was made without error, and `exists`
  answered `false`.
- `createTempDirectory` made a new **temporary directory** for the demo.
- The second `writeString`, with `APPEND`, added a third line and did not
  replace the first two.
- After `Files.delete`, `deleteIfExists` found nothing and returned `false`, but
  a second `delete` threw.
- `main` declares `throws IOException`, so the example does not handle each
  call.

## Your turn

In `Files2.java`:

No method here declares `throws IOException`. The tests call the methods without
handling it, so a `throws` clause would stop the tests from compiling. Catch
`IOException` inside each method and rethrow it as an `UncheckedIOException`, as
shown in *Useful checks*.

- `public static void save(Path path, String text)`, which writes `text` to the
  file and replaces what was there. It creates parent directories as needed.
- `public static String load(Path path, String fallback)`, which returns the
  whole contents of the file, or `fallback` when the file does not exist.
- `public static long countLines(Path path)`, which returns the number of lines.
  Stream them with `Files.lines` and close the stream, because a test deletes
  the file right after. An empty file has 0 lines.
- `public static void append(Path path, String line)`, which adds `line` as a
  new line at the end of the file. Add the `"\n"` yourself. It creates the file
  if it does not exist yet, so two appends make a file of two lines.
- `public static List<String> findContaining(Path path, String needle)`, which
  returns the lines that contain `needle`, in order, or an empty list.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- `Path` is only a location, and the static methods of `Files` do the work.
- `readAllLines` loads every line into memory, and `lines` reads them lazily.
- Close the stream from `Files.lines` with try-with-resources, or it leaks a
  file handle.
- `IOException` is checked. Handle it, declare it, or wrap it in
  `UncheckedIOException`.

Next: lesson 8, *Modules, annotations and reflection*, covers what frameworks do
with your classes.
