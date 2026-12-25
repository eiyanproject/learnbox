---
title: Modelling a domain with types
summary: Design types so that wrong values cannot be built, with records for data, enums for fixed lists, and checks in the constructor.
order: 1
files: [Booking.java]
run: javac Booking.java && java Booking
hints:
  - "`Status` is an enum with PENDING, CONFIRMED and CANCELLED. An enum can hold fields and methods. Give it `boolean isFinal()`, which returns true for CANCELLED."
  - "`Reservation` is a record with a compact constructor that validates: `Reservation { if (guests < 1) throw ... }`. It has no parameter list and no assignments."
  - "A record is immutable, so `confirm()` returns a NEW Reservation with the status changed: `new Reservation(reference, guests, Status.CONFIRMED)`."
  - "Reject a null or blank reference too: `reference == null || reference.isBlank()`."
---

## What you'll learn

A program that accepts impossible values has to check for them everywhere. Good
types remove that work, and the bugs that come with it.

After this lesson you can:

- use an enum for a fixed list of possibilities;
- write a record that refuses invalid values;
- change immutable data by returning a new value.

Builds on: Silver lesson 5, *Methods, overloading and objects*, and Silver
lesson 7, *Exceptions, finally and try-with-resources*.

This lesson covers enums, records and validation. It does not cover storing
objects (lesson 2, *Building a small service*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **modelling** | the design step: you decide which types a program has and what values they may hold |
| **invalid state** | a value that should never exist, such as `guests = -3` |
| **"wrong states cannot be built"** | the design goal: the type itself refuses invalid values |
| **enum** (enumeration) | a type with a fixed list of possible values |
| **constant** (of an enum) | one of those values, written in capitals: `PENDING` |
| **closed set** | a fixed list of possibilities, known in advance, such as three booking states |
| **exhaustive switch** | a `switch` that covers every enum constant, so it needs no `default` |
| **record** | an immutable data class with generated accessors, `equals`, `hashCode` and `toString` |
| **component** | one value a record holds: `reference`, `guests`, `status` |
| **compact constructor** | a record constructor with no parameter list, where validation (checking the values) goes |
| **canonical constructor** | the constructor that takes every component; every way of creating a record goes through it |
| **immutable** | cannot change after creation |
| **derive a new value** | return a changed copy instead of changing the original |
| **fail fast** | reject bad input at once, where it arrives, with a message that names the rule |
| **boundary** | the place where data enters your types, such as a constructor |
| **static factory** | a static method that creates an object, such as `of(...)` |
| **blank** | empty or only spaces |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Booking.java && java Booking` | builds and runs this lesson's file |

### Java keywords, classes and methods

| Name | What it does |
|---|---|
| `enum Status { PENDING, CONFIRMED, CANCELLED }` | declares an enum |
| `boolean isFinal() { return this == CANCELLED; }` | a method inside an enum; `this` is the constant |
| `Status.PENDING` | one constant |
| `==`, `!=` on enum constants | correct, because each constant is one shared object |
| `record Reservation(String reference, int guests, Status status)` | declares a record |
| `Reservation { if (guests < 1) throw ...; }` | a compact constructor |
| `reference == null \|\| reference.isBlank()` | missing or blank |
| `new Reservation(reference, guests, Status.CONFIRMED)` | a changed copy |
| `static Reservation of(String reference, int guests)` | a factory (a method that creates objects) that starts the booking as `PENDING` |
| `r.status()` | a record accessor |

### Errors

| Error | Means |
|---|---|
| `IllegalArgumentException` | thrown by the compact constructor for an invalid value |
| `cannot find symbol: variable CONFRIMED` | a misspelt enum constant, caught by the compiler |

---

The certification sections teach the language. This section is about using it.
The first job in any real program is to decide what the types are.

The goal is a design where **wrong states cannot be built**. A check in the
constructor is a check that the rest of the program never has to repeat.

Compare a booking stored as a few separate variables: a `String status` and an
`int guests`. Nothing stops `status = "confrimed"` or `guests = -3`. So every
method that uses them has to check them again. The method that forgets is where
the bug appears. In this lesson you build a booking where those values cannot
exist.

## Enums for closed sets

A booking is pending, confirmed or cancelled. These are three states, known in
advance:

```java
enum Status { PENDING, CONFIRMED, CANCELLED }
```

An **enum** (enumeration) is a type with a fixed list of possible values, its
**constants**, written in capitals. A variable of type `Status` can only ever
hold `Status.PENDING`, `Status.CONFIRMED`, `Status.CANCELLED`, or `null`.

Do not use a `String`, which accepts `"confrimed"`. Do not use an `int`, which
accepts 47. With an enum:

- the compiler checks every use (`Status.CONFRIMED` is a compile error);
- a `switch` can be exhaustive (cover every constant) without a `default`;
- the list of possibilities is written in one place.

Enums are full classes: they can hold fields, constructors and methods. So
behaviour that differs between cases can live with each case, not in a `switch`
somewhere else. You call an enum method on a constant, and `this` is that
constant:

```java
enum Status {
    PENDING, CONFIRMED, CANCELLED;      // the semicolon ends the list of constants

    boolean isActive() { return this != CANCELLED; }
}
```

(This is a fragment, not a full program.) `Status.PENDING.isActive()` is `true`.
Each enum constant is a single, shared object. So comparing constants with `==`
or `!=` is correct and normal, unlike with strings.

## Records for data

```java
record Booking(String reference, int guests, Status status) {}
```

A record is immutable (it cannot change). Java generates `equals`, `hashCode`,
`toString` and the accessors (methods that read the values). The compact
constructor is where validation goes:

```java
record Booking(String reference, int guests, Status status) {
    Booking {
        if (guests < 1) throw new IllegalArgumentException("at least one guest");
    }
}
```

It has no parameter list and no assignments. The compiler adds the assignments
after your code runs. From that moment, every `Booking` you hold is valid, with
no more checks.

Every way of creating a record goes through its canonical constructor (the one
that takes every component). So the check also covers helper methods, such as
`confirm()` in the next section, and any static factory you add.

## Changing immutable data

You do not change it. You derive a new value (make a changed copy):

```java
Booking confirm() { return new Booking(reference, guests, Status.CONFIRMED); }
```

This method is inside the record. So `reference` and `guests` are this
booking's own components. Copying looks wasteful, but it almost never is,
because a small object is cheap to create.

In return, no other part of the program can change a booking without your
knowledge. Such hidden changes are the largest source of "how did it get into
that state?" bugs. `String.toUpperCase()` and `LocalDate.plusDays()` return new
values for the same reason.

## Fail fast

Validate at the boundary (where data enters), throw at once, and name what was
wrong. A constructor that accepts nonsense moves the failure far away. There the
stack trace (the list of method calls) no longer points at the cause. The
message "at least one guest" tells the log reader exactly which rule was broken.

A **static factory** is a static method that creates an object, used instead of
calling the constructor directly. For example, `of(reference, guests)` can fill
in the starting status. Then callers cannot forget it or choose the wrong one.
`List.of` and `LocalDate.of` are factories in the standard library.

## Run

```java
public class Bookings {
    enum Status { PENDING, CONFIRMED, CANCELLED }

    record Booking(String reference, int guests, Status status) {
        Booking {
            if (guests < 1) throw new IllegalArgumentException("at least one guest");
        }

        Booking confirm() { return new Booking(reference, guests, Status.CONFIRMED); }
    }

    public static void main(String[] args) {
        Booking b = new Booking("R1", 2, Status.PENDING);
        Booking c = b.confirm();
        System.out.println(b.status() + " -> " + c.status());
        System.out.println(c);
        try {
            new Booking("R2", 0, Status.PENDING);
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
    }
}
```

```output
PENDING -> CONFIRMED
Booking[reference=R1, guests=2, status=CONFIRMED]
rejected: at least one guest
```

Here is what happened:

- `confirm()` returned a new booking and left `b` as it was, so `b` is still
  `PENDING`.
- The record printed itself with its generated `toString`.
- The booking with zero guests never existed: the compact constructor threw
  before the object could be created.

## Your turn

In `Booking.java`, the public class is already called `Booking`, and it only
holds `main`. So the record gets a different name, `Reservation`. Write the enum
and the record **after** the `Booking` class, in the same file, with no access
modifier:

- `enum Status { PENDING, CONFIRMED, CANCELLED }` with
  `public boolean isFinal()`, which returns `true` only for `CANCELLED`.
- `record Reservation(String reference, int guests, Status status)`, with a
  compact constructor that checks two rules. The reference is not null or blank
  (only spaces counts as blank), and guests is at least 1. Otherwise it throws
  `IllegalArgumentException`. The check must apply to `new Reservation(...)`
  too, not only to `of`.
- `Reservation confirm()` and `Reservation cancel()`, which return a new
  reservation with the status changed and the other fields kept.
- `static Reservation of(String reference, int guests)`, which returns a new
  `PENDING` reservation.

Two reservations with the same reference, guests and status are equal. The
record does that for you.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- An enum gives a variable a fixed list of constants, and the compiler checks
  their names.
- A compact constructor validates every record, so an invalid one never exists.
- A record is immutable: a change means returning a new record.

Next: lesson 2, *Building a small service*, puts data like this in a store
behind an interface.
