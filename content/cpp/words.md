Words the C++ lessons use again and again. Every lesson shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **compiler** | the program that turns C++ code into a program the computer can run |
| **header file** | a file of declarations that several source files share |
| **namespace** | a named group of names; the standard library's is `std` |
| **standard library** | the types and functions that come with C++, all in `std` |
| **class** | a design for a kind of object: its data and its functions |
| **object** | a value made from a class |
| **member function** | a function that belongs to a class |
| **data member** | a variable that belongs to an object |
| **constructor** | the function that runs when an object is made |
| **destructor** | the function that runs when an object is gone: `~Name()` |
| **RAII** | tying a resource to an object, so it is released when the object is gone |
| **scope** | the part of the code, between `{` and `}`, in which a name exists |
| **reference** | another name for an existing object: `int&` |
| **const reference** | a reference that may only read: `const T&` |
| **pointer** | a variable that holds the address of an object |
| **smart pointer** | a pointer that frees its object by itself, such as `std::unique_ptr` |
| **null pointer** | a pointer to nothing: `nullptr` |
| **ownership** | who must free an object |
| **by value** | the function gets a copy |
| **by reference** | the function works on the original |
| **move semantics** | handing over an object's contents instead of copying them |
| **rvalue** | a temporary value that is about to go away |
| **lvalue** | a value with a name or place you can use again |
| **copy constructor** | the constructor that makes a copy of an object |
| **move constructor** | the constructor that takes over another object's contents |
| **rule of five** | write one of the destructor, two copy and two move functions, and you should think about all five |
| **rule of zero** | let the members clean up after themselves and write none of the five |
| **stack** | memory for local variables; it is freed by itself |
| **heap** | memory asked for while the program runs, which someone must free |
| **memory leak** | memory that is never freed |
| **undefined behaviour** | code for which C++ promises nothing |
| **dangling reference**, **dangling pointer** | one that points to an object that is gone |
| **template** | code written once for many types |
| **template parameter** | the placeholder type in a template: `T` |
| **template argument deduction** | the compiler working out the `T` from the call |
| **specialization** | a separate version of a template for one type |
| **operator overloading** | giving an operator such as `+` a meaning for your own type |
| **inheritance** | building a class on another one |
| **base class** | the class another one is built on |
| **derived class** | a class built on another one |
| **virtual function** | a function whose version is chosen by the object's real type |
| **pure virtual function** | a virtual function without a body, which a derived class must write |
| **container** | an object that holds many values, such as `std::vector` |
| **iterator** | an object marking a position in a container |
| **lambda** | a small function written in place: `[](int x) { return x * 2; }` |
| **capture list** | the square brackets of a lambda: which outside variables it may use |
| **exception** | an error thrown in one place and caught in another |
| **compile time** | while the program is being built |
| **run time** | while the program is running |
| **linked list** | items that each point to the next one |
| **iterator invalidation** | a change to a container making its old iterators unusable |

| Name | What it means |
|---|---|
| `std` | the namespace of the standard library |
| `std::string` | text that manages its own memory |
| `std::vector` | a list that can grow; the usual container |
| `std::map` | a store that finds a value by its key and keeps the keys in order |
| `std::unordered_map` | a store that finds a value by its key, faster and without order |
| `std::unique_ptr` | a smart pointer with one owner |
| `std::shared_ptr` | a smart pointer with several owners; the last one frees the object |
| `std::optional` | a value that may be missing |
| `std::move` | marks an object as ready to be moved from |
| `std::sort` | puts a range in order |
| `std::cout` | the stream that writes to the screen |
| `nullptr` | a pointer to nothing |
| `new` | makes an object on the heap; you must free it |
| `delete` | frees an object made with `new` |
| `const` | must not be changed; after a member function, it does not change the object |
| `auto` | lets the compiler work out the type |
| `override` | asks the compiler to check that this really replaces a virtual function |
| `virtual` | lets a derived class replace the function |
| `explicit` | stops the compiler from using this constructor for silent conversions |
| `noexcept` | promises that the function throws nothing |
| `constexpr` | can be worked out while compiling |
| `typename` | in a template, says that a name is a type |
| `this` | a pointer to the current object |
| `begin()` | an iterator to the first element |
| `end()` | an iterator to the place after the last element |
