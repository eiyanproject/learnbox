---
title: Strings, immutability and StringBuilder
summary: Why every String method returns a new String, when not to use ==, and the one case where you should change text in place.
order: 2
files: [Text.java]
run: javac Text.java && java Text
hints:
  - "`shout` should trim, change to capitals and add an exclamation mark. Each String method RETURNS a new String, so `s.trim()` alone does nothing."
  - "`reverse` is a job for StringBuilder: `new StringBuilder(s).reverse().toString()`."
  - "`sameContent` must use `.equals()`, not `==`. The test builds a String at run time on purpose, so the two are not the same object."
  - "`initials`: split on whitespace, take charAt(0) of each part, make it a capital, and join. `String.join` or a StringBuilder both work."
---

## What you'll learn

Programs handle text all the time. Java strings have two behaviours that cause
silent bugs, and the exam returns to them again and again.

After this lesson you can:

- use the common `String` methods, knowing that each one returns a new string;
- compare text with `equals` and explain why `==` can give a wrong answer;
- split text into parts with `split`, including the regex traps;
- build long text with `StringBuilder`.

Builds on: lesson 1, *Primitives, casting and operator traps* (`char` and
`int`).

This lesson covers strings and `StringBuilder`. It does not cover arrays in
detail (lesson 4, *Arrays, multidimensional arrays and varargs*) or loops
(lesson 3, *Control flow and switch*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **`String`** | Java's class for text |
| **immutable** | cannot change after it is made. `String` methods return new strings |
| **mutable** | can be changed in place, like a `StringBuilder` |
| **reference** | a link to an object. A `String` variable holds one |
| **same object** vs **same content** | `==` asks about the object, and `equals` asks about the content |
| **string pool** | the one shared copy of each string literal in the code |
| **interning** | putting a string in the pool |
| **run time** | while the program runs. Strings built then are new objects, not pooled |
| **position** (index) | where a character is, counted from 0 |
| **exclusive end** | `substring(a, b)` stops before `b`, so the result has `b - a` characters |
| **whitespace** | spaces, tabs and new lines |
| **Unicode** | the standard that gives a number to every character in every language |
| **CSV** | comma-separated values: one record per line, with commas between the fields |
| **regex** (regular expression) | a pattern language. `split` takes one |
| **escape** | a backslash that changes the meaning of the next character. In a Java string, `\\` is one backslash |
| **buffer** | the storage inside a `StringBuilder` that can change |
| **chaining** | call a method on what the previous call returned: `sb.append("a").append("b")` |
| **return-this** | a method that changes the object and returns that same object |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Text.java && java Text` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `s.length()` | number of characters (a method: brackets; arrays use the field `length`) |
| `s.charAt(i)` | the character at position `i`, as a `char` |
| `s.substring(a, b)` | the characters from `a` up to, not including, `b` |
| `s.indexOf(t)` | where `t` first appears, or -1 |
| `s.trim()`, `s.strip()` | a copy without spaces at the ends; `strip` knows Unicode spaces |
| `s.toUpperCase()`, `s.toLowerCase()` | a copy in capitals or small letters |
| `s.replace(a, b)` | a copy with every `a` replaced by `b` |
| `s.split(regex)` | the pieces between matches of the pattern, as a `String[]` |
| `split("\\.")`, `split("\\s+")` | split on a real full stop; on any run of whitespace |
| `s.isBlank()` | `true` if empty or only whitespace |
| `a.equals(b)`, `a.equalsIgnoreCase(b)` | same text; same text ignoring capitals |
| `new String("java")` | a new string object, not the pooled one |
| `Integer.parseInt("1815")` | text to an `int` |
| `String.join(".", parts)` | joins pieces with a separator |
| `new StringBuilder()`, `new StringBuilder(s)` | an empty builder; one starting with `s` |
| `sb.append(x)`, `insert`, `delete`, `reverse()` | change the builder and return it |
| `sb.toString()` | the builder's contents as an ordinary `String` |
| `s += i` | builds a whole new string each time; slow in a loop |

### Errors

| Error | Means |
|---|---|
| `StringIndexOutOfBoundsException` | a position outside the string, as in `"hello".substring(1, 9)` |
| *(no error at all)* | `s.trim();` with the result thrown away: it compiles and does nothing |

---

Java's `String` class handles text. It differs from strings in some other
languages in two important ways. A `String` can never change, and `==` does not
compare the text. Both cause bugs that compile and run without any error.

A `String` in Java is **immutable**: after it is made, its characters can never
change. No method changes it. A method that seems to change a string really
returns a new one and leaves the original as it was.

```java
String s = "  hello ";
s.trim();                 // does nothing you can observe
s = s.trim();             // this is what you meant
```

The first line compiles and runs, but it has no effect. `trim()` builds a new
string without the outer spaces and returns it. Nothing stores the result, so
it is lost. The second line stores the new string in `s`. This is the most
common Java beginner bug, and the exam hides it in many questions.

Immutability is a design choice. You can share a string between variables and
threads, or use it as a key in a map. Nobody who holds it can change it for
the others.

## == compares references

A `String` variable holds a **reference**, a link to a string object, not the
characters. `==` on two references asks "are these the very same object?". It
does not ask "do they hold the same text?". To compare the text, use `equals`:

```java
String a = "java";
String b = "java";
String c = new String("java");

a == b        // true  - both point at the same pooled literal
a == c        // false - c is a different object
a.equals(c)   // true  - same characters
```

These are expressions with their results. The last program in this lesson
prints them.

Java keeps one shared copy of each string literal in the **string pool**. Every
`"java"` written in the code refers to that one object. Putting a string in the
pool is called **interning** it. So `==` *seems* to work, until a string comes
from input, from joining strings at run time, or from `new`. Then it fails, and
the bug appears only sometimes. **Always use `equals` to compare content.**
(`equalsIgnoreCase` also ignores capital letters.)

## The methods worth knowing

The table lists the methods that you use most:


| Method | |
|---|---|
| `length()` | the number of characters. It is a method, so it has brackets. Arrays use the field `length`, with no brackets |
| `charAt(i)` | one character, as a `char`; positions start at 0 |
| `substring(a, b)` | from a, **up to but not including** b |
| `indexOf(s)` | position, or -1 |
| `trim()` / `strip()` | remove spaces from both ends. `strip` also handles Unicode spaces, so prefer it |
| `toUpperCase()` / `toLowerCase()` | a copy in upper or lower case |
| `replace(a, b)` | all occurrences |
| `split(regex)` | note it takes a **regex**, not a literal |
| `isBlank()` | empty or only whitespace |

`substring` stops before the end position, so `"hello".substring(1, 3)` is
`"el"`: positions 1 and 2. To remember it, note that the result has `b - a`
characters. Java does not accept a position past the end, unlike Python:
`"hello".substring(1, 9)` throws `StringIndexOutOfBoundsException`.

You often use `split` for data in a fixed format, such as one line of a CSV
(comma-separated values) file. Spreadsheets can export this format:

```java
public class Csv {
    public static void main(String[] args) {
        String line = "ada,1815,London";
        String[] parts = line.split(",");
        System.out.println(parts.length);               // prints 3
        System.out.println(parts[0] + " was born in " + parts[1]);
        int born = Integer.parseInt(parts[1]);          // text to a number
        System.out.println(2026 - born);                // prints 211
    }
}
```

```output
3
ada was born in 1815
211
```

`split` returns an array of the parts. Arrays are the topic of lesson 4, and
`parts[0]` is the first part. Every part is a `String`, even `"1815"`, so you
need `Integer.parseInt` before you do arithmetic with it.

`split` takes a **regex** (regular expression), a pattern language in which some
characters have special meanings. `split(",")` is safe, because a comma means
only itself.

But a `.` means "any character". To split on a real full stop,
write `split("\\.")`. The backslash says "a real full stop". You double it
because a backslash in a Java string must also be escaped. To split on any run
of spaces, use `split("\\s+")`. Here `\s` means "a whitespace character", and
`+` means "one or more".

## StringBuilder

A `String` cannot change, so `s += i` cannot add to `s`. Instead, it builds a
whole new string, copies every character into it, and points `s` at it. In a
loop, each pass makes a new, longer `String`:

```java
String s = "";
for (int i = 0; i < 10000; i++) s += i;    // 10000 discarded objects
```

Both lines belong inside a method. The work grows with the square of the
length, so it becomes slow fast. `StringBuilder` is a **mutable** sequence of
characters for exactly this job. It changes one buffer instead:

```java
StringBuilder sb = new StringBuilder();
for (int i = 0; i < 10000; i++) sb.append(i);
String s = sb.toString();
```

`toString()` at the end turns the content of the builder into an ordinary,
immutable `String`.

The methods `append`, `insert`, `delete` and `reverse` change the builder and
return it. For this reason you can chain them: `sb.append("a").append("b")`
calls the second `append` on the same builder that the first one returned. This
**return-this** behaviour is the opposite of `String`, which returns a copy.
The exam compares the two on purpose. `sb.reverse();` changes `sb`, even if you
do not use the result. On a `String`, such a line does nothing.

You can join a few parts in one expression, such as `"Hello, " + name + "!"`.
The compiler turns it into efficient code. Avoid joining inside a loop.

## The traps in one program

Each line of this program is like an exam question. Cover the output and predict
all seven lines first:

```java
public class Strings {
    public static void main(String[] args) {
        String s = "  hello ";
        s.trim();
        System.out.println("[" + s + "]");
        s = s.trim();
        System.out.println("[" + s + "]");

        String a = "java", b = "java", c = new String("java");
        System.out.println((a == b) + " " + (a == c) + " " + a.equals(c));
        String half = "ja";
        String built = half + "va";                  // made at run time
        System.out.println((a == built) + " " + a.equals(built));

        System.out.println("hello".substring(1, 3));
        System.out.println("a.b.c".split(".").length + " " + "a.b.c".split("\\.").length);

        StringBuilder sb = new StringBuilder("abc");
        sb.append("d").reverse();                    // changes sb itself
        System.out.println(sb);
    }
}
```

```output
[  hello ]
[hello]
true false true
false true
el
0 3
dcba
```

Here is what happens, line by line:

1. The program threw away the result of the first `trim()`, so the brackets
   show the original spaces.
2. After `s = s.trim()`, the spaces are gone.
3. The literals `a` and `b` are the same object in the pool. `c` is not.
4. `built` is not the same object either, but `equals` gives true.
5. `substring(1, 3)` takes positions 1 and 2.
6. `split(".")` gives **zero** parts. `.` is the regex for "any character", so
   every character is a separator. Only empty strings are left, and `split`
   drops all empty strings at the end of the result. `split("\\.")` splits on
   real full stops and gives three parts.
7. `reverse()` changed `sb` itself.

## Your turn

In `Text.java`, write these methods:

- `public static String shout(String s)` returns the text without outer spaces,
  in capitals, with `!` added: `shout("  hello ")` is `"HELLO!"`.
- `public static String reverse(String s)` returns the characters in reverse
  order, with `StringBuilder`: `reverse("java")` is `"avaj"`, and an empty
  string stays empty.
- `public static boolean sameContent(String a, String b)` returns whether the
  two strings hold the same text. A test passes a string built at run time, so
  `==` gives the wrong answer there.
- `public static String initials(String fullName)` returns the first letter of
  each name, in capitals, each followed by a full stop: `"ada lovelace"`
  becomes `"A.L."`. Extra spaces make no difference, so `"  grace   hopper "`
  becomes `"G.H."`. Trim first, then split on runs of spaces.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- `String` methods return a new string and never change the old one.
- `==` compares objects and `equals` compares content.
- `split` takes a regex, so a real full stop is `split("\\.")`.
- Use `StringBuilder` to build text in a loop.

Next: lesson 3, *Control flow and switch*, chooses and repeats code.
