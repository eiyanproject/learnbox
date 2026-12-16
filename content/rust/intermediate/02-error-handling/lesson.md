---
title: Designing errors
summary: A custom error enum with Display and std::error::Error, From conversions so ? converts errors for you, source chains, and Box<dyn Error> at the top.
order: 2
files: [src/lib.rs]
run: cargo test
hints:
  - "`ConfigError` has variants `Missing(String)`, `InvalidNumber { key: String, source: ParseIntError }` and `OutOfRange { key: String, value: i64 }`, with `#[derive(Debug)]`."
  - "`impl fmt::Display for ConfigError`: one `match self` arm per variant, using `write!(f, ...)` with the exact messages from the lesson."
  - "`impl std::error::Error for ConfigError { fn source(&self) -> Option<&(dyn Error + 'static)> { match self { Self::InvalidNumber { source, .. } => Some(source), _ => None } } }`."
  - "`get_port`: `let raw = config.get(\"port\").ok_or_else(|| ConfigError::Missing(\"port\".into()))?;` then `raw.trim().parse::<i64>().map_err(|source| ConfigError::InvalidNumber { key: \"port\".into(), source })?`, then the range check."
---

## What you'll learn

A caller that gets `Err("port out of range")` as a string can only read
the text. An error type lets it `match` on what went wrong, and lets `?`
convert errors for you.

After this lesson you can:

- design an error enum with one variant per way to fail;
- implement `Display` and `std::error::Error`, with `source()` linking to
  the cause;
- make `?` convert errors with `From`, or add context with `map_err`;
- return `Box<dyn Error>` at the top of a program, and `downcast_ref` it.

Builds on: Beginner lesson 8, *Option and Result* (`?` and `map_err`),
Beginner lesson 7, *Enums and match*, and Beginner lesson 10, *Traits*.

This lesson covers error types written by hand. It does not cover the
`thiserror` and `anyhow` crates, which generate the same code.


## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **caller** | the code that called your function and must react to its error |
| **error type** | an enum with one variant per thing that can go wrong |
| **variant data** | what each error carries: which file, which line, the original error |
| **`..`** (in a struct pattern) | "and any other fields" |
| **`Display`** vs **`Debug`** | the message for users (`{}`) vs the full detail for programmers (`{:?}`) |
| **`std::error::Error`** | the standard trait for "this is an error"; needs `Debug` and `Display` |
| **`source()`** | the lower-level error that caused this one |
| **source chain** | each error linked to its cause, down to `None` |
| **`dyn Error + 'static`** | some error type decided at run time, holding no short-lived borrows |
| **`From`** | the conversion `?` uses: `Err(From::from(e))` |
| **context** | information the low-level error lacks (which key, which line), added with `map_err` |
| **`Box<dyn Error>`** | "some error of any type", for `main` and top-level glue |
| **downcast** | ask a boxed error whether it is a particular type |
| **library vs application** | libraries return precise enums; applications box them |
| **`thiserror`**, **`anyhow`** | crates that automate these two styles |
| **range check** | parse into `i64` first so negative and too-large values can both be reported |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `cargo test` | compiles and runs the tests |

### Rust names

| Name | What it does |
|---|---|
| `#[derive(Debug)] enum ConfigError { Missing(String), InvalidNumber { key: String, source: ParseIntError }, OutOfRange { key: String, value: i64 } }` | the error type |
| `impl fmt::Display for ConfigError` | the messages |
| `impl std::error::Error for ConfigError { fn source(&self) -> Option<&(dyn Error + 'static)> }` | the cause |
| `impl From<io::Error> for AppError` | lets `?` convert automatically |
| `raw.trim().parse::<i64>().map_err(\|source\| ConfigError::InvalidNumber { key: key.into(), source })?` | convert with context |
| `map.get("port").ok_or_else(\|\| ConfigError::Missing("port".into()))?` | an `Option` into a `Result` |
| `u16::try_from(n)`, `n as u16` | convert after the range check |
| `fn load(...) -> Result<(u16, u16), Box<dyn Error>>` | the top-level function |
| `err.downcast_ref::<ConfigError>()` | `Some(&ConfigError)` if that is what is boxed |
| `while let Some(e) = cause { ...; cause = e.source(); }` | walks the source chain |

### Errors

| Error | Means |
|---|---|
| `error[E0277]: LoadError doesn't implement std::fmt::Display` | `Error` needs `Display` first |
| `? couldn't convert the error` | no `From` for that error; add one or use `map_err` |
| `ParseIntError`, `io::Error` | the lower-level errors wrapped here |

---

The Beginner track used `Result<T, String>` for errors. A string is fine for
a quick program. But think about the **caller** of a function that loads a
configuration and returns `Err("port out of range: 70000")`. It may want to
react differently to "the key is missing" (use a default) and "the value is
broken" (stop and complain). Then it has to inspect the text, and the day you
reword a message, its code silently breaks.

The fix is to make each kind of failure a value the caller can `match` on.
That is an error **type**, usually an enum, with one variant per thing that
can go wrong. This lesson builds one, step by step, and connects it to the
standard library's error machinery, so that `?` and printing work as
expected.

## An error enum

```rust
use std::num::ParseIntError;

#[derive(Debug)]
pub enum LoadError {
    NotFound(String),
    BadNumber { line: usize, source: ParseIntError },
}
```

(A fragment.) Each variant is one way to fail, carrying the data a caller
needs to react or to report it. Here that is *which* file was not found,
*which* line had the bad number, and the original `ParseIntError` that says
what was wrong with it. A caller can now write
`match err { LoadError::NotFound(_) => ..., ... }`. If you add a variant
later, every exhaustive `match` points out the new case (Beginner lesson 7,
*Enums and match*).

`#[derive(Debug)]` is not optional here. The `Error` trait, in the next
section but one, requires it, and `unwrap()` uses it to print the error when
it panics.

## Display: the message for people

An error type should print a message meant for a human, with `{}`. That is
the `Display` trait (lesson 10), with one `match` arm per variant:

```rust
use std::fmt;

impl fmt::Display for LoadError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            LoadError::NotFound(path) => write!(f, "file not found: {path}"),
            LoadError::BadNumber { line, .. } => write!(f, "bad number on line {line}"),
        }
    }
}
```

`{ line, .. }` binds the `line` field and ignores the rest: `..` in a struct
pattern means "and any other fields". Conventionally the message is short,
lower-case and without a full stop, because it often ends up inside a
longer one: `error: bad number on line 3`.

The two kinds of printing have different readers. `{}` (Display) is for the
user of the program. `{:?}` (Debug) is for the programmer, showing the
variant and every field:
`BadNumber { line: 3, source: ParseIntError { kind: InvalidDigit } }`.

> Try it: predict what `println!("{}", LoadError::NotFound("a.txt".into()))`
> prints, and what `{:?}` prints for the same value.

## The Error trait, and source chains

`std::error::Error` is the standard library's trait for "this is an error".
Implementing it lets your type work with everything else that handles
errors, such as `Box<dyn Error>` at the end of this lesson. It needs `Debug`
and `Display` first; forget `Display` and the compiler says so:

```text
error[E0277]: `LoadError` doesn't implement `std::fmt::Display`
 --> src/lib.rs:3:28
  |
3 | impl std::error::Error for LoadError {}
  |                            ^^^^^^^^^ unsatisfied trait bound
```

All of its methods have defaults, so `impl std::error::Error for LoadError {}`
with an empty body is a complete implementation. The one worth writing is
`source()`:

```rust
impl std::error::Error for LoadError {
    fn source(&self) -> Option<&(dyn std::error::Error + 'static)> {
        match self {
            LoadError::BadNumber { source, .. } => Some(source),
            _ => None,
        }
    }
}
```

`source()` answers "what lower-level error caused this one?". Errors come in
layers. The program could not load its settings, *because* line 3 of the
file had a bad number, *because* `"4x"` has an invalid digit. Each layer's
message is meaningful on its own, and `source()` links each to the next,
forming a **source chain**:

```text
LoadError::BadNumber        "bad number on line 3"
   └── source(): ParseIntError   "invalid digit found in string"
          └── source(): None
```

The return type reads: "maybe (`Option`) a reference (`&`) to some error
type (`dyn Error`, decided at run time) that contains no short-lived borrows
(`'static`)". `NotFound` has no underlying cause, so it returns `None`. A
good rule: put the cause in your `Display` message, or return it from
`source()`, but not both. Otherwise a printed chain shows the same text
twice. `LoadError` returns it from `source()`.

## From: making ? convert for you

Beginner lesson 8, *Option and Result*, showed that `?` on an `Err(e)`
returns `Err(From::from(e))`. It converts the error into the function's
error type, if a conversion exists. Implement `From` for your type, and
lower-level errors convert silently:

```rust
#[derive(Debug)]
enum AppError {
    Io(std::io::Error),
}

impl From<std::io::Error> for AppError {
    fn from(e: std::io::Error) -> Self {
        AppError::Io(e)
    }
}

fn read_config() -> Result<String, AppError> {
    let text = std::fs::read_to_string("app.toml")?;   // io::Error becomes AppError::Io
    Ok(text)
}
```

(A fragment.) `read_to_string` returns `Result<String, io::Error>`, and
`read_config` returns `Result<String, AppError>`. Without the `From` impl,
the `?` would fail with the ``?` couldn't convert the error`` message. With
it, `?` calls `AppError::from(e)` on the way out.

`From` only sees the lower-level error. Sometimes the new error needs
context the old one does not have: which key, which line? Then convert by
hand with `map_err`, and a closure that builds the new error from the old
one:

```rust
text.trim().parse().map_err(|source| LoadError::BadNumber { line, source })
```

(An expression.) `|source| ...` receives the `ParseIntError`. The struct
literal uses field init shorthand (Beginner lesson 6) for both `line`, from
the surrounding function, and `source`. The task uses exactly this pattern.
Its cousin `ok_or_else` turns an `Option` into a `Result`, calling a closure
for the error when the value is `None`:
`map.get("port").ok_or_else(|| ConfigError::Missing("port".into()))?`.

> Try it: in *Optional: run it*, predict what `parse_line(2, "")` returns,
> and what its `source()` prints.

## Box<dyn Error>: the application boundary

A precise error enum is right for a library, where callers need to react to
each case. At the top of an application, in `main`, there is usually only
one reaction: print the message and stop. Listing every possible error type
there would be tiresome. `Box<dyn Error>` means "some error, of any type
that implements `Error`", boxed because the types differ in size (the
`Box<dyn Trait>` of Beginner lesson 10):

```rust
fn main() -> Result<(), Box<dyn std::error::Error>> {
    let config = load_file("app.toml")?;   // a LoadError, say
    let port = get_port(&config)?;         // a ConfigError
    Ok(())
}
```

(A fragment.) Both `?`s work because the standard library implements `From`
for `Box<dyn Error>` from every type that implements `Error`. Each error is
boxed on the way out. When `main` returns an `Err`, Rust prints it in debug
form and exits with a failure status.

The box forgets the concrete type, but it can be asked.
`err.downcast_ref::<ConfigError>()` returns `Some(&ConfigError)` if the
boxed error is a `ConfigError`, otherwise `None`. The task's tests use this
to check that `load` really passes your error through.

A rule of thumb: **libraries return precise enums; `main` and top-level
glue use `Box<dyn Error>`**. Two popular crates automate these styles.
`thiserror` derives the `Display`, `Error` and `From` impls of this lesson,
and `anyhow` provides a better `Box<dyn Error>`. Knowing what they generate
makes both straightforward to use.

## Optional: run it

```rust
use std::error::Error;
use std::fmt;
use std::num::ParseIntError;

#[derive(Debug)]
enum LoadError {
    NotFound(String),
    BadNumber { line: usize, source: ParseIntError },
}

impl fmt::Display for LoadError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            LoadError::NotFound(path) => write!(f, "file not found: {path}"),
            LoadError::BadNumber { line, .. } => write!(f, "bad number on line {line}"),
        }
    }
}

impl Error for LoadError {
    fn source(&self) -> Option<&(dyn Error + 'static)> {
        match self {
            LoadError::BadNumber { source, .. } => Some(source),
            _ => None,
        }
    }
}

fn parse_line(line: usize, text: &str) -> Result<i32, LoadError> {
    text.trim().parse().map_err(|source| LoadError::BadNumber { line, source })
}

fn main() {
    let e = parse_line(3, "4x").unwrap_err();
    println!("{e}");
    let mut cause = e.source();
    while let Some(c) = cause {
        println!("caused by: {c}");
        cause = c.source();
    }
    println!("{e:?}");
    println!("{}", LoadError::NotFound("app.toml".into()));
    let boxed: Box<dyn Error> = Box::new(e);       // any Error fits the box
    println!("{boxed} / {}", boxed.downcast_ref::<LoadError>().is_some());
    println!("{:?}", parse_line(1, " 7 ").ok());
}
```

```output
bad number on line 3
caused by: invalid digit found in string
BadNumber { line: 3, source: ParseIntError { kind: InvalidDigit } }
file not found: app.toml
bad number on line 3 / true
Some(7)
```

The `while let` loop walks the source chain: one cause, then `source()` of
the `ParseIntError` is `None` and the loop ends. Debug shows every field;
Display only the message. After boxing, the message is unchanged, and
`downcast_ref` recovers the concrete type.

## Your turn

In `src/lib.rs`, configuration arrives as a `HashMap<String, String>` of key
to raw text. Write:

- `ConfigError`, deriving `Debug`, with exactly these variants:
  `Missing(String)`, `InvalidNumber { key: String, source: ParseIntError }`
  and `OutOfRange { key: String, value: i64 }`.
- `Display` for it, using the key's name in each message. The tests use
  both `port` and `workers`.
  - `Missing` prints `missing key: port`.
  - `InvalidNumber` prints `port is not a number`. The cause goes in
    `source()`, not in the message.
  - `OutOfRange` prints `port out of range: 70000`.
- `Error` for it, with `source()` returning the `ParseIntError` for
  `InvalidNumber`, and `None` for the other two.
- `get_port(config)` returns the `"port"` value as a `u16` from 1 to 65535.
  Whitespace around it is ignored: `" 8080 "` gives 8080.
  - A missing key gives `Missing("port")`.
  - Text that is not a whole number gives `InvalidNumber`.
  - Numbers outside the range, **including negative ones**, give
    `OutOfRange` with the parsed value: `"0"`, `"70000"` and `"-1"` give
    values 0, 70000 and -1. So parse into `i64` first, then check the
    range, then convert.
- `get_workers(config)` returns the `"workers"` value, or `Ok(4)` when the
  key is missing. Otherwise the same rules apply, with the range 1 to 64.
- `load(config)` returns both, as `Ok((port, workers))`. Its type is
  `Result<(u16, u16), Box<dyn Error>>`, and it uses `?` on each.

`get_port` and `get_workers` differ only in key and range. A private helper
saves writing the logic twice:
`fn parse_in_range(key: &str, raw: &str, min: i64, max: i64) -> Result<u16, ConfigError>`.

Here **Run** runs `cargo test`. Then press **Check**. You pass when every
test passes.

## Key points

- An error enum gives each way to fail its own variant, so callers can
  `match` on it instead of reading text.
- `Display` is the message for people; `Error::source()` links to the
  lower-level cause, forming a source chain.
- `?` converts errors through `From`; use `map_err` when the new error needs
  context, and `ok_or_else` to turn `None` into an error.
- Libraries return precise enums; `main` uses `Box<dyn Error>`, which any
  `Error` converts into, and `downcast_ref` gets the type back.

Next: lesson 3, *Traits in depth*, covers associated types, generic traits
and operator overloading.
