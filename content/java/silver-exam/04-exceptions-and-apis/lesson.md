---
title: "Paper 4: exceptions and the core APIs"
summary: Which catch block runs, what finally does to a return, and the boxing and date rules from the last lesson.
order: 4
files: [Paper4.java]
run: javac Paper4.java && java Paper4
hints:
  - "`finallyWins` should return the value from the finally block. A return in finally replaces the one from try, which is lost."
  - "`classify` returns the class name of the exception without its package, from `e.getClass().getSimpleName()`. It returns `\"none\"` when nothing is thrown."
  - "`sumOrNull` must not unbox a null. Check each Integer for null before you add, and return null if either one is null."
  - "`isLeap` can use `java.time.Year.isLeap(year)`, or the rule itself. A year divisible by 4 is a leap year, but a century must also be divisible by 400."
---

## Chapter 0: the words in this lesson

Here are the words, commands and names that this paper uses. Read them first,
or come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **checked exception** | must be caught or declared with `throws` |
| **unchecked exception** | under `RuntimeException`; you do not have to catch or declare it |
| **narrowest first** | catch the most specific type first, or the later catch is unreachable |
| **subclass exception** | an exception under another one: `NumberFormatException` extends `IllegalArgumentException`, so a catch for the parent catches it |
| **`finally`** | always runs; a `return` in it replaces the `return` from `try` |
| **try-with-resources** | closes its resources in reverse order of declaration |
| **integer cache** | Java shares the `Integer` objects from -128 to 127, so `==` works only for them |
| **unboxing `null`** | throws `NullPointerException` |
| **`java.time`** | the date and time classes; they are immutable, so `d.plusMonths(1);` alone changes nothing |
| **leap year** | a year divisible by 4; a century is a leap year only if it is divisible by 400 |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Paper4.java && java Paper4` | builds and runs this paper's file |

### Java names

| Name | What it does |
|---|---|
| `e.getClass().getSimpleName()` | the class name of the exception without its package, such as `"ArithmeticException"` |
| `action.run()` | runs a `Runnable` |
| `Integer sumOrNull(Integer a, Integer b)` | returns `null` when either is `null`, instead of unboxing it |
| `java.time.Year.isLeap(year)` | whether a year is a leap year |
| `java.time.Month.of(month).name()` | the month's name, such as `"JANUARY"` |

### Errors

| Error | Means |
|---|---|
| `IllegalStateException` | the object is not in a state for that call |
| `NumberFormatException` | text that is not a number |
| `ArithmeticException` | integer division by zero |
| `NullPointerException` | unboxing or using `null` |
| `java.time.DateTimeException` | an invalid date value, such as month 13 |

---

The last paper covers exceptions, and the behaviour of the core APIs (standard
library classes) from lesson 8. In these two areas, the exam often shows you
code and asks what it prints.

## Worth re-reading

- **You must handle or declare a checked exception, but not an unchecked one.**
  Everything under `RuntimeException` is unchecked.
- **Catch narrowest first.** A broader type before a narrower one is a compile
  error, not a warning.
- **`NumberFormatException extends IllegalArgumentException`.** So a catch for
  `IllegalArgumentException` also catches a `NumberFormatException`.
- **`finally` always runs**, and a `return` inside it replaces the one from
  `try`. It also throws away an exception that was on its way out. The code is
  legal, but it is a mistake.
- **try-with-resources closes in reverse order**, before `catch` or `finally`
  runs.
- **`Integer` caches -128..127**, so `==` on boxed values (`Integer` objects) is
  not reliable.
- **Unboxing `null` throws `NullPointerException`**, on a line that looks like
  ordinary arithmetic.
- **`java.time` types are immutable.** A method that changes a date returns a
  new value.

The next program shows these rules as lines of output, plus one `java.time` case that the exam likes. Use it as a practice question. Cover the output, write down each line that you expect, then compare.

```java
import java.time.LocalDate;

public class ExamApis {
    @SuppressWarnings("finally")
    static int f() {
        try {
            throw new IllegalStateException();
        } finally {
            return 7;
        }
    }

    public static void main(String[] args) {
        try {
            Integer.parseInt("x");
        } catch (IllegalArgumentException e) {
            System.out.println(e.getClass().getSimpleName());
        }
        System.out.println(f());
        Integer a = 128, b = 128;
        System.out.println(a == b);
        LocalDate d = LocalDate.of(2026, 1, 31);
        d.plusMonths(1);
        System.out.println(d + " " + d.plusMonths(1));   // no February 31st
    }
}
```

```output
NumberFormatException
7
false
2026-01-31 2026-02-28
```

Here is what each part shows:

- `parseInt("x")` throws `NumberFormatException`, and the `catch` for its parent
  `IllegalArgumentException` catches it.
- `f()` throws, but the `return` in `finally` replaces the exception with 7.
- `128` is one past the end of the `Integer` cache, so the two boxes are
  different objects.
- Adding a month to 31 January cannot give 31 February. So `plusMonths` moves
  back to the last valid day of that month, 28 February (29 in a leap year). It
  does not throw, and it does not continue into March.
- The line `d.plusMonths(1);` on its own changes nothing, as always with
  immutable types.

## Your turn

In `Paper4.java`:

- `public static int finallyWins()` — its `try` returns 1 and its `finally`
  returns 2. It shows which value the caller sees.
- `public static String classify(Runnable action)` — runs the action. It returns
  the class name, without the package, of what the action throws, such as
  `"IllegalStateException"`, `"NumberFormatException"` or
  `"ArithmeticException"`. It returns `"none"` if the action throws nothing.
  Report the actual class, not a parent: `e.getClass().getSimpleName()` does
  that.
- `public static Integer sumOrNull(Integer a, Integer b)` — returns their sum, or
  `null` if either one is `null`. The return type is `Integer`, so `null` is a
  possible result. Check before you add, because adding unboxes both values.
- `public static boolean isLeap(int year)` — returns whether the year is a leap
  year. 2024 and 2000 are leap years. 2023, 1900 and 2026 are not.
- `public static String monthName(int month)` — returns the name of the month in
  capitals: `"JANUARY"` for 1 and `"DECEMBER"` for 12. It throws
  `java.time.DateTimeException` for an invalid month such as 0 or 13.
  `java.time.Month.of(month)` does both. It returns the enum constant (a named
  value), whose `name()` is the name in capitals. It throws for anything outside
  1 to 12.
