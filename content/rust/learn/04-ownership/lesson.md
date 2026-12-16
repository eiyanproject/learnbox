---
title: Ownership
summary: Moves, clones and copies. This starter does not compile; fixing it is the lesson.
order: 4
files: [src/drills.rs, src/lib.rs]
run: cargo check
hints:
  - "Read each error from the top. `cannot borrow as mutable` on `exclaim`: the parameter needs `mut`, as in `fn exclaim(mut s: String)`."
  - "`cannot move out of index`: you cannot take a `String` out of a `Vec` by position and leave a hole. Take a copy with `names[0].clone()`."
  - "`use of moved value` in `twice`: after `let a = s;`, `s` is gone. Clone before moving: `let a = s.clone();`."
  - "In `shout_all`, `for w in words` moves the vector into the loop. Loop over a borrow instead, `for w in &words`, so `words.len()` still works afterwards."
---

## What you'll learn

Ownership is the rule that lets Rust free memory at exactly the right
moment, with no garbage collector. Most early compile errors come from it.

After this lesson you can:

- say who owns a value, and when it is dropped;
- predict when an assignment or a call moves a value, and when it copies;
- fix the four common ownership errors: use after move, move out of an
  index, a loop that consumes a vector, and changing an immutable binding;
- choose between `clone` and borrowing with `&`.

Builds on: lesson 1, *Hello, cargo* (reading compiler errors, `String`),
and lesson 3, *Control flow* (`for` loops).

This lesson covers moves, clones and copies. It does not cover references
in depth (lesson 5, *Borrowing and slices*) or `Vec` methods (lesson 9,
*Vec, String and HashMap*). `vec![...]` appears here only to hold a few strings.


## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **the stack** | memory for values of known size; each function's locals are removed when it returns |
| **the heap** | memory for values whose size is only known at run time, such as a `String`'s text |
| **address** | where a block of memory is |
| **free** | give memory back |
| **garbage collector** | what Python and Java use to find and free unused memory while running |
| **double free** | freeing the same memory twice, which corrupts it |
| **ownership** | Rust's compile-time rules deciding exactly when each value is freed |
| **owner** | the variable (or field, or vector slot) a value belongs to; one at a time |
| **scope** | the block, between `{` and `}`, where a variable was declared |
| **drop** | free a value automatically when its owner goes out of scope |
| **move** | hand ownership to another owner; the old one can no longer be used |
| **length** / **capacity** | how many bytes a `String` uses / how many it has room for |
| **clone** | an explicit copy of the heap data too, giving a second owner |
| **`Copy` type** | a small, stack-only value (integers, floats, `bool`, `char`) that is copied instead of moved |
| **trait** | a named set of abilities a type can have, such as `Copy` (Learn lesson 10) |
| **consume** | `for item in vec` moves every item out, and the vector is gone |
| **borrow** | lend a value with `&` instead of moving it (Learn lesson 5) |
| **binding** | a name bound to a value; mutability belongs to it, so a parameter can be `mut s` |
| **signature** | a function's parameter and return types; adding `mut` to a parameter does not change it |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `cargo check` | shows the compile errors to fix, fastest |
| `rustc --explain E0382` | a long explanation of the use-after-move error |

### Rust names

| Name | What it does |
|---|---|
| `String::from("hello")` | a new `String` from a literal |
| `let b = a;` | moves `a` into `b` (for a `String`) or copies it (for an `i32`) |
| `a.clone()` | an independent copy |
| `&names[0]` | borrows an item instead of moving it out |
| `names[0].clone()` | copies an item out |
| `names.remove(0)`, `names.swap_remove(0)` | takes an item out of the vector, by moving |
| `for w in &words` | loops over references, so `words` survives |
| `fn exclaim(mut s: String) -> String` | takes ownership and may change its own copy |
| `s.push('!')` | adds a character to a `String` |

### Errors

| Error | Means |
|---|---|
| `error[E0382]: borrow of moved value` | used a value after it was moved |
| `which does not implement the Copy trait` | the reason it was moved rather than copied |
| `error[E0507]: cannot move out of index of Vec<String>` | tried to move one item out of a vector by index |
| `error[E0596]: cannot borrow s as mutable, as it is not declared as mutable` | changing a binding that is not `mut` |

---

**This lesson's starter code does not compile.** Run `cargo check`, read
the errors, and fix them one by one. These four errors are the ones you will
meet most in your first weeks of Rust. After this, they will look familiar.

Ownership is the idea that makes Rust different from every language you may
have used before, so this lesson starts with the problem it solves.

## Background: where values live

A running program keeps its data in two places:

- The **stack** holds values whose size is known when the program is
  compiled: an `i32`, a `bool`, a fixed-size tuple. Each function call puts
  its local variables on top of the stack. They are all removed at once when
  the function returns. That is fast and automatic, like a stack of plates:
  you only ever add to or take from the top.
- The **heap** holds values whose size is only known while the program runs,
  or can change: the text of a `String`, the items of a `Vec`. The program
  asks for a block of heap memory of the size it needs and gets back its
  address. It must give the block back when it is done.

That last step, giving heap memory back, is where languages differ. Python,
Java and JavaScript run a **garbage collector**. It finds and frees memory
nobody uses any more, at the cost of extra work while the program runs. C makes you free memory by hand. Freeing too early, too late or twice
causes a large share of all security bugs. Rust does
neither. It follows a set of rules, checked by the compiler, that decide
exactly when each value is freed.

## The rules

1. Each value has an **owner**: the variable, or the struct field, vector
   slot and so on, that it belongs to.
2. There is only one owner at a time.
3. When the owner goes out of scope, the value is **dropped**: its memory is
   freed, automatically.

A variable's **scope** is the block, between `{` and `}`, where it was
declared. When the block ends, its variables are dropped, in reverse order.
Ownership can be handed on to another owner, which is called a **move**, and
after a move the old owner can no longer be used.

## Moves

A `String` is three numbers on the stack (an address, a length and a
capacity) plus the text itself on the heap:

```text
 stack                     heap
 a: [ addr | len 5 | cap 5 ] ----> h e l l o
```

What should `let b = a;` do? Copying only the stack part would give two
owners of one heap block. When both were dropped, the block would be freed
twice: a **double free**, which corrupts memory. Copying the heap text
too would be slow and invisible. Rust does a third thing: it copies the
stack part and makes `a` unusable, so `b` is the only owner:

```text
 stack                     heap
 a: (moved, unusable)
 b: [ addr | len 5 | cap 5 ] ----> h e l l o
```

In code:

```rust
let a = String::from("hello");
let b = a;              // the String moves from a to b
println!("{a}");        // error[E0382]: borrow of moved value: `a`
```

Here is the full message. Read it the way lesson 1, *Hello, cargo*,
described:

```text
error[E0382]: borrow of moved value: `a`
 --> src/lib.rs:4:16
  |
2 |     let a = String::from("hello");
  |         - move occurs because `a` has type `String`, which does not implement the `Copy` trait
3 |     let b = a;
  |             - value moved here
4 |     println!("{a}");
  |                ^ value borrowed here after move
  |
help: consider cloning the value if the performance cost is acceptable
  |
3 |     let b = a.clone();
  |              ++++++++
```

The three labelled lines tell the whole story in order. `a` is a `String`,
which is not a **`Copy` type** (the section *Copy types* explains), so line 3
moved it, so line 4 cannot use it. The `help:` offers one fix, `clone`. Its
wording, "if the performance cost is acceptable", hints that it is not
always the right one. Often the better fix is to borrow (lesson 5,
*Borrowing and slices*). `rustc --explain E0382` explains this error at
length.

Passing a value to a function moves it too: the parameter becomes the new
owner, and the value is dropped when the function ends.

```rust
fn consume(s: String) { }

let name = String::from("Ana");
consume(name);
// consume(name);       // uncomment: error[E0382], name was moved by the first call
```

A function can give ownership back by returning the value, which moves it
out to the caller.

> Try it: take `let s = String::from("hi"); let t = s; let u = s;`. Predict
> which line fails to compile, and what the error's three labels say. Check
> it inside a function with `cargo check`.

::drill 1 2

## clone

When you really want two independent copies, say so:

```rust
let a = String::from("hello");
let b = a.clone();      // deep copy: both a and b are usable
```

`clone` copies the heap data as well, so now there are two separate
strings, each with its own owner. It is explicit because it can be
expensive, and Rust wants you to see where copies happen. A useful
consequence: any copy Rust makes *without* being asked is always cheap.

::drill 3 4

## Copy types

Small values that live entirely on the stack (integers, floats, `bool`,
`char`, and tuples or arrays of those) are **copied** instead of moved:

```rust
let x = 5;
let y = x;
println!("{x} {y}");    // fine: i32 is Copy
```

This looks exactly like the `String` example, and behaves differently. An
`i32` owns no heap memory, so copying its bits is both cheap and safe: there
is nothing to free twice. Types like that implement the `Copy` trait
(traits are lesson 10, *Traits*). That is what "does not implement the
`Copy` trait" in the E0382 message means. A type that owns heap memory, such
as `String` or `Vec`, can never be `Copy`.

> Try it: predict whether `let p = (1, 2); let q = p; println!("{p:?}");`
> compiles. Then change it to `let p = (1, String::new());`. Does it still?

## Moving out of a collection

You cannot move one item out of a `Vec` by index. That would leave a hole
the vector still owns, and the vector would later try to drop it:

```rust
let names = vec![String::from("Ana")];
let first = names[0];           // error[E0507]: cannot move out of index
let first = names[0].clone();   // fine
let first = &names[0];          // also fine: borrow it (next lesson)
```

(Three alternatives.) The compiler offers both fixes itself:

```text
error[E0507]: cannot move out of index of `Vec<String>`
  |
3 |     let first = names[0];
  |                 ^^^^^^^^ move occurs because value has type `String`, which does not implement the `Copy` trait
  |
help: consider borrowing here
  |
3 |     let first = &names[0];
  |                 +
help: consider cloning the value if the performance cost is acceptable
  |
3 |     let first = names[0].clone();
  |                         ++++++++
```

::drill 5 6

## Loops move too

`for item in vec` consumes the vector: each item is moved out of it into
`item`, and afterwards the vector is gone:

```rust
for w in words { }
words.len();            // error: borrow of moved value
for w in &words { }     // loops over references, words survives
```

(Three lines from inside a function.) `&words` lends the vector to the loop
instead. `w` is a reference to each item, and `words` is still there
afterwards. The `&` is borrowing, the subject of lesson 5, *Borrowing and
slices*.

::drill 7

## Mutability belongs to the binding

```rust
fn exclaim(s: String) -> String {
    s.push('!');        // error[E0596]: cannot borrow `s` as mutable
    s
}
```

```text
error[E0596]: cannot borrow `s` as mutable, as it is not declared as mutable
  |
2 |     s.push('!');
  |     ^ cannot borrow as mutable
  |
help: consider changing this to be mutable
  |
1 | pub fn exclaim(mut s: String) -> String {
  |                +++
```

Ownership of `s` came with the call, but the binding (the name) is
immutable, like any `let` without `mut`. Write `mut s` in the parameter
list. That does not change the function's signature: callers still pass a
`String` and get a `String` back. The `mut` only says that the function may
change the value it now owns.

::drill 8

## Optional: the working versions, run

```rust
fn consume(s: String) -> usize {
    s.len()
}

fn main() {
    let a = String::from("hello");
    let b = a.clone();          // two independent Strings
    println!("{a} {b}");

    let x = 5;
    let y = x;                  // i32 is Copy
    println!("{x} {y}");

    let names = vec![String::from("Ana")];
    let first = &names[0];      // borrow, do not move
    println!("{first} {}", names.len());

    let n = consume(b);         // b moves in; using b after this would not compile
    println!("{n}");

    let words = vec!["a", "b"];
    for w in &words {
        print!("{w} ");
    }
    println!("{}", words.len()); // still here: the loop borrowed it
}
```

```output
hello hello
5 5
Ana 1
5
a b 2
```

Each line here is the fix for one of the errors in this lesson. Try
breaking it on purpose: add `println!("{b}");` after the `consume(b)` line
and read the error.

## Your turn

In `src/lib.rs`, make `cargo check` succeed, and make each function return
what its comment says:

- `exclaim(s)` returns the text with `!` added to the end:
  `exclaim(String::from("hello"))` returns `"hello!"`.
- `first_and_count(names)` returns a copy of the first name and how many
  names there are: for `ana`, `budi` and `citra` it returns
  `("ana", 3)`.
- `twice(s)` returns two separate copies of the text.
- `shout_all(words)` returns every word upper-cased, and prints how many
  there were.

Do not change any parameter or return type. Adding `mut` before a
parameter's name is fine: it does not change the signature. Fix the errors
one at a time, from the top, and re-run `cargo check` after each fix. One
fix often clears several messages, or reveals the next.

Here **Run** runs `cargo check`. Then press **Check**. You pass when every
test passes, the drills' tests included.

## Key points

- Every value has one owner, and the value is dropped when its owner goes
  out of scope.
- Assigning or passing a `String` or `Vec` moves it; the old name can no
  longer be used. Small stack-only values such as `i32` are `Copy` and are
  copied instead.
- `clone()` makes an independent copy, and is explicit because it can be
  expensive. Borrowing with `&` lends a value without moving it.
- `for x in v` consumes the vector; `for x in &v` borrows it. A parameter
  needs `mut` before its name to be changed.

Next: lesson 5, *Borrowing and slices*, lends values with `&` and `&mut`
instead of moving them.
