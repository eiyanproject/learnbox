Words the C# lessons use again and again. Every lesson shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **.NET** | the platform that runs C# programs and brings the standard library |
| **compiler** | the program that translates your code before it runs, and reports mistakes |
| **class** | a design for a kind of object: its data and its methods |
| **object** | a value made from a class |
| **instance** | one object made from a class |
| **method** | a function that belongs to a class |
| **property** | looks like a field from outside, but runs code when read or set |
| **field** | a variable stored in an object; in a line of text, one of its parts |
| **constructor** | the method that runs when an object is made |
| **parameter** | a named input of a method |
| **argument** | a value you hand to a method in a call |
| **caller** | the code that called the method |
| **interface** | a list of members a class promises to have |
| **inheritance** | building a class on another one |
| **base class** | the class another one is built on |
| **derived class** | a class built on another one |
| **abstract class** | a class you cannot make objects of; others build on it |
| **reference type** | a type whose variables hold a link to an object, such as a class |
| **value type** | a type whose variables hold the value itself and are copied, such as `int` or a struct |
| **nullable reference type** | a type with `?` that says "this may be null" |
| **boxing** | wrapping a value type in an object on the heap |
| **stack** | short-lived memory for a method's own variables |
| **heap** | memory for objects, cleaned up by the garbage collector |
| **garbage collector** | frees objects that nothing uses any more |
| **record** | a type for data; two records with equal values are equal |
| **struct** | a small value type that is copied when passed on |
| **immutable** | cannot change after it is made |
| **generics** | types with a placeholder, such as `List<T>` |
| **type parameter** | the placeholder in a generic type: the `T` in `List<T>` |
| **delegate** | a type for a method you can store and hand over |
| **lambda** | a short function written in place: `x => x * 2` |
| **event** | a notice an object sends to every method that signed up for it |
| **LINQ** | Language Integrated Query: methods such as `Where` and `Select` for working with collections |
| **extension method** | a method added to a type from outside, called as if it belonged to it |
| **deferred execution** | the query runs only when you read its results |
| **lazy** | doing nothing until a result is asked for |
| **iterator** | a method that hands out items one at a time with `yield return` |
| **pattern matching** | comparing a value with several shapes and taking parts out of it |
| **switch expression** | a choice between patterns that gives a value |
| **exception** | an object describing a problem, thrown where the problem happens |
| **stack trace** | the report of the calls that led to an exception |
| **thread** | one line of work inside a program; several can run side by side |
| **deadlock** | two jobs each waiting for the other, for ever |
| **asynchronous** | not making the thread wait while something slow happens |
| **compile time** | while the code is being compiled |
| **run time** | while the program is running |

| Name | What it means |
|---|---|
| `null` | no object |
| `var` | lets the compiler work out the type |
| `string` | the type of text |
| `string?` | text that may be missing |
| `int` | a whole number of 32 bits |
| `double` | a number with a decimal point |
| `decimal` | an exact decimal number, used for money |
| `bool` | `true` or `false` |
| `static` | belongs to the class itself, not to one object |
| `readonly` | can be set only while the object is being made |
| `sealed` | cannot be built on |
| `virtual` | lets a derived class replace the method |
| `override` | replaces a virtual method |
| `async` | marks a method that can wait without blocking |
| `await` | waits for a task without holding up the thread |
| `Task` | a job that will finish later |
| `Task<T>` | a job that will finish later and give a `T` |
| `using` | releases something at the end, even after an error |
| `IDisposable` | the interface of things that must be released |
| `IEnumerable<T>` | anything you can loop over |
| `List<T>` | a list that can grow |
| `Dictionary<TKey, TValue>` | a store that finds a value by its key |
| `yield return` | hands out one item and pauses |
| `?.` | goes on only if the value is not null |
| `??` | uses the right side when the left side is null |
| `=>` | separates a lambda's inputs from its code |
