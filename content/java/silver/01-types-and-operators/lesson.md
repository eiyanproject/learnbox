---
title: Primitives, casting and operator traps
summary: The eight primitives, which conversions happen by themselves and which need a cast, integer division, and the promotion rules that exam questions use.
order: 1
files: [Numbers.java]
run: javac Numbers.java && java Numbers
hints:
  - "`averageOf(int, int)` must keep the fraction. Divide by 2.0, or cast one operand, or the division happens in int before the result becomes a double."
  - "`narrow(long)` needs an explicit `(int)` cast. A long does not fit in an int, so the compiler refuses to convert it by itself."
  - "`overflowed()` should return Integer.MAX_VALUE + 1, which wraps round to Integer.MIN_VALUE. Java does not throw an exception on integer overflow."
  - "In `isEven`, use `n % 2 == 0`. It must work for negative numbers too. In Java -3 % 2 is -1, not 1, so a comparison with 1 would be wrong."
---

## What you'll learn

Java checks the type of every value, and the rules for mixing types can
surprise you. The exam asks many questions about these rules.

After this lesson you can:

- choose a primitive type and write a literal for it;
- say which conversions are automatic and which need a cast;
- predict the result of integer division, `%` and promotion;
- predict what happens on overflow and with `i++` and `++i`.

Builds on: Environment lesson 1, *javac, java and the classpath* (compiling,
running and `jshell`).

This lesson covers primitive types and their operators. It does not cover
text (Silver lesson 2, *Strings, immutability and StringBuilder*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **type** | the kind of value that a variable holds. You set it when you write the code |
| **reference type** | the variable holds a reference to an object, such as a `String` |
| **primitive type** | the variable holds the value itself: one of the eight types in the next table |
| **bit** | one binary digit. More bits means a bigger range |
| **literal** | a value written directly in code: `42`, `1.5`, `'A'`, `"hi"` |
| **suffix** | the `L` in `10L` (a `long`) or the `f` in `1.5f` (a `float`) |
| **UTF-16 code** | the number that stands for a character: `'A'` is 65 |
| **local variable** | a variable declared inside a method. It has no value until you give it one |
| **field** | a variable declared in a class, outside methods. It starts at `0`, `false` or `null` |
| **initialise** | give a variable its first value |
| **widening** | convert to a type with a bigger range. It is automatic and safe |
| **narrowing** | convert to a smaller range. It needs a cast and may lose data |
| **cast** | the target type in brackets before a value: `(int) l` |
| **lossy conversion** | a conversion that could lose information |
| **operand** | a value that an operator works on: in `7 / 2`, the values 7 and 2 |
| **integer division** | `/` with two whole numbers. Java drops the fraction and rounds towards zero |
| **remainder** (`%`) | what is left after division. It has the sign of the left-hand number |
| **promotion** | values smaller than `int` become `int` in any arithmetic |
| **compound assignment** | `+=`, `-=`, `*=` and so on. It includes a hidden cast back to the variable's type |
| **overflow** | a result too big for its type wraps round to the other end, without any warning |
| **floating point** | how `double` and `float` store decimals, in binary. Most decimal fractions are not exact |
| **post-increment** (`i++`) | use the old value, then add one |
| **pre-increment** (`++i`) | add one, then use the new value |
| **string concatenation** | `+` with a string on either side joins text, read from left to right |
| **thread** | a separate line of execution (Gold lesson 6) |

### The primitive types

| Type | Holds |
|---|---|
| `byte`, `short`, `int`, `long` | whole numbers in 8, 16, 32 and 64 bits; `int` is the default |
| `float`, `double` | decimals in 32 and 64 bits; `double` is the default |
| `char` | one character, as a 16-bit number |
| `boolean` | only `true` or `false`, never 0 or 1 |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `jshell` | try an expression at once, such as `(int) 'A'` |
| `javac Numbers.java && java Numbers` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `Integer.MAX_VALUE`, `Integer.MIN_VALUE` | the largest and smallest `int` |
| `Byte.MIN_VALUE` | the smallest `byte`, -128 |
| `10_000_000_000L` | a `long` literal; the underscores are only for reading |
| `(int) big`, `(byte) 200`, `(char) (code + 1)` | casts |
| `Math.addExact(a, b)` | adds, but throws instead of overflowing |
| `java.math.BigDecimal` | exact decimal arithmetic, for money |
| `new BigDecimal("0.1").add(...)` | make one from a string, then add |
| `n % 2 == 0` | true for even numbers, negative ones included |
| `System.out.println(a + " " + b)` | prints the values with a space between |

### Errors

| Error | Means |
|---|---|
| `incompatible types: int cannot be converted to boolean` | a number was used where a `boolean` is needed |
| `variable total might not have been initialized` | a local variable was used before it was given a value |
| `incompatible types: possible lossy conversion from long to int` | narrowing without a cast |
| `ArithmeticException` | thrown by `Math.addExact` on overflow (and by integer division by zero) |

---

Every variable in Java has a type that you set when you write the code. The
compiler checks every assignment against this type. Most types are **reference
types**: the variable holds a reference to an object, such as a `String`. Eight
types are **primitive types**: the variable holds the value itself. The value
is a number, a character or true/false, with no object around it.

Primitives are fast and small. They have rules for conversion from one type to
another, and these rules surprise most people once. The exam asks much more
about the borders between types than about the types alone.

The table lists the eight primitive types:

| Type | Bits | Notes |
|---|---|---|
| `byte` | 8 | -128 to 127 |
| `short` | 16 | |
| `int` | 32 | the default for integer literals |
| `long` | 64 | literal needs `L`: `10000000000L` |
| `float` | 32 | literal needs `f`: `1.5f` |
| `double` | 64 | the default for decimal literals |
| `char` | 16 | unsigned, holds one UTF-16 unit |
| `boolean` | — | only `true` / `false`, never 0 or 1 |

More bits means a bigger range. An `int` goes from about minus 2.1 billion to
plus 2.1 billion, and a `long` goes to about 9.2 quintillion. A **literal** is
a value that you write directly in the code, like `42` or `1.5`. A
whole-number literal is an `int` unless it ends in `L`. A decimal literal is a
`double` unless it ends in `f`. For this reason you need these suffixes. You may
put underscores inside numbers to make them easier to read: `10_000_000_000L`.

A `char` holds one character as a number, its UTF-16 code. For example, `'A'`
is 65. Characters use single quotes, and strings use double quotes. A
`boolean` is not a number. Unlike C, Java does not treat `1` as true, so
`boolean flag = 1;` is a compile error
(`incompatible types: int cannot be converted to boolean`).

### Local variables have no default value

A variable that you declare inside a method is a **local variable**. Java does
not give it a starting value. If you use it before you give it one, you get a
compile-time error, not a zero:

```text
error: variable total might not have been initialized
    System.out.println(total);
                       ^
```

Fields (variables declared in a class, outside any method) are different. They
start at `0`, `false` or `null`. This difference surprises people, because the
same declaration, `int total;`, behaves differently in different places.

You can check facts like these yourself in `jshell` (Environment lesson 1). Try
`Integer.MAX_VALUE`, `Byte.MIN_VALUE` or `(int) 'A'`, and each one answers at
once.

## Widening is silent, narrowing is not

**Widening** converts a value to a type with a bigger range. It can never lose
information, so Java does it automatically. **Narrowing** goes the other way,
and the value might not fit. So Java makes you ask for it with a **cast**: the
target type in brackets before the value.

```java
int i = 10;
long l = i;        // widening: always safe, automatic
int back = (int) l; // narrowing: might lose data, so you must say so
```

These lines belong inside a method. If you leave out the cast, the code does not
compile:

```text
error: incompatible types: possible lossy conversion from long to int
        int back = l;
                   ^
```

"Lossy" means that some information could be lost. The compiler does not check
whether *this* value would fit. It refuses because a `long` in general might
not fit.

The types widen in this order: `byte -> short -> int -> long -> float ->
double`.

A `char` widens to `int`. To go backwards along this order, you need a
cast. The cast drops the bits that do not fit, without any warning.
For example, `(int) 10_000_000_000L` keeps only the lowest 32 bits of the
64-bit number. They make `1410065408`, as the last program in this lesson
shows. A cast tells the compiler "I know, do it anyway". It does not check the
result.

## Integer division truncates

```java
int a = 7 / 2;          // 3, not 3.5
double b = 7 / 2;       // still 3.0 - the division happened in int first
double c = 7 / 2.0;     // 3.5
```

When both operands of `/` are integer types, Java does **integer division**. It
drops the fraction and rounds towards zero. If at least one operand is a
`double` (or a `float`), Java does ordinary division.

The middle line is one of the most common traps in the whole exam. Java first
works out the right-hand side on its own, and only then assigns the result.
The type on the left does not change how Java works out the expression. When
the result widens to `double`, the fraction is already gone.

The remainder operator `%` also rounds towards zero, so its result has the sign
of the left-hand number. `7 % 2` is `1`, but `-7 % 2` is `-1`, not `1`. Python
gives `1` there, but Java and C do not. This matters for an "is it odd?"
check. `n % 2 == 1` is false for every negative odd number. But `n % 2 != 0`
and `n % 2 == 0` give correct answers for all numbers.

## Promotion

In any arithmetic expression, Java first changes operands smaller than `int`
into `int`. This step is called **promotion**. It is a widening that Java does
by itself while it works out an expression:

```java
byte a = 10, b = 20;
byte c = a + b;         // does NOT compile: a + b is an int
byte d = (byte) (a + b);
```

The second line fails with
`incompatible types: possible lossy conversion from int to byte`. `a + b` is an
`int`, and storing an `int` in a `byte` is narrowing. The same happens with
`char`: `char next = ch + 1;` is an error, and it needs `(char) (ch + 1)`.

If one operand has a larger type, the whole expression widens to that type.
`int` plus `long` gives a `long`, and `int` times `double` gives a `double`.

The exam often uses one exception. The **compound assignment** operators (`+=`,
`-=`, `*=` and so on) include a hidden cast back to the variable's type. So
`b += 1;` compiles for a `byte b`, although `b = b + 1;` does not.

## Overflow is silent

`Integer.MAX_VALUE + 1` gives `Integer.MIN_VALUE`, with no exception and no
warning. **Overflow** happens when a result is too big for its type. The number
wraps round from the largest value to the smallest, like a car's distance
counter rolling over. Code that expects an error here is wrong, and tests
rarely catch it. To fix it, use a bigger type (`long`). Or use
`Math.addExact(a, b)`, which throws an `ArithmeticException` instead of
wrapping.

### Decimals are not exact

A `double` stores numbers in binary. Most decimal fractions, such as 0.1, have
no exact binary form, so small errors appear. `0.1 + 0.2` prints
`0.30000000000000004`. That is fine for measurements, but very bad for money.


For exact decimal arithmetic, Java has the class `java.math.BigDecimal`.
`new BigDecimal("0.1").add(new BigDecimal("0.2"))` is exactly `0.3`. Create it
from a string, as here. `new BigDecimal(0.1)` would copy the error of the
`double`.

## Increment and decrement

`i++` and `++i` both add one to `i`. The difference is the value that the
expression itself gives. It matters when you use the result in the same
statement. Predict the four printed numbers before you read the output:

```java
public class Increment {
    public static void main(String[] args) {
        int i = 5;
        int a = i++;      // a gets the OLD value, then i becomes 6
        System.out.println(a + " " + i);

        int j = 5;
        int b = ++j;      // j becomes 6 first, and b gets the NEW value
        System.out.println(b + " " + j);
    }
}
```

```output
5 6
6 6
```

Read `i++` as "use `i`, then add one" (**post-increment**). Read `++i` as "add
one, then use `i`" (**pre-increment**). `i--` and `--i` work in the same way,
but they subtract. On a line of its own, `i++;` and `++i;` do the same thing.
The exam puts them inside larger expressions, where they do not.

`i++` is really three steps: read `i`, add one, and write `i` back. This
matters when several threads share a variable (Gold lesson 6).

## Every rule in one program

The next program uses all the earlier rules. Predict each line that it prints
before you read its output:

```java
public class Promotion {
    public static void main(String[] args) {
        int a = 7 / 2;
        double b = 7 / 2;
        double c = 7 / 2.0;
        System.out.println(a + " " + b + " " + c);

        long big = 10_000_000_000L;
        System.out.println((int) big);           // the high bits are thrown away
        System.out.println(Integer.MAX_VALUE + 1);

        byte x = 10, y = 20;
        System.out.println((byte) (x + y) + " " + (byte) 200);

        char ch = 'A';
        int code = ch;                            // char widens to int
        System.out.println(code + " " + (char) (code + 1));
    }
}
```

```output
3 3.0 3.5
1410065408
-2147483648
30 -56
65 B
```

Here is each output line in turn:

1. Integer division gives 3 twice, and the second one prints as the `double`
   `3.0`.
2. The cast of ten billion keeps only its low 32 bits.
3. `MAX_VALUE + 1` wraps to the most negative `int`.
4. `(byte) 200` does not fit in a byte's range of -128 to 127, so it wraps to
   -56 (200 - 256).
5. `'A'` is the number 65, so adding 1 and casting back gives `'B'`.

Inside `println`, `+` with a string on either side means "join as text". Java
reads `+` from left to right. For this reason, `a + " " + b` prints the values
with a space between them and does not add them.

## Your turn

In `Numbers.java`, write these methods:

- `public static double averageOf(int a, int b)` returns the true average, with
  its fraction. `averageOf(7, 2)` is `4.5`, and `averageOf(-2, -3)` is `-2.5`.
- `public static int narrow(long value)` returns the value as an `int`, with an
  explicit cast. Small values stay the same. For a value too big for an `int`,
  the high bits are dropped: `narrow(4294967303L)` (2³² + 7) is `7`.
- `public static int overflowed()` returns `Integer.MAX_VALUE + 1`. The tests
  expect `Integer.MIN_VALUE`.
- `public static boolean isEven(int n)` works for negative numbers too:
  `isEven(-4)` is `true`, and `isEven(-3)` is `false`.
- `public static char nextLetter(char c)` returns the next character:
  `nextLetter('a')` is `'b'`. Remember that `c + 1` is an `int`.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- A primitive variable holds the value itself. `L` and `f` mark `long` and
  `float` literals.
- Widening is automatic. Narrowing needs a cast, and the cast can drop bits.
- Integer division drops the fraction. `%` has the sign of the left-hand
  number, and small operands are promoted to `int`.
- Overflow wraps round without a warning. `i++` gives the old value and `++i`
  gives the new value.

Next: lesson 2, *Strings, immutability and StringBuilder*, works with text.
