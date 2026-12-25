---
title: Building a small service
summary: An interface, a class behind it, and a dependency that is passed in instead of created. Most Java applications have this shape.
order: 2
files: [Library.java]
run: javac Library.java && java Library
hints:
  - "`BookStore` is the interface: `save(Book)`, `findByTitle(String)` returning Optional, and `all()`. `InMemoryStore` implements it with a LinkedHashMap keyed by title."
  - "`LibraryService` takes a BookStore in its CONSTRUCTOR. This is dependency injection, and the test relies on it to pass in its own store."
  - "`add` must reject a duplicate title with IllegalStateException. Check `findByTitle` first."
  - "`titlesByAuthor` groups with a stream: `all().stream().collect(groupingBy(Book::author, mapping(Book::title, toList())))`."
---

## What you'll learn

A program whose parts are fixed to each other is hard to test and hard to
change. An interface between the parts avoids both problems.

After this lesson you can:

- write code against an interface instead of a class;
- inject a dependency through a constructor;
- split a program into layers that depend in one direction.

Builds on: lesson 1, *Modelling a domain with types*, Silver lesson 6,
*Inheritance, overriding and interfaces*, and Gold lesson 4, *Streams*.

This lesson covers the shape of a small service. It does not cover how to write
good tests (lesson 3, *Tests that let you change things*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **service** | the class that holds the program's operations, here `LibraryService` |
| **store** | where data is kept: a map today, a database tomorrow |
| **interface** | says what something does, not how |
| **implementation** | a class that does it, such as `InMemoryStore` |
| **program to the interface** | declare variables and parameters with the interface type; name the class only where you create it |
| **dependency** | an object another object needs, as the service needs a store |
| **dependency injection** | passing the dependency in, usually through the constructor, instead of creating it inside |
| **welded** | fixed to one implementation, so you cannot swap it or test it |
| **fake** | a stand-in implementation written for a test |
| **spy** | a fake that records the calls made to it |
| **anonymous class** | an interface implemented on the spot: `new BookStore() { ... }` |
| **layer** | one level of the program: model, store, service, caller |
| **depends downwards** | each layer knows only the ones below it |
| **leak** (between layers) | a type from one layer appears in another layer's method signature |
| **model** | the data types, such as `Book`; validation rules live here |
| **Spring** | a framework that automates dependency injection |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Library.java && java Library` | builds and runs this lesson's file |

### Java keywords, classes and methods

| Name | What it does |
|---|---|
| `interface BookStore { void save(Book b); Optional<Book> findByTitle(String t); List<Book> all(); }` | the store's interface |
| `class InMemoryStore implements BookStore` | the in-memory implementation |
| `LinkedHashMap` | a map that keeps insertion order, for `all()` |
| `LibraryService(BookStore store) { this.store = store; }` | constructor injection |
| `private final BookStore store;` | the injected dependency |
| `Optional<Book>` | "maybe a book", instead of `null` |
| `store.findByTitle(t).isPresent()` | is that title already stored |
| `Collectors.groupingBy(Book::author, LinkedHashMap::new, Collectors.mapping(Book::title, Collectors.toList()))` | author to titles, in insertion order |

### Errors

| Error | Means |
|---|---|
| `IllegalArgumentException` | an invalid book, such as a blank title |
| `IllegalStateException` | a duplicate title: the store already has it |

---

Most real Java programs have the same shape:

- an interface that describes what something does;
- a class that does it;
- callers that depend on the interface, not on the class.

In this lesson you build the smallest complete example: a library that stores
books and answers questions about them. You can read it in one sitting. It has
every part that a large application has, so the shape carries over directly.

## Program to the interface

```java
interface BookStore {
    void save(Book book);
    Optional<Book> findByTitle(String title);
    List<Book> all();
}
```

The interface says *what*, not *how*. Today the implementation is a `HashMap`.
Tomorrow it is a database. Code that uses `BookStore` does not have to change,
because it does not know which one it has.

"Programming to the interface" means this: declare variables, fields and
parameters with the interface type (`BookStore store`). Name the concrete class
only in the one place where you create the object.

`findByTitle` returns `Optional<Book>`, not a `Book` that might be `null`. So the
signature itself tells callers that a title may not be found (Gold lesson 5,
*Optional, and the absence of a value*).

## Inject the dependency, do not create it

```java
class LibraryService {
    private final BookStore store;

    LibraryService(BookStore store) {   // handed in
        this.store = store;
    }
}
```

Compare this with `this.store = new InMemoryStore();` inside the constructor.
That version is welded to one implementation and **cannot be tested** without
it. You cannot use a fake, and you cannot check what the service asked the store
to do.

A **dependency** is an object that another object needs in order to work: the
service needs a store. **Injecting** it means passing it in from outside,
usually through the constructor. The object does not create its own.

This is dependency injection, and it is the whole idea, before any framework is
involved. Spring connects the objects for you automatically. It does not change
the shape.

This design lets a test give the service a store of its own. The test writes
that store on the spot, and the store records what it was asked to do:

```java
import java.util.*;

public class Injection {
    record Book(String title) {}

    interface BookStore {
        void save(Book book);
        Optional<Book> findByTitle(String title);
    }

    static class LibraryService {
        private final BookStore store;
        LibraryService(BookStore store) { this.store = store; }
        void add(Book b) { store.save(b); }
    }

    public static void main(String[] args) {
        List<String> saved = new ArrayList<>();
        BookStore spy = new BookStore() {               // a fake, made for the test
            public void save(Book book) { saved.add(book.title()); }
            public Optional<Book> findByTitle(String t) { return Optional.empty(); }
        };
        new LibraryService(spy).add(new Book("Dune"));
        System.out.println("the service saved " + saved);
    }
}
```

```output
the service saved [Dune]
```

The service never knew that it was using a fake. A fake like this, which records
the calls made to it, is often called a **spy**. If the service created the
store itself, none of this would be possible.

`new BookStore() { ... }` is an anonymous class (Gold lesson 3, *Lambdas and
functional interfaces*): an interface implemented on the spot. You cannot use a
lambda here, because `BookStore` has more than one method.

## Keep the layers apart

| Layer | Knows about |
|---|---|
| Model (`Book`) | nothing else |
| Store | the model |
| Service | the store interface |
| Caller | the service |

A layer is one level of the program. The table shows what each one knows about:
each layer depends downwards only.

Rules about what makes a valid book belong in the model: in the compact
constructor of `Book`, not in the service. Then every book is valid, however it
was created, and the service does not repeat the check.

## Your turn

In `Library.java`:

Write everything in the one file, after the public `Library` class:

- `record Book(String title, String author, int year)`. Its compact constructor
  rejects a null or blank title with `IllegalArgumentException`.
- `interface BookStore` with `void save(Book)`, `Optional<Book>
  findByTitle(String)` and `List<Book> all()`.
- `class InMemoryStore implements BookStore`, where `all()` returns the books in
  the order they were saved.
- `class LibraryService`, which takes a `BookStore` in its constructor and has
  these methods:
  - `add(Book)` stores the book. If the title is already stored, it throws
    `IllegalStateException` and stores nothing.
  - `find(String)` returns the book with that title as an `Optional`, which is
    empty if there is none.
  - `count()` returns how many books are stored.
  - `titlesByAuthor()` returns a `Map<String, List<String>>` from each author to
    their titles, in the order the books were added. With no books, the map is
    empty.

The service must use only the `BookStore` interface, because a test gives it a
store of its own, like the spy in `Injection`.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- Declare with the interface type, and name the class only where you create it.
- Pass a dependency into the constructor. Then a test can give a fake.
- Each layer knows only the layers below it, and the model holds its own rules.

Next: lesson 3, *Tests that let you change things*, covers how to write tests
that survive changes to the code.
