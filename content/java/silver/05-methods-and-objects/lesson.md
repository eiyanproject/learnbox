---
title: Methods, overloading and objects
summary: How Java picks an overload, static against instance members, constructor chaining, and why Java always passes by value.
order: 5
files: [Account.java]
run: javac Account.java && java Account
hints:
  - "You need two constructors. `Account(String owner)` starts with a zero balance, so call `this(owner, 0)` and do not repeat the assignments."
  - "`this(...)` must be the FIRST statement in a constructor. Use it in only one of your two constructors."
  - "`deposit` should reject an amount that is zero or less with IllegalArgumentException. `withdraw` should also reject more than the balance."
  - "`transferTo` moves money between two accounts: withdraw here, then deposit there. If either one refuses, let the exception pass to the caller."
---

## What you'll learn

Real programs are made of objects. You need to know which method Java runs, and what belongs to the class or to one
object. You also need to know what happens when you pass an object to a method.

After this lesson you can:

- predict which overloaded method a call runs;
- tell `static` members from instance members;
- write constructors and chain them with `this(...)`;
- explain why a method can change an object but cannot replace the caller's
  variable.

Builds on: lesson 1, *Primitives, casting and operator traps* (widening), and
lesson 4, *Arrays, multidimensional arrays and varargs*.

This lesson covers methods, constructors and passing values. It does not cover
inheritance (lesson 6, *Inheritance, overriding and interfaces*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **object** | a value that holds data (fields) together with the code that works on it (methods) |
| **class** | the design that objects are made from |
| **field** | a variable that belongs to a class or to each object |
| **method** | a named block of code that belongs to a class |
| **parameter list** | the types of the parameters of a method, in order |
| **overloading** | several methods with one name and different parameter lists |
| **signature** | the name of a method and its parameter types. The return type is not part of it |
| **overload resolution** | how the compiler picks: exact match, then widening, then boxing, then varargs |
| **boxing** / **unboxing** | wrap a primitive in its object type (`int` to `Integer`) / take it out again |
| **wrapper class** | the object type of a primitive: `Integer`, `Double`, `Boolean` and so on |
| **static member** | belongs to the class: one shared copy, used as `Account.count` |
| **instance member** | belongs to each object: every account has its own `balance` |
| **`this`** | the object that the current method was called on |
| **static context** | inside a static method, where there is no `this` |
| **constructor** | code that runs on `new` to set up the fields. It has the name of the class and no return type |
| **default constructor** | the constructor without arguments that Java gives you only if you write none |
| **constructor chaining** | one constructor calls another with `this(...)`, as its first statement |
| **`super(...)`** | calls the constructor of the parent class |
| **class hierarchy** | a class, its parent, the parent of the parent, up to `Object` |
| **reference** | a link to an object. An object variable holds the link, not the object |
| **pass by value** | a method gets a copy of each argument. For objects, it is a copy of the reference |
| **mutate** vs **repoint** | change the shared object, or make the local copy refer to another object |
| **nested class** | a class declared inside another class. `static` means it needs no outer object |
| **propagate** | an exception passes on to the caller because nothing caught it |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Account.java && java Account` | builds and runs this lesson's file |

### Java keywords, classes and methods

| Name | What it does |
|---|---|
| `int add(int a, int b)` / `double add(double a, double b)` | two overloads of one name |
| `static int count;` | one field shared by the whole class |
| `private double balance;` | one field per object |
| `private final String owner;` | set once in the constructor, never reassigned |
| `public Account(String owner, double balance)` | a constructor |
| `this(owner, 0);` | runs the other constructor, here with a balance of 0 |
| `new Account("ada")` | creates an object and gives back a reference to it |
| `Integer.valueOf(5)` | boxes 5 into an `Integer` |
| `acc.owner` | a field of the object `acc` refers to |
| `throw new IllegalArgumentException("amount must be positive");` | rejects a bad value |

### Errors

| Error | Means |
|---|---|
| `non-static variable count cannot be referenced from a static context` | a static method (such as `main`) used an instance field |
| `constructor St in class St cannot be applied to given types` | no constructor matches those arguments, often because the free one disappeared |
| `IllegalArgumentException` | thrown on purpose for an amount that is not allowed |

---

An object holds data (its **fields**) together with the code that works on it
(its **methods**). A class is the design that objects are made from. This lesson
shows how Java picks a method when several share a name. It shows what belongs
to the class and what belongs to each object. It also shows how constructors set
up objects, and what happens when you pass an object to a method. Many people
believe a wrong idea about that last point.

## Overloading

Several methods can share a name if their **parameter lists** differ. This is
called **overloading**. It lets one name cover one kind of job on different
kinds of input. `System.out.println` does this for numbers, strings and more:

```java
int add(int a, int b)
double add(double a, double b)
int add(int... values)
```

These are only method headers. The compiler picks a method from the types of
the arguments, at compile time. So `add(1, 2)` and `add(1.5, 2.5)` call
different methods. The name and the parameter types form the method's
**signature**. Each signature must be unique in a class. Two rules matter:

- **The return type is not part of the signature.** Two methods that differ only
  in their return type do not compile.
- **Java prefers the most specific match.** It tries, in order: exact match,
  widening, boxing, and then varargs. So `add(1, 2)` picks the `int` version.
  Varargs comes last, so a new varargs overload rarely breaks existing calls.

**Boxing** means that Java wraps a primitive in its object type. An `int`
becomes an `Integer`, and a `double` becomes a `Double`. Each primitive has such
a **wrapper class**. Collections hold only objects, so wrappers let you put
primitives into them. The opposite step is **unboxing**. The order in the rules
means that for an `int`, Java prefers widening to `long` over boxing to
`Integer`. The last program in this lesson shows this.

## static and instance members

A `static` member belongs to the class. An **instance member** belongs to one
object.

```java
static int count;         // one, shared
private double balance;   // one per account
```

These are two field declarations. Every `Account` object gets its own
`balance`. There is only one `count`, stored on the class, no matter how many
accounts exist. You reach a static field through the class name,
`Account.count`. You call a static method the same way, `Math.max(1, 2)`,
without creating an object.

A static method cannot use `this` and cannot use instance fields, because there
is no object. `this` means "the object that this method was called on", and a
static method was not called on one. The error "non-static variable cannot be
referenced from a static context" says exactly this. You get it when `main`
tries to use a field:

```text
St.java:4: error: non-static variable count cannot be referenced from a static context
    count++;
    ^
```

To fix it, make the field static, or create an object (`new St()`) and use the
field through it.

## Constructors

A **constructor** is the code that runs when you create an object with `new`.
It gives the fields their starting values. It has the name of the class and no
return type, not even `void`. A "constructor" with `void` is really an ordinary
method with the same name, and it never runs on `new`.

If you write no constructor, Java gives you a default constructor without
arguments. It does this **only if you write no constructor at all**. When you
add any constructor, the free one disappears. Then `new Thing()` fails, and the
error can look like a bug in Java:

```text
error: constructor St in class St cannot be applied to given types;
    new St();
    ^
  required: int
  found:    no arguments
```

The class now has only `St(int x)`, so a call without arguments has no match.
If you still want one, write the constructor without arguments yourself.

A class can have several constructors, overloaded like methods. Use `this(...)`
to chain them and keep the logic in one place:

```java
public Account(String owner) {
    this(owner, 0);          // must be the first statement
}
```

`this(owner, 0)` runs the constructor with two arguments, with a balance of 0.
So you write the assignments and checks once, not in every constructor.

`this(...)` calls another constructor of the same class. `super(...)` calls a
constructor of the parent. A constructor can use one of them, as its first
statement, but never both. If it uses neither, Java adds a call to `super()`
for you. So Java builds every object from the top of its class hierarchy down.

## Java always passes by value

First, see what a variable of an object type really holds. Look at the three
parts of this statement:

```java
Account acc = new Account("ada");
```

- `Account acc` declares a variable called `acc` that can refer to an
  `Account`. At this point it refers to nothing.
- `new Account("ada")` creates a new object and runs the constructor with
  `"ada"`. It gives a **reference** to the object, a link to it.
- `=` copies that reference into `acc`.

So `acc` does not contain the account. It contains a link to it. A primitive
variable is different: it contains the value itself, and assignment copies the
value:

```java
public class Copies {
    public static void main(String[] args) {
        int first = 10;
        int second = first;           // copies the number 10
        second = 5;                   // changes only second
        System.out.println(first + " " + second);

        StringBuilder a = new StringBuilder("hi");
        StringBuilder b = a;          // copies the reference: one object, two names
        b.append("!");                // changes the one object
        System.out.println(a + " " + b);
    }
}
```

```output
10 5
hi! hi!
```

When the program changed `second`, `first` stayed the same, because each
variable holds its own number. When it appended through `b`, `a` saw the change
too, because both hold the same reference. Remember this picture.

**Pass by value** means that a method gets a *copy* of each argument. So a new
value given to a parameter cannot change the caller's variable. Java passes
everything by value. For a primitive, Java copies the number. For an object, the
variable holds only a reference, so Java copies the **reference**. The method
gets a second reference to the same object:

```java
void rename(Account a) { a.setOwner("x"); }   // caller sees the change
void replace(Account a) { a = new Account(); } // caller sees nothing
```

The first method changes the object that both references point at. The second
one points its local copy at a new object, and the caller's reference stays the
same. Think of two labels tied to one box. Through either label you can change
what is in the box. If you move your label to another box, the other label does
not move. Some people say "Java is pass by reference", but that is wrong. The
exam tests this difference directly.

## The rules in one program

```java
public class Methods {
    static String pick(long x) { return "long (widening)"; }
    static String pick(Integer x) { return "Integer (boxing)"; }
    static String pick(int... x) { return "varargs"; }

    static class Account { String owner = "ana"; }
    static void rename(Account a) { a.owner = "x"; }
    static void replace(Account a) { a = new Account(); a.owner = "y"; }

    public static void main(String[] args) {
        System.out.println(pick(5));                   // widening beats boxing
        System.out.println(pick(Integer.valueOf(5)));  // an exact match
        System.out.println(pick());                    // only varargs fits

        Account acc = new Account();
        rename(acc);
        System.out.println(acc.owner);
        replace(acc);
        System.out.println(acc.owner);                 // unchanged by replace
    }
}
```

```output
long (widening)
Integer (boxing)
varargs
x
x
```

Here is what each call shows:

1. `pick(5)` passes an `int`. No `pick(int)` exists, so Java tries widening
   first. It finds `pick(long)` before it considers boxing to `Integer`.
2. `pick(Integer.valueOf(5))` passes an `Integer`, an exact match.
3. `pick()` has no arguments, and only varargs accepts none.
4. `rename` changed the shared object, so `acc.owner` is `x`.
5. `replace` changed only its own copy of the reference, so `acc.owner` is
   still `x`.

`static class Account` is a class declared inside another class, a **nested
class**. Here `static` means that it does not need an object of `Methods` to
exist. The nesting keeps the example in one file.

## Your turn

In `Account.java`, write:

- the fields `private final String owner` and `private double balance`;
- the constructors `Account(String owner, double balance)` and
  `Account(String owner)`, where the second one chains to the first with a
  balance of 0;
- the methods `getOwner()` and `getBalance()`;
- `deposit(double)`, which adds to the balance. It throws
  `IllegalArgumentException` if the amount is zero or less.
- `withdraw(double)`, which subtracts from the balance. It throws
  `IllegalArgumentException` if the amount is zero or less, or more than the
  balance. A rejected withdrawal leaves the balance the same, so check before
  you subtract.
- `transferTo(Account other, double amount)`, which moves the amount from this
  account to `other`. If the withdrawal is refused, the exception passes to the
  caller and *neither* account changes. To get this, withdraw first and deposit
  second.

To reject a value, write
`throw new IllegalArgumentException("amount must be positive");`. Lesson 7,
*Exceptions, finally and try-with-resources*, covers exceptions.

Press **Run** to see what your `main` prints, then **Check**. You pass when
every test passes.

## Key points

- Java picks an overload by exact match, then widening, boxing and varargs.
- `static` members belong to the class, and a static method has no `this`.
- A constructor has no return type, and `this(...)` must be its first
  statement.
- Java passes a copy of each value, so a method can change a shared object but
  cannot replace the caller's variable.

Next: lesson 6, *Inheritance, overriding and interfaces*, builds classes on
other classes.
