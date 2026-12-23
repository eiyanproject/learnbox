Words the Rust lessons use again and again. Every lesson shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **compiler** | the program that turns your code into a program the computer can run, and checks it first |
| **crate** | a Rust package: a library or a program |
| **Cargo** | Rust's build tool: it compiles, tests and fetches crates |
| **module** | a named container for functions and types, which decides what is visible outside |
| **function** | a named block of code, declared with `fn` |
| **method** | a function that belongs to a type, called with a dot |
| **associated function** | a function that belongs to a type but takes no `self`, such as `String::new()` |
| **parameter** | a named input of a function, with its type: `a: i32` |
| **argument** | a value you hand to a function inside its brackets |
| **caller** | the code that called the function |
| **return type** | the type after `->` |
| **signature** | a function's name, parameters and return type, without its body |
| **variable** | a name for a value, made with `let` |
| **expression** | code that produces a value: `a + b` |
| **statement** | code that does something and produces nothing, ending in `;` |
| **literal** | a value written directly in the code, such as `42` or `"hi"` |
| **shadowing** | using `let` again with the same name; the new variable hides the old one |
| **ownership** | the rule that each value has one owner, and is freed when the owner is gone |
| **owner** | the variable a value belongs to; one at a time |
| **borrow** | use a value through a reference, without owning it |
| **borrow checker** | the part of the compiler that makes sure no reference is used after its value is gone or while it is being changed |
| **reference** | a link to a value that does not own it: `&T` |
| **shared reference** | a read-only reference, `&T`; there may be many at once |
| **mutable reference** | a reference that can change the value, `&mut T`; only one at a time |
| **dereference** | follow a reference to its value, written `*x` |
| **mutable** | allowed to change; Rust needs `mut` for it |
| **lifetime** | how long a reference is valid, written like `'a` |
| **scope** | the part of the code, between `{` and `}`, in which a variable exists |
| **clone** | make a full copy of a value, with its own memory |
| **stack** | fast memory for values whose size is known in advance |
| **heap** | memory for values that can grow, or whose size is known only while the program runs |
| **allocation** | asking for a piece of heap memory |
| **pointer** | a value that says where another value is in memory |
| **smart pointer** | a type that points to a value and also looks after it, such as `Box` or `Rc` |
| **reference counting** | counting a value's owners and freeing it when none are left |
| **struct** | a type that groups named values |
| **field** | one named value in a struct |
| **enum** | a type whose value is exactly one of a fixed list of variants |
| **variant** | one of an enum's possibilities, such as `Direction::East` |
| **tuple** | a fixed group of values, which may have different types: `(1, 2.5)` |
| **array** | a list of fixed length, all of one type: `[i64; 5]` |
| **vector** | a list that can grow, all of one type: `Vec<T>` |
| **slice** | a view of part of a list or text, which does not own it |
| **string slice** | a view of some text, `&str` |
| **hash map** | a store that finds a value by its key: `HashMap` |
| **index** | the position number of an item, counted from 0 |
| **trait** | a named set of methods that a type can have |
| **trait bound** | a condition on a generic type: `T: Display` means "any type that can be printed" |
| **trait object** | a value known only by its trait, `dyn Trait`; the real type is found while the program runs |
| **associated type** | a type that each implementation of a trait chooses for itself |
| **generic**, **generics** | written once for many types, with a letter such as `T` in place of the type |
| **monomorphization** | the compiler making a separate copy of generic code for each type used |
| **derive** | ask the compiler to write a trait's methods for you |
| **macro** | code that writes code; its name ends in `!`, as in `println!` |
| **pattern matching** | comparing a value with several patterns and running the first that fits |
| **match arm** | one `pattern => code` line in a `match` |
| **exhaustive** | covering every possible case, which `match` must do |
| **closure** | a small function written in place: `\|n\| n * 2`; it can use the variables around it |
| **iterator** | something that hands out items one at a time |
| **lazy** | doing nothing until a result is asked for |
| **panic** | stop the program with an error message |
| **error type** | the type that says what went wrong, often an enum |
| **propagate** | pass an error on to the caller, usually with `?` |
| **type inference** | the compiler working out a type you did not write |
| **compile time** | while the program is being built |
| **run time** | while the program is running |
| **zero-cost** | adding no work while the program runs |
| **overflow** | a result too big for its number type |
| **undefined behaviour** | code whose result nothing guarantees; safe Rust rules it out |
| **unsafe** | marks code whose safety the compiler cannot check, so you must |
| **thread** | one line of work inside a program; several can run side by side |
| **mutex** | a lock around a value: one thread at a time may use it |
| **data race** | two threads using the same value at once, with at least one changing it |
| **deadlock** | two threads each waiting for the other, for ever |
| **atomic** | done in one step that no other thread can interrupt |
| **channel** | a queue that carries values from one thread to another |
| **concurrency** | several jobs in progress at the same time |
| **future** | a value that will be ready later; `.await` waits for it |
| **executor** | the code that runs futures until they are finished |
| **unit test** | a small test of one function |
| **standard library** | the types and functions that come with Rust |
| **parse** | turn text into a value, such as a number |
| **I/O** | input and output: files, the terminal, the network |
| **API** | the functions and types that other code may use |

| Name | What it means |
|---|---|
| `fn` | starts a function |
| `let` | makes a variable |
| `const` | makes a fixed value that never changes |
| `mut` | allows a variable or a reference to change its value |
| `impl` | gives a type its methods, or a trait |
| `pub` | makes something visible outside its module |
| `use` | brings a name in from another module |
| `struct` | starts a type that groups named values |
| `enum` | starts a type with a fixed list of variants |
| `trait` | starts a set of methods that types can have |
| `match` | compares a value with patterns, top to bottom, and runs the first that fits |
| `if let` | runs its lines only when a value fits one pattern |
| `for` | runs its lines once for each item |
| `while` | repeats its lines as long as a condition is true |
| `loop` | repeats until `break` |
| `return` | leaves the function early with a value |
| `move` | makes a closure take ownership of the variables it uses |
| `dyn` | marks a trait object |
| `?` | on an error, returns it to the caller; otherwise hands you the value |
| `self` | the value the method was called on |
| `&self` | the method only reads the value |
| `&mut self` | the method may change the value |
| `Self` | the type this `impl` is for |
| `String` | text that owns its memory and can grow |
| `&str` | a view of some text, which does not own it |
| `char` | one character |
| `bool` | true or false |
| `i32` | a whole number of 32 bits, the usual one |
| `i64` | a whole number of 64 bits |
| `u8` | a whole number from 0 to 255, one byte |
| `u32` | a whole number of 32 bits that cannot be negative |
| `u64` | a whole number of 64 bits that cannot be negative |
| `usize` | the whole number type used for positions and lengths |
| `f64` | a number with a decimal point |
| `()` | the "nothing" value |
| `Vec`, `Vec<T>` | a list that can grow |
| `HashMap` | a store that finds a value by its key |
| `HashSet` | a collection in which each value appears once |
| `Option`, `Option<T>` | a value that may be missing: `Some(value)` or `None` |
| `Some` | the `Option` variant that holds a value |
| `None` | the `Option` variant that means "no value" |
| `Result`, `Result<T, E>` | the outcome of something that can fail: `Ok(value)` or `Err(error)` |
| `Ok` | the `Result` variant for success |
| `Err` | the `Result` variant for failure |
| `unwrap()` | takes the value out, and panics if there is none |
| `expect()` | like `unwrap()`, with your own message for the panic |
| `Box`, `Box<T>` | owns one value on the heap |
| `Rc` | lets several owners share a value in one thread |
| `Arc` | like `Rc`, and safe between threads |
| `RefCell` | checks the borrowing rules while the program runs instead of while compiling |
| `Mutex` | a lock around a value, for sharing it between threads |
| `Copy` | the trait of small values that are copied instead of moved |
| `Clone` | the trait of values that can be copied with `.clone()` |
| `Debug` | the trait that allows printing with `{:?}` |
| `Display` | the trait that allows printing with `{}` |
| `Drop` | the trait whose method runs when a value is freed |
| `Iterator` | the trait of things that hand out items one at a time |
| `Send` | the trait of values that may be moved to another thread |
| `Sync` | the trait of values that several threads may read at once |
| `'static` | valid for the whole run of the program |
| `println!` | prints a line; `{}` marks where values go |
| `cargo test` | builds the project and runs its tests |
| `cargo run` | builds the program and starts it |
