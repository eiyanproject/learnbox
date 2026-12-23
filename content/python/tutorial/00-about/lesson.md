---
title: "The Python Tutorial"
summary: "From the official Python tutorial."
order: 0
files: ["try.py"]
run: "python -i try.py"
source: "[The Python Tutorial](https://docs.python.org/3/tutorial/index.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **high-level data structures** | ready-made ways to hold many values, such as lists and dictionaries, that look after the computer's memory for you |
| **object-oriented programming** | organising a program around objects: values that carry their own data and their own functions |
| **syntax** | the rules for how code must be written: which words and symbols may go where |
| **dynamic typing** | a variable can hold any kind of value, and Python checks the kind while the program runs |
| **interpreted** | run directly from the source file, with no separate step that first turns it into a program file |
| **scripting** | writing short programs that automate a task |
| **rapid application development** | getting a working program quickly, then improving it in small steps |
| **platform** | a kind of computer and its operating system, such as Windows, macOS or Linux |
| **interpreter** | the program that reads Python code and runs it |
| **standard library** | the large set of modules that comes with Python, ready to import |
| **source** | the code as people wrote it; "source form" means you get that code and build the program yourself |
| **binary** | already turned into a program the computer can run |
| **third party** | made by someone other than you or the Python project |
| **module** | a Python file whose functions and values other programs can use |
| **data type** | a kind of value, such as whole number, text or list |
| **callable from C** | able to be used by a program written in the language C |
| **extension language** | a language built into a bigger application so that its users can add features |
| **customizable application** | a program whose users can change how it works |
| **self-contained** | complete by itself; nothing else is needed to follow it |
| **object** | any value in Python: a number, a text, a list, a function |

---

> **Tip**
>
> This tutorial is designed for *programmers* that are new to the Python language, **not** *beginners* who are new to programming.

Python is an easy to learn, powerful programming language. It has efficient high-level data structures and a simple but effective approach to object-oriented programming. Python’s elegant syntax and dynamic typing, together with its interpreted nature, make it an ideal language for scripting and rapid application development in many areas on most platforms.

The Python interpreter and the extensive standard library are freely available in source or binary form for all major platforms from the Python website, [https://www.python.org/](<https://www.python.org/>), and may be freely distributed. The same site also contains distributions of and pointers to many free third party Python modules, programs and tools, and additional documentation.

The Python interpreter is easily extended with new functions and data types implemented in C or C++ (or other languages callable from C). Python is also suitable as an extension language for customizable applications.

This tutorial introduces the reader informally to the basic concepts and features of the Python language and system. Be aware that it expects you to have a basic understanding of programming in general. It helps to have a Python interpreter handy for hands-on experience, but all examples are self-contained, so the tutorial can be read off-line as well.

For a description of standard objects and modules, see [Python built-ins reference](<https://docs.python.org/3/builtins/index.html#builtins-index>) and [The Python standard library](<https://docs.python.org/3/library/index.html#library-index>).  [The Python Language Reference](<https://docs.python.org/3/reference/index.html#reference-index>) gives a more formal definition of the language.  To write extensions in C or C++, read [Extending and Embedding the Python Interpreter](<https://docs.python.org/3/extending/index.html#extending-index>) and [Python/C API reference manual](<https://docs.python.org/3/c-api/index.html#c-api-index>). There are also several books covering Python in depth.

This tutorial does not attempt to be comprehensive and cover every single feature, or even every commonly used feature. Instead, it introduces many of Python’s most noteworthy features, and will give you a good idea of the language’s flavor and style. After reading it, you will be able to read and write Python modules and programs, and you will be ready to learn more about the various Python library modules described in [The Python standard library](<https://docs.python.org/3/library/index.html#library-index>).

The [Glossary](<https://docs.python.org/3/glossary.html#glossary>) is also worth going through.

- [1. Whetting Your Appetite](</learn/python/tutorial/01-appetite>)

- [2. Using the Python Interpreter](</learn/python/tutorial/02-interpreter>)

  - [2.1. Invoking the Interpreter](</learn/python/tutorial/02-interpreter>)

    - [2.1.1. Argument Passing](</learn/python/tutorial/02-interpreter>)

    - [2.1.2. Interactive Mode](</learn/python/tutorial/02-interpreter>)

  - [2.2. The Interpreter and Its Environment](</learn/python/tutorial/02-interpreter>)

    - [2.2.1. Source Code Encoding](</learn/python/tutorial/02-interpreter>)

- [3. An Informal Introduction to Python](</learn/python/tutorial/03-introduction>)

  - [3.1. Using Python as a Calculator](</learn/python/tutorial/03-introduction>)

    - [3.1.1. Numbers](</learn/python/tutorial/03-introduction>)

    - [3.1.2. Text](</learn/python/tutorial/03-introduction>)

    - [3.1.3. Lists](</learn/python/tutorial/03-introduction>)

  - [3.2. First Steps Towards Programming](</learn/python/tutorial/03-introduction>)

- [4. More Control Flow Tools](</learn/python/tutorial/04-controlflow>)

  - [4.1. `if` Statements](</learn/python/tutorial/04-controlflow>)

  - [4.2. `for` Statements](</learn/python/tutorial/04-controlflow>)

  - [4.3. The `range()` Function](</learn/python/tutorial/04-controlflow>)

  - [4.4. `break` and `continue` Statements](</learn/python/tutorial/04-controlflow>)

  - [4.5. `else` Clauses on Loops](</learn/python/tutorial/04-controlflow>)

  - [4.6. `pass` Statements](</learn/python/tutorial/04-controlflow>)

  - [4.7. `match` Statements](</learn/python/tutorial/04-controlflow>)

  - [4.8. Defining Functions](</learn/python/tutorial/04-controlflow>)

  - [4.9. More on Defining Functions](</learn/python/tutorial/04-controlflow>)

    - [4.9.1. Default Argument Values](</learn/python/tutorial/04-controlflow>)

    - [4.9.2. Keyword Arguments](</learn/python/tutorial/04-controlflow>)

    - [4.9.3. Special parameters](</learn/python/tutorial/04-controlflow>)

      - [4.9.3.1. Positional-or-Keyword Arguments](</learn/python/tutorial/04-controlflow>)

      - [4.9.3.2. Positional-Only Parameters](</learn/python/tutorial/04-controlflow>)

      - [4.9.3.3. Keyword-Only Arguments](</learn/python/tutorial/04-controlflow>)

      - [4.9.3.4. Function Examples](</learn/python/tutorial/04-controlflow>)

      - [4.9.3.5. Recap](</learn/python/tutorial/04-controlflow>)

    - [4.9.4. Arbitrary Argument Lists](</learn/python/tutorial/04-controlflow>)

    - [4.9.5. Unpacking Argument Lists](</learn/python/tutorial/04-controlflow>)

    - [4.9.6. Lambda Expressions](</learn/python/tutorial/04-controlflow>)

    - [4.9.7. Documentation Strings](</learn/python/tutorial/04-controlflow>)

    - [4.9.8. Function Annotations](</learn/python/tutorial/04-controlflow>)

  - [4.10. Intermezzo: Coding Style](</learn/python/tutorial/04-controlflow>)

- [5. Data Structures](</learn/python/tutorial/05-datastructures>)

  - [5.1. More on Lists](</learn/python/tutorial/05-datastructures>)

    - [5.1.1. Using Lists as Stacks](</learn/python/tutorial/05-datastructures>)

    - [5.1.2. Using Lists as Queues](</learn/python/tutorial/05-datastructures>)

    - [5.1.3. List Comprehensions](</learn/python/tutorial/05-datastructures>)

    - [5.1.4. Nested List Comprehensions](</learn/python/tutorial/05-datastructures>)

    - [5.1.5. Unpacking in Lists and List Comprehensions](</learn/python/tutorial/05-datastructures>)

  - [5.2. The `del` statement](</learn/python/tutorial/05-datastructures>)

  - [5.3. Tuples and Sequences](</learn/python/tutorial/05-datastructures>)

  - [5.4. Sets](</learn/python/tutorial/05-datastructures>)

  - [5.5. Dictionaries](</learn/python/tutorial/05-datastructures>)

  - [5.6. Looping Techniques](</learn/python/tutorial/05-datastructures>)

  - [5.7. More on Conditions](</learn/python/tutorial/05-datastructures>)

  - [5.8. Comparing Sequences and Other Types](</learn/python/tutorial/05-datastructures>)

- [6. Modules](</learn/python/tutorial/06-modules>)

  - [6.1. More on Modules](</learn/python/tutorial/06-modules>)

    - [6.1.1. Executing modules as scripts](</learn/python/tutorial/06-modules>)

    - [6.1.2. The Module Search Path](</learn/python/tutorial/06-modules>)

    - [6.1.3. “Compiled” Python files](</learn/python/tutorial/06-modules>)

  - [6.2. Standard Modules](</learn/python/tutorial/06-modules>)

  - [6.3. The `dir()` Function](</learn/python/tutorial/06-modules>)

  - [6.4. Packages](</learn/python/tutorial/06-modules>)

    - [6.4.1. Importing \* From a Package](</learn/python/tutorial/06-modules>)

    - [6.4.2. Intra-package References](</learn/python/tutorial/06-modules>)

- [7. Input and output](</learn/python/tutorial/07-inputoutput>)

  - [7.1. Fancier output formatting](</learn/python/tutorial/07-inputoutput>)

    - [7.1.1. Formatted string literals](</learn/python/tutorial/07-inputoutput>)

    - [7.1.2. The string format() method](</learn/python/tutorial/07-inputoutput>)

    - [7.1.3. Manual string formatting](</learn/python/tutorial/07-inputoutput>)

    - [7.1.4. Old string formatting](</learn/python/tutorial/07-inputoutput>)

  - [7.2. Reading and writing files](</learn/python/tutorial/07-inputoutput>)

    - [7.2.1. Methods of file objects](</learn/python/tutorial/07-inputoutput>)

    - [7.2.2. Saving structured data with `json`](</learn/python/tutorial/07-inputoutput>)

- [8. Errors and Exceptions](</learn/python/tutorial/08-errors>)

  - [8.1. Syntax Errors](</learn/python/tutorial/08-errors>)

  - [8.2. Exceptions](</learn/python/tutorial/08-errors>)

  - [8.3. Handling Exceptions](</learn/python/tutorial/08-errors>)

  - [8.4. Raising Exceptions](</learn/python/tutorial/08-errors>)

  - [8.5. Exception Chaining](</learn/python/tutorial/08-errors>)

  - [8.6. User-defined Exceptions](</learn/python/tutorial/08-errors>)

  - [8.7. Defining Clean-up Actions](</learn/python/tutorial/08-errors>)

  - [8.8. Predefined Clean-up Actions](</learn/python/tutorial/08-errors>)

  - [8.9. Raising and Handling Multiple Unrelated Exceptions](</learn/python/tutorial/08-errors>)

  - [8.10. Enriching Exceptions with Notes](</learn/python/tutorial/08-errors>)

- [9. Classes](</learn/python/tutorial/09-classes>)

  - [9.1. A Word About Names and Objects](</learn/python/tutorial/09-classes>)

  - [9.2. Python Scopes and Namespaces](</learn/python/tutorial/09-classes>)

    - [9.2.1. Scopes and Namespaces Example](</learn/python/tutorial/09-classes>)

  - [9.3. A First Look at Classes](</learn/python/tutorial/09-classes>)

    - [9.3.1. Class Definition Syntax](</learn/python/tutorial/09-classes>)

    - [9.3.2. Class Objects](</learn/python/tutorial/09-classes>)

    - [9.3.3. Instance Objects](</learn/python/tutorial/09-classes>)

    - [9.3.4. Method Objects](</learn/python/tutorial/09-classes>)

    - [9.3.5. Class and Instance Variables](</learn/python/tutorial/09-classes>)

  - [9.4. Random Remarks](</learn/python/tutorial/09-classes>)

  - [9.5. Inheritance](</learn/python/tutorial/09-classes>)

    - [9.5.1. Multiple Inheritance](</learn/python/tutorial/09-classes>)

  - [9.6. Private Variables](</learn/python/tutorial/09-classes>)

  - [9.7. Odds and Ends](</learn/python/tutorial/09-classes>)

  - [9.8. Iterators](</learn/python/tutorial/09-classes>)

  - [9.9. Generators](</learn/python/tutorial/09-classes>)

  - [9.10. Generator Expressions](</learn/python/tutorial/09-classes>)

- [10. Brief tour of the standard library](</learn/python/tutorial/10-stdlib>)

  - [10.1. Operating system interface](</learn/python/tutorial/10-stdlib>)

  - [10.2. File wildcards](</learn/python/tutorial/10-stdlib>)

  - [10.3. Command-line arguments](</learn/python/tutorial/10-stdlib>)

  - [10.4. Error output redirection and program termination](</learn/python/tutorial/10-stdlib>)

  - [10.5. String pattern matching](</learn/python/tutorial/10-stdlib>)

  - [10.6. Mathematics](</learn/python/tutorial/10-stdlib>)

  - [10.7. Internet access](</learn/python/tutorial/10-stdlib>)

  - [10.8. Dates and times](</learn/python/tutorial/10-stdlib>)

  - [10.9. Data compression](</learn/python/tutorial/10-stdlib>)

  - [10.10. Performance measurement](</learn/python/tutorial/10-stdlib>)

  - [10.11. Quality control](</learn/python/tutorial/10-stdlib>)

  - [10.12. Batteries included](</learn/python/tutorial/10-stdlib>)

- [11. Brief tour of the standard library — part II](</learn/python/tutorial/11-stdlib2>)

  - [11.1. Output formatting](</learn/python/tutorial/11-stdlib2>)

  - [11.2. Templating](</learn/python/tutorial/11-stdlib2>)

  - [11.3. Working with binary data record layouts](</learn/python/tutorial/11-stdlib2>)

  - [11.4. Multi-threading](</learn/python/tutorial/11-stdlib2>)

  - [11.5. Logging](</learn/python/tutorial/11-stdlib2>)

  - [11.6. Weak references](</learn/python/tutorial/11-stdlib2>)

  - [11.7. Tools for working with lists](</learn/python/tutorial/11-stdlib2>)

  - [11.8. Decimal floating-point arithmetic](</learn/python/tutorial/11-stdlib2>)

- [12. Virtual Environments and Packages](</learn/python/tutorial/12-venv>)

  - [12.1. Introduction](</learn/python/tutorial/12-venv>)

  - [12.2. Creating Virtual Environments](</learn/python/tutorial/12-venv>)

  - [12.3. Managing Packages with pip](</learn/python/tutorial/12-venv>)

- [13. What Now?](</learn/python/tutorial/13-whatnow>)

- [14. Interactive Input Editing and History Substitution](</learn/python/tutorial/14-interactive>)

  - [14.1. Tab Completion and History Editing](</learn/python/tutorial/14-interactive>)

  - [14.2. Alternatives to the Interactive Interpreter](</learn/python/tutorial/14-interactive>)

- [15. Floating-Point Arithmetic:  Issues and Limitations](</learn/python/tutorial/15-floatingpoint>)

  - [15.1. Representation Error](</learn/python/tutorial/15-floatingpoint>)

- [16. Appendix](</learn/python/tutorial/16-appendix>)

  - [16.1. Interactive Mode](</learn/python/tutorial/16-appendix>)

    - [16.1.1. Error Handling](</learn/python/tutorial/16-appendix>)

    - [16.1.2. Executable Python Scripts](</learn/python/tutorial/16-appendix>)

    - [16.1.3. The Interactive Startup File](</learn/python/tutorial/16-appendix>)

    - [16.1.4. The Customization Modules](</learn/python/tutorial/16-appendix>)
