---
title: Smart pointers
summary: Box for recursive types and heap values, Rc for shared ownership, RefCell for checked mutation behind a shared reference.
order: 5
files: [src/lib.rs]
run: cargo test
hints:
  - "`Expr` is `enum Expr { Num(f64), Add(Box<Expr>, Box<Expr>), Mul(Box<Expr>, Box<Expr>), Neg(Box<Expr>) }`, and `eval` recurses with `match self`."
  - "The helpers wrap in a box: `pub fn add(a: Expr, b: Expr) -> Expr { Expr::Add(Box::new(a), Box::new(b)) }`."
  - "`SharedLog` holds `Rc<RefCell<Vec<String>>>`; `clone_handle` is `SharedLog { entries: Rc::clone(&self.entries) }`, and `push` uses `self.entries.borrow_mut().push(...)`."
  - "`handle_count` is `Rc::strong_count(&self.entries)`. `try_push` uses `self.entries.try_borrow_mut()` and returns `false` when that fails."
---

## What you'll learn

Some data does not fit "one owner, checked at compile time": a type that
contains itself, a value with several owners, a change made through a
shared reference. Three standard library types cover these cases.

After this lesson you can:

- build a recursive type with `Box`;
- share one value between several owners with `Rc`, and read its count;
- change a value behind a shared reference with `RefCell`, and avoid its
  panic with `try_borrow_mut`;
- combine them as `Rc<RefCell<T>>` for shared, changeable state.

Builds on: Beginner lesson 4, *Ownership*, Beginner lesson 5, *Borrowing
and slices*, and Beginner lesson 7, *Enums and match*.

This lesson covers single-threaded smart pointers. It does not cover their
thread-safe versions, `Arc` and `Mutex` (Advanced lesson 3, *Shared
state*), or `Weak` (Advanced lesson 7, *Trees, graphs and Weak*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **smart pointer** | a struct that owns data, points to it, and adds behaviour (freeing, counting, checking) |
| **`Deref`** | the trait that lets a smart pointer act like a reference: `*boxed`, `boxed.len()` |
| **`Box<T>`** | owns one value on the heap; one pointer in size, no other cost |
| **recursive type** | a type that contains itself, like a list cell holding the rest of the list |
| **indirection** | holding a pointer to a value instead of the value, so the size is known |
| **linked list** | cells, each holding a value and a pointer to the next |
| **`Rc<T>`** | reference counted: several owners of one value, freed when the last goes |
| **handle** | one `Rc` pointing at the shared value |
| **reference count** | how many handles exist |
| **`Rc::clone`** | a cheap count increment, not a deep copy |
| **single-threaded** | `Rc` and `RefCell` cannot be sent to other threads; `Arc`, `Mutex` are the thread-safe ones |
| **`RefCell<T>`** | moves the borrow check to run time |
| **interior mutability** | changing a value through `&self`, inside something that looks immutable |
| **`Ref`** / **`RefMut`** | the run-time shared / mutable borrows; they last until dropped |
| **temporary** | a value dropped at the end of its statement |
| **`Rc<RefCell<T>>`** | several owners who can all change the value |
| **leak** | two `Rc`s pointing at each other never reach 0; `Weak` breaks the cycle |
| **fully parenthesised** | every `Add` and `Mul` printed in brackets |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `cargo test` | compiles and runs the tests |

### Rust names

| Name | What it does |
|---|---|
| `Box::new(x)` | moves `x` to the heap |
| `enum List { Cons(i32, Box<List>), Nil }` | a recursive type with indirection |
| `enum Expr { Num(f64), Add(Box<Expr>, Box<Expr>), Mul(...), Neg(Box<Expr>) }` | the exercise's expression type |
| `use std::rc::Rc; use std::cell::RefCell;` | bring the types in |
| `Rc::new(v)`, `Rc::clone(&a)`, `Rc::strong_count(&a)` | make one; another handle; how many handles |
| `cell.borrow()`, `cell.borrow_mut()` | shared / mutable run-time borrow |
| `cell.try_borrow_mut()` | a `Result` instead of a panic |
| `*other.borrow_mut() += 1` | change a shared, counted value |
| `drop(held)` | ends a borrow early |
| `v.borrow().clone()` | a copy of the entries |

### Errors

| Error | Means |
|---|---|
| `error[E0072]: recursive type List has infinite size` | a type contains itself without a `Box` |
| `error[E0596]: cannot borrow data in an Rc as mutable` | `Rc` gives shared access only |
| `RefCell already borrowed` | a run-time panic: a borrow rule was broken |
| `Rc<...> cannot be sent between threads safely` | `Rc` used with threads; use `Arc` |

---

The Beginner track's ownership rules say every value has exactly one owner.
You may have many shared references or one mutable reference, all checked
at compile time. Those rules handle most programs. This lesson is about
three situations they cannot express, and the standard library type that
solves each:

| Problem | Type | What it does |
|---|---|---|
| a type that contains itself (a tree, a list) | `Box<T>` | puts a value on the heap, with one owner |
| one value that genuinely has several owners | `Rc<T>` | counts owners; drops the value when the last one goes |
| changing a value that is only reachable through shared references | `RefCell<T>` | checks the borrow rules at run time instead |

All three are **smart pointers**: structs that own some data, point to it,
and add behaviour on top, such as freeing, counting or checking. `String`
and `Vec` are smart pointers already: each owns a heap buffer and frees it
when dropped. A smart pointer acts like a reference to what it holds, so
`boxed.len()` or `*boxed` work as on the value itself. That comes from the
`Deref` trait, which these types implement.

## Box<T>: a value on the heap

`Box::new(x)` moves `x` to the heap and gives back a `Box`, a pointer that
**owns** it. When the box is dropped, the value inside is dropped and its
heap memory freed, exactly like any owned value. A `Box` adds no other
cost: it is one pointer in size, with no counter and no checks.

Why put a value on the heap at all? The main reason is **recursive types**.
Try a linked list, where each cell holds a number and the rest of the list:

```rust
pub enum List {
    Cons(i32, List),
    Nil,
}
```

```text
error[E0072]: recursive type `List` has infinite size
 --> src/lib.rs:1:1
  |
1 | pub enum List {
  | ^^^^^^^^^^^^^
2 |     Cons(i32, List),
  |               ---- recursive without indirection
  |
help: insert some indirection (e.g., a `Box`, `Rc`, or `&`) to break the cycle
  |
2 |     Cons(i32, Box<List>),
  |               ++++    +
```

The compiler must know the size of every type. To size a `List`, it needs
the size of a `Cons`, which contains a `List`, which contains a `Cons`, and
so on forever. A `Box<List>` is always one pointer, whatever it points to,
so the size becomes "an `i32` plus a pointer". The rest of the list lives
on the heap, one box after another:

```text
 list: Cons(1, ●)
               └──> heap: Cons(2, ●)
                                  └──> heap: Nil
```

That is what the `help:` calls **indirection**: holding a pointer to the
value instead of the value itself.

Box's other uses you have already met. `Box<dyn Trait>` is a value whose
concrete type is only known at run time (Beginner lesson 10), and
`Box<dyn Error>` comes from lesson 2, *Designing errors*.

## Rc<T>: shared ownership

Sometimes a value really has several owners, and none of them is in charge
of when it ends. Think of a node in a graph that several edges point to, or
a configuration that many parts of a program hold on to. With one owner,
you would have to pick one part to own it, and prove the others never
outlive it. That may not be possible.

`Rc<T>` (**r**eference **c**ounted) allows several owners. It keeps the value
on the heap next to a counter of how many `Rc` handles exist:

```rust
use std::rc::Rc;

let shared = Rc::new(String::from("config"));
let a = Rc::clone(&shared);      // cheap: adds 1 to the counter, no deep copy
let b = Rc::clone(&shared);
Rc::strong_count(&shared)        // 3
```

(A fragment.) `shared`, `a` and `b` are three handles to the **same**
`String`:

```text
 shared ─┐
 a ──────┼──> heap: [ count: 3 | "config" ]
 b ──────┘
```

Each handle dropped lowers the count, and when the last one goes, the count
reaches 0 and the `String` is dropped. The ownership rules still hold; the
value's single "owner" is now the group of handles together.

`Rc::clone(&shared)` is written that way, rather than `shared.clone()`, by
convention. Both do the same thing. But `Rc::clone` makes it visible that
this is a cheap count increment, not a deep copy like `String::clone`.

> Try it: predict `Rc::strong_count(&shared)` after `let c = Rc::clone(&a);`
> and again after `drop(c);`. Check with *Optional: run it*.

`Rc` gives only **shared** access, like `&T`. With several owners, letting
any one of them change the value would break "one writer or many readers":

```rust
let shared = Rc::new(vec![1]);
shared.push(2);
```

```text
error[E0596]: cannot borrow data in an `Rc` as mutable
  |
4 |     shared.push(2);
  |     ^^^^^^ cannot borrow as mutable
  |
  = help: trait `DerefMut` is required to modify through a dereference, but it is not implemented for `Rc<Vec<i32>>`
```

`Rc` is for one thread only. Its counter is not safe to change from two
threads at once, and the compiler stops you from sending it to another
thread. `Arc` is the thread-safe version (Advanced lesson 3, *Shared
state*).

## RefCell<T>: the borrow rules, checked at run time

Sometimes you need to change a value that you can only reach through a
shared reference, such as the contents of an `Rc`. `RefCell<T>` makes this
possible by moving the borrow check from compile time to run time. You ask
it for a borrow, and it keeps count:

```rust
use std::cell::RefCell;

let log = RefCell::new(Vec::new());
log.borrow_mut().push("started");      // exclusive borrow, while this line runs
println!("{:?}", log.borrow());         // shared borrow
```

(A fragment.) Note that `log` is not `mut`, and yet its contents changed:
`borrow_mut` works through `&self`. This is called **interior mutability**:
the mutation happens inside a value that looks immutable from outside.

- `borrow()` returns a `Ref<T>`, which acts like `&T`;
- `borrow_mut()` returns a `RefMut<T>`, which acts like `&mut T`;
- the borrow lasts until that `Ref` or `RefMut` is dropped. A temporary, as
  in the two lines of the fragment, is dropped at the end of its
  statement.

The rule is the same as at compile time: many `Ref`s, or one `RefMut`, never
both. The difference is what happens when you break it. Instead of a
compile error, you get a **panic** when the program runs:

```rust
fn main() {
    let log = RefCell::new(vec![1]);
    let reading = log.borrow();
    log.borrow_mut().push(2);         // panics: `reading` is still alive
    println!("{}", reading.len());
}
```

```text
thread 'main' (4242) panicked at src/main.rs:4:9:
RefCell already borrowed
```

(Older Rust versions word it as `already borrowed: BorrowMutError`.) This is
the price of `RefCell`. A mistake the compiler would have caught now
surfaces only when that code runs. When panicking is not acceptable, use
`try_borrow()` and `try_borrow_mut()`. They return a `Result` instead: `Err`
when the borrow is not possible right now.

> Try it: predict which line panics:
> `let r = log.borrow(); let n = log.borrow().len(); log.borrow_mut().clear();`

`RefCell` is also one-thread only; `Mutex` and `RwLock` are the thread-safe
equivalents (Advanced lesson 3, *Shared state*).

## Rc<RefCell<T>>: shared and mutable

Put the two together, and you get several owners that can all change the
same value: `Rc` provides the sharing, `RefCell` the mutation:

```rust
let counter = Rc::new(RefCell::new(0));
let other = Rc::clone(&counter);
*other.borrow_mut() += 1;
assert_eq!(*counter.borrow(), 1);
```

(A fragment.) Read the third line from the inside out:

- `other` is an `Rc`, which acts as a reference to the `RefCell`;
- `.borrow_mut()` asks the `RefCell` for exclusive access and gets a
  `RefMut<i32>`;
- `*` reaches the `i32` inside it, and `+= 1` changes it.

The change is visible through `counter`, because both handles point at the
same `RefCell`.

This combination is the standard tool for shared, changeable state in
single-threaded code. Its counterpart with threads is `Arc<Mutex<T>>`. Reach
for it only when ownership really is shared: it trades compile-time
guarantees for run-time checks. And note one trap: if two `Rc`s point at
each other, neither count ever reaches 0, and both values leak. Advanced
lesson 7, *Trees, graphs and Weak*, shows `Weak`, a non-owning `Rc`, for
such back-references.

## Optional: run it

```rust
use std::cell::RefCell;
use std::rc::Rc;

enum List {
    Cons(i32, Box<List>),
    Nil,
}

fn sum(list: &List) -> i32 {
    match list {
        List::Cons(v, rest) => v + sum(rest),
        List::Nil => 0,
    }
}

fn main() {
    let list = List::Cons(1, Box::new(List::Cons(2, Box::new(List::Nil))));
    println!("{}", sum(&list));

    let shared = Rc::new(String::from("config"));
    let a = Rc::clone(&shared);
    {
        let _b = Rc::clone(&shared);
        println!("{}", Rc::strong_count(&shared));
    }                                   // _b dropped: the count goes down
    println!("{} {}", Rc::strong_count(&shared), a);

    let log = RefCell::new(Vec::new());
    log.borrow_mut().push("started");
    println!("{:?}", log.borrow());
    let held = log.borrow();
    println!("{}", log.try_borrow_mut().is_err());   // a shared borrow is alive
    drop(held);
    println!("{}", log.try_borrow_mut().is_ok());

    let counter = Rc::new(RefCell::new(0));
    let other = Rc::clone(&counter);
    *other.borrow_mut() += 1;
    println!("{}", counter.borrow());
}
```

```output
3
3
2 config
["started"]
true
true
1
```

Line by line: `sum` follows the boxes, 1 + 2 + 0. Three handles while `_b`
existed, two after its block ended, and `a` still reads the same `String`.
`held` is a live `Ref`, so `try_borrow_mut` failed, without panicking;
`drop(held)` ended that borrow early, and the next try succeeded. Finally the
`+= 1` through `other` was seen through `counter`. (`sum(rest)` works because
`rest` is a `&Box<List>`, and the `Box` acts as a reference to the `List`
inside it.)

## Your turn

In `src/lib.rs`, write:

- `Expr`, a recursive enum with `Num(f64)`, `Add` and `Mul` (two boxed
  sub-expressions each), and `Neg` (one boxed sub-expression).
- `eval()` returns the value of the expression. The tests build an
  expression 1000 levels deep, so recursion must work for that; plain
  recursion does.
- `Display`, fully parenthesised. Every `Add` and `Mul` goes in brackets,
  with spaces around the operator. `Neg` is a `-` directly in front.
  Numbers print with `{}`, which shows `1.0` as `1` and `0.5` as `0.5`. So
  `mul(add(num(1.0), num(2.0)), neg(num(3.0)))` prints `((1 + 2) * -3)`.
- The helpers `add`, `mul` and `neg` (`num` is given). Each takes plain
  `Expr` values, boxes them, and returns the new `Expr`.
- `SharedLog`, several handles to one list of entries, stored as
  `Rc<RefCell<Vec<String>>>`:
  - `new()` returns an empty log with one handle;
  - `clone_handle()` returns a new handle to the **same** entries;
  - `push(&self, entry: &str)` adds an entry. It takes `&self`, not
    `&mut self`, so the `RefCell` is what makes the change possible;
  - `entries()` returns a copy of the entries as a `Vec<String>`;
  - `handle_count()` returns how many handles exist right now;
  - `try_push(&self, entry: &str) -> bool` adds the entry and returns
    `true`. When the entries are currently borrowed, it changes nothing and
    returns `false` instead of panicking. (The provided `with_entries` holds
    a borrow while its closure runs.)

Here **Run** runs `cargo test`. Then press **Check**. You pass when every
test passes.

## Key points

- `Box<T>` owns a value on the heap at the cost of one pointer; it makes
  recursive types possible.
- `Rc<T>` gives several owners one shared, read-only value; the value is
  dropped when the last handle goes. `Rc::strong_count` reports the count.
- `RefCell<T>` checks the borrow rules at run time: `borrow_mut` through
  `&self` works, a conflicting borrow panics, and `try_borrow_mut` returns
  `Err` instead.
- `Rc<RefCell<T>>` is shared, changeable state for one thread. Two `Rc`s
  pointing at each other leak.

Next: lesson 6, *Patterns in depth*, covers the rest of what a pattern can
match and bind.
