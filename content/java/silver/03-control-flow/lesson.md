---
title: Control flow and switch
summary: if and the ternary operator, the fall-through of the old switch statement, the switch expression that fixes it, and loop control with labels.
order: 3
files: [Flow.java]
run: javac Flow.java && java Flow
hints:
  - "`grade` is a chain of if/else. Check the highest boundary first, or a high score matches a lower branch first."
  - "`dayType` is a switch. Use an arrow switch expression, such as `case SATURDAY, SUNDAY -> \"weekend\";`. It cannot fall through by accident."
  - "`firstMultiple` returns the first value in the array that n divides, or -1. A plain loop with an early `return` is the clearest form."
  - "`countdown` builds \"3,2,1\". Add the separator between items, not after each one, or you get a comma at the end."
---

## What you'll learn

A program that runs the same lines every time cannot react to anything. You
need to choose between branches and repeat work, and two of Java's tools for
this have exam traps.

After this lesson you can:

- choose a branch with `if`, the ternary operator and an if/else chain;
- trace the old `switch` statement and write a switch expression;
- repeat work with the four Java loops;
- leave loops with `break`, `continue` and labels.

Builds on: lesson 1, *Primitives, casting and operator traps* (`boolean` and
integer division).

This lesson covers choices and loops. It does not cover arrays in detail
(lesson 4, *Arrays, multidimensional arrays and varargs*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **control flow** | how a program chooses which lines run, and how often |
| **condition** | a `boolean` expression that decides a branch or a loop |
| **branch** | one of the paths that an `if` or a `switch` can take |
| **block** | statements in curly braces `{ }` that run together |
| **statement** vs **expression** | a statement does something, and an expression gives a value. `if` is a statement, the ternary operator an expression |
| **ternary operator** | `condition ? a : b` gives `a` if true, otherwise `b` |
| **if/else ladder** | a chain of `else if` branches. The first true one runs, so order matters |
| **truthiness** | treating 0 or empty as false. Java does not do this: a condition must be `boolean` |
| **`switch`** | compares one value with a list of constant `case` labels |
| **`case` label** | a value to match. It only marks where running starts |
| **`default`** | where a switch goes when no case matches |
| **fall-through** | in the old switch, running on past the next label until a `break` |
| **switch expression** | the arrow form (Java 14 and later). It gives a value and never falls through |
| **arm** | one `case ... ->` line of a switch expression |
| **`yield`** | gives the value of a block arm in a switch expression |
| **exhaustive** | covers every possible value. A switch expression must be exhaustive |
| **enum** | a type with a fixed list of named constants, such as `DayOfWeek` |
| **loop** | code that repeats |
| **iteration** (round) | one run of the body of a loop |
| **classic `for`** | start, condition, step: `for (int i = 0; i < n; i++)` |
| **`while`** | checks first, so it may run zero times |
| **`do-while`** | checks after, so it always runs at least once |
| **enhanced `for`** | `for (String s : items)` takes each element in turn, without its index |
| **trace table** | a table with a row for each check of the condition, to follow a loop by hand |
| **`break`** / **`continue`** | leave the loop / skip to the next round |
| **label** | a name and a colon before a loop, so `break outer` leaves the outer loop |
| **flag variable** | a `boolean` that you set to remember that something happened |
| **separator** | the comma between items. Put it between them, not after each one |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Flow.java && java Flow` | builds and runs this lesson's file |

### Java keywords and names

| Name | What it does |
|---|---|
| `if (c) { } else if (d) { } else { }` | runs the first branch whose condition is true |
| `score >= 50 ? "pass" : "fail"` | the ternary |
| `switch (day) { case 6: ... break; default: ... }` | the old switch statement |
| `case SATURDAY, SUNDAY -> "weekend";` | one arm of a switch expression, with two labels |
| `case 1 -> { ...; yield x * 2; }` | an arm with a block |
| `for (int i = 0; i < n; i++)` | count from 0 up to `n - 1` |
| `while (c) { }`, `do { } while (c);` | loop while `c` holds; check before / after |
| `for (int day : new int[] {5, 6})` | loop over an array made on the spot |
| `break outer;` | leaves the loop labelled `outer:` |
| `return -1;` | the "not found" answer, and an early exit from the loop |
| `DayOfWeek` | the enum of the seven days |
| `score / 10` | integer division: 72 becomes 7 |

### Errors

| Error | Means |
|---|---|
| `incompatible types: int cannot be converted to boolean` | a condition such as `if (1)` or `if (x = 5)` that is not a `boolean` |
| `the switch expression does not cover all possible input values` | a switch expression without `default` or every case |
| *(no error at all)* | a forgotten `break`, or an if/else ladder in the wrong order: wrong results, silently |

---

A program that always runs the same lines in the same order cannot react to
anything. **Control flow** is how it chooses: run a block only if a condition is
true, pick a branch by a value, or repeat until the work is done. Java's tools
look like C's. The exam tests two of them in detail: `switch` and the label on
a loop. The newer switch *expression* fixes an old trap of the older form.

## if and the ternary operator

## if, and the ternary

`if (condition) { ... } else { ... }` runs one block or the other. The
**ternary operator**, `condition ? a : b`, makes the same choice but gives a
value: `a` if the condition is true, otherwise `b`:

```java
String label = score >= 50 ? "pass" : "fail";
```

This fragment uses `score`, an `int` defined somewhere else. It does the same as:

```java
String label;
if (score >= 50) {
    label = "pass";
} else {
    label = "fail";
}
```

The ternary operator is an **expression**, so it produces a value. `if` is a
**statement** and does not. For this reason, the ternary operator can go inside
a method call, as in `System.out.println(n > 0 ? "positive" : "not positive")`.
`if` cannot go there.

### The order of an if/else ladder is the logic

An `if` / `else if` chain, also called an **if/else ladder**, runs the
**first** branch whose condition is true and skips the rest. So the order of
the conditions is part of the meaning. The following grading chain checks the
lowest score first. It runs on three scores:

```java
public class Ladder {
    static String grade(int score) {
        if (score >= 50) {
            return "pass";
        } else if (score >= 70) {          // never reached for 70 or more...
            return "merit";
        } else if (score >= 90) {          // ...and neither is this
            return "distinction";
        }
        return "fail";
    }

    public static void main(String[] args) {
        System.out.println(grade(95));      // expected distinction
        System.out.println(grade(75));      // expected merit
        System.out.println(grade(40));
    }
}
```

```output
pass
pass
fail
```

95 is at least 50, so the first branch matches, and Java never looks at the
other two. Every score from 50 up is a "pass". To fix it, test the highest
boundary first: `>= 90`, then `>= 70`, then `>= 50`. Each later branch can then
assume that the earlier ones failed. When Java checks `>= 70`, it already knows
that the score is below 90. The `grade` exercise in this lesson has this shape.

Every condition in Java must be a `boolean`. Java has no **truthiness**: it does
not treat 0, empty strings or null as false, as Python and JavaScript do. So
`if (1)` does not compile. `if (x = 5)`, a common mistake with `=` in place of
`==`, does not compile either, unless `x` is a boolean. Both fail with
`incompatible types: int cannot be converted to boolean`. This rule removes a
whole family of bugs that C has.

## switch: the old form fell through

A `switch` compares one value with a list of constants, called the `case`
labels, and jumps to the label that matches. It goes to `default` if none
match. It works on `int` and the smaller integer types, `char`, `String` and
enums. Since Java 21 it also works on objects by type, which this lesson does
not cover.

```java
switch (day) {
    case 6:
    case 7:
        type = "weekend";
        break;          // without this, execution continues into the next case
    default:
        type = "weekday";
}
```

A `case` label only marks where to *start*. After Java jumps there, it runs
every line that follows, past the next labels, until it reaches a `break` or
the end of the `switch`. This is called **fall-through**. Here, day 6 jumps to
`case 6:`, finds no code there, and falls into the lines of `case 7:`. These
lines set "weekend", and the `break` stops it before `default`.

Fall-through is a design choice, and stacking `case 6:` and `case 7:` uses it.
But a forgotten `break` is a silent bug, and the exam uses it often. When you
read a `switch`, follow each case to the next `break`. The last program in this
lesson has a missing `break` on purpose.

## switch expressions

Since Java 14, the arrow form gives a value and cannot fall through:

```java
String type = switch (day) {
    case SATURDAY, SUNDAY -> "weekend";
    default -> "weekday";
};
```

In this fragment, `day` is a `DayOfWeek`, an enum of the seven days, so the
labels are its constants.

The arrow form improves three things. It needs no `break`, one arm can have
several labels, and it is an expression, so you can assign the result. Each
`case ... ->` line is an **arm**: the labels before the arrow, and the value
after it. Only the matching arm runs, and nothing falls into the next one.

Compare the two forms doing the same job. The old form needs a variable
declared first, an assignment in each case, and a `break` after each one. The
main idea, "Saturday and Sunday are the weekend", is hidden in this extra code.
The new form says only the main idea:

```java
// statement: assigns in each case, and needs every break
String type;
switch (day) {
    case SATURDAY:
    case SUNDAY:
        type = "weekend";
        break;
    default:
        type = "weekday";
}

// expression: produces the value directly
String type = switch (day) {
    case SATURDAY, SUNDAY -> "weekend";
    default -> "weekday";
};
```

When an arm needs several statements, use a block and `yield`. `yield` gives
the value of the block. It works like `return`, but for the switch, not for the
method:

```java
case 1 -> { int x = compute(); yield x * 2; }
```

A switch **expression** must be **exhaustive**: it must cover every possible
value, or have a `default`. It must give a value for any input. If a value is
missing, the compiler reports an error (`the switch expression does not cover
all possible input values`). A switch **statement** does not need to be
exhaustive. If nothing matches, it does nothing.

## Loops

Java has four loops. Each one repeats a block of code:

- `for (int i = 0; i < n; i++) { ... }`, the classic counting loop: a start
  (`int i = 0`), a condition checked before every round (`i < n`), and a step
  run after every round (`i++`, add one to `i`).
- `while (condition) { ... }`, which checks the condition before every round,
  so it may run zero times.
- `do { ... } while (condition);`, which checks *after* every round, so it
  always runs at least once.
- the **enhanced for**, which visits each element of an array or collection:

```java
for (String s : items) { ... }
```

Read the colon as "in": for each `s` in `items`. The **enhanced for** gives you
the element, not the index. You cannot change the array through it. `s = "x";`
inside the loop changes only the loop variable, not the array. Use a classic
`for` when you need the position.

When a loop is hard to follow, trace it. Draw a table with a column for each
variable and for the condition. Write one row each time Java checks the
condition. The next loop adds 3 four times:

```java
int result = 0;
for (int i = 0; i < 4; i++) {
    result += 3;
}
```

The trace table for this loop is:

| `result` | `i` | `i < 4` |
|---|---|---|
| 0 | 0 | true |
| 3 | 1 | true |
| 6 | 2 | true |
| 9 | 3 | true |
| 12 | 4 | false: the loop ends |

The last row shows two facts. Java checks the condition one more time than the
body runs. Also, `i` ends at 4, one more than the last value that the body saw.

`break` leaves the loop, and `continue` skips to the next round. Both can take a
**label**: a name followed by a colon, written before a loop. With a label,
they act on an outer loop and not on the inner one:

```java
outer:
for (...) { for (...) { if (found) break outer; } }
```

In this sketch, the `...` stand for real loop headers. A plain `break` inside
the inner loop leaves only the inner loop, and the outer loop continues.
`break outer` leaves both at once. Labels are the only safe use of a jump like
"goto" in Java. They mean that you do not need a flag variable.

## The traps in one program

```java
public class Flow {
    public static void main(String[] args) {
        for (int day : new int[] {5, 6}) {
            String type = "unset";
            switch (day) {
                case 5:
                    type = "friday";          // no break: falls into case 6
                case 6:
                    type = type + "+weekend";
                    break;
                default:
                    type = "weekday";
            }
            System.out.println(day + " " + type);
        }

        int n = 0;
        do { n++; } while (n < 0);            // false at once, but the body ran
        System.out.println("do-while ran " + n);

        String found = "none";
        outer:
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                if (i * j == 2) { found = i + "," + j; break outer; }
            }
        }
        System.out.println(found);

        int score = 72;
        System.out.println(switch (score / 10) {
            case 9, 10 -> "A";
            case 7, 8 -> "B";
            default -> "C";
        });
    }
}
```

```output
5 friday+weekend
6 unset+weekend
do-while ran 1
1,2
B
```

Here is what each line of output shows:

- Day 5 matches `case 5:` and sets `"friday"`. There is no `break`, so it falls
  into `case 6:`, which adds `"+weekend"`.
- Day 6 jumps straight to `case 6:`, so `type` still holds its starting value,
  `"unset"`. The missing `break` causes this result.
- The `do-while` condition `n < 0` is false at the first check, but the body
  has already run once.
- The nested loops first reach `i * j == 2` at `i = 1, j = 2`, and
  `break outer` stops both loops there.
- `72 / 10` is `7` (integer division), which matches `case 7, 8`.

`new int[] {5, 6}` creates an array with these two values, so the loop can go
through them.

## Your turn

In `Flow.java`, write these methods:

- `public static String grade(int score)` returns `"A"` for 90 or more, `"B"`
  for 80 or more, `"C"` for 70 or more, `"D"` for 60 or more, and `"F"`
  otherwise. So 90 is an `"A"` and 89 is a `"B"`.
- `public static String dayType(int day)` returns `"weekday"` for 1 to 5,
  `"weekend"` for 6 and 7, and `"invalid"` for anything else (such as 0 or 8).
  Write it as a switch.
- `public static int firstMultiple(int[] values, int n)` returns the first
  value, in array order, that `n` divides exactly. It returns -1 if none does,
  and also for an empty array. "First" means earliest, not smallest:
  `firstMultiple(new int[] {6, 4}, 2)` is `6`.
- `public static String countdown(int from)` returns the numbers from `from`
  down to 1, separated by commas, with no comma at the end. `3` gives
  `"3,2,1"`, `1` gives `"1"`, and 0 or less gives `""`.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- An if/else chain runs the first true branch, so check the highest boundary
  first.
- The old `switch` falls through until a `break`. A switch expression does not
  fall through, and it must be exhaustive.
- `while` may run zero times, `do-while` runs at least once, and the enhanced
  `for` gives no index.
- `break` and `continue` can take a label to act on an outer loop.

Next: lesson 4, *Arrays, multidimensional arrays and varargs*, stores many
values.
