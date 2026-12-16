---
title: Control flow
summary: if as an expression, loop, while and for over ranges, and returning values out of loops.
order: 3
files: [src/drills.rs, src/lib.rs]
run: cargo test
hints:
  - "`fizzbuzz` can be one `if / else if / else` chain used as the function's final expression. The number case is `n.to_string()`."
  - "`sum_of_multiples`: `for n in 1..limit { if n % 3 == 0 || n % 5 == 0 { total += n; } }`."
  - "`collatz_steps` takes `n: u64` by value, so you can shadow it as mutable: `let mut n = n;` then `while n != 1 { ... }`."
  - "`is_prime`: numbers below 2 are not prime. Otherwise try divisors from 2 while `d * d <= n`; return `false` as soon as one divides evenly."
---

## What you'll learn

Programs need to choose and to repeat, and in Rust both choosing and
looping can produce a value you keep.

After this lesson you can:

- use `if` / `else if` / `else` as an expression whose value you assign or
  return;
- repeat with `loop`, `while` and `for`, and carry a value out with `break`;
- count with ranges such as `1..10`, `1..=10` and `(1..=3).rev()`;
- order a chain of conditions so the right branch wins.

Builds on: lesson 1, *Hello, cargo* (functions and tail expressions), and
lesson 2, *Variables and types* (`mut`, shadowing, `%`).

This lesson covers `if` and the three loops. It does not cover `match`
(lesson 7, *Enums and match*) or iterator methods such as `map` and `sum`
(lesson 11, *Iterators and closures*).


## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **control flow** | choosing which code runs and how often |
| **expression** | code that produces a value; in Rust `if` and `loop` are expressions |
| **ternary operator** | `c ? a : b` in other languages; Rust uses `if` instead |
| **block** | code in `{ }`; its last expression without a semicolon is its value |
| **branch** | one of the paths an `if` can take; all must give the same type |
| **condition** | must be a `bool` |
| **truthiness** | treating 0 or empty values as false; Rust has none |
| **if/else if chain** | the first true branch runs, so order is part of the logic |
| **`loop`** | repeats forever until `break` |
| **`break` with a value** | leaves a `loop` and makes that value the loop's result |
| **`while`** | repeats while a condition holds |
| **`for`** | walks anything iterable: a range, an array, a string's characters |
| **iterable** | something that can hand out its items one by one |
| **range** | `a..b`: from `a` up to but not including `b`; `a..=b` includes `b` |
| **label** | a name starting with `'` on a loop, so `break 'outer` leaves it |
| **parameter** | immutable like a `let`; shadow it with `let mut n = n;` to change it |
| **`&'static str`** | the type of a string literal (Learn lesson 12 explains `'static`) |
| **turbofish** (`::<>`) | tells a generic function which type to produce: `collect::<Vec<_>>()` |
| **`_`** (in a type) | "let the compiler work it out" |
| **FizzBuzz** | Fizz for multiples of 3, Buzz for 5, FizzBuzz for both |
| **Collatz steps** | halve even numbers, turn odd ones into 3n + 1, count the steps to 1 |
| **prime** | a number greater than 1 divisible only by 1 and itself |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `cargo test` | compiles and runs the tests |

### Rust keywords and methods

| Name | What it does |
|---|---|
| `let label = if x > 0 { "positive" } else { "not" };` | `if` producing a value |
| `loop { ... break value; }` | a loop that hands back a value |
| `while n > 1 { }` | a `while` loop |
| `for i in 0..5`, `for i in 1..=5` | ranges, excluding / including the end |
| `(1..4).rev()`, `(0..10).step_by(2)` | reversed; every second value |
| `'outer: for ... { break 'outer; }` | a labelled loop |
| `n % 3 == 0` | divisible by 3 |
| `n.to_string()` | a number as an owned `String` |
| `.collect::<Vec<_>>()` | gathers values into a vector |
| `d * d <= n` | only try divisors up to the square root |

### Errors

| Error | Means |
|---|---|
| `expected bool, found integer` | a condition such as `if count` that is not a `bool` |
| `if and else have incompatible types` | two branches that give different types |

---

Programs need to choose and to repeat: their **control flow**. Rust's tools
are `if`, `match` (lesson 7, *Enums and match*), and three loops: `loop`,
`while` and `for`. Unlike many languages, `if` and `loop` are
**expressions**. They produce a value, like `a + b` does, so you can assign
their result.

## if is an expression

In Rust, `if` produces a value, so there is no separate ternary operator:

```rust
let label = if temperature > 30 { "hot" } else { "fine" };
```

(A fragment.) Each branch is a block whose last expression, with no
semicolon, is that branch's value, the same rule as a function body.

Both branches must produce the same type: `if x { 1 } else { "one" }` is a
compile error, because `label` must have one type whichever branch runs.

The condition must be a `bool`. Rust has no **truthiness**, which treats 0 or
empty values as false, as Python and JavaScript do. So `if count { }` does
not compile (`expected bool, found integer`): write `if count != 0`.

```rust
fn sign(n: i32) -> &'static str {
    if n < 0 {
        "negative"
    } else if n == 0 {
        "zero"
    } else {
        "positive"
    }
}
```

The whole `if` is the last expression of the function, so its value is
returned. (`&'static str` is a string literal's type; lesson 12, *Generics
and lifetimes*, explains `'static`.)

> Try it: predict `sign(-1)`, `sign(0)` and `sign(1)`. Then swap the first
> two conditions, so `n == 0` is checked first. Does any answer change?

An **if/else if chain** runs the **first** branch whose condition holds,
so the order of the checks is part of the logic. FizzBuzz written in the
order the rules are usually stated goes wrong:

```rust
fn fizzbuzz(n: u32) -> String {
    if n % 3 == 0 {
        "Fizz".to_string()
    } else if n % 5 == 0 {
        "Buzz".to_string()
    } else if n % 15 == 0 {              // never reached: 15 already matched % 3
        "FizzBuzz".to_string()
    } else {
        n.to_string()
    }
}

fn main() {
    for n in [3, 5, 15] {
        println!("{n} -> {}", fizzbuzz(n));
    }
}
```

```output
3 -> Fizz
5 -> Buzz
15 -> Fizz
```

15 divides by 3, so the first branch wins and "FizzBuzz" can never be
produced. Put the most demanding condition, divisible by both, first.
`.to_string()` turns a `&str` or a number into an owned `String`, so every
branch has the same type.

::drill 1 2 3 4

## loop

`loop` repeats forever until you `break`. `break` can carry a value out,
which becomes the value of the whole `loop` expression. So a loop can
compute a result and hand it to a `let`. That is **`break` with a value**:

```rust
let mut n = 1;
let first_big_power = loop {
    n *= 2;
    if n > 1000 {
        break n;       // the loop evaluates to 1024
    }
};
```

::drill 5

## while

```rust
let mut countdown = 3;
while countdown > 0 {
    println!("{countdown}");
    countdown -= 1;
}
```

::drill 6

## for and ranges

`for` walks anything iterable: each element of an array or vector, each
character of a string, each number in a range. Ranges are the common case:

```rust
for i in 0..5 { }      // 0, 1, 2, 3, 4    (end excluded)
for i in 1..=5 { }     // 1, 2, 3, 4, 5    (end included)
for i in (1..=3).rev() { }   // 3, 2, 1
for i in (0..10).step_by(2) { }
```

(Loop headers with empty bodies.) `a..b` counts from `a` up to but not
including `b`; `a..=b` includes `b`. `.rev()` reverses the order, and
`.step_by(2)` takes every second value.

> Try it: predict the numbers `(2..=10).step_by(4)` gives, and how many times
> `for i in 5..5 {}` runs its body. Check against the ranges in *Optional:
> run it*, at the end of the lesson.

`for` over a range can never index out of bounds and never loops forever.
That is why it is preferred over `while` with a counter, where forgetting
the `+= 1` or getting the `<` wrong is a common slip.

::drill 7 8 9

## Optional: labels

A plain `break` inside nested loops only leaves the innermost one. To break
out of an outer loop from an inner one, give it a **label**, a name starting
with an apostrophe, and break to that name:

```rust
'outer: for x in 0..10 {
    for y in 0..10 {
        if x * y == 42 {
            break 'outer;
        }
    }
}
```

## Parameters are immutable too

A parameter behaves like a `let` binding. To change it inside the function,
shadow it: `let mut n = n;`.

## Optional: run it

```rust
fn sign(n: i32) -> &'static str {
    if n < 0 {
        "negative"
    } else if n == 0 {
        "zero"
    } else {
        "positive"
    }
}

fn main() {
    println!("{} {} {}", sign(-5), sign(0), sign(9));

    let mut n = 1;
    let first_big_power = loop {
        n *= 2;
        if n > 1000 {
            break n;
        }
    };
    println!("{first_big_power}");

    println!("{:?}", (0..5).collect::<Vec<_>>());
    println!("{:?}", (1..=5).collect::<Vec<_>>());
    println!("{:?}", (1..=3).rev().collect::<Vec<_>>());
    println!("{:?}", (0..10).step_by(2).collect::<Vec<_>>());

    let mut found = (0, 0);
    'outer: for x in 0..10 {
        for y in 0..10 {
            if x * y == 42 {
                found = (x, y);
                break 'outer;
            }
        }
    }
    println!("{found:?}");
}
```

```output
negative zero positive
1024
[0, 1, 2, 3, 4]
[1, 2, 3, 4, 5]
[3, 2, 1]
[0, 2, 4, 6, 8]
(6, 7)
```

`.collect::<Vec<_>>()` gathers the values of a range into a vector so it can
be printed; iterators and `collect` are lesson 11, *Iterators and closures*.
The `::<Vec<_>>` part, the **turbofish**, tells `collect` which kind of
collection to build, and `_` lets the compiler work out the element type. The labelled loop stopped at the first pair whose
product is 42, `(6, 7)`, without trying the rest.

## Your turn

In `src/lib.rs`, write:

- `fizzbuzz(n)` returns `"Fizz"` for multiples of 3, `"Buzz"` for multiples
  of 5, `"FizzBuzz"` for multiples of both, and otherwise the number as a
  `String`. Mind the order of the checks: `fizzbuzz(30)` returns
  `"FizzBuzz"`.
- `sum_of_multiples(limit)` returns the sum of all numbers **below** `limit`
  that are multiples of 3 or 5: `sum_of_multiples(10)` returns `23`
  (3 + 5 + 6 + 9).
- `collatz_steps(n)` returns how many **Collatz steps** it takes to reach 1:
  halve an even number, and turn an odd one into `3n + 1`.
  `collatz_steps(1)` returns `0` and `collatz_steps(27)` returns `111`.
  Parameters are immutable, so shadow it first: `let mut n = n;`.
- `is_prime(n)` returns `true` for prime numbers and `false` otherwise. 0 and
  1 are not prime; 2 is. Trying divisors while `d * d <= n` is enough.

Here **Run** runs `cargo test`, a fast way to see compile errors. Then press
**Check**. You pass when every test passes, the drills' tests included.

## Key points

- `if` is an expression: each branch's last expression is its value, and
  every branch must have the same type. The condition must be a `bool`.
- A chain runs the first branch whose condition holds, so put the most
  demanding check first.
- `loop` repeats until `break`, and `break value` makes the whole loop
  produce that value; `while` repeats while a condition holds.
- `for` over a range (`a..b`, `a..=b`) cannot run out of bounds or loop
  forever, which makes it the usual way to count.

Next: lesson 4, *Ownership*, explains who is responsible for a value's
memory, and why that decides when it is freed.
