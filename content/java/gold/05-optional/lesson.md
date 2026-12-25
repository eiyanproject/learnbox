---
title: Optional, and the absence of a value
summary: A type that shows in the method header that there may be no value, and the ways of using it that lose that benefit.
order: 5
files: [Maybe.java]
run: javac Maybe.java && java Maybe
hints:
  - "`find` returns `Optional.ofNullable(map.get(key))` - ofNullable handles the missing case, where Optional.of(null) would throw."
  - "`nameLength` should map inside the Optional rather than unwrapping: `find(...).map(String::length).orElse(-1)`."
  - "`firstNonBlank` can chain with `or`: `first.or(() -> second)` takes the second only when the first is empty."
  - "`requireValue` throws NoSuchElementException when empty - `orElseThrow()` with no argument does exactly that."
---

## What you'll learn

A method that returns `null` for "nothing found" does not warn its caller.
`Optional` puts that warning in the return type, and the exam tests its traps.

After this lesson you can:

- make an `Optional` with `of`, `ofNullable` or `empty`;
- transform and take out the value without calling `get()`;
- choose between `map` and `flatMap`, and between `orElse` and `orElseGet`;
- say where `Optional` should not be used.

Builds on: lesson 3, *Lambdas and functional interfaces*, and lesson 4,
*Streams*.

This lesson covers `Optional`. It does not cover threads (lesson 6, *Threads,
executors and safe sharing*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **`null`** | "no object"; it carries no information and causes `NullPointerException` |
| **null reference** | a variable that refers to nothing |
| **`Optional<T>`** | a small container holding one `T` or nothing |
| **present** / **empty** | the Optional holds a value / holds nothing |
| **in the type** | the signature itself says "there may be no answer", so callers must deal with it |
| **bridge** | `ofNullable`: turns code that returns `null` into an `Optional` |
| **chain** | calls one after another, each on the previous result |
| **nested Optional** | `Optional<Optional<T>>`, a box in a box; `flatMap` avoids it |
| **pyramid of null checks** | nested `if (x != null)` blocks, which `flatMap` chains replace |
| **eager** vs **lazy default** | `orElse(x)` always computes `x`. `orElseGet(() -> x)` computes it only when the Optional is empty |
| **supplier** | a function with no arguments that produces a value: the "recipe" for a default |
| **unwrapping** | taking the value out with `get()`; risky, prefer to work inside the Optional |
| **return type only** | the rule: use `Optional` for what a method returns, not for fields or parameters |
| **serializable** | can be written out with Java's built-in object serialization; `Optional` is not |
| **allocation** | creating one more object in memory |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Maybe.java && java Maybe` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `Optional.of(value)` | an Optional holding `value`; throws if it is `null` |
| `Optional.ofNullable(value)` | empty if `value` is `null` |
| `Optional.empty()` | an empty Optional |
| `opt.map(f)` | applies `f` to the value if present |
| `opt.flatMap(f)` | `map` for an `f` that itself returns an Optional |
| `opt.filter(p)` | keeps the value only if `p` is true for it |
| `opt.orElse(d)` | the value, or `d` |
| `opt.orElseGet(() -> ...)` | the value, or a default computed only when needed |
| `opt.orElseThrow()` | the value, or `NoSuchElementException` |
| `opt.orElseThrow(() -> new SomeException(...))` | the value, or your own exception |
| `opt.ifPresent(c)` | runs `c` with the value, if there is one |
| `opt.or(() -> other)` | this Optional if present, otherwise `other` |
| `opt.isPresent()`, `opt.get()` | the unsafe way: check, then unwrap |
| `map.get(key)` | `null` for a missing key |
| `s.isBlank()` | `true` for an empty or all-space string |
| `Optionals::expensive` | a method reference used as a supplier |

### Errors

| Error | Means |
|---|---|
| `NoSuchElementException` | `get()` or `orElseThrow()` on an empty Optional |
| `NullPointerException` | `Optional.of(null)`, or using a `null` that was returned instead of an Optional |

---

Tony Hoare introduced the **null reference** in 1965. Later he called it his
"billion-dollar mistake", because of all the crashes it has caused since.

`null` carries no information. A method that returns `String` might return a
string or might return `null`. The signature does not say which. So every
caller must check, or sooner or later gets a `NullPointerException`.

`Optional<T>` (Java 8) puts that fact in the type.

```java
Optional<String> found = lookup(key);
```

This is a fragment, where `lookup` stands for any method that might find
nothing. An `Optional<String>` is a small container that holds one `String` or
nothing: it is **present** or **empty**. The type is `Optional<String>` and not
`String`, so the caller cannot call `String` methods on it directly. To use the
value, they must first deal with the case where it is missing. That is the whole
benefit. The compiler tells them now, instead of a crash telling them later.

## Making one

```java
Optional.of(value)            // throws if value is null
Optional.ofNullable(value)    // empty if value is null
Optional.empty()
```

Use `of` only for values that you know are present. If the value can be `null`,
`of` throws the `NullPointerException` at once. `ofNullable` is the **bridge**
from code that uses `null`. For example, `Map.get` returns `null` for a missing
key, and `Optional.ofNullable(map.get(key))` turns that `null` into an empty
Optional.

## Using one well

```java
opt.map(String::length)                  // Optional<Integer>
opt.filter(s -> !s.isBlank())
opt.orElse("default")
opt.orElseGet(() -> expensive())         // only evaluated when empty
opt.orElseThrow()                        // NoSuchElementException
opt.ifPresent(System.out::println)
opt.or(() -> otherOptional)
```

These are calls on some `Optional<String> opt`. Here is what each one does:

- `map(f)` applies `f` to the value if there is one, and returns a new Optional
  with the result. An empty Optional stays empty. That is what makes a
  **chain** of calls safe: `opt.map(String::length)` is an `Optional<Integer>`,
  present or empty to match.
- `filter(p)` keeps the value only if `p` is true for it. Otherwise the result
  is empty.
- `orElse(d)`, `orElseGet(s)` and `orElseThrow()` take the value out. If there
  is no value, they give a default, a computed default, or an exception.
- `ifPresent(c)` runs `c` with the value, only if there is one.
- `or(s)` (Java 9) means "this Optional if present, otherwise the Optional that
  `s` supplies". It is a fallback that may itself be empty.
- `flatMap(f)` is `map` for a function that returns an `Optional`. With `map`
  you would get a **nested Optional**, `Optional<Optional<...>>`, a box in a
  box. `flatMap` gives one box.
- `orElseThrow(() -> new SomeException(...))` throws an exception that you
  choose, with a useful message, instead of `NoSuchElementException`.

Think of an `Optional` as a stream that holds at most one element. `map`,
`filter` and `flatMap` mean the same as they do on streams.

`flatMap` is made for a chain of lookups, where each one may find nothing. With
`null` checks, the code becomes a **pyramid of null checks**:

```java
// every step can be missing, so every step needs a check
User user = findUser(id);
if (user != null) {
    Address address = user.getAddress();
    if (address != null) {
        return address.getCity();
    }
}
return "unknown";
```

Suppose `findUser` and `getAddress` return `Optional`s instead. Then the same
logic is one chain, and a missing value at any step gives an empty result:

```java
return findUser(id)                     // Optional<User>
        .flatMap(User::getAddress)      // Optional<Address>: getAddress returns an Optional
        .map(Address::getCity)          // Optional<String>: getCity returns a plain String
        .orElse("unknown");
```

These are sketches: `findUser`, `User` and `Address` stand for your own code.
To choose, use `map` when the function returns a plain value, and `flatMap`
when it returns an `Optional`.

`orElse` **always** computes its argument, even when the value is present.
`orElseGet` takes a **supplier** and calls it only when needed. If the default
is costly or has side effects, this difference causes a real bug, and is not
only a matter of style. It is not special to `Optional`: Java always computes a
method's arguments before the call. So `expensive()` runs before `orElse` even
starts. `() -> expensive()` passes the *recipe* instead, and `orElseGet`
follows it only when needed.

## Using one badly

```java
if (opt.isPresent()) { use(opt.get()); }
```

This is a `null` check with more code and no extra safety, because `get()` on
an empty Optional throws. Taking the value out with `get()` is called
**unwrapping**. Prefer `map`, `filter`, `ifPresent` and `orElse`: keep the
value inside the Optional and change it there. Here is the same logic both ways:

```java
// unwrapping: two steps, and get() is a crash waiting for the check to go missing
int length;
if (opt.isPresent()) {
    length = opt.get().length();
} else {
    length = -1;
}

// keeping it inside: one expression, and nothing can throw
int length = opt.map(String::length).orElse(-1);
```

The designers of the API give two more rules:

- **Do not use `Optional` for fields or parameters.** It is meant as a return
  type only. It is not **serializable** (Java's built-in object serialization
  cannot write it out). Inside an object it adds an **allocation** (one more
  object) for no gain. An `Optional` parameter can itself be passed `null`,
  which defeats the purpose.
- **Never return `null` from a method that returns `Optional`.** That gives the
  problems of both, and it happens more often than you would think.

## Run

```java
import java.util.NoSuchElementException;
import java.util.Optional;

public class Optionals {
    static String expensive() {
        System.out.println("computing default");
        return "default";
    }

    public static void main(String[] args) {
        Optional<String> some = Optional.of("value");
        System.out.println(some.orElse(expensive()));             // runs expensive()
        System.out.println(some.orElseGet(Optionals::expensive)); // does not

        Optional<String> none = Optional.ofNullable(null);
        System.out.println(none.map(String::length).orElse(-1));
        try {
            none.orElseThrow();
        } catch (NoSuchElementException e) {
            System.out.println("orElseThrow: NoSuchElementException");
        }
        try {
            Optional.of(null);
        } catch (NullPointerException e) {
            System.out.println("of(null): NullPointerException");
        }
    }
}
```

```output
computing default
value
value
-1
orElseThrow: NoSuchElementException
of(null): NullPointerException
```

Here is how the output comes about:

- `some.orElse(expensive())` printed "computing default" although `some` had a
  value. The argument ran first, and its result was thrown away.
- `orElseGet` got `Optionals::expensive` as a supplier and never called it.
- On the empty Optional, `map` did nothing, and `orElse(-1)` gave the answer.
- `orElseThrow()` threw, and `Optional.of(null)` failed at once.

## Your turn

In `Maybe.java`:

- `public static Optional<String> find(Map<String, String> map, String key)`,
  which returns the value for `key`, or an empty Optional (never `null`) when
  the key is missing.
- `public static int nameLength(Map<String, String> map, String key)`, which
  returns the length of the value for `key`, or -1 when it is missing. Build it
  from `find`, and use `map` inside the Optional.
- `public static Optional<String> firstNonBlank(Optional<String> a, Optional<String> b)`,
  which returns `a` if it holds a non-blank string, otherwise `b` if it does,
  otherwise empty. A string of only spaces is blank, so `Optional.of("   ")` is
  skipped like an empty Optional.
- `public static String requireValue(Optional<String> value)`, which returns the
  value, and throws `NoSuchElementException` when empty.
- `public static String orDefault(Optional<String> value, String fallback)`,
  which returns the value, or `fallback` when empty.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- `of` throws for `null`, `ofNullable` gives an empty Optional, and `empty()`
  makes one directly.
- `map`, `filter`, `orElse` and `ifPresent` work on the value without `get()`.
- `flatMap` avoids a nested Optional. `orElse` always computes its default,
  and `orElseGet` only when empty.
- Use `Optional` as a return type, not for fields or parameters.

Next: lesson 6, *Threads, executors and safe sharing*, covers running code at
the same time.
