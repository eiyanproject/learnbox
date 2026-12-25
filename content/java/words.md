Words the Java lessons use again and again. Every lesson shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **compiler** | the program that translates your code before it runs: `javac` |
| **compile** | translate source code into bytecode, and report the mistakes found on the way |
| **bytecode** | the compact form in a `.class` file, which the JVM runs |
| **JVM** | Java Virtual Machine: the program that runs bytecode |
| **JDK** | Java Development Kit: the compiler, the JVM and the standard library together |
| **classpath** | the list of folders and jar files in which Java looks for classes |
| **class** | the design that objects are made from |
| **object** | a value that holds data together with the methods that work on it |
| **instance** | one object made from a class |
| **method** | a function that belongs to a class |
| **field** | a variable that belongs to an object or a class |
| **constructor** | the special method that sets up a new object |
| **parameter** | a variable in a method's brackets that receives a value |
| **argument** | a value you hand to a method in a call |
| **caller** | the code that called the method |
| **return type** | the type of the value a method hands back, or `void` for none |
| **signature** | a method's name with the types of its parameters |
| **local variable** | a variable declared inside a method; it must be given a value before use |
| **reference** | a link to an object; variables hold the link, not the object itself |
| **reference type** | a type whose variables hold a link to an object, such as `String` |
| **primitive** | one of the eight basic types, such as `int`, that hold the value itself |
| **literal** | a value written directly in the code, such as `42` or `"hi"` |
| **expression** | code that produces a value |
| **statement** | one instruction, usually ending in `;` |
| **ternary operator** | a choice in one expression: `x > 0 ? "yes" : "no"` |
| **array** | a row of values of one type, with a fixed length |
| **index** | the position number of an element, counted from 0 |
| **interface** | a list of methods a class promises to have |
| **functional interface** | an interface with one abstract method, which a lambda can stand for |
| **abstract class** | a class you cannot make objects of; other classes extend it |
| **abstract method** | a method without a body, which a subclass must write |
| **inheritance** | building a class on another one, so that it gets the other's fields and methods |
| **subclass** | a class that extends another one |
| **superclass** | the class that another one extends |
| **polymorphism** | one call running different code, depending on the object it is made on |
| **encapsulation** | keeping fields private and letting others use only methods |
| **override** | write an inherited method again in the subclass |
| **overload** | give several methods the same name but different parameters |
| **access modifier** | `public`, `protected`, `private` or none: who may use something |
| **package** | a named group of classes, such as `java.util` |
| **record** | a short class that only holds values: `record Point(int x, int y) {}` |
| **enum** | a type with a fixed list of named values |
| **sealed** | allows only the listed classes to extend it |
| **immutable** | cannot change after it is made |
| **mutable** | can be changed in place |
| **generics** | types with a placeholder, such as `List<String>` |
| **type parameter** | the placeholder in a generic type: the `T` in `List<T>` |
| **wildcard** | the `?` in `List<?>`: one specific type that the code does not know |
| **type erasure** | the compiler removing generic types, so they are gone when the program runs |
| **boxing**, **autoboxing** | wrapping an `int` in an `Integer` object |
| **unboxing** | taking the `int` out of an `Integer` object |
| **cast** | treating a value as another type: `(int) x` |
| **widening** | converting to a type with a bigger range; it happens by itself |
| **integer division** | dividing whole numbers drops the fraction: `9 / 5` is `1` |
| **overflow** | a result too big for its type, which wraps round to a wrong number |
| **string pool** | a shared store of text literals, so equal literals are one object |
| **exception** | an object describing a problem, thrown where the problem happens |
| **checked exception** | an exception the compiler makes you catch or declare with `throws` |
| **unchecked exception** | an exception you need not declare: a `RuntimeException` or an `Error` |
| **stack trace** | the report of the method calls that led to an exception |
| **try-with-resources** | a `try` that closes files and connections for you |
| **lambda** | a short function written in place: `s -> s.length()` |
| **method reference** | a method named instead of called: `String::length` |
| **terminal operation** | the last step of a stream, which makes it run and gives the result |
| **intermediate operation** | a step of a stream that gives another stream and waits |
| **collector** | tells a stream how to gather its results, for example into a list |
| **lazy** | doing nothing until a result is asked for |
| **side effect** | anything code does besides producing its value, such as printing |
| **hash code** | a number made from an object, used to find it quickly in a `HashMap` |
| **thread** | one line of work inside a program; several can run side by side |
| **race condition** | a bug that depends on which of two threads gets there first |
| **deadlock** | two threads each waiting for the other, for ever |
| **thread pool** | a group of waiting threads that take jobs from a queue |
| **garbage collector** | the part of the JVM that frees objects nothing uses any more |
| **compile-time error** | the compiler refused the code; nothing ran |
| **compile time**, **compile-time** | while the code is being compiled |
| **run time**, **run-time** | while the program is running |
| **standard library** | the classes that come with Java |
| **unit test** | a small test of one method or class |
| **JUnit** | the usual library for writing tests in Java |
| **parse** | turn text into a value, such as a number |

| Name | What it means |
|---|---|
| `null` | no object; calling a method on it throws an exception |
| `new` | makes an object |
| `this` | the object the method was called on |
| `super` | the parent class's version |
| `static` | belongs to the class itself, not to one object |
| `final` | cannot be given a new value, overridden or extended |
| `void` | the method hands back nothing |
| `public` | usable from everywhere |
| `private` | usable only inside this class |
| `protected` | usable in this package and in subclasses |
| `extends` | builds this class on another one |
| `implements` | promises to have an interface's methods |
| `throws` | lists the exceptions a method may pass on |
| `throw` | reports a problem now |
| `try` | runs code that may throw an exception |
| `catch` | handles an exception from the `try` |
| `finally` | runs at the end, with or without an exception |
| `var` | lets the compiler work out the type |
| `int` | a whole number of 32 bits |
| `long` | a whole number of 64 bits |
| `double` | a number with a decimal point |
| `boolean` | `true` or `false` |
| `char` | one character |
| `String` | the type of text |
| `Integer` | an object holding an `int` |
| `StringBuilder` | text you can change, for building a string piece by piece |
| `List` | values in order; the same one may appear twice |
| `ArrayList` | the usual `List`, which can grow |
| `Set` | a collection in which each value appears once |
| `Map` | a store that finds a value by its key |
| `HashMap` | the usual `Map`; it keeps no order |
| `Optional` | a box that holds one value or nothing, instead of `null` |
| `Runnable` | code to run, with one method, `run()` |
| `Comparable` | the interface of objects that have a natural order |
| `Comparator` | an object that says which of two values comes first |
| `==` | for objects, asks whether both are the same object |
| `equals`, `equals()` | asks whether two objects have the same content |
| `hashCode`, `hashCode()` | gives the number that hash collections use to find an object |
| `toString()` | gives an object's text |
| `instanceof` | asks whether an object is of a type |
| `@Override` | asks the compiler to check that this really replaces an inherited method |
| `->` | separates a lambda's inputs from its code |
