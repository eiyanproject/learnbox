---
title: Arrays, multidimensional arrays and varargs
summary: Fixed length, default values, the Arrays helper methods, and why equals on two arrays does not compare their contents.
order: 4
files: [Arrays2.java]
run: javac Arrays2.java && java Arrays2
hints:
  - "`sum(int... values)` uses varargs, so inside the method `values` is an int[] and an enhanced for works. With no arguments it is an empty array, not null."
  - "`largest` should throw IllegalArgumentException for an empty array, and not return 0. An empty array has no largest element."
  - "`copyWithout` works best in two passes: count the values that stay, make an array of exactly that size, then fill it."
  - "`grid(rows, cols)` returns int[rows][cols], where each cell is row * cols + col. Use a nested loop, with rows in the outer loop."
---

## What you'll learn

Programs often hold many values of one type, such as ten scores or a week of
temperatures. Java's array does this job, and its rules appear in many exam
questions.

After this lesson you can:

- create an array, read and replace its elements, and use `length`;
- use the `Arrays` helper methods to print, sort, copy and compare arrays;
- work with arrays of arrays, including rows of different lengths;
- write a method that takes varargs.

Builds on: lesson 3, *Control flow and switch* (loops), and lesson 2,
*Strings, immutability and StringBuilder* (`equals` and `==`).

This lesson covers arrays and varargs. It does not cover collections that can
grow, such as `ArrayList` (Gold lesson 2, *Collections*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **array** | a row of values with numbers, all of one type |
| **element** | one value in an array |
| **index** | the position of an element, from 0 to `length - 1` |
| **offset** | the distance from the start. It is why indexes begin at 0 |
| **fixed length** | the size of an array is set when it is made and never changes |
| **default value** | what a new array holds: `0`, `false`, `'\u0000'` or `null` |
| **`null`** | "no object": the default for elements of a reference type |
| **array literal** | `{1, 2, 3}`: an array made from a list of values |
| **field** vs **method** | `a.length` (no brackets) vs `s.length()` |
| **in place** | changes the array itself. `Arrays.sort` does this and returns nothing |
| **reference equality** | `a.equals(b)` on arrays asks only "is it the same object?" |
| **identity hash** | the `@6d06d69c` part of the default text of an array |
| **multidimensional array** | an array of arrays: `int[][]` |
| **ragged array** | an array of arrays whose rows have different lengths |
| **varargs** | `int... values`: any number of arguments, received as an array |
| **resize** | not possible. Make a bigger copy instead |
| **run-time check** | Java checks array bounds when the line runs, not when it compiles |
| **two passes** | loop once to count, and once to fill |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Arrays2.java && java Arrays2` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `new int[3]` | an array of three `int`s, all 0 |
| `int[] b = {1, 2, 3};` | an array holding those values |
| `b[0]`, `b[2] = 9;` | read an element; replace one |
| `a.length` | the number of elements |
| `import java.util.Arrays;` | the class of array helpers |
| `Arrays.toString(a)` | the contents as text, `"[1, 2, 3]"` |
| `Arrays.sort(a)` | sorts `a` itself |
| `Arrays.copyOf(a, 5)` | a copy of length 5, padded with defaults |
| `Arrays.equals(a, b)`, `Arrays.deepEquals` | compare contents; for nested arrays |
| `Arrays.fill(a, 7)` | sets every element to 7 |
| `new int[3][4]`, `new int[3][]` | 3 rows of 4; 3 rows still to be made |
| `grid[1][2]` | row 1, position 2 |
| `static int sum(int... values)` | a varargs method; `sum()` gives an empty array |
| `String.format(String, Object...)` | a varargs method you already use |
| `throw new IllegalArgumentException("empty array");` | refuses an argument that makes no sense |
| `try { ... } catch (...) { ... }` | catches an exception (Silver lesson 7) |
| `e.getMessage()` | the exception's message text |

### Errors

| Error | Means |
|---|---|
| `ArrayIndexOutOfBoundsException` | an index below 0 or at least `length`, such as `Index 2 out of bounds for length 2` |
| `IllegalArgumentException` | thrown on purpose for a bad argument, such as an empty array |
| `[I@6d06d69c` | not an error: what printing an array directly shows |

---

An **array** holds a row of values with numbers, all of the same type: ten
scores, a week of temperatures, or the squares of a game board. It is the most
basic collection in Java, and the fastest, because its elements are next to each
other in memory. The cost is that an array has a **fixed length**. You choose
it when you create the array, and it never changes. For a collection that can
grow, Java has `ArrayList` (Gold lesson 2, *Collections*). `ArrayList` is built
on top of an array.

```java
int[] a = new int[3];              // [0, 0, 0] - never null elements for primitives
int[] b = {1, 2, 3};               // literal form
String[] s = new String[2];        // [null, null]
```

These lines belong inside a method. `int[]` is the type "array of `int`". `new
int[3]` creates an array with three elements. `{1, 2, 3}` creates an array that
holds those values, and its length is the number of values. You reach elements
by position, from 0: `b[0]` is `1`, and `b[2] = 9;` replaces the last one.

Elements start with the default value of their type: `0` for number types,
`false` for boolean, `'\u0000'` for char, and `null` for any reference type. An
array element is never without a value.

`length` is a **field**, not a method. You write `a.length`, with no brackets.
Strings use `length()`. The exam likes to test this one-character difference.

Why does the count start at 0? The elements of an array sit one after another
in memory, and the variable refers to where the first one begins. An index is
an **offset**, a distance from the start. `a[0]` means "the start, moved by 0
elements", and `a[2]` means "moved by 2". For this reason, the first element is
0 and the last is `length - 1`.

Indexes go from `0` to `length - 1`. Any other index throws
`ArrayIndexOutOfBoundsException` at run time. The compiler does not catch this,
even for a fixed number. `z[2] = 1` on an array of length 2 compiles without
errors. It fails only when that line runs, and the last program in this lesson
shows the message. Array bounds are a run-time check, not a compile-time one.

## Arrays helper methods

Arrays have almost no methods of their own. The class `java.util.Arrays` gives
them instead, as static methods that take the array as an argument. The next
lines show the most useful calls:

```java
import java.util.Arrays;

Arrays.toString(a)        // "[1, 2, 3]" - printing an array directly gives [I@1b6d
Arrays.sort(a)            // sorts IN PLACE, returns void
Arrays.copyOf(a, 5)       // a longer copy, padded with defaults
Arrays.equals(a, b)       // element by element
Arrays.fill(a, 7)         // sets every element to 7
```

The comments say what each call does, and the last program in this lesson runs
several of them. You cannot resize an array. To get a bigger one, `copyOf`
makes a new array of the size you want and copies the old elements into it.

Two points matter most:

- **`a.equals(b)` compares references**, so two arrays with the same contents
  are not equal. Use `Arrays.equals(a, b)`. For nested arrays, use
  `Arrays.deepEquals`.
- **`System.out.println(a)` prints something like `[I@6d06d69c`**: the type and
  a hash, not the contents. `[I` is the JVM's internal name for "array of
  `int`". The part after `@` is a number that comes from the object's identity.
  Use `Arrays.toString(a)` instead.

Both points have one cause. An array is an object, but it does not override
`equals` or `toString`. So it uses the default versions from `Object`, which look
at identity and not at contents.

## Multidimensional arrays

```java
int[][] grid = new int[3][4];      // 3 rows, 4 columns
int[][] ragged = new int[3][];     // rows allocated separately, may differ in length
```

Java has no true two-dimensional array. `int[][]` is an array **of arrays**, and
for this reason rows can have different lengths. `grid.length` is the number of
rows, and `grid[0].length` is the width of row 0. `grid[1][2]` reads row 1, and
then position 2 in that row. `new int[3][4]` creates the outer array and all
three rows at once. `new int[3][]` creates only the outer array. Each row is
`null` until you assign one, such as `ragged[0] = new int[5];`.

## Varargs

```java
public static int sum(int... values)
```

**Varargs** (variable arguments) are written as the type followed by `...`.
They let a method take any number of values of that type. Inside the method,
`values` is an ordinary `int[]`. The caller can pass any number of arguments,
even none, which gives an empty array and never `null`. The caller can also pass
an array: `sum(1, 2, 3)` and `sum(new int[] {1, 2, 3})` are the same call.


Varargs must be the **last** parameter, and a method can have only one.
Otherwise Java could not tell where the variable part ends. You will often use
the varargs method `String.format(String format, Object... args)`.

## The array rules in one program

```java
import java.util.Arrays;

public class ArraysDemo {
    public static void main(String[] args) {
        int[] a = new int[3];
        String[] s = new String[2];
        System.out.println(Arrays.toString(a) + " " + Arrays.toString(s));

        int[] x = {3, 1, 2};
        int[] y = {3, 1, 2};
        System.out.println(x.equals(y) + " " + Arrays.equals(x, y));
        Arrays.sort(x);
        System.out.println(Arrays.toString(Arrays.copyOf(x, 5)));
        System.out.println(String.valueOf(x).startsWith("[I@"));   // what println(x) shows

        int[][] ragged = {{1}, {2, 3, 4}};
        System.out.println(ragged.length + " " + ragged[1].length);
        System.out.println(sum() + " " + sum(1, 2, 3));

        try {
            int[] z = new int[2];
            z[2] = 1;
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println(e.getMessage());
        }
    }

    static int sum(int... values) {
        int total = 0;
        for (int v : values) total += v;
        return total;
    }
}
```

```output
[0, 0, 0] [null, null]
false true
[1, 2, 3, 0, 0]
true
2 3
0 6
Index 2 out of bounds for length 2
```

Here is what each line of output shows:

1. New arrays hold the default values.
2. `equals` on two arrays with the same contents is `false`, because they are
   different objects. `Arrays.equals` is `true`.
3. `sort` changed `x` itself, and `copyOf` made a copy of length five with
   zeros at the end.
4. The default text of an array starts with `[I@`.
5. The ragged array has 2 rows, and the second row has length 3.
6. Varargs with no arguments gives 0.
7. A write to index 2 of a two-element array throws an exception. `try` and
   `catch` (lesson 7) catch it here, so the program can print the message.

## Your turn

In `Arrays2.java`, write these methods:

- `public static int sum(int... values)` returns the total, and 0 for no
  arguments.
- `public static int largest(int[] values)` returns the biggest element. It
  must work for arrays where all values are negative: `{-5, -2, -9}` gives `-2`,
  so do not start from 0. For an empty array, it throws
  `IllegalArgumentException`, because an empty array has no largest element:
  `throw new IllegalArgumentException("empty array");`
- `public static int[] copyWithout(int[] values, int unwanted)` returns a new
  array without any copy of `unwanted`. Its length is exactly the number of
  values that remain. `{1, 2, 3, 2}` without 2 is `{1, 3}`, with length 2. If
  you remove everything, the length is 0. Do not change the array you were
  given.
- `public static int[][] grid(int rows, int cols)` returns `rows` rows with
  `cols` cells each, where cell `[r][c]` holds `r * cols + c`. `grid(2, 3)` is
  `{{0, 1, 2}, {3, 4, 5}}`. Each row must be its own array.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- An array has a fixed length, uses `length` with no brackets, and starts with
  default values.
- Use `Arrays.toString`, `sort`, `copyOf` and `equals`, because `equals` on an
  array compares references.
- `int[][]` is an array of arrays, so rows can differ in length.
- Varargs arrive as an array, must come last, and may be empty.

Next: lesson 5, *Methods, overloading and objects*, groups data and behaviour.
