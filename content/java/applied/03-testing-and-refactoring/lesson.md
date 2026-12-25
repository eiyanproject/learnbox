---
title: Tests that let you change things
summary: Test what the code does, not how it is built, use arrange-act-assert, and refactor while every test still passes.
order: 3
files: [Cart.java]
run: javac Cart.java && java Cart
hints:
  - "`total()` applies the discount AFTER it adds everything up, and rounds to 2 decimals: `Math.round(value * 100) / 100.0`."
  - "`addItem` with an existing name must increase the quantity, not add a second line. The test checks that behaviour, not how you store it."
  - "`applyCoupon` accepts SAVE10 (10%) and HALF (50%), and rejects an unknown code with IllegalArgumentException."
  - "`itemCount` is the total quantity, not the number of different lines: two apples and one pear is 3."
---

## What you'll learn

Code that nobody dares to change gets worse over time. Good tests tell you at
once when a change breaks something.

After this lesson you can:

- write tests that check behaviour, not internals;
- structure a test as arrange, act, assert;
- choose edge cases to test;
- refactor code while the tests keep passing.

Builds on: lesson 2, *Building a small service*, and Silver lesson 7,
*Exceptions, finally and try-with-resources*.

This lesson covers how to write and use tests. It does not cover reading
arguments and files in a tool (lesson 4, *Capstone: a command line tool*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **test suite** | all of a program's tests, run together |
| **JUnit** | Java's standard testing library |
| **test method** | a method marked `@Test`, which JUnit finds and runs |
| **assertion** | a check of one fact that fails the test, showing both values, if it is false |
| **tolerance** | how close two `double`s must be to count as equal |
| **behaviour** vs **implementation** | what the code does, compared with how it is built inside |
| **brittle test** | a test that breaks when the internals change, although nothing is wrong |
| **arrange, act, assert** | set up, do the one thing, check the outcome |
| **edge case** (boundary) | empty, one, the maximum, invalid input, a duplicate: places where bugs are often found |
| **happy path** | the ordinary case where everything is valid |
| **test-driven development** (TDD) | write a failing test, then only enough code to pass it, then tidy |
| **refactoring** | changing the structure of code without changing what it does |
| **ossify** | become code that nobody dares to change |
| **coupon** | a code that gives a discount |
| **subtotal** | the sum before the discount |
| **rounding to 2 decimals** | `Math.round(value * 100) / 100.0` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `jshell` | try one input yourself when a test fails |
| `javac Cart.java && java Cart` | builds and runs this lesson's file |

### Java classes and methods

| Name | What it does |
|---|---|
| `@Test void discountAppliesToTheTotal() { ... }` | a JUnit test method, named for its behaviour |
| `assertEquals(expected, actual)` | the two must be equal |
| `assertEquals(2.70, total, 0.001)` | equal to within 0.001 |
| `assertTrue(c)`, `assertFalse(c)` | the condition must be true, or false |
| `assertThrows(SomeException.class, () -> ...)` | the lambda must throw that exception |
| `Map<String, Integer>` | one way to store each item's quantity, keyed by name |
| `Math.round(x)` | the nearest whole number, as a `long` |

### Errors

| Error | Means |
|---|---|
| `expected: <2.7> but was: <3.0>` | a JUnit failure: the values it compared |
| `IllegalArgumentException` | a quantity of zero or less, or an unknown coupon |

---

A test suite is not there to prove that code works. It is there so that you can
**change** code and find out at once whether you broke something. That purpose
decides how you write the tests.

The tests in this course are **JUnit** tests: classes with methods marked
`@Test`. The JUnit runner (the program that runs the tests) finds them and calls
them one by one. Inside each, an **assertion** checks one fact. If the fact is
false, the test fails, and the message shows both values. These are the main
assertions:

- `assertEquals(expected, actual)`: the two must be equal. For `double`s, a
  third argument gives the tolerance, because decimal sums are rarely exact.
  `assertEquals(2.70, total, 0.001)` passes for anything within 0.001 of 2.70.
- `assertTrue(condition)` and `assertFalse(condition)`: the condition must be
  true, or false.
- `assertThrows(SomeException.class, () -> ...)`: passes only if the lambda
  throws that exception.

In this lesson the tests already exist, and you write the code. Read the files
in `tests/` as examples of the style that this lesson describes.

## Test behaviour, not implementation

```java
// brittle: breaks when you switch List to Map, even though nothing broke
assertEquals(1, cart.getItemsList().size());

// durable: describes what the cart does
assertEquals(2, cart.itemCount());
```

These are two alternative assertions. The first one checks *how* the cart is
built: it reaches into the cart for its internal list. If you change the
internals, the test fails although the program is fine.

Then you stop trusting the suite, which is worse than having no tests. A test
that fails when nothing is broken teaches everyone to ignore failures, including
the real ones. Tests that depend on the internals like this are called
**brittle**.

Ask this question about each assertion: *if I rewrote the internals completely
but kept the behaviour, would this still pass?* If not, it tests the wrong thing.

## Arrange, act, assert

```java
@Test
void discountAppliesToTheTotal() {
    Cart cart = new Cart();                 // arrange
    cart.addItem("apple", 2, 1.50);

    cart.applyCoupon("SAVE10");             // act

    assertEquals(2.70, cart.total(), 0.001); // assert
}
```

Every test has the same three parts:

- **Arrange** sets up the situation: a cart with two apples at 1.50.
- **Act** does the one thing that you test: apply the coupon.
- **Assert** checks the result: 3.00 less 10% is 2.70.

A blank line between the parts makes every test read the same way.

Test one behaviour in each test, and give it a name that says what it is. A test
called `testCart1` tells you nothing when it fails at 3am.
`discountAppliesToTheTotal` tells you what stopped being true. A test that checks
several behaviours stops at its first failure, and hides whether the rest still
work.

## Test the edges

The interesting cases are the edges: empty, one, the maximum, invalid input, a
duplicate. Bugs gather there. The happy path (the normal, valid case) is usually
tested anyway, each time you run the program. For a cart, the edges are:

- an empty cart;
- adding the same item twice;
- a quantity of zero or less;
- an unknown coupon;
- a coupon applied before any items are added;
- a total that needs rounding.

The tests in this lesson check every one of these.

## Test first

Writing the test before the code is called **test-driven development** (TDD).
Repeat these steps for each small piece of behaviour:

1. **Write one test** for a behaviour that does not exist yet.
2. **Run it, and watch it fail.** A new test that passes at once tests nothing
   new, or is wrong.
3. **Write only enough code** to make it pass, and no more.
4. **Run all the tests.** If any fail, fix the code (or, if the code is
   right, the newest test).
5. **Tidy up** the code (next section), running the tests after each change.

If you work in small steps like this, you always know which change broke
something: the last one.

## When a test fails

Use this checklist when you do not know where the problem is:

1. **Read the failure message.** JUnit shows the expected and actual values. The
   difference often names the bug: `expected 2.70 but was 3.0` says that the
   discount was never applied.
2. **Read the stack trace** if an exception was thrown. Find the first line in
   your own file (Environment lesson 1, *javac, java and the classpath*).
3. **Run that one test alone**, and try the same input yourself in `main` or
   `jshell`.
4. **Print the values** of the variables at each step, and compare them with
   what you expected.
5. **Check the edge**: is it the empty case, the duplicate, the zero?

## Then refactor

**Refactoring** means changing the structure of code without changing what it
does. Examples are moving lines into a new method, choosing a different data
structure, or renaming things.

When tests fix the behaviour in place, you can change the structure freely. The
tests tell you within seconds whether the behaviour survived. Without tests,
every change is a gamble. Then the sensible choice is to stop changing anything,
and this is how code ossifies.

The cart is a good example. You might first store the lines in a `List`. Later
you see that a `Map` from name to quantity makes "add the same item again"
easier. The tests here only call `addItem`, `itemCount`, `subtotal`,
`applyCoupon` and `total`. So you can make that change, and they keep passing.
They test the behaviour, not the list.

## Your turn

In `Cart.java`, write a shopping cart with these methods:

- `addItem(String name, int quantity, double unitPrice)`: if the name is
  already in the cart, increase its quantity instead of adding a second line.
  Reject a quantity of zero or less with `IllegalArgumentException`.
- `itemCount()`: returns the total quantity across all lines (two apples and
  one pear is 3), or `0` for an empty cart.
- `subtotal()`: returns the sum of quantity times unit price, before any
  discount.
- `applyCoupon(String code)`: `SAVE10` is 10% off and `HALF` is 50% off. Any
  other code throws `IllegalArgumentException`. The coupon applies to the whole
  cart, including items added after it.
- `total()`: returns the subtotal after the discount, rounded to 2 decimals
  (`Math.round(value * 100) / 100.0`). Three items at 0.335 come to 1.005, which
  rounds to `1.01`. The total of an empty cart is `0.0`.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- Test what the code does, not how it is built.
- Arrange, act, assert, with one behaviour in each test, and include the edges.
- With tests in place, you can refactor and see at once if something broke.

Next: lesson 4, *Capstone: a command line tool*, puts these ideas into one
program.
