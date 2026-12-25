---
title: "Paper 2: strings, arrays and equality"
summary: Questions on strings that never change and on same object against same value, plus the array traps with length and equals.
order: 2
files: [Paper2.java]
run: javac Paper2.java && java Paper2
hints:
  - "`chained` shows that String methods return new strings. Apply them in order and return the result, for example `s.trim().replace(\" \", \"_\").toUpperCase()`."
  - "`identical` must return whether the two are the SAME OBJECT, so use ==. `equivalent` must compare the content with equals. The tests compare the two on purpose."
  - "`sameElements` needs `java.util.Arrays.equals(a, b)`, because a.equals(b) on arrays only asks whether both are the same array."
  - "`describe` returns, for example, `\"[1, 2, 3] len=3\"`. Use Arrays.toString, because printing an array directly gives text such as [I@1b6d3586."
---

## Chapter 0: the words in this lesson

Here are the words, commands and names that this paper uses. Read them first,
or come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **identity** | being the same object; `==` checks this for references |
| **equivalence** | holding the same value; `equals` checks this |
| **immutable** | cannot change: a `String` never changes, so `s.toUpperCase();` alone has no effect |
| **reference equality** | the same-object check: `array.equals(other)` is true only for the very same array |
| **`length`** vs **`length()`** | arrays have the field, strings have the method |
| **exclusive end** | `substring(a, b)` stops before `b`, giving `b - a` characters |
| **regex** | a text pattern, which `split` takes: `"."` means any character, `"\\."` a real full stop |
| **chaining** | calling one method on the result of another: `s.trim().toUpperCase()` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Paper2.java && java Paper2` | builds and runs this paper's file |

### Java names

| Name | What it does |
|---|---|
| `s.trim()`, `s.toUpperCase()`, `s.replace(" ", "_")` | return new strings |
| `a == b`, `a.equals(b)` | same object; same text |
| `Arrays.equals(a, b)`, `Arrays.deepEquals` | compare array contents; nested arrays |
| `Arrays.toString(values)` | the contents as text, `"[1, 2, 3]"` |
| `s.substring(a, b)` | part of a string |
| `s.length() / 3` | a third of the length, by integer division |

---

The second paper covers strings, arrays and the equality rules for both. One
idea returns again and again: **being the same object** is different from
**holding the same value**. Java keeps the two apart everywhere, and the exam
asks about this very often.

## Worth re-reading

- **String is immutable.** A method that changes the text returns a new string.
  `s.toUpperCase();` on its own line has no effect.
- **`==` on references checks identity.** For strings it *appears* to work,
  because Java shares one object between equal literals (the string pool). It
  fails for a string that is built while the program runs.
- **Arrays use `length`, strings use `length()`.** The first is a field, the
  second is a method.
- **`array.equals(other)` is reference equality.** `Arrays.equals` compares
  elements. `Arrays.deepEquals` also compares nested arrays (arrays inside
  arrays).
- **Printing an array** gives its type and hash code (a number made from the
  object), not its contents.
- **`substring(a, b)` excludes `b`**, so the result is `b - a` characters long.
- **`split` takes a regex** (a text pattern). So splitting on `"."` matches
  every character, unless you escape the dot.

The next program shows these rules as lines of output. Use it as a practice question. Cover the output, write down each line that you expect, then compare.

```java
import java.util.Arrays;

public class Equality {
    public static void main(String[] args) {
        String s = "java";
        s.toUpperCase();
        System.out.println(s);
        String built = new StringBuilder("ja").append("va").toString();
        System.out.println((s == built) + " " + s.equals(built));

        int[][] x = {{1}}, y = {{1}};
        System.out.println(x.equals(y) + " " + Arrays.equals(x, y) + " " + Arrays.deepEquals(x, y));
        System.out.println("hello".substring(1, 4).length());
        System.out.println("a.b".split(".").length + " " + "a.b".split("\\.").length);
    }
}
```

```output
java
false true
false false true
3
0 2
```

`Arrays.equals` on a nested array compares the inner arrays with `equals`, which
means by reference. For this reason, only `deepEquals` says `true`.

The other lines work like this:

- `toUpperCase()` returned a new string that nobody kept, so `s` is still `java`.
- The string built while the program ran is a different object with the same
  characters.
- `substring(1, 4)` is positions 1, 2 and 3, so 3 characters.
- Splitting on the regex `.` leaves only empty strings, which `split` drops.
- `\\.` splits on the real dot.

## Your turn

In `Paper2.java`:

- `public static String chained(String s)` — returns the text trimmed, then with
  spaces replaced by underscores, then in capitals, in that order.
  `"  hello world "` gives `"HELLO_WORLD"`.
- `public static boolean identical(String a, String b)` — returns whether they
  are the same object. (Here `==` is correct, because this is the question being
  asked.)
- `public static boolean equivalent(String a, String b)` — returns whether they
  hold the same characters.
- `public static boolean sameElements(int[] a, int[] b)` — compares element by
  element. Arrays of different lengths are not the same. The same numbers in a
  different order are not the same either.
- `public static String describe(int[] values)` — returns text such as
  `"[1, 2, 3] len=3"`, and `"[] len=0"` for an empty array.
- `public static String middle(String s)` — returns the middle third of a string
  whose length divides by three. `"123456"` is split into `"12"`, `"34"` and
  `"56"`, so the answer is `"34"`. For `"abc"` it is `"b"`. If one third is `n`
  characters long, the middle runs from position `n` up to (not including)
  `2 * n`.
