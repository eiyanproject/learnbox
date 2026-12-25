---
title: Inheritance, overriding and interfaces
summary: What a subclass may change, why the object's real type decides which method runs, and what an interface can contain now.
order: 6
files: [Shapes.java]
run: javac Shapes.java && java Shapes
hints:
  - "Put everything in Shapes.java. Only ONE class in a file may be public, so give Shape, Circle and Square no modifier. Keep `public class Shapes` as the public one."
  - "`abstract class Shape` declares `public abstract double area();` and a `describe()` with a body that calls it. That call is the polymorphism that the test checks."
  - "An overriding method cannot be MORE private than the method that it overrides. `@Override` makes the compiler check that you matched the signature."
  - "`Named` is an interface with a `String name()` method. Both shapes implement it, and a default method in the interface gives them `label()`."
---

## What you'll learn

A drawing program has many kinds of shape that share some behaviour and differ
in the rest. Inheritance and interfaces let you write the shared part once.

After this lesson you can:

- extend a class and write an abstract class;
- override a method correctly and tell an override from an overload;
- predict which method or field a variable of the parent type uses;
- write an interface with a default method, and test a type with `instanceof`.

Builds on: lesson 5, *Methods, overloading and objects* (constructors,
references and overloading).

This lesson covers inheritance and interfaces. It does not cover lambdas in
depth (Gold lesson 3, *Lambdas and functional interfaces*) or exceptions
(lesson 7, *Exceptions, finally and try-with-resources*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **inheritance** | a subclass gets the fields and methods of a parent class, and can add to them or replace them |
| **subclass** / **superclass** (parent) | the class that extends / the class that it extends |
| **"is a"** | the relationship that inheritance means: a `Circle` is a `Shape` |
| **"has a"** | keep another object in a field instead |
| **composition** | build a class from objects that it holds, instead of extending one |
| **abstract class** | cannot be made with `new`. It may declare methods without a body |
| **abstract method** | a method declared without a body. A concrete subclass must write it |
| **concrete class** | a class that you can make objects of: every method has a body |
| **instantiate** | create an object of a class with `new` |
| **single inheritance** | a class has exactly one parent, `Object` if you name none |
| **Javadoc** | Java's official documentation pages, at docs.oracle.com |
| **overriding** | a subclass writes its own version of an inherited method, with the same name and parameters |
| **subtype** | a class that is a kind of another class: `Circle` is a subtype of `Shape` |
| **covariant return** | an override may return a subtype of the original return type |
| **checked exception** | an exception that the compiler makes you handle or declare (Silver lesson 7) |
| **overload** (by accident) | same name, different parameters. It has no link to the parent's method |
| **polymorphism** | one variable type, many possible behaviours |
| **declared type** vs **actual type** | the type of the variable (what you may call) vs the class of the object (what runs) |
| **dynamic dispatch** | the JVM picks the method from the actual type of the object, at run time |
| **shadowing** a field | a subclass declares a field with the same name, so two fields exist |
| **interface** | a named set of methods that a class promises to have: an ability |
| **implements** | says that a class keeps the promise of an interface |
| **default method** | an interface method with a body. Every class that implements the interface gets it |
| **lambda** | a short way to write an object with one abstract method: `() -> s` (Gold lesson 3) |
| **instance state** | the fields that belong to each object. Interfaces cannot have them |
| **cast** | tell the compiler to treat an object as a narrower type |
| **pattern matching** | `instanceof Circle c`: test and cast in one step |
| **scope** | the part of the code where you can use a name |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Shapes.java && java Shapes` | builds and runs this lesson's file |

### Java keywords, classes and methods

| Name | What it does |
|---|---|
| `class Circle extends Shape` | makes `Circle` a subclass of `Shape` |
| `abstract class Shape`, `abstract double area();` | an abstract class and method |
| `@Override` | asks the compiler to check that this really overrides something |
| `interface Named { String name(); }` | declares an interface; `name()` is public and abstract |
| `default String label() { ... }` | a default method |
| `class Shape implements Named` | promises the interface's methods |
| `getClass().getSimpleName()` | the object's actual class name, such as `"Circle"` |
| `Math.PI * r * r` | a circle's area |
| `s instanceof Circle c` | `true` if `s` is a `Circle`, and then `c` is it, typed as `Circle` |
| `(Circle) s` | a cast |
| `Shape[]` | an array that can hold any kind of shape |

### Errors

| Error | Means |
|---|---|
| `Shape is abstract; cannot be instantiated` | `new` on an abstract class |
| `attempting to assign weaker access privileges; was public` | an implementation or override narrowed access |
| `ClassCastException` | a cast to a class the object is not an instance of |
| `method does not override or implement a method from a supertype` | `@Override` on something that overrides nothing |

---

A drawing program has circles, squares and triangles. They share behaviour:
every shape has an area and can describe itself. But each one calculates its
area differently. **Inheritance** lets the shared parts live in one parent
class, while each subclass writes its own version of the parts that differ.

Code can then work with "any shape" without knowing which shape it has, and the
right calculation still runs. This lesson covers the rules for this. It also
covers **interfaces**, Java's way to describe an ability that unrelated classes
can share.

## Extending a class

`class Circle extends Shape` makes `Circle` a **subclass** of `Shape`. It
inherits the fields and methods of `Shape`, and it can add its own or replace
inherited ones.

```java
abstract class Shape {
    abstract double area();

    String describe() {
        return getClass().getSimpleName() + " of area " + area();
    }
}

class Circle extends Shape {
    @Override
    double area() { return Math.PI * r * r; }
}
```

This is only a sketch: the radius field and constructor of `Circle` are left
out.

You cannot **instantiate** an **abstract** class (create an object of it with
`new`), and it may declare methods with no body. It exists so that other classes
extend it. It may still hold state and concrete methods. This is the most
important difference from an interface.

`new Shape()` is a compile error (`Shape is abstract; cannot be instantiated`).
This is correct: a shape that is no particular shape has no area. A concrete
subclass must give a body to every abstract method that it inherits. If not, it
must be declared `abstract` too.

`getClass().getSimpleName()` gives the name of the actual class of the object,
such as `"Circle"`. So one `describe()` method in the parent gives the right
name for every subclass.

### When not to inherit

Inheritance means "is a": a `Circle` *is a* `Shape`, so you can use it wherever a
`Shape` is expected. A common mistake is to extend a class only to reuse its
code. For example, an `Order` needs a customer's name and address, so someone
writes `class Order extends Customer`. It compiles, and `order.getAddress()`
works. But now an order *is a* customer, and this causes three problems:

- you can pass it to any method that expects a `Customer`;
- it has every customer method, including `setAddress`;
- two orders from one customer are two separate customers, and their addresses
  can become different.

The correct relationship is "an order *has a* customer":

```java
class Order {
    private final Customer customer;    // has a, not is a
    private final String product;
    ...
}
```

This is a sketch. To keep an object in a field, and not extend its class, is
called **composition**. Before you write `extends`, ask "is X really a kind of
Y?". If the answer is "X *has* a Y", use a field.

You can see where a class sits in the hierarchy in its official documentation,
the **Javadoc**. The page for `String` shows `java.lang.Object` first, then
`java.lang.String` under it, and lists every interface that `String` implements.
The pages are at docs.oracle.com, and it is good to start reading them now.

Java has **single inheritance**: one `extends` and any number of `implements`. A
class has exactly one parent (`Object`, if you name none). So it is always clear
which version of a method runs.

## Overriding rules

**Overriding** means that a subclass writes its own version of a method that it
inherited. An override must have the same name and parameters, and it must
follow three rules:

- the return type must be the same or a **subtype**, called a **covariant
  return**. If the parent method returns `Shape`, the child method may return
  `Circle`.
- access may become wider but never narrower. `protected` can become `public`,
  not `private`.
- it may not throw wider *checked* exceptions than the original (lesson 7
  explains checked exceptions).

All three rules come from one idea. Code written for the parent must still work
when it gets a child. If the parent has a public method, the child cannot make
it private. If the parent promises a `Shape`, a `Circle` is fine, because a
circle is a shape.

`@Override` is optional, but always write it. It turns "I thought I was
overriding" into a compile error. A method with different parameters is an
**overload**. It has no link to the parent method, and the exam often uses this
to trick you.

## Polymorphism

```java
Shape s = new Circle(2);
s.area();          // Circle's area - decided at RUNTIME by the object's type
```

A variable of a parent type can hold any subclass object, because a circle *is
a* shape. The result is **polymorphism** ("many forms"): one variable type,
many possible behaviours.

The declared type of the variable decides what you may *call*. The actual type
of the object decides what *runs*. The compiler checks the first one, because it
knows only the declared type. The JVM decides the second one while the program
runs, because it knows the real object. This is **dynamic dispatch**. For this
reason, `describe()` in the parent can call `area()` and get the child's
version.

Fields do not work this way. Java finds a field from the declared type, at
compile time. If a subclass declares a field with the same name, it
**shadows** the parent's field. You then have two fields and a confusing bug:
the variable's type decides which one you see. The last program in this lesson
shows it.

## Interfaces

An **interface** is a named set of methods that a class promises to have. It is
an ability, such as "can be named" or "can be compared", and not a kind of
thing. A class makes the promise with `implements`, and many unrelated classes
can make it. Code can then accept "anything `Named`" and does not care what else
the object is.

```java
interface Named {
    String name();                                   // abstract, public

    default String label() { return "<" + name() + ">"; }
    static Named of(String s) { return () -> s; }
}
```

An interface method without a body is automatically `public` and `abstract`. So
the version in the class must be `public` too, because a class may not narrow
access. If you write `String name() { ... }` in the class with no modifier, the
compiler reports `name() in Wk cannot implement name() in N` and then
`attempting to assign weaker access privileges; was public`.

`() -> s` in the `of` method is a **lambda**. It is a short way to write an
object that implements an interface with one abstract method (the Gold section
covers lambdas). Here it is a `Named` whose `name()` returns `s`.

Since Java 8, an interface may have `default` methods (classes inherit them and
may override them) and `static` methods. Since Java 9, it may also have
`private` helper methods. It still cannot have instance state: its only fields
are `public static final` constants. A `default` method is useful, because it
gives every class that implements the interface working behaviour for free. It
uses the abstract methods, so `label()` works on anything that has `name()`.

A class that implements two interfaces with the same default method must
override it. So Java allows multiple inheritance of *behaviour*, without the
confusion of multiple inheritance of *state*.

## instanceof

```java
if (s instanceof Circle c) {    // pattern matching, Java 16+
    ...c.radius()...
}
```

`instanceof` asks "is this object an instance of that class, or of a subclass of
it?". The old way to use a `Shape` as a `Circle` was to test and then **cast**. A cast
tells the compiler to treat it as the narrower type. The pattern form does
both:

```java
// before Java 16: test, then cast, repeating the type
if (s instanceof Circle) {
    Circle c = (Circle) s;
    ...c.radius()...
}
```

The pattern form tests and casts in one step. `c` is in **scope** (usable) only
where the test was true. So you do not need the extra cast, and you cannot get
it wrong. A `ClassCastException` is the run-time error when you cast an object to
a class that it is not an instance of.

## The rules in one program

```java
public class Dispatch {
    static class Parent {
        String name = "parent-field";
        String who() { return "parent"; }
        String greet(Object o) { return "parent greet"; }
    }

    static class Child extends Parent {
        String name = "child-field";
        @Override String who() { return "child"; }
        String greet(String s) { return "child greet"; }   // an overload, not an override
    }

    interface Named {
        String name();
        default String label() { return "<" + name() + ">"; }
    }

    public static void main(String[] args) {
        Parent p = new Child();
        System.out.println(p.who());        // methods: the object's type
        System.out.println(p.name);         // fields: the variable's type
        System.out.println(p.greet("hi"));  // Parent has only greet(Object)

        Named n = () -> "ana";
        System.out.println(n.label());

        Object o = p;
        if (o instanceof Child c) System.out.println("a Child, field " + c.name);
    }
}
```

```output
child
parent-field
parent greet
<ana>
a Child, field child-field
```

Here is what happens, with `p` declared as `Parent` but holding a `Child`:

- `p.who()` runs the override in `Child`. Methods follow the object.
- `p.name` reads the field in `Parent`. Fields follow the type of the variable.
- `p.greet("hi")` runs `greet(Object)` in `Parent`. The compiler chose the
  method from `Parent`, the declared type, and `Parent` has no `greet(String)`.
- `greet(String)` in `Child` has different parameters, so it is an overload, not
  an override. Dynamic dispatch never looks at it. With `@Override` on it, the
  compiler would have said so.
- `n.label()` runs the default method, which calls `name()` of the lambda.
- Through `c`, typed as `Child`, the program reads the field in `Child`.

## Your turn

In `Shapes.java`, put everything in one file. Only `Shapes` is public, and the
others have no access modifier. Write:

- `interface Named` with `String name()` and a `default String label()` that
  returns `"<"` + `name()` + `">"`, such as `"<circle>"`;
- `abstract class Shape implements Named` with `abstract double area()` and
  `String describe()`. `describe()` returns `"<name> area=<area>"`, such as
  `"square area=9.0"`;
- `class Circle extends Shape implements Named`: the constructor takes the
  radius, `name()` returns `"circle"`, and the area is `Math.PI * r * r`;
- `class Square extends Shape implements Named`: the constructor takes the side,
  `name()` returns `"square"`, and the area is side times side;
- `public class Shapes` with a `main`.

`describe()` can call `name()` because `Shape` implements `Named`. An abstract
class does not need to write `name()` itself, but each subclass does. `name()`
comes from an interface, so declare it `public` in each subclass. The tests also
check that `Shape` is abstract and that a `Shape[]` can hold both kinds.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- A subclass inherits from one parent. An abstract class cannot be created and
  may have methods without a body.
- An override has the same parameters and may not narrow access. `@Override`
  catches an accidental overload.
- Methods follow the object's type, and fields follow the variable's type.
- An interface is a promise with optional default methods, and
  `instanceof Circle c` tests and casts in one step.

Next: lesson 7, *Exceptions, finally and try-with-resources*, handles failures.
