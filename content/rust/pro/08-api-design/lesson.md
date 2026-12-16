---
title: Designing a library API
summary: Builders, newtypes, sealed traits, must_use, accepting the widest input, and making misuse hard to compile.
order: 8
files: [src/lib.rs]
run: cargo test
hints:
  - "`ClientBuilder` takes `impl Into<String>` for the URL, and `build()` returns `Result<Client, BuildError>` so a missing URL is an error rather than a panic."
  - "`#[must_use]` on the `RequestBuilder` struct makes ignoring one a warning."
  - "Sealing: `mod private { pub trait Sealed {} }`, then `pub trait Backend: private::Sealed` and implement `Sealed` only for your own types, so outside crates cannot add implementations. For `describe`, give the trait a required `fn persistent(&self) -> bool` that the default method uses."
  - "`Timeout(Duration)` and `Retries(u8)` are newtypes, so `Client::configure(Timeout(..), Retries(..))` cannot be called with the arguments swapped."
---

## What you'll learn

Internals can be rewritten on a quiet afternoon; a public signature,
once others depend on it, cannot. Rust has specific tools that make the
right call quick to write and the wrong one hard.

After this lesson you can:

- design a builder that validates at `build()` and returns a precise
  error;
- accept wide inputs (`impl Into`, `AsRef`, slices) and return specific
  types;
- stop argument mix-ups with newtypes, and silent mistakes with
  `#[must_use]`;
- seal a trait, so users can use it but not implement it.

Builds on: Advanced lesson 6, *Conversions*, Advanced lesson 4, *Generics
and typestate*, Intermediate lesson 1, *Modules and visibility*, and
Intermediate lesson 2, *Designing errors*.

This lesson covers the shape of a public API. It does not cover
publishing crates, semantic versioning tools, or documentation tests.

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **API** | the public types, functions and traits other code depends on |
| **call site** | where the API is used; good design makes the right call short and the wrong one hard |
| **breaking change** | a change to a public signature that stops callers compiling |
| **builder** | a separate object that names each setting, with defaults, and validates in `build()` |
| **chainable setter** | takes `self` by value and returns `Self` |
| **validate, don't panic** | return an error the caller can fix instead of panicking |
| **widest input** | `impl Into<String>`, `AsRef`, slices: callers need not convert |
| **most specific output** | concrete types or iterators, so callers can do the most |
| **newtype** | a one-field struct giving a value its own type, such as `Timeout(Duration)` |
| **`#[must_use]`** | warns when a value is thrown away |
| **sealed trait** | a public trait only your crate can implement, via a private supertrait |
| **supertrait** | a trait required by another |
| **`#![deny(missing_docs)]`** | makes an undocumented public item a compile error |
| **naming conventions** | `as_` cheap view, `to_` costly conversion, `into_` consumes `self`; getters named after the field |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `cargo test` | compiles and runs the tests, which read your source for `#[must_use`, `Sealed` and `impl Into<String>` |
| `cargo doc --open` | builds and opens your crate's documentation |

### Rust names

| Name | What it does |
|---|---|
| `Client::builder(url: impl Into<String>) -> ClientBuilder` | starts a builder |
| `fn timeout(mut self, t: Duration) -> Self { self.timeout = t; self }` | a chainable setter |
| `fn build(self) -> Result<Client, BuildError>` | validates and builds |
| `BuildError::MissingUrl`, `BuildError::TooManyRetries(n)` | the build errors |
| `Duration::from_secs(30)`, `Duration::from_millis(500)` | durations |
| `#[must_use = "call .send()"] pub struct RequestBuilder` | warns if a request is never sent |
| `url.trim_end_matches('/')` | joins URL and path with exactly one `/` |
| `pub struct Timeout(pub Duration); pub struct Retries(pub u8);` | newtypes |
| `mod private { pub trait Sealed {} } pub trait Backend: private::Sealed { ... }` | a sealed trait |
| `impl private::Sealed for Memory {}` | lets your own type implement `Backend` |
| `Box<dyn Backend>` | the sealed trait used as an object |
| `#[derive(Debug, Default)]` | traits users cannot add themselves |

### Errors

| Error | Means |
|---|---|
| `warning: unused RequestBuilder that must be used` | a builder thrown away without `.send()` |
| `error[E0603]: module private is private` | outside code trying to implement a sealed trait |

---

Code that only you call can have any shape you like. The moment someone else
depends on it, including you in six months, its **API**, the set of public
types, functions and traits, matters more than its internals. Internals can
be rewritten on a quiet afternoon; changing a public signature breaks every
caller.

Good API design is mostly about the **call site**. Is the right call quick
to write and to read? Is the wrong call hard to write at all? Rust has
specific tools for that, and this lesson collects them. Most are
applications of things you already know: builders and `impl Into`
(Advanced lesson 6), newtypes (Advanced lesson 4), and `#[must_use]`.
**Sealed** traits are new.

## Constructors and builders

A function with six parameters is unreadable at the call site:
`Client::new("https://api.example.com", 5, 3, true, None, false)`. Which
number is the timeout? What does `true` mean? A **builder** names each
setting, makes most of them optional with sensible defaults, and checks
everything at the end:

```rust
let client = Client::builder("https://api.example.com")
    .timeout(Duration::from_secs(5))
    .retries(3)
    .build()?;
```

(A fragment.) The pieces:

- `Client::builder(url)` takes only what is required, and returns a
  separate `ClientBuilder` holding the defaults.
- Each setter takes `self` **by value** and returns `Self`:
  `fn timeout(mut self, t: Duration) -> Self { self.timeout = t; self }`.
  So the calls chain, each one consuming the builder and handing back the
  updated one.
- `build()` validates and returns `Result<Client, BuildError>`. A library
  should not **panic** on input the caller could fix: return an error and
  let the caller decide. A precise error enum (Intermediate lesson 2) tells
  them what to fix.

## Accept the widest input, return the most specific type

Parameters should ask for the least they need, so callers do not have to
convert. Return types should be specific, so callers can do the most with
them:

```rust
fn new(name: impl Into<String>) -> Self          // &str or String
fn open(path: impl AsRef<Path>) -> io::Result<File>
fn sum(values: &[i64]) -> i64                     // not &Vec<i64>
fn names(&self) -> impl Iterator<Item = &str>     // not a new Vec<String>
```

(Signatures.) Use `impl Into<String>` for a value you will **store**; only
a `&str` argument then costs an allocation. Use `AsRef` for one you only
read (Advanced lesson 6), and slices instead of `&Vec`. Returning an
iterator lets the caller decide whether to collect, without the function
allocating a `Vec` they may not need.

> Try it: for `fn names(&self) -> Vec<String>` and
> `fn names(&self) -> impl Iterator<Item = &str>`, predict how many
> allocations `client.names().count()` makes with each.

## Newtypes stop argument mix-ups

Two parameters of the same type can be swapped by mistake, and the
compiler cannot help:

```rust
fn configure(timeout_ms: u64, retries: u64)      // configure(3, 500) compiles, wrongly
```

Wrapping each in its own one-field struct, a **newtype**, makes the meaning
part of the type:

```rust
pub struct Timeout(pub Duration);
pub struct Retries(pub u8);

fn configure(t: Timeout, r: Retries)      // configure(Retries(3), Timeout(..)) will not compile
```

(Fragments.) The call site now says what each value is:
`client.configure(Timeout(Duration::from_millis(500)), Retries(2))`. A
newtype costs nothing at run time: it has exactly the layout of what it
wraps. The same trick gives validated values a type of their own. An
`Email` is checked once, at the boundary, so every function taking an
`Email` knows it is valid (Intermediate lesson 1's `Percent`).

## must_use

Some values do nothing until you use them. A `RequestBuilder` sends nothing
until `.send()`; forgetting that call is a silent bug. `#[must_use]` on a
type makes the compiler warn whenever a value of it is thrown away, with your
message:

```rust
#[must_use = "a RequestBuilder does nothing until you call send()"]
pub struct RequestBuilder { ... }
```

```text
warning: unused `RequestBuilder` that must be used
 --> src/lib.rs:4:14
  |
4 | pub fn f() { request(); }
  |              ^^^^^^^^^
  |
  = note: a RequestBuilder does nothing until you call send()
```

`Result` is already `#[must_use]`, which is why ignoring an error warns, and
so are iterator adapters (Beginner lesson 11's ``unused `Map` ``). It can also
go on a function, for a return value that must not be ignored. Add it
wherever ignoring the value is almost certainly a bug.

## Sealed traits

A public trait that anyone can implement is a promise. If you later add a
required method, every implementation in other people's crates stops
compiling. So you effectively cannot change the trait without a breaking
release. Sometimes, though, a trait only exists so that **your** types can
share an interface: storage backends that your crate provides, say. Then
you want users to *use* the trait, but not *implement* it. That is a
**sealed** trait:

```rust
mod private {
    pub trait Sealed {}
}

pub trait Backend: private::Sealed {
    fn name(&self) -> &str;
}

impl private::Sealed for Memory {}
impl Backend for Memory { ... }
```

How it works:

- `Backend` has a supertrait (Intermediate lesson 3), `private::Sealed`, so
  implementing `Backend` requires implementing `Sealed` first.
- `Sealed` is `pub`, so it may appear in a public trait's signature, but it
  lives in the **private** module `private`. Code outside your crate cannot
  name `private::Sealed`, so it cannot implement it, and therefore cannot
  implement `Backend`:

```text
error[E0603]: module `private` is private
   |
13 | impl storage::private::Sealed for Cloud {}
   |               ^^^^^^^  ------ trait `Sealed` is not publicly re-exported
   |               |
   |               private module
```

- Users can still call `Backend` methods and use `Box<dyn Backend>`. And
  you remain free to add methods to `Backend` later, since every
  implementation is in your own crate.

> Try it: predict the error a user gets for `impl Backend for MyStore {}`
> in their own crate.

The standard library uses this for traits it may need to extend.

## The rest of the checklist

- Derive the expected traits on public types: `Debug` always (users cannot
  add it themselves, the orphan rule), plus `Clone`, `PartialEq`,
  `Default` where they make sense.
- One error enum per crate (or per module), implementing `std::error::Error`.
- Document every public item; `#![deny(missing_docs)]` at the top of
  `lib.rs` makes a missing doc comment a compile error.
- Keep `pub` deliberate: re-export a small surface from `lib.rs` and keep the
  module layout private (Intermediate lesson 1).
- Follow the naming conventions:
  - `as_` for cheap borrowed views (`as_str`);
  - `to_` for conversions that cost something (`to_string`);
  - `into_` for conversions that consume `self` (`into_bytes`);
  - getters are named after the field (`url()`, not `get_url()`).

## Optional: run it

```rust
use std::time::Duration;

#[derive(Debug)]
struct Client {
    url: String,
    timeout: Duration,
    retries: u8,
}

#[must_use = "a ClientBuilder does nothing until you call build()"]
struct ClientBuilder {
    url: String,
    timeout: Duration,
    retries: u8,
}

impl Client {
    fn builder(url: impl Into<String>) -> ClientBuilder {
        ClientBuilder { url: url.into(), timeout: Duration::from_secs(30), retries: 0 }
    }
}

impl ClientBuilder {
    fn timeout(mut self, t: Duration) -> Self {
        self.timeout = t;
        self
    }
    fn retries(mut self, n: u8) -> Self {
        self.retries = n;
        self
    }
    fn build(self) -> Result<Client, String> {
        if !self.url.starts_with("https://") {
            return Err(format!("not https: {}", self.url));
        }
        Ok(Client { url: self.url, timeout: self.timeout, retries: self.retries })
    }
}

fn main() {
    let client = Client::builder("https://api.example.com")
        .timeout(Duration::from_secs(5))
        .retries(3)
        .build();
    println!("{client:?}");
    println!("{:?}", Client::builder(String::from("http://x")).build().err());
}
```

```output
Ok(Client { url: "https://api.example.com", timeout: 5s, retries: 3 })
Some("not https: http://x")
```

`builder` took a `&str` the first time and a `String` the second:
`impl Into<String>` at work. The second builder failed validation, and the
caller got an `Err` to handle rather than a panic. (`Duration`'s `Debug`
prints `5s`.)

## Your turn

In `src/lib.rs`, write:

- `Client::builder(url)`, taking `impl Into<String>`, with chainable
  `.timeout(Duration)`, `.retries(u8)` and `.header(key, value)`, and
  `build() -> Result<Client, BuildError>`.
  - The defaults are a 30-second timeout, 0 retries, and no headers.
  - A URL that is empty or only whitespace gives `BuildError::MissingUrl`.
  - More than 10 retries gives `BuildError::TooManyRetries(n)`; exactly 10
    is fine.
- Getters on `Client`: `url()`, `timeout()` and `retries()` return those
  settings.
- `Client::request(method, path)`, returning a `RequestBuilder` marked
  `#[must_use]`. It has a chainable `.header(key, value)`, and
  `.send() -> String`. Nothing is really sent: `send` returns a
  description of the request.
  - The format is `"<METHOD> <url><path> [<k>: <v>, ...]"`. The client's
    headers come first, then the request's, separated by `", "`.
  - For example
    `"GET https://api.example.com/users [Authorization: Bearer t, Accept: json]"`,
    or `"POST https://api.example.com/x [Authorization: Bearer t]"`.
  - The client URL may end with `/`, and the path starts with `/`. Join
    them with exactly one: `"https://api.example.com/"` plus `"/users"` is
    `"https://api.example.com/users"`.
- Newtypes `Timeout(pub Duration)` and `Retries(pub u8)`, and
  `Client::configure(&mut self, Timeout, Retries)`, which sets both.
- A **sealed** trait `Backend`, implemented for two types of your own:
  - `Memory`, a unit struct, named `"memory"`, not persistent;
  - `Disk { path: String }`, deriving `Default`, named `"disk"`,
    persistent;
  - required methods `name(&self) -> &str`, and a way to say whether it is
    persistent;
  - a **default** method `describe(&self) -> String`, returning
    `"memory (volatile)"` and `"disk (persistent)"`;
  - it must work as `Box<dyn Backend>`.

The tests read your source for `#[must_use`, `Sealed` and
`impl Into<String>`.

Here **Run** runs `cargo test`. Then press **Check**. You pass when every
test passes.

## Key points

- A builder names each setting, keeps defaults, and validates once in
  `build()`, returning an error instead of panicking.
- Ask for the least you need (`impl Into<String>`, `AsRef`, slices), and
  return the most specific type.
- Newtypes make arguments impossible to swap; `#[must_use]` warns when a
  value that does nothing on its own is thrown away.
- A sealed trait has a supertrait in a private module, so only your crate
  can implement it, and you can still add methods later.

Next: lesson 9, *Advanced traits*, covers associated types, operator
overloading and the rest of the trait toolbox.
