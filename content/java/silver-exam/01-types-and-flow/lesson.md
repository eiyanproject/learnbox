---
title: "Paper 1: types, operators and flow"
summary: Mixed questions on the first half of Silver, with the type promotion and integer division traps that the real exam often uses.
order: 1
files: [Paper1.java]
run: javac Paper1.java && java Paper1
hints:
  - "`evaluate` must return 3 for (7, 2). The exam point: int division drops the fraction before any conversion to a wider type."
  - "`promote` returns the TYPE NAME of the result of `a + b`. byte + byte is int. int + long is long. Anything with a double is double. Return the string, and do not compute the value."
  - "`ternaryChain` is `n < 0 ? \"negative\" : n == 0 ? \"zero\" : \"positive\"`. The ternary is right-associative (it groups from the right), so you can chain it."
  - "`fizzOrBuzz` can use a switch on a computed key, or plain if/else. Both are fine, but check the combined case first."
---

## Chapter 0: the words in this lesson

Here are the words, commands and names that this paper uses. Read them first,
or come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **exam paper** | mixed questions on earlier lessons, with nothing new to learn |
| **integer division** | `/` on two whole numbers drops the fraction before any widening (Silver lesson 1) |
| **truncate** | drop the fraction, which rounds towards zero: `7 / 2` is 3, `-7 / 2` is -3 |
| **promotion** | values smaller than `int` become `int` in arithmetic; a wider value widens the whole expression |
| **overflow** | a result too big for its type wraps round, with no error |
| **remainder** (`%`) | keeps the sign of the left operand (the value on the left): `-7 % 3` is -1 |
| **ternary operator** | `c ? x : y`; it is **right-associative** (groups from the right), so `a ? x : b ? y : z` means `a ? x : (b ? y : z)` |
| **compound assignment** | `+=`, `-=` and similar operators cast back to the variable's type: if a `byte` `b` is 10, `b += 300` gives 54 |
| **type name** | here, a string such as `"int"` that names the type of an expression |
| **FizzBuzz** | a well-known exercise: "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for both |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Paper1.java && java Paper1` | builds and runs this paper's file |

### Java names

| Name | What it does |
|---|---|
| `byte`, `short`, `int`, `long`, `float`, `double` | the numeric primitive types, narrowest to widest |
| `Integer.MAX_VALUE + 1` | wraps to `Integer.MIN_VALUE` |
| `(byte) x` | a narrowing cast |
| `n % 15 == 0` | divisible by both 3 and 5 |
| `String.valueOf(n)` | a number as text, such as `"7"` |

---

This paper teaches nothing new. It tests the Silver objectives from the first
four lessons, mixed and without labels. The questions are written as the exam
writes them: short methods where the answer depends on one rule.

## The rules being tested

Read these again before you start, because each one appears at least once:

- **Integer division truncates** (drops the fraction). The type of the variable
  that receives the result does not change that. `double d = 7 / 2` is `3.0`.
- **Promotion goes up, never down.** In arithmetic, a type narrower than `int`
  becomes `int`. If either operand (value) is wider, the whole expression becomes
  the wider type.
- **Overflow wraps with no error.** `Integer.MAX_VALUE + 1` is negative.
- **`%` keeps the sign of the left operand.** `-7 % 3` is `-1`.
- **The ternary is right-associative.** Java reads `a ? x : b ? y : z` as
  `a ? x : (b ? y : z)`, so you can chain ternaries.
- **Compound assignment casts for you.** `byte b = 10; b += 300;` compiles and
  gives a wrapped value. In contrast, `b = b + 300` does not compile. This rule
  catches many people.

The next program shows each rule as a line of output. Use it as a practice question. Cover the output, write down each line that you expect, then compare.

```java
public class Rules {
    public static void main(String[] args) {
        double d = 7 / 2;
        System.out.println(d);
        System.out.println(Integer.MAX_VALUE + 1);
        System.out.println(-7 % 3);
        int a = 5;
        System.out.println(a > 3 ? "big" : a > 1 ? "medium" : "small");
        byte b = 10;
        b += 300;                  // (byte) (10 + 300)
        System.out.println(b);
    }
}
```

```output
3.0
-2147483648
-1
big
54
```

Here is how each line is worked out:

- `7 / 2` is integer division, so it gives `3`. Only then is it widened to `3.0`.
- `MAX_VALUE + 1` wraps round to the most negative `int`.
- `-7 % 3`: `-7 / 3` truncates towards zero to `-2`, and `-2 * 3` is `-6`.
  So the remainder is `-7 - (-6)`, which is `-1`. It takes the sign of the left
  operand.
- `a > 3` is true, so Java takes the first branch and never looks at the rest of
  the chain.
- `b += 300` computes `10 + 300 = 310` as an `int`, then casts it back to
  `byte`. A byte holds -128 to 127, so 310 wraps: `310 - 256` is `54`.

This table gives the promotion rules for the `promote` question. The result is
the wider of the two operand types, but never narrower than `int`:

| Left | Right | Result |
|---|---|---|
| `byte` | `byte` | `int` |
| `short` | `byte` | `int` |
| `int` | `long` | `long` |
| `long` | `float` | `float` |
| `int` | `double` | `double` |

`long` plus `float` is a `float`, even though a `long` has more bits. In the
widening order, `float` comes after `long`. The reason is that `float` covers a
much wider range of values, with less precision.

## Your turn

In `Paper1.java`:

- `public static int evaluate(int a, int b)` — returns `a / b` with integer
  division. `evaluate(7, 2)` is `3`. `evaluate(-7, 2)` is `-3`, because Java
  truncates towards zero.
- `public static String promote(String leftType, String rightType)` — receives
  two of `"byte"`, `"short"`, `"int"`, `"long"`, `"float"`, `"double"`. It
  returns the name of the type of their sum, as a string. Use the promotion
  table: `promote("byte", "byte")` is `"int"`. Do not compute any sums, because
  this question is about the rule.
- `public static String ternaryChain(int n)` — returns `"negative"`, `"zero"` or
  `"positive"`. Write it as a chained ternary.
- `public static String fizzOrBuzz(int n)` — returns `"FizzBuzz"` for multiples
  of 15, `"Fizz"` for other multiples of 3, and `"Buzz"` for other multiples of
  5. For any other number, it returns the number as a string (`"7"`).
- `public static byte compound(byte start, int add)` — returns the result of
  `start += add`. A result that is too big wraps and does not fail:
  `compound((byte) 10, 300)` is `54`.
