Words the C lessons use again and again. Every lesson shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **compiler** | the program that turns C code into a program the computer can run: `gcc` |
| **compile** | turn C code into machine code |
| **linker** | joins the compiled files and libraries into one program |
| **preprocessor** | handles the lines starting with `#` before the compiler runs |
| **object file** | one compiled `.c` file, not yet a whole program |
| **header file** | a `.h` file of declarations that several `.c` files share |
| **source file** | a `.c` file with your code |
| **warning** | the compiler pointing out a likely mistake that it still accepts |
| **standard library** | the functions that come with C, such as `printf` |
| **function** | a named piece of code that does a job when you call it |
| **parameter** | a named input of a function |
| **argument** | a value you hand to a function in a call |
| **caller** | the code that called the function |
| **by value** | the function gets a copy, so changing it does not change the original |
| **declaration** | says that something exists and what type it has |
| **definition** | the function's body, or the place where a variable gets its memory |
| **scope** | the part of the code in which a name can be used |
| **pointer** | a variable that holds the address of another value |
| **null pointer** | a pointer to nothing: `NULL` |
| **dereference** | follow a pointer to the value it points to: `*p` |
| **memory address** | the number of one place in memory |
| **pointer arithmetic** | adding to a pointer moves it by whole elements, not by bytes |
| **array** | values of one type side by side in memory |
| **index** | the position number of an element, counted from 0 |
| **out of bounds** | past the end of an array; C does not stop you |
| **buffer** | a piece of memory used to hold data for a while |
| **buffer overflow** | writing past the end of a buffer |
| **null terminator** | the zero byte, `'\0'`, that marks the end of a string |
| **struct** | a type that groups named values |
| **linked list** | items that each point to the next one |
| **stack** | the memory for a function's own variables; it is freed when the function ends |
| **heap** | the memory you ask for with `malloc` and must give back with `free` |
| **memory leak** | memory that was asked for and never given back |
| **use-after-free** | using memory after giving it back |
| **double free** | giving the same memory back twice |
| **undefined behaviour** | code for which C promises nothing: it may work, crash or give nonsense |
| **segmentation fault** | the system stopping a program that touched memory it may not use |
| **signed** | can be negative |
| **unsigned** | cannot be negative |
| **overflow** | a result too big for its type |
| **cast** | turn a value into another type: `(int)x` |
| **byte** | 8 bits; the size of a `char` |
| **bitwise** | working on each bit of a number |
| **macro** | a name the preprocessor replaces with other text |

| Name | What it means |
|---|---|
| `NULL` | a pointer to nothing |
| `int` | a whole number, usually 32 bits |
| `char` | one byte, used for one character |
| `double` | a number with a decimal point |
| `void` | nothing: the function hands back no value |
| `void *` | a pointer to memory of any type |
| `size_t` | the type for sizes and counts; it cannot be negative |
| `const` | must not be changed |
| `static` | on a function, usable only in this file; on a variable, kept between calls |
| `struct` | starts a type that groups named values |
| `typedef` | gives a type another name |
| `sizeof` | the size of a type or value in bytes |
| `malloc` | asks for heap memory |
| `calloc` | asks for heap memory and fills it with zeros |
| `realloc` | makes a piece of heap memory bigger or smaller; it may move |
| `free` | gives heap memory back |
| `printf` | prints text; `%d` marks where a whole number goes |
| `strlen` | counts the characters before the zero byte |
| `->` | reaches a member through a pointer: `p->next` |
| `#include` | puts the content of a header file here |
| `#define` | makes a macro |
| `%` | gives the remainder of a division |
