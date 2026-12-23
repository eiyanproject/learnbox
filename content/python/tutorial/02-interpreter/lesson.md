---
title: "2. Using the Python Interpreter"
summary: "Invoking the Interpreter; The Interpreter and Its Environment"
order: 2
files: ["try.py"]
run: "python -i try.py"
source: "[2. Using the Python Interpreter](https://docs.python.org/3/tutorial/interpreter.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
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
| **invoke**, **invoking** | start or run something |
| **Unix** | the family of operating systems that includes Linux and macOS |
| **shell** | the program in the terminal that reads your commands and runs them |
| **search path** | the list of folders the shell looks in to find a command you type |
| **directory**, **directories** | a folder |
| **installation option** | something the person installing Python can choose |
| **system administrator** | the person who looks after a computer that others use |
| **launcher**, **py.exe launcher** | a small program that starts another one; on Windows, `py` finds and starts Python |
| **end-of-file character** | a key press that says "there is no more input": Control-D on Linux and macOS, Control-Z then Enter on Windows |
| **exit status** | a number a program hands back when it ends: zero means success, any other number means a problem |
| **line-editing** | moving back along the line you are typing and changing it, before you press Enter |
| **history substitution** | bringing back a line you typed earlier, for example with the up arrow |
| **code completion** | the interpreter finishes a half-typed name when you press Tab |
| **command line** | the line in the terminal where you type a command, and the text you type there |
| **standard input** | where a program reads its input from: your keyboard, unless you send it a file or another program's output |
| **tty device**, **tty** | a terminal: a screen and keyboard with a person at them. The name is short for "teletype" |
| **script** | a Python file that you run as a program |
| **execute** | run |
| **analogous** | working in a similar way |
| **quote** | put quotation marks around a text, so the shell passes it on as one piece |
| **module** | a Python file whose functions and values other programs can use |
| **source file**, **source code file** | a file holding code as a person wrote it |
| **option** | an extra setting typed after a command, starting with `-`, such as `-i` |
| **argument** | a value given to a program or function; after a script's name, each word you type is one argument |
| **variable** | a name that refers to a value |
| **empty string** | a text with nothing in it: `''` |
| **consumed** | taken and used up; an option Python does not consume is passed on to your program |
| **interactive mode**, **interactively** | Python runs each line as you type it and shows the result at once |
| **primary prompt** | the `>>>` Python shows when it is ready for a new command |
| **secondary prompt** | the `...` Python shows when a command needs more lines |
| **prompt** | the sign that shows Python is waiting for you to type |
| **continuation line** | the second or a later line of a command that takes more than one line |
| **multi-line construct** | code that takes several lines, such as an `if` with the lines inside it |
| **environment** | the settings a program runs with |
| **encoding** | the rule for storing characters as bytes in a file |
| **UTF-8** | the most common encoding; it can store the characters of every language |
| **ASCII** | an old, small set of 128 characters: English letters, digits and common signs |
| **string literal** | a text written directly in the code, between quotes |
| **identifier** | a name you choose in code, for a variable, function or class |
| **comment** | text after `#`, written for people; Python ignores it |
| **standard library** | the large set of modules that comes with Python |
| **portable** | working on other computers and systems without changes |
| **declare** | state something in the code for Python to read |
| **syntax** | the rules for how code must be written |
| **Windows-1252** | an older encoding for Western European languages, used on Windows |
| **shebang**, **UNIX “shebang” line** | a first line starting with `#!` that tells Linux and macOS which program runs the file |
| **executable** | a file the computer can run as a program |

### Names and commands

| Name | What it means |
|---|---|
| `/usr/local/bin`, `/usr/local/bin/python3.15` | a folder where Linux and macOS keep programs added by the person who runs the computer; Python is one of them |
| `python`, `python3.15` | the command that starts the interpreter |
| `py` | the Windows command that starts Python |
| `quit()` | ends the interactive interpreter |
| `Control`, `Ctrl` | the Ctrl key; Control-D means hold Ctrl and press D |
| `python -c command [arg] ...` | runs the code you type in place of `command`. The square brackets mean "optional" and `...` means "more of the same" |
| `python -m module [arg] ...` | finds a module by its name and runs it as a program, for example `python -m venv` |
| `-c`, `'-c'` | short for "command": the text after it is Python code to run, so no file is needed. Example: `python -c "print(2 + 3)"` |
| `-m`, `'-m'` | short for "module": the word after it names a module to run as a program |
| `-i` | short for "interactive": after the script ends, Python stays open so you can try things |
| `sys` | a module about Python itself: its settings, the arguments it was given, its input and output |
| `import sys` | makes the `sys` module ready to use in your code |
| `argv` | short for "argument values"; the list lives in the `sys` module, so you write `sys.argv` |
| `sys.argv` | the list of words typed on the command line, starting with the script's name. For `python add.py 2 3` it is `['add.py', '2', '3']` |
| `sys.argv[0]` | the first item of that list: the script's name |
| `'-'` | a dash typed where a file name goes. It means "read from standard input", that is, from the keyboard or another program, instead of a file |
| `>>>` | the primary prompt: type a new command here |
| `...` | the secondary prompt: the command is not finished, so type its next line, or press Enter to end it |
| `if` | runs the lines inside it only when a condition is true |
| `codecs` | the module that knows every encoding Python can read and write |
| `^[[D`, `^B` | what you see when the terminal prints a key press as characters instead of acting on it |

---

## 2.1. Invoking the Interpreter

The Python interpreter is usually installed as `/usr/local/bin/python3.15` on those machines where it is available; putting `/usr/local/bin` in your Unix shell’s search path makes it possible to start it by typing the command:

```text
python3.15
```

to the shell.  \[1\] Since the choice of the directory where the interpreter lives is an installation option, other places are possible; check with your local Python guru or system administrator.  (E.g., `/usr/local/python` is a popular alternative location.)

On Windows machines where you have installed Python from the [Microsoft Store](<https://docs.python.org/3/using/windows.html#windows-store>), the `python3.15` command will be available. If you have the [py.exe launcher](<https://docs.python.org/3/using/windows.html#launcher>) installed, you can use the `py` command. See [Python install manager](<https://docs.python.org/3/using/windows.html#setting-envvars>) for other ways to launch Python.

Typing an end-of-file character (`Control`-`D` on Unix, `Control`-`Z` on Windows) at the primary prompt causes the interpreter to exit with a zero exit status.  If that doesn’t work, you can exit the interpreter by typing the following command: `quit()`.

The interpreter’s line-editing features include interactive editing, history substitution and code completion on most systems. Perhaps the quickest check to see whether command line editing is supported is typing a word in on the Python prompt, then pressing Left arrow (or `Control`-`b`). If the cursor moves, you have command line editing; see Appendix [Interactive Input Editing and History Substitution](</learn/python/tutorial/14-interactive>) for an introduction to the keys. If nothing appears to happen, or if a sequence like `^[[D` or `^B` appears, command line editing isn’t available; you’ll only be able to use backspace to remove characters from the current line.

The interpreter operates somewhat like the Unix shell: when called with standard input connected to a tty device, it reads and executes commands interactively; when called with a file name argument or with a file as standard input, it reads and executes a *script* from that file.

A second way of starting the interpreter is `python -c command [arg] ...`, which executes the statement(s) in *command*, analogous to the shell’s [`-c`](<https://docs.python.org/3/using/cmdline.html#cmdoption-c>) option.  Since Python statements often contain spaces or other characters that are special to the shell, it is usually advised to quote *command* in its entirety.

Some Python modules are also useful as scripts.  These can be invoked using `python -m module [arg] ...`, which executes the source file for *module* as if you had spelled out its full name on the command line.

When a script file is used, it is sometimes useful to be able to run the script and enter interactive mode afterwards.  This can be done by passing [`-i`](<https://docs.python.org/3/using/cmdline.html#cmdoption-i>) before the script.

All command line options are described in [Command line and environment](<https://docs.python.org/3/using/cmdline.html#using-on-general>).

### 2.1.1. Argument Passing

When known to the interpreter, the script name and additional arguments thereafter are turned into a list of strings and assigned to the `argv` variable in the `sys` module.  You can access this list by executing `import sys`.  The length of the list is at least one; when no script and no arguments are given, `sys.argv[0]` is an empty string.  When the script name is given as `'-'` (meaning  standard input), `sys.argv[0]` is set to `'-'`.  When [`-c`](<https://docs.python.org/3/using/cmdline.html#cmdoption-c>) *command* is used, `sys.argv[0]` is set to `'-c'`.  When [`-m`](<https://docs.python.org/3/using/cmdline.html#cmdoption-m>) *module* is used, `sys.argv[0]`  is set to the full name of the located module.  Options found after  [`-c`](<https://docs.python.org/3/using/cmdline.html#cmdoption-c>) *command* or [`-m`](<https://docs.python.org/3/using/cmdline.html#cmdoption-m>) *module* are not consumed  by the Python interpreter’s option processing but left in `sys.argv` for  the command or module to handle.

### 2.1.2. Interactive Mode

When commands are read from a tty, the interpreter is said to be in *interactive mode*.  In this mode it prompts for the next command with the *primary prompt*, usually three greater-than signs (`>>>`); for continuation lines it prompts with the *secondary prompt*, by default three dots (`...`). The interpreter prints a welcome message stating its version number and a copyright notice before printing the first prompt:

```console
$ python3.15
Python 3.15 (default, May 7 2025, 15:46:04)
[GCC 10.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

Continuation lines are needed when entering a multi-line construct. As an example, take a look at this [`if`](<https://docs.python.org/3/reference/compound_stmts.html#if>) statement:

```pycon
>>> the_world_is_flat = True
>>> if the_world_is_flat:
...     print("Be careful not to fall off!")
...
Be careful not to fall off!
```

For more on interactive mode, see [Interactive Mode](</learn/python/tutorial/16-appendix>).

## 2.2. The Interpreter and Its Environment

### 2.2.1. Source Code Encoding

By default, Python source files are treated as encoded in UTF-8.  In that encoding, characters of most languages in the world can be used simultaneously in string literals, identifiers and comments — although the standard library only uses ASCII characters for identifiers, a convention that any portable code should follow.  To display all these characters properly, your editor must recognize that the file is UTF-8, and it must use a font that supports all the characters in the file.

To declare an encoding other than the default one, a special comment line should be added as the *first* line of the file.  The syntax is as follows:

```python
# -*- coding: encoding -*-
```

where *encoding* is one of the valid [`codecs`](<https://docs.python.org/3/library/codecs.html#module-codecs>) supported by Python.

For example, to declare that Windows-1252 encoding is to be used, the first line of your source code file should be:

```python
# -*- coding: cp1252 -*-
```

One exception to the *first line* rule is when the source code starts with a [UNIX “shebang” line](</learn/python/tutorial/16-appendix>).  In this case, the encoding declaration should be added as the second line of the file.  For example:

```python
#!/usr/bin/env python3
# -*- coding: cp1252 -*-
```

**Footnotes**

\[1\] On Unix, the Python 3.x interpreter is by default not installed with the executable named `python`, so that it does not conflict with a simultaneously installed Python 2.x executable.
