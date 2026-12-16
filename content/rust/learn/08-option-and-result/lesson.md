---
title: Option and Result
summary: No null, no exceptions. Model "maybe missing" and "might fail" in the type, and propagate errors with ?.
order: 8
files: [src/drills.rs, src/lib.rs]
run: cargo test
hints:
  - "`find_index`: loop with `for (i, item) in items.iter().enumerate()`; `return Some(i)` on a match; `None` after the loop."
  - "`parse_age`: `let n: i64 = s.trim().parse().map_err(|_| format!(\"not a number: {}\", s.trim()))?;` then check `0..=150` and return `Ok(n as u8)`."
  - "`add_strings` returns the same error type as `parse`, so `?` can pass it straight up: `Ok(a.trim().parse::<i64>()? + b.trim().parse::<i64>()?)`."
  - "`safe_divide(a, b)`: `if b == 0 { None } else { Some(a / b) }`, or use `a.checked_div(b)`."
---

## What you'll learn

Almost every program has to handle a value that might be missing and an
operation that might fail. Rust puts both in the type, so the compiler
makes sure you deal with them.

After this lesson you can:

- return `Option` for "might be missing" and `Result` for "might fail";
- take the value out with `match`, `unwrap_or`, `map` and, in tests,
  `unwrap`;
- pass an error up to the caller with the `?` operator;
- turn one error type into another with `map_err`.

Builds on: lesson 7, *Enums and match*: `Option` and `Result` are enums.

This lesson covers `Option`, `Result` and `?`. It does not cover designing
your own error types (Intermediate lesson 2, *Designing errors*) or closures
in depth (lesson 11, *Iterators and closures*).


## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **null** | another languages' "nothing" value, which any reference might secretly be; Rust has none |
| **exception** | another languages' error that jumps out of a function, invisible in its signature; Rust has none |
| **`Option<T>`** | either `Some(value)` or `None`: "might be missing" |
| **`Result<T, E>`** | either `Ok(value)` or `Err(error)`: "might fail" |
| **generic** (`<T>`) | works for any type `T` (Learn lesson 12) |
| **in scope** | usable without a `use`; `Option`, `Some`, `None`, `Ok`, `Err` always are |
| **`ParseIntError`** | the error from parsing text that is not a whole number |
| **panic** | stop the program with a message |
| **`unwrap`** / **`expect`** | take the value out, panicking on `None` or `Err`; `expect` adds your message |
| **closure** | a small inline function: `\|n\| n * 2` (Learn lesson 11) |
| **the `?` operator** | "give me the value, or return the error now" |
| **propagate** | pass an error up to the caller |
| **`From`** | the trait `?` uses to convert an error type |
| **signed type wide enough** | `i64` holds both `151` and `-3`, so they can be range-checked |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `cargo test` | compiles and runs the tests |

### Rust names

| Name | What it does |
|---|---|
| `Some(3)`, `None`, `Ok(42)`, `Err(e)` | the variants |
| `"42".parse::<i32>()` | a `Result<i32, ParseIntError>` |
| `s.trim()` | the text without surrounding whitespace |
| `opt.unwrap_or(0)` | the value, or 0 |
| `opt.map(\|n\| n * 2)` | changes the value inside, if any |
| `opt.is_some()`, `opt.is_none()` | tests |
| `res.ok()` | a `Result` turned into an `Option` |
| `res.unwrap_or_default()` | the value, or the type's default (0 for numbers) |
| `res.map_err(\|e\| e.to_string())` | changes the error type |
| `let n: i64 = s.parse()?;` | parse, or return the error |
| `items.iter().position(\|x\| x == target)` | the index of the first match, as an `Option` |
| `for &n in nums` | copies each number out of the slice |

### Errors

| Error | Means |
|---|---|
| `called Result::unwrap() on an Err value` | a panic from `unwrap` |
| `invalid digit found in string` | how a `ParseIntError` prints |
| `error[E0277]: ? couldn't convert the error to String` | `?` with no `From` conversion; use `map_err` |
| `the ? operator can only be used in a function that returns Result or Option` | `?` with nowhere to return the error |
| `cannot multiply Option<i32> by {integer}` | using an `Option` as if it were the value |

---

Two questions come up in almost every program: "what if there is nothing
there?" (no user with that name, no even number in the list) and "what if it
fails?" (the text is not a number, the file does not exist).

Many languages answer the first with **null**: a special value meaning
"nothing", which every reference might secretly be. Forget to check for it,
and the program crashes at run time, wherever the null finally gets used.
Tony Hoare, who introduced null in 1965, later called it his "billion-dollar
mistake". The second question is usually answered with an **exception**. It
jumps out of the function, invisible in its signature, so a reader cannot
tell which calls may fail.

Rust has neither. Instead, two ordinary enums from the standard library make
"might be missing" and "might fail" part of a function's **type**. They are
built exactly like the enums of lesson 7, *Enums and match*. The caller can
see them in the signature, and the compiler will not let them forget.

## Option

```rust
enum Option<T> {
    Some(T),
    None,
}
```

(This is how the standard library defines it; you do not write it
yourself.) The `<T>` means `Option` works for any type `T`. An `Option<i32>`
holds either `Some(an i32)` or `None`; an `Option<String>` holds either
`Some(a String)` or `None`. (Writing such generic types yourself is lesson
12, *Generics and lifetimes*.) `Option`, `Some` and `None` are always in
scope, so you write `Some(3)`, not `Option::Some(3)`.

```rust
fn first_even(nums: &[i32]) -> Option<i32> {
    for &n in nums {
        if n % 2 == 0 {
            return Some(n);
        }
    }
    None
}

match first_even(&[1, 3, 4]) {
    Some(n) => println!("found {n}"),
    None => println!("no even numbers"),
}
```

(`for &n in nums` takes each `&i32` the slice gives and copies the number out
of it, so `n` is a plain `i32`.)

An `Option<i32>` is **not** an `i32`, and that is the whole point. You cannot
use it as a number until you have dealt with the `None` case:

```rust
let n = first_even(&[1, 3, 4]);
let doubled = n * 2;      // error[E0369]: cannot multiply `Option<i32>` by `{integer}`
```

With null, `n * 2` would compile and fail on the day the list had no even
number. Here it cannot compile, so that day never comes.

> Try it: predict what `first_even(&[])` and `first_even(&[7, 8, 9, 10])`
> return. Then write the `match` that prints a message for each case.

::drill 1

## Result

```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

`Result` is for operations that can fail. `Ok` holds the value of type `T`
on success; `Err` holds an error of type `E` saying what went wrong. Unlike
`None`, an `Err` carries information. For example, `"42".parse::<i32>()`
returns `Result<i32, ParseIntError>`:

```rust
match "42".parse::<i32>() {
    Ok(n) => println!("{n}"),
    Err(e) => println!("bad number: {e}"),
}
```

(`parse::<i32>()` names the target type directly. This `::<...>` syntax is
the same one `collect` used in lesson 3, *Control flow*.) A `ParseIntError`
prints as a human-readable reason, such as `invalid digit found in string`.

::drill 2

## Taking the value out: unwrap and expect

The quickest way to get the value out is `unwrap()`. It gives the value
inside `Some` or `Ok`. On `None` or `Err` it **panics**, stopping the
program:

```rust
fn main() {
    let n: i32 = "x".parse().unwrap();
    println!("{n}");
}
```

```text
thread 'main' (4242) panicked at src/main.rs:2:30:
called `Result::unwrap()` on an `Err` value: ParseIntError { kind: InvalidDigit }
```

The panic message says which thread failed; the number in brackets is its
ID, different on every run. It says where (`src/main.rs`, line 2, column 30)
and why, printing the `Err` value in debug form. `expect("message")` does the
same but puts your own message first. So `.expect("age must be a number")`
explains the failure in words.

`unwrap` and `expect` are fine in tests, in quick experiments, and where a
failure would really be a bug in your own program. Some failures happen in
normal use, such as a user typing text instead of a number. Crashing is the
wrong answer there: handle them with `match`, the methods in the next
section, or `?`.

## Handy methods

Both types have many helpers, so you rarely need a full `match`:

```rust
opt.unwrap_or(0)              // the value, or 0 if None
opt.is_some()   opt.is_none() // ask which variant it is
opt.map(|n| n * 2)            // Some(5) becomes Some(10); None stays None
res.unwrap_or_default()       // the value, or the type's default (0, "", ...)
res.ok()                      // Result to Option: Ok(v) to Some(v), Err to None
res.map_err(|e| e.to_string())   // change the error, keep the Ok value
```

(Calls on some `opt: Option<i32>` and `res: Result<i32, ...>`.) `|n| n * 2`
is a **closure**, a small function written inline. It takes `n` and returns
`n * 2`. Closures get a lesson of their own, lesson 11, *Iterators and
closures*. For now, read `|x| expr` as "given `x`, produce `expr`".

> Try it: predict `Some(3).map(|n| n + 1)`, `None::<i32>.unwrap_or(7)` and
> `"x".parse::<i32>().ok()`. Check them against the program in *Optional:
> run it*, which uses the same methods.

::drill 3 4 5 6 7 8 9

## The ? operator

A function that does several steps that can fail would need a `match` for
each one. Here is one step, written out in full:

```rust
use std::num::ParseIntError;

fn double_string(s: &str) -> Result<i32, ParseIntError> {
    let n: i32 = match s.parse() {
        Ok(v) => v,
        Err(e) => return Err(e),    // give up, and hand the error to our caller
    };
    Ok(n * 2)
}
```

That `match`, "give me the value, or return the error", is so common that it
has its own operator, **the `?` operator**. `?` after a `Result` means
exactly that:

```rust
fn double_string(s: &str) -> Result<i32, ParseIntError> {
    let n: i32 = s.parse()?;     // on Err, double_string returns that Err now
    Ok(n * 2)
}
```

On `Ok(v)`, the expression `s.parse()?` is `v`. On `Err(e)`, the function
returns `Err(e)` immediately, and the lines after it never run. The error
**propagates** (is passed up) to the caller, who can deal with it or pass it
up again with their own `?`.

`?` does a little more than that `match`. It returns `Err(From::from(e))`,
converting the error to the function's error type when a conversion is
defined. When none is, you get an error like this one, from a function
returning `Result<i32, String>`:

```text
error[E0277]: `?` couldn't convert the error to `String`
  |
2 | fn f(s: &str) -> Result<i32, String> {
  |                  ------------------- expected `String` because of this
3 |     let n: i32 = s.parse()?;
  |                  ---------^ the trait `From<ParseIntError>` is not implemented for `String`
  |                  |
  |                  this can't be annotated with `?` because it has type `Result<_, ParseIntError>`
  |
  = note: the question mark operation (`?`) implicitly performs a conversion on the error value using the `From` trait
```

The fix is to convert the error yourself before the `?`:
`s.parse().map_err(|e: ParseIntError| e.to_string())?`, or with your own
message, `map_err(|_| format!("not a number: {s}"))?`. (`From` is a trait,
lesson 10, *Traits*; Intermediate lesson 2, *Designing errors*, builds on
this.)

Two more rules:

- `?` only works inside a function that itself returns `Result` (or
  `Option`), because it needs somewhere to return the error to. Used in a
  function returning `()` or `i32`, it is a compile error.
- `?` works on `Option` too, in a function returning `Option`: `None` is
  returned early, `Some(v)` gives `v`.

::drill 10

## Optional: run it

```rust
use std::num::ParseIntError;

fn first_even(nums: &[i32]) -> Option<i32> {
    for &n in nums {
        if n % 2 == 0 {
            return Some(n);
        }
    }
    None
}

fn double_string(s: &str) -> Result<i32, ParseIntError> {
    let n: i32 = s.parse()?;
    Ok(n * 2)
}

fn main() {
    println!("{:?} {:?}", first_even(&[1, 3, 4]), first_even(&[1, 3]));
    match "4x".parse::<i32>() {
        Ok(n) => println!("{n}"),
        Err(e) => println!("bad number: {e}"),
    }

    let opt: Option<i32> = None;
    println!("{} {:?}", opt.unwrap_or(0), Some(5).map(|n| n * 2));
    println!("{:?} {:?}", double_string("21"), double_string("x").map_err(|e| e.to_string()));

    let res: Result<i32, String> = Err("nope".into());
    println!("{:?} {}", res.clone().ok(), res.unwrap_or_default());
}
```

```output
Some(4) None
bad number: invalid digit found in string
0 Some(10)
Ok(42) Err("invalid digit found in string")
None 0
```

Line by line:

- `[1, 3]` has no even number, so `None`.
- `"4x"` failed to parse, and the `Err` arm printed the reason.
- `unwrap_or` supplied the 0 for `None`.
- `double_string("x")` returned early at the `?`, and `map_err` turned its
  `ParseIntError` into a `String`.
- `.ok()` of an `Err` is `None`, and the default for `i32` is 0. `.clone()`
  is there because `.ok()` takes the `Result` by value, and the next call
  still needs it.

## Your turn

In `src/lib.rs`, write:

- `find_index(items, target)` returns the position of the first item equal
  to `target`, as `Some(position)`, or `None` if it is not there.
- `parse_age(s)` returns the text as an age, a `Result<u8, String>`:
  - ignore whitespace around the number: `" 7\n"` is `Ok(7)`;
  - text that is not a whole number gives `Err("not a number: <text>")`, for
    example `"not a number: forty"` and `"not a number: 4.5"`;
  - a whole number outside 0 to 150 gives `Err("out of range: <n>")`: both
    `"151"` and `"-3"` are out of range, not "not a number". Parse into a
    signed type wide enough for both, such as `i64`, then check the range.
- `add_strings(a, b)` parses both as `i64`, ignoring surrounding
  whitespace, and returns `Ok` of their sum. It passes any `ParseIntError`
  up unchanged with `?`: `add_strings("1", "two")` returns the very error
  `"two".parse::<i64>()` gives.
- `safe_divide(a, b)` returns `Some(a / b)`, or `None` when `b` is 0.

Here **Run** runs `cargo test`, a fast way to see compile errors. Then press
**Check**. You pass when every test passes, the drills' tests included.

## Key points

- `Option<T>` is `Some(value)` or `None`; `Result<T, E>` is `Ok(value)` or
  `Err(error)`. Neither can be used as the value inside until you handle the
  other case.
- `unwrap` and `expect` panic on `None` or `Err`: fine in tests, wrong for
  failures that happen in normal use.
- `unwrap_or`, `map`, `ok` and `map_err` handle the common cases without a
  full `match`.
- `?` gives the value inside `Ok` or `Some`, or returns the error to the
  caller at once. It works only in a function that returns `Result` or
  `Option`.

Next: lesson 9, *Vec, String and HashMap*, stores many values in `Vec`, `String` and
`HashMap`.
