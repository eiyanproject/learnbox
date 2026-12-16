---
title: Generics and lifetimes
summary: Write one type or function for many types, and tell the compiler how long borrowed data lives.
order: 12
files: [src/drills.rs, src/lib.rs]
run: cargo test
hints:
  - "`longest<'a>(a: &'a str, b: &'a str) -> &'a str`: `if b.len() > a.len() { b } else { a }`. The shared `'a` is the whole trick."
  - "`Stack<T>` wraps a `Vec<T>`: `new` is `Stack { items: Vec::new() }`, `push` calls `self.items.push(item)`, `pop` returns `self.items.pop()`."
  - "`peek(&self) -> Option<&T>` is `self.items.last()`."
  - "`Excerpt::first_sentence(&self) -> &'a str`: find the first `'.'` with `self.text.find('.')` and slice up to and including it; if there is none, return the whole text."
---

## What you'll learn

A stack of numbers and a stack of strings should be one type, written
once. And a function that returns a reference must say where it borrowed
from. Generics and lifetimes cover both.

After this lesson you can:

- write a generic struct and its `impl<T>` block, and add methods only for
  some `T` with a bound;
- read the "missing lifetime specifier" error and fix it with `'a`;
- tell when lifetime elision fills lifetimes in for you;
- write a struct that holds a reference, with methods that return data
  borrowed from the original.

Builds on: lesson 5, *Borrowing and slices* (a reference must not outlive
its value), and lesson 10, *Traits* (bounds).

This lesson covers generic types and lifetime annotations. It does not
cover harder lifetime cases, such as several lifetimes on one struct
(Intermediate lesson 10, *Lifetimes in depth*).


## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **generics** | code written once with a placeholder type, used with many types |
| **type parameter** | the placeholder, conventionally `T` |
| **`impl<T> Pair<T>`** | "for any type `T`, here are the methods of `Pair<T>`" |
| **bounded impl** | `impl<T: PartialOrd + Copy> Pair<T>`: methods only for types with those abilities |
| **zero cost** | generic code is specialised per type, so it is as fast as hand-written code |
| **lifetime** | the stretch of the program during which a reference's target is guaranteed to exist |
| **lifetime parameter** | a name starting with `'`, such as `'a`, declared like a type parameter |
| **annotation** | `&'a str`: describes a relationship; changes nothing about how long values live |
| **shorter-lived input** | `longest` promises only as long as the shorter of its two inputs |
| **lifetime elision** | three rules that fill in obvious lifetimes so you rarely write them |
| **struct holding a reference** | `struct Excerpt<'a> { part: &'a str }`: must not outlive what it borrows |
| **`'static`** | valid for the whole run; string literals are `&'static str` |
| **stack** (data structure) | a last-in, first-out pile |
| **last in, first out** | the most recently pushed item is the first popped |
| **same slice** | the very same place in memory, not merely equal text |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `cargo check` | shows the missing-lifetime error to fix |
| `cargo test` | compiles and runs the tests |

### Rust names

| Name | What it does |
|---|---|
| `struct Pair<T> { a: T, b: T }` | a generic struct |
| `Pair::new(1, 2)` | `T` is worked out as `i32` |
| `fn longest<'a>(a: &'a str, b: &'a str) -> &'a str` | the annotated signature |
| `struct Stack<T> { items: Vec<T> }` | a generic stack |
| `self.items.push(x)`, `self.items.pop()`, `self.items.last()` | push; pop (an `Option`); peek (an `Option<&T>`) |
| `self.items.len()`, `self.items.is_empty()` | size; emptiness |
| `impl<'a> Excerpt<'a> { fn first_sentence(&self) -> &'a str }` | a method returning a borrow of the original text |
| `text.find('.')` | the byte position of the first full stop, or `None` |
| `&text[..=i]` | the text up to and including position `i` |

### Errors

| Error | Means |
|---|---|
| `error[E0106]: missing lifetime specifier` | a returned reference whose source the signature does not say |
| `error[E0597]: inner does not live long enough` | a borrowed value dropped while still in use |
| `the trait bound Vec<i32>: Copy is not satisfied` | a method from a bounded impl on a type without the bound |

---

This lesson has two parts that look alike on the page, because both are
written in `<...>` after a name. They answer different questions:

- **Generics** answer "which *type*?". Write a struct or function once,
  with a placeholder for a type, and use it with many types.
- **Lifetimes** answer "borrowed from *where*, and for how long?". When a
  function returns a reference, or a struct holds one, say which input it
  borrows from. The compiler then checks it never outlives that input.

## Generics

Without generics, a pair of numbers and a pair of strings would need two
nearly identical structs, `PairI32` and `PairStr`, with every bug fixed
twice. A **type parameter**, by custom `T`, stands in for "some type, chosen
by whoever uses this":

```rust
struct Pair<T> {
    first: T,
    second: T,
}

impl<T> Pair<T> {
    fn new(first: T, second: T) -> Self {
        Self { first, second }
    }

    fn swap(self) -> Self {
        Self { first: self.second, second: self.first }
    }
}

let p = Pair::new(1, 2);          // Pair<i32>
let q = Pair::new("a", "b");      // Pair<&str>
```

(A fragment.) Reading the declarations:

- `struct Pair<T>`: "`Pair` has a type parameter `T`". Both fields have
  that type, so a `Pair` holds two values *of the same type*.
- `impl<T> Pair<T>`: the first `<T>` declares the parameter for this block,
  the second uses it. Read it as "for any type `T`, here are the methods of
  `Pair<T>`".
- At `Pair::new(1, 2)`, the compiler works out that `T` is `i32` from the
  arguments. `Pair::new(1, "b")` does not compile, because `T` cannot be
  `i32` and `&str` at once.

You have used generic types since lesson 8, *Option and Result*:
`Vec<T>`, `Option<T>`, `Result<T, E>` and `HashMap<K, V>` are all written
this way. As with generic functions, the compiler makes a specialised copy
for each type actually used. So generic code costs nothing at run time.

### Bounds on an impl

Inside `impl<T> Pair<T>`, nothing is known about `T`. So `swap` can only
move the values around; it cannot compare or print them. A separate `impl`
block can require abilities, with a bound as in lesson 10, *Traits*:

```rust
impl<T: PartialOrd + Copy> Pair<T> {
    fn larger(&self) -> T {
        if self.first > self.second { self.first } else { self.second }
    }
}
```

`larger` exists only for pairs whose `T` can be compared and copied. A
`Pair<i32>` has it, and a `Pair<Vec<i32>>` does not, because a `Vec` is not
`Copy`. Every `Pair` still has `new` and `swap`.

> Try it: predict which of these compile: `Pair::new(1, 2).larger()`,
> `Pair::new(1, "b")`, and `Pair::new(String::new(), String::new()).larger()`.

::drill 1 2 3 4 5

## Lifetimes

Every reference has a **lifetime**: the stretch of the program during which
the value it points at is sure to still exist. Lesson 5's second rule, "a
reference must never outlive the value it points to", is checked with
lifetimes. Inside one function the compiler works them all out itself. That
is why you have not needed to write any so far.

It needs help in one situation: a function that takes references and
**returns** one. Take a function returning the longer of two strings:

```rust
fn longest(a: &str, b: &str) -> &str {
    if a.len() > b.len() { a } else { b }
}
```

```text
error[E0106]: missing lifetime specifier
 --> src/lib.rs:1:33
  |
1 | fn longest(a: &str, b: &str) -> &str {
  |               ----     ----     ^ expected named lifetime parameter
  |
  = help: this function's return type contains a borrowed value, but the signature does not say whether it is borrowed from `a` or `b`
help: consider introducing a named lifetime parameter
  |
1 | fn longest<'a>(a: &'a str, b: &'a str) -> &'a str {
  |           ++++     ++          ++          ++
```

The `help:` states the problem exactly. The result borrows from `a` or from
`b`, depending on the lengths, which are only known at run time. A caller
must know how long the result stays valid, and that depends on which input
it came from. The signature does not say. (In lesson 5, `dangle` got the
same error number for a different reason: it had no input to borrow from.)

The fix, as the `help:` suggests, is a **lifetime parameter**. Lifetime names
start with an apostrophe, and are usually short: `'a`, `'b`.

```rust
fn longest<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() > b.len() { a } else { b }
}
```

Piece by piece:

- `<'a>` declares a lifetime parameter, as `<T>` declares a type
  parameter.
- `a: &'a str` and `b: &'a str` say both inputs are valid for at least the
  span `'a`.
- `-> &'a str` says the result is valid for that same span `'a`.

Together they say: "the result lives no longer than the **shorter-lived**
of the two inputs". That is the only promise true whichever one is
returned.

Lifetime annotations do not change how long anything lives. Nothing is kept
alive longer or dropped earlier. They describe a relationship, which the
compiler then **checks** at every call. Here the description catches a real
bug:

```rust
fn main() {
    let outer = String::from("a long string");
    let result;
    {
        let inner = String::from("short");
        result = longest(&outer, &inner);
    }                       // inner is dropped here
    println!("{result}");
}
```

```text
error[E0597]: `inner` does not live long enough
  --> src/main.rs:6:34
   |
 5 |         let inner = String::from("short");
   |             ----- binding `inner` declared here
 6 |         result = longest(&outer, &inner);
   |                                  ^^^^^^ borrowed value does not live long enough
 7 |     }
   |     - `inner` dropped here while still borrowed
 8 |     println!("{result}");
   |                ------ borrow later used here
```

As a picture of the spans:

```text
 outer   |--------------------------------------------|
 inner        |-----------|        dropped at the inner }
 'a           |-----------|        no longer than either input
 result used here:                       ^   outside 'a: error
```

Here `result` would actually be `outer`, which is still alive, so this
program would have worked by luck. The compiler does not run the program to
find out. It checks the signature's promise, and the promise only covers
`'a`. Change the strings so `inner` is longer, and the program would really
print freed memory.

> Try it: predict whether it compiles with the `println!` moved inside the
> inner block, before the `}`. Why does that fix it?

### Most functions need no annotations

You wrote functions returning references in lesson 5, such as
`first_word(s: &str) -> &str`, without any `'a`. Three **lifetime elision**
rules fill in the obvious cases:

1. Each reference parameter gets its own lifetime.
2. If there is exactly one reference parameter, the result gets its
   lifetime. The result can only have been borrowed from that one input.
3. In a method, if one of the parameters is `&self` or `&mut self`, the
   result gets `self`'s lifetime.

`longest` has two reference parameters and no `self`. No rule decides, so
you write it yourself.

::drill 6 7 8

## Structs that hold references

A struct can hold a reference instead of owning its data. Then the struct
must not outlive what it borrows from. The struct declares a lifetime
parameter and uses it on the field:

```rust
struct Excerpt<'a> {
    text: &'a str,
}

impl<'a> Excerpt<'a> {
    fn first_word(&self) -> &'a str {
        self.text.split_whitespace().next().unwrap_or("")
    }
}
```

`Excerpt<'a>` reads "an excerpt that borrows from something valid for `'a`".
In `first_word`, the result is `&'a str`, borrowed from the **original
text**, not from the `Excerpt`. Writing `&str` there would have used elision
rule 3, tying the result to `&self`, the short-lived `Excerpt`. With `'a`,
the word can outlive the `Excerpt` itself, as *Optional: run it* shows. The
task's `first_sentence` has the same signature for the same reason, and its
tests check exactly this.

## 'static

`'static` is the one lifetime with a built-in name: "valid for the whole
run of the program". String literals are `&'static str` because their text
is stored inside the compiled program itself, so it is never dropped. That
is why earlier lessons could return `"zero"` or `"small"` as `&'static str`
without any input to borrow from.

## Optional: run it

```rust
struct Pair<T> {
    first: T,
    second: T,
}

impl<T> Pair<T> {
    fn new(first: T, second: T) -> Self {
        Self { first, second }
    }
    fn swap(self) -> Self {
        Self { first: self.second, second: self.first }
    }
}

impl<T: PartialOrd + Copy> Pair<T> {
    fn larger(&self) -> T {
        if self.first > self.second { self.first } else { self.second }
    }
}

fn longest<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() > b.len() { a } else { b }
}

struct Excerpt<'a> {
    text: &'a str,
}

impl<'a> Excerpt<'a> {
    fn first_word(&self) -> &'a str {
        self.text.split_whitespace().next().unwrap_or("")
    }
}

fn main() {
    let p = Pair::new(1, 2).swap();
    println!("{} {} {}", p.first, p.second, p.larger());
    println!("{}", Pair::new("a", "b").larger());
    println!("{}", longest("a long string", "short"));

    let text = String::from("call me Ishmael");
    let word;
    {
        let e = Excerpt { text: &text };
        word = e.first_word();
    }   // e is gone, but word borrows from text, not from e
    println!("{word}");
}
```

```output
2 1 2
b
a long string
call
```

After `swap`, the pair is `(2, 1)` and the larger is 2. `&str` is `Copy` and
can be compared, so `Pair<&str>` has `larger` too: `"b"` sorts after
`"a"`.

## Your turn

In `src/lib.rs`, write:

- `longest(a, b)` returns the longer string slice. It does not compile as
  given: add the lifetime parameter. When both have the same length, it
  returns `a`, the first one. The test checks that it is the very same
  slice (the same place in memory), not merely equal text.
- A generic `Stack<T>`, a last-in, first-out pile, stored in its `Vec<T>`:
  - `new()` returns an empty stack;
  - `push(item)` puts an item on top;
  - `pop()` removes and returns the top item, or `None` when empty;
  - `peek()` returns a reference to the top item without removing it, or
    `None` when empty;
  - `len()` and `is_empty()` return what their names say.
- `Excerpt::first_sentence()` returns the text up to and including the first
  `.`: `"Rust is fast. It is also safe."` gives `"Rust is fast."`. With no
  `.`, it returns all of the text. The result borrows from the original
  text, so it stays usable after the `Excerpt` is gone.

Here **Run** runs `cargo test`, a fast way to see compile errors. Then press
**Check**. You pass when every test passes, the drills' tests included.

## Key points

- A type parameter `<T>` lets one struct or function serve many types;
  `impl<T: Bound>` adds methods only for the types that meet the bound.
- A lifetime `'a` names how long borrowed data stays valid. Annotations
  describe a relationship the compiler checks; they never change how long
  anything lives.
- Elision fills lifetimes in for one reference input, or for `&self`
  methods. Two reference inputs and a reference result need `'a` written.
- A struct holding a reference needs a lifetime parameter. Returning
  `&'a str` from its method ties the result to the original data, not to
  the struct.

Next: the Intermediate track starts with lesson 1, *Modules and
visibility*, which splits a crate into modules and decides what each one
shows.
