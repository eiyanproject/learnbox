---
title: "1. Whetting Your Appetite"
summary: "From the official Python tutorial."
order: 1
files: ["try.py"]
run: "python -i try.py"
source: "[1. Whetting Your Appetite](https://docs.python.org/3/tutorial/appetite.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **automate** | make the computer do a repeated task for you |
| **search-and-replace** | find every copy of one piece of text and put another in its place |
| **custom database** | your own organised store of data, made for one purpose |
| **GUI** | graphical user interface: windows, buttons and menus instead of typed commands |
| **C**, **C++** | older languages whose programs run very fast and must be compiled first |
| **Java** | a widely used language whose programs must be compiled before they run |
| **library**, **libraries** | ready-made code that your program can use |
| **compile**, **compilation** | translate source code into a form the computer can run, before running it |
| **linking** | the step after compiling that joins the compiled pieces and libraries into one program |
| **test suite** | a collection of tests that is run together |
| **extension language** | a language built into a bigger application so that its users can add features |
| **Unix** | the family of operating systems that includes Linux and macOS |
| **shell script** | a file of terminal commands that run one after another |
| **batch file** | the Windows version of a shell script, ending in `.bat` |
| **structure** | ways to divide a large program into clear parts |
| **error checking** | noticing mistakes, such as a wrong list position, and reporting them instead of carrying on |
| **very-high-level language** | a language that handles the computer's details, such as memory, so you write about the problem itself |
| **data type** | a kind of value, such as whole number, text or list |
| **array** | a row of values stored in order; Python's own version is the list |
| **dictionary** | a store that finds a value by its key, the way a phone book finds a number by a name |
| **problem domain** | the kind of work a tool is suited for |
| **Awk**, **Perl** | two older languages, used mainly to process text files |
| **module** | a Python file whose functions and values other programs can use |
| **standard module** | a module that comes with Python |
| **file I/O** | file input/output: reading from files and writing to them |
| **system call** | a request from a program to the operating system, for example to open a file |
| **socket** | one end of a network connection between two programs |
| **toolkit** | a library for building one kind of thing, here windows and buttons |
| **Tk** | a toolkit for drawing windows and buttons; Python reaches it through its `tkinter` module |
| **interpreted language** | a language whose programs run directly from the source file, with no separate compile step |
| **interpreter** | the program that reads Python code and runs it |
| **interactively** | one line at a time, seeing each result before typing the next line |
| **throw-away program** | a small program you use once and delete |
| **bottom-up program development** | writing and testing the small parts first, then building the program from them |
| **expression** | code that produces a value, such as `2 + 3` |
| **statement** | one instruction in a program |
| **statement grouping** | showing which statements belong together, for example inside a loop |
| **indentation** | spaces at the start of a line; Python uses them to group statements |
| **variable** | a name that refers to a value |
| **argument** | a value you hand to a function |
| **declaration** | a line that announces a variable and its type before it is used; Python needs none |
| **extensible** | able to be given new features by adding code to it |
| **built-in** | always available in Python, with nothing to import |
| **critical operation** | a part of the program whose speed matters most |
| **binary form** | already compiled, without the source code |
| **vendor-specific** | made by one company for its own product |
| **command language** | a language for giving an application its commands |
| **exception** | an error that happens while a program runs, which the program can deal with |
| **class**, **classes** | a design for your own kind of object: the data it holds and what it can do |

---

If you do much work on computers, eventually you find that there’s some task you’d like to automate.  For example, you may wish to perform a search-and-replace over a large number of text files, or rename and rearrange a bunch of photo files in a complicated way. Perhaps you’d like to write a small custom database, or a specialized GUI application, or a simple game.

If you’re a professional software developer, you may have to work with several C/C++/Java libraries but find the usual write/compile/test/re-compile cycle is too slow.  Perhaps you’re writing a test suite for such a library and find writing the testing code a tedious task.  Or maybe you’ve written a program that could use an extension language, and you don’t want to design and implement a whole new language for your application.

Python is just the language for you.

You could write a Unix shell script or Windows batch files for some of these tasks, but shell scripts are best at moving around files and changing text data, not well-suited for GUI applications or games. You could write a C/C++/Java program, but it can take a lot of development time to get even a first-draft program.  Python is simpler to use, available on Windows, macOS, and Unix operating systems, and will help you get the job done more quickly.

Python is simple to use, but it is a real programming language, offering much more structure and support for large programs than shell scripts or batch files can offer.  On the other hand, Python also offers much more error checking than C, and, being a *very-high-level language*, it has high-level data types built in, such as flexible arrays and dictionaries.  Because of its more general data types Python is applicable to a much larger problem domain than Awk or even Perl, yet many things are at least as easy in Python as in those languages.

Python allows you to split your program into modules that can be reused in other Python programs.  It comes with a large collection of standard modules that you can use as the basis of your programs — or as examples to start learning to program in Python.  Some of these modules provide things like file I/O, system calls, sockets, and even interfaces to graphical user interface toolkits like Tk.

Python is an interpreted language, which can save you considerable time during program development because no compilation and linking is necessary.  The interpreter can be used interactively, which makes it easy to experiment with features of the language, to write throw-away programs, or to test functions during bottom-up program development. It is also a handy desk calculator.

Python enables programs to be written compactly and readably.  Programs written in Python are typically much shorter than equivalent C,  C++, or Java programs, for several reasons:

- the high-level data types allow you to express complex operations in a single statement;

- statement grouping is done by indentation instead of beginning and ending brackets;

- no variable or argument declarations are necessary.

Python is *extensible*: if you know how to program in C it is easy to add a new built-in function or module to the interpreter, either to perform critical operations at maximum speed, or to link Python programs to libraries that may only be available in binary form (such as a vendor-specific graphics library). Once you are really hooked, you can link the Python interpreter into an application written in C and use it as an extension or command language for that application.

By the way, the language is named after the BBC show “Monty Python’s Flying Circus” and has nothing to do with reptiles.  Making references to Monty Python skits in documentation is not only allowed, it is encouraged!

Now that you are all excited about Python, you’ll want to examine it in some more detail.  Since the best way to learn a language is to use it, the tutorial invites you to play with the Python interpreter as you read.

In the next chapter, the mechanics of using the interpreter are explained.  This is rather mundane information, but essential for trying out the examples shown later.

The rest of the tutorial introduces various features of the Python language and system through examples, beginning with simple expressions, statements and data types, through functions and modules, and finally touching upon advanced concepts like exceptions and user-defined classes.
