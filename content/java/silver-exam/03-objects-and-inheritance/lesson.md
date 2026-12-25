---
title: "Paper 3: objects, inheritance and dispatch"
summary: How constructors call each other, what overriding really needs, and how the declared type differs from the object you made.
order: 3
files: [Paper3.java]
run: javac Paper3.java && java Paper3
hints:
  - "Keep one public class: `public class Paper3` plus package-private Animal, Dog and Cat in the same file."
  - "`Animal.speak()` returns \"...\", and Dog and Cat override it. `describe()` on Animal calls speak(), and the override runs. That is the method choice (dispatch) being tested."
  - "`Animal` has a no-argument constructor. It calls `Animal(String name)` with \"unnamed\", by using `this(\"unnamed\")`."
  - "`soundOf(Animal a)` takes the PARENT type and returns a.speak(). The caller passes a Dog, and the Dog version runs."
---

## Chapter 0: the words in this lesson

Here are the words, commands and names that this paper uses. Read them first,
or come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **constructor** | sets up a new object; constructors are **not inherited** |
| **`this(...)`** / **`super(...)`** | call another constructor of this class / of the parent; must be the first statement |
| **implicit `super()`** | a call that Java adds when a constructor calls neither `this(...)` nor `super(...)` |
| **overriding** | writing an inherited method again in a subclass, with the same name and parameters (the same signature) |
| **widen access** | an override may be more open (towards `public`), never less |
| **`@Override`** | asks the compiler to check that you really override |
| **overload** | the same method name with different parameters; a separate method |
| **covariant return** | an override may return a subtype of the original return type |
| **dynamic dispatch** | at run time, the actual type of the object chooses which method runs |
| **fields by declared type** | the type of the variable chooses the field, not the type of the object |
| **hiding** | a `static` method with the same signature in a subclass hides the parent's method and does not override it |
| **declared type** vs **runtime type** | the declared type decides what you may call; the runtime type decides which code runs |
| **package-private** | with no access modifier; one file can hold several such classes, but only one `public` class |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `javac Paper3.java && java Paper3` | builds and runs this paper's file |

### Java names

| Name | What it does |
|---|---|
| `class Dog extends Animal` | `Dog` is a subclass of `Animal` |
| `Animal(String name)`, `Animal()` | two constructors; the second can call the first with `this("unnamed")` |
| `Dog(String name) { super(name); }` | passes the name to the parent's constructor |
| `String speak()` | each subclass overrides it |
| `"<name> says <speak>"` | the parent builds this text with the child's `speak()` |
| `Animal a = new Dog("rex");` | a parent-type variable holding a child object |

---

The third paper is about objects: constructors, overriding, and which method
really runs.

## Worth re-reading

- **A constructor is not inherited.** A subclass has its own constructors. If you
  write none, Java adds one with no arguments. Each constructor starts with a
  call to `this(...)` or to a parent constructor. You write `super(...)`, or Java
  adds `super()` for you. If the parent has no no-argument constructor, you must
  call `super(...)` with arguments. Otherwise the code does not compile.
- **`this(...)` and `super(...)` must be first**, and a constructor may use only
  one of them.
- **Overriding needs the same signature.** Different parameters make an
  overload. That is a separate method, and it overrides nothing, with no warning.
  `@Override` turns this mistake into a compile error.
- **Access may widen, never narrow.** The return type may be covariant (a
  subtype of the original one).
- **The runtime type chooses the method, but not the field.** A field with the
  same name in a subclass does not override the parent's field. It only shadows
  (covers) it. The declared type of the variable decides which field you get.
- **`static` methods are hidden, not overridden.** Declaring one again in a
  subclass looks like overriding, but the *declared* type chooses the method.

## The one that decides most questions

```java
Animal a = new Dog();
a.speak();       // Dog's speak
```

The declared type `Animal` decides what you are **allowed to call**. The actual
object decides **which implementation runs**. Nearly every inheritance question
on the exam tests these two sentences.

The next program shows four of the rules. Use it as a practice question. Cover the output, write down each line that you expect, then compare.

```java
public class Hiding {
    static class Animal {
        String name = "animal";
        Animal() { System.out.println("Animal()"); }
        static String kind() { return "Animal.kind"; }
        String speak() { return "..."; }
    }

    static class Dog extends Animal {
        String name = "dog";
        Dog() { System.out.println("Dog()"); }          // super() runs first
        static String kind() { return "Dog.kind"; }     // hides, does not override
        @Override String speak() { return "Woof"; }
    }

    public static void main(String[] args) {
        Animal a = new Dog();
        System.out.println(a.speak() + " " + a.name + " " + a.kind());
    }
}
```

```output
Animal()
Dog()
Woof animal Animal.kind
```

Here is what happens. `new Dog()` runs the constructor of `Dog`. Its hidden
first line is `super()`, so `Animal()` prints before `Dog()`. Java builds the
parent part of an object first. Then, with `a` declared as `Animal`:

- `a.speak()` is an instance method (not `static`) that `Dog` overrides. So the
  type of the object decides: `Woof`.
- `a.name` is a field, so the declared type decides: the `name` in `Animal`.
- `a.kind()` is a static method. It belongs to a class, not to an object. So the
  compiler chooses it by the declared type: `Animal.kind`. Calling a static
  method through a variable, as here, is legal but misleading (the compiler can
  warn about it). In real code, write `Animal.kind()`.

## Your turn

In `Paper3.java`:

Put everything in one file: `public class Paper3`, plus the other three classes
with no access modifier.

- `class Animal`, with:
  - a `name` field and `Animal(String name)`;
  - a no-argument constructor that calls it with `"unnamed"`, so that
    `new Animal().getName()` is `"unnamed"`;
  - `getName()`;
  - `String speak()`, which returns `"..."`;
  - `String describe()`, which returns `"<name> says <speak>"`. Build it by
    calling `speak()`, so that `new Dog("rex").describe()` is `"rex says woof"`.
- `class Dog extends Animal` — its constructor takes a name and passes it to the
  parent with `super(name)`. Its `speak()` returns `"woof"`.
- `class Cat extends Animal` — the same, but `speak()` returns `"meow"`.
- `public class Paper3`, with `public static String soundOf(Animal a)`, which
  returns `a.speak()`.
