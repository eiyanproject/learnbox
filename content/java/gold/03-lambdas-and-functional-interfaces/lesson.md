---
title: Lambdas and functional interfaces
summary: What a lambda is, the four main interfaces of java.util.function, and the four forms of method reference.
order: 3
files: [Funcs.java]
run: javac Funcs.java && java Funcs
hints:
  - "A functional interface has exactly ONE abstract method. `@FunctionalInterface` makes the compiler enforce it."
  - "`applyTwice(UnaryOperator<Integer> f, int x)` is `f.apply(f.apply(x))`."
  - "`describeAll(List<String>, Function<String,String>)` maps each item through the function into a new list."
  - "`counter()` returns a Supplier<Integer> that increments a captured value - use an int[] or AtomicInteger, because a captured local must be effectively final."
---

## What you'll learn

Sometimes a method needs to be told what to do, such as how to sort. A lambda
does that in one line, and streams and much of the exam depend on it.

After this lesson you can:

- write a lambda for a functional interface;
- say which local variables a lambda can capture;
- choose between `Supplier`, `Consumer`, `Function` and `Predicate`;
- recognise the four forms of method reference.

Builds on: lesson 1, *Generics and wildcards* (type arguments), and lesson 2,
*The collections framework* (lists).

This lesson covers lambdas and method references. It does not cover streams
(lesson 4, *Streams*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **behaviour as a value** | passing "what to do" to a method, such as how to sort |
| **anonymous class** | a class with no name, declared on the spot to implement an interface |
| **ceremony** | code that is required but says nothing about the problem |
| **lambda** | an implementation of a one-method interface written as an expression: `(a, b) -> a + b` |
| **arrow** (`->`) | separates a lambda's parameters from its body |
| **expression body** / **block body** | a single expression, returned automatically / braces with a `return` |
| **type inference** | the compiler working out the lambda's parameter types from the interface |
| **functional interface** | an interface with exactly one abstract method |
| **`@FunctionalInterface`** | asks the compiler to check that rule |
| **capture** | a lambda using a local variable from the surrounding method |
| **effectively final** | assigned once and never reassigned; only such variables can be captured |
| **closure** | a function that can still change the variables around it. Java lambdas cannot do that with local variables |
| **supplier** | produces a value from nothing |
| **consumer** | uses a value and returns nothing |
| **function** | turns a value into another |
| **predicate** | answers yes or no about a value |
| **arity** | how many arguments a function takes |
| **unary** / **binary** operator | one argument / two arguments, result of the same type |
| **compose** | build one function out of two |
| **method reference** | `Class::method`: a lambda that only calls one existing method |
| **receiver** | the object a method is called on; in `String::toUpperCase` it becomes the argument |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Funcs.java && java Funcs` | builds and runs this lesson's file |

### Java interfaces and methods

| Name | What it does |
|---|---|
| `Runnable r = () -> ...;` | code to run, with no arguments and no result |
| `Comparator<String> c = (a, b) -> ...;` | how to order two strings |
| `Supplier<T>` / `get()` | nothing in, a `T` out |
| `Consumer<T>` / `accept(t)` | a `T` in, nothing out |
| `Function<T, R>` / `apply(t)` | a `T` in, an `R` out |
| `Predicate<T>` / `test(t)` | a `T` in, a `boolean` out |
| `BiFunction<T, U, R>` | two arguments |
| `UnaryOperator<T>`, `BinaryOperator<T>` | one / two `T`s in, a `T` out |
| `IntPredicate` | a predicate on a plain `int`, without boxing |
| `f.andThen(g)`, `f.compose(g)` | run `f` then `g`; run `g` then `f` |
| `p.and(q)`, `p.or(q)`, `p.negate()` | combine predicates |
| `String::toUpperCase` | `s -> s.toUpperCase()` |
| `System.out::println` | `x -> System.out.println(x)` |
| `Integer::parseInt` | `s -> Integer.parseInt(s)` |
| `ArrayList::new` | `() -> new ArrayList<>()` |
| `list.forEach(action)` | runs `action` on each element |
| `int[] counter = {0};` | a one-element array, so a lambda can change what is inside |
| `AtomicInteger` | a changeable integer object, another way to count inside a lambda |

### Errors

| Error | Means |
|---|---|
| `local variables referenced from a lambda expression must be final or effectively final` | a lambda tried to change, or use a changed, local variable |
| `Unexpected @FunctionalInterface annotation` | the interface has more than one abstract method |

---

Many methods need a piece of **behaviour** and not a value: how to sort, what
to do with each element, or which items to keep. Before Java 8, the only way to
pass behaviour was an object that implements an interface. To write one you
used an **anonymous class**, a class with no name, declared where you need it.
Sorting strings by length looked like this:

```java
Comparator<String> byLength = new Comparator<String>() {
    @Override
    public int compare(String a, String b) {
        return a.length() - b.length();
    }
};
```

Of these lines, only `a.length() - b.length()` says anything about the problem.
The rest is **ceremony**: code that Java requires but that adds no meaning. A
**lambda** keeps only the useful part:

```java
Runnable r = () -> System.out.println("hi");
Comparator<String> byLength = (a, b) -> a.length() - b.length();
```

These are fragments. A lambda is an implementation of an interface with one
abstract method, written as an expression. The parameters come before the
**arrow** `->`, and the body comes after it. The parameters go in brackets. You
may leave out the brackets for exactly one parameter, as in `x -> x + 1`.

A body can take two forms. An **expression body** is one expression, and its
value is returned automatically. A **block body** is in braces and needs its
own `return`, as in
`(a, b) -> { int d = a.length() - b.length(); return d; }`. You usually leave
out the parameter types, because the compiler knows them from the interface. A
`Comparator<String>` compares two `String`s, so `a` and `b` are `String`s. This
is **type inference**.

An interface with exactly one abstract method is a **functional interface**. A
lambda supplies one method body, so it can implement only a functional
interface. The annotation `@FunctionalInterface` asks the compiler to check
this rule. If such an interface has a second abstract method, you get
`Unexpected @FunctionalInterface annotation`. `Comparator` and `Runnable` are
functional interfaces. The next section lists the general ones.

A lambda is **not** a closure over values that change. A lambda can **capture**
a local variable (use one from the surrounding method) only if the variable is
**effectively final**. That means it is assigned once and never again, with or
without the word `final`. If you break this rule, the code does not compile:

```text
error: local variables referenced from a lambda expression must be final or effectively final
    Runnable r = () -> n++;
                       ^
```

The reason is that the lambda may run later, after the method has returned and
its local variables are gone. So the lambda gets a copy of the value. If either
side could change it, the two would silently differ. To change something,
capture a field or an array element. The array reference never changes; only
the content changes. The counter exercise in *Your turn* needs exactly this.

## The four shapes

Almost all of `java.util.function` is a variation on four ideas:

| Interface | Method | Takes | Returns |
|---|---|---|---|
| `Supplier<T>` | `get()` | nothing | T |
| `Consumer<T>` | `accept(t)` | T | nothing |
| `Function<T,R>` | `apply(t)` | T | R |
| `Predicate<T>` | `test(t)` | T | boolean |

Read each name as what it does:

- A **supplier** gives a value and takes nothing, like a factory or a counter.
- A **consumer** takes a value and returns nothing, like printing or saving.
- A **function** turns one value into another.
- A **predicate** answers yes or no about a value, like a filter.

There are also variants for more arguments and for primitives. **Arity** is the
number of arguments that a function takes. `BiFunction<T,U,R>` takes two, a `T`
and a `U`. `UnaryOperator<T>` is a `Function<T,T>`, so the result has the same
type as the argument. `BinaryOperator<T>` takes two `T`s and returns a `T`, as
`+` does. `IntPredicate` and similar interfaces take or return primitives
directly. They avoid **boxing** every `int` into an `Integer`.

These interfaces also have **default methods** that combine them. `Function`
can **compose**, which builds one function from two. `f.andThen(g)` runs `f`
first, then `g` on the result. `f.compose(g)` runs `g` first. `Predicate` has
`and`, `or` and `negate`, so `isEmpty.negate()` means "is not empty".

## Method references

Some lambdas only call one existing method. A **method reference**,
`Class::method`, says the same thing more briefly. There are four forms, and
the exam expects you to know all four. Each line shows the lambda that it
stands for:

```java
String::toUpperCase      // an instance method of the parameter     s -> s.toUpperCase()
System.out::println      // an instance method of a specific object x -> System.out.println(x)
Integer::parseInt        // a static method                        s -> Integer.parseInt(s)
ArrayList::new           // a constructor                          () -> new ArrayList<>()
```

`String::toUpperCase` needs care. The **receiver** (the object the method is
called on) becomes the argument of the lambda. So it is a
`Function<String,String>`, although `toUpperCase` takes no arguments. The left
side of `::` tells you which form it is. A class name with an instance method
means "the method of the parameter". An object, such as `System.out`, means
"the method of that object".

## Run

```java
import java.util.ArrayList;
import java.util.List;
import java.util.function.*;

public class Lambdas {
    public static void main(String[] args) {
        Function<Integer, Integer> plus1 = x -> x + 1, times2 = x -> x * 2;
        System.out.println(plus1.andThen(times2).apply(5) + " " + plus1.compose(times2).apply(5));

        Function<String, String> upper = String::toUpperCase;
        Function<String, Integer> parse = Integer::parseInt;
        Supplier<List<String>> make = ArrayList::new;
        List<String> list = make.get();
        list.add(upper.apply("hi"));
        list.forEach(System.out::println);
        System.out.println(parse.apply("41") + 1);

        Predicate<String> empty = String::isEmpty;
        System.out.println(empty.negate().test("") + " " + empty.or(s -> s.startsWith("a")).test("abc"));

        int[] counter = {0};              // a local int could not be changed here
        Runnable bump = () -> counter[0]++;
        bump.run();
        bump.run();
        System.out.println(counter[0]);
    }
}
```

```output
12 11
HI
42
false true
2
```

Here is how each output line comes about:

- `plus1.andThen(times2)` adds one, then doubles: `(5 + 1) * 2` is 12.
  `plus1.compose(times2)` doubles first: `5 * 2 + 1` is 11.
- `ArrayList::new`, used as a `Supplier`, made a new list.
  `String::toUpperCase`, used as a `Function`, turned `"hi"` into `"HI"`.
  `forEach(System.out::println)` printed each element.
- `"".isEmpty()` is true, so its negation is false. `"abc"` is not empty, but
  it starts with `a`, so the `or` is true.
- The lambda changed an element of the array, which is allowed. Changing a
  local variable is not allowed.

## Your turn

In `Funcs.java`:

- `@FunctionalInterface interface Transformer { String apply(String input); }`,
  declared inside `Funcs` (the tests use the name `Funcs.Transformer`).
- `public static String transform(String s, Transformer t)`, which returns the
  result of applying `t` to `s`. It must work with a lambda and with a method
  reference such as `String::toUpperCase`.
- `public static int applyTwice(UnaryOperator<Integer> f, int x)`, which
  applies `f` to `x`, then applies `f` again to that result. Doubling 2 twice
  gives 8.
- `public static List<String> describeAll(List<String> items, Function<String, String> f)`,
  which returns a new list with `f` applied to each item, in order. The input
  list must not change.
- `public static List<String> keep(List<String> items, Predicate<String> test)`,
  which returns a new list of the items for which `test` is true, in order.
- `public static Supplier<Integer> counter()`, which returns a counter. Each
  `get()` returns 1, then 2, then 3, and so on. Each call to `counter()` makes a
  new, independent counter that starts at 1 again.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- A lambda implements the one abstract method of a functional interface.
- A lambda captures only local variables that are effectively final.
- `Supplier` gives a value, `Consumer` takes one, `Function` changes one and
  `Predicate` tests one.
- Method references point to a static method, a method of one object, a method
  of the parameter, or a constructor.

Next: lesson 4, *Streams*, uses lambdas to process collections.
