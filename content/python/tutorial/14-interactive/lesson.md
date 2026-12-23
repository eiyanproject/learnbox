---
title: "14. Interactive Input Editing and History Substitution"
summary: "Tab Completion and History Editing; Alternatives to the Interactive Interpreter"
order: 14
files: ["try.py"]
run: "python -i try.py"
source: "[14. Interactive Input Editing and History Substitution](https://docs.python.org/3/tutorial/interactive.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **interpreter** | the program that reads Python code and runs it |
| **interactive interpreter** | Python running line by line at the `>>>` prompt |
| **input line** | the line you are typing |
| **history substitution** | bringing back a line you typed earlier |
| **history** | the lines you typed earlier, which the up arrow brings back |
| **Korn shell**, **Bash shell** | two programs that read and run the commands you type in a terminal |
| **GNU** | a project that makes free software, including many Linux tools |
| **GNU Readline** | the library that lets you edit a line as you type it; many terminal programs use it |
| **library** | ready-made code that a program can use |
| **tab completion**, **completion** | the interpreter finishes a half-typed name when you press Tab |
| **variable** | a name that refers to a value |
| **module** | a Python file whose functions and values other files can use |
| **dotted expression** | code with a dot in it, such as `string.a` |
| **evaluate** | work out to a value |
| **attribute** | a value that belongs to an object, reached with a dot |
| **object** | any value in Python: a number, a text, a list, a function |
| **application-defined code** | code from the program itself, not from Python |
| **default configuration** | the settings you get when you change nothing |
| **user directory** | your own home folder |
| **interactive interpreter session** | the time from starting Python to closing it |
| **indentation** | spaces at the start of a line, showing what belongs together |
| **continuation line** | the second or a later line of a command that takes more than one line |
| **parser** | the part of Python that reads your code and works out its structure |
| **token** | the smallest meaningful piece of code: a name, a number, a sign |
| **symbol table** | Python's list of names and the values they refer to |
| **object exploration** | looking at what a value is and what it can do |
| **embedded** | built into another program |

### Names

| Name | What it means |
|---|---|
| `Tab` | the Tab key |
| `string.a` | an example of a half-typed name: the interpreter offers everything in `string` that starts with "a" |
| `__getattr__()` | a method that runs when an attribute is not found; a class can use it to make one up |
| `.python_history` | the file that keeps the lines you typed at the prompt |
| `INDENT` | the parser's word for "the code moves one level to the right here" |
| **IPython** | another program for typing Python line by line, with more help built in |
| **bpython** | another program for typing Python line by line, which shows suggestions as you type |

---

Some versions of the Python interpreter support editing of the current input line and history substitution, similar to facilities found in the Korn shell and the GNU Bash shell.  This is implemented using the [GNU Readline](<https://tiswww.case.edu/php/chet/readline/rltop.html>) library, which supports various styles of editing.  This library has its own documentation which we won’t duplicate here.

## 14.1. Tab Completion and History Editing

Completion of variable and module names is [automatically enabled](<https://docs.python.org/3/library/site.html#rlcompleter-config>) at interpreter startup so that the `Tab` key invokes the completion function; it looks at Python statement names, the current local variables, and the available module names.  For dotted expressions such as `string.a`, it will evaluate the expression up to the final `'.'` and then suggest completions from the attributes of the resulting object.  Note that this may execute application-defined code if an object with a [`__getattr__()`](<https://docs.python.org/3/reference/datamodel.html#object.__getattr__>) method is part of the expression.  The default configuration also saves your history into a file named `.python_history` in your user directory. The history will be available again during the next interactive interpreter session.

## 14.2. Alternatives to the Interactive Interpreter

This facility is an enormous step forward compared to earlier versions of the interpreter; however, some wishes are left: It would be nice if the proper indentation were suggested on continuation lines (the parser knows if an [`INDENT`](<https://docs.python.org/3/library/token.html#token.INDENT>) token is required next).  The completion mechanism might use the interpreter’s symbol table.  A command to check (or even suggest) matching parentheses, quotes, etc., would also be useful.

One alternative enhanced interactive interpreter that has been around for quite some time is [IPython](<https://ipython.org/>), which features tab completion, object exploration and advanced history management.  It can also be thoroughly customized and embedded into other applications.  Another similar enhanced interactive environment is [bpython](<https://bpython-interpreter.org/>).
