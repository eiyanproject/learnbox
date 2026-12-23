---
title: "16. Appendix"
summary: "Interactive Mode"
order: 16
files: ["try.py"]
run: "python -i try.py"
source: "[16. Appendix](https://docs.python.org/3/tutorial/appendix.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **interactive mode**, **interactive shell**, **interactive session** | Python running line by line at the `>>>` prompt |
| **REPL** | read, evaluate, print, loop: Python reads a line, runs it, shows the result and waits for the next |
| **interpreter** | the program that reads Python code and runs it |
| **platform** | a kind of computer and its operating system |
| **paste mode** | a setting in which pasted lines are taken as one block, not run one by one |
| **function key** | one of the keys F1 to F12 |
| **command-line history** | the lines you typed earlier |
| **parentheses** | round brackets: `(` and `)` |
| **environment variable** | a named setting that the shell hands to the programs it starts |
| **stack trace** | the report that shows which calls led to the error; read its last line first |
| **primary prompt** | the `>>>` Python shows when it is ready for a new command |
| **secondary prompt** | the `...` Python shows when a command needs more lines |
| **prompt** | the sign that shows Python is waiting for you to type |
| **exit status** | a number a program hands back when it ends: zero means success, any other number means a problem |
| **nonzero** | any number except 0 |
| **exception** | an error that happens while a program runs, which the program can deal with |
| **handled** | caught and dealt with |
| **clause** | one part of a longer statement |
| **unconditionally fatal** | always ending the program |
| **internal inconsistencies** | Python finding that its own inner data is wrong |
| **standard error stream** | the separate way out for error messages, usually the screen |
| **standard output** | where a program's normal output goes, usually the screen |
| **interrupt character** | the key press that stops a running program, usually Control-C |
| **BSD** | a family of Unix systems; "BSD'ish" means similar to them |
| **Unix** | the family of operating systems that includes Linux and macOS |
| **script** | a file that you run as a program |
| **shell script** | a file of terminal commands that run one after another |
| **shell** | the program in the terminal that reads your commands and runs them |
| **executable** | able to be run as a program |
| **executable mode** | a mark on a file that allows it to be run as a program |
| **permission** | what the system lets people do with a file: read it, change it or run it |
| **line ending** | the invisible characters that end each line of a file |
| **chmod** | the command that changes a file's permissions; `chmod +x` allows it to be run |
| **console window** | the window in which a program's text appears |
| **suppressed** | not shown |
| **startup file**, **start-up file** | a file whose commands run each time Python starts |
| **namespace** | a set of names and what each one refers to |
| **qualification** | writing the module's name and a dot in front |
| **current directory** | the folder you are working in now |
| **directory** | a folder |
| **explicitly** | by writing it out yourself |
| **hook** | a place where you can add your own code to a program |
| **sitecustomize** | a file that runs at every start of Python, for everyone on the computer |
| **usercustomize** | a file that runs at every start of Python, for you only |
| **site-packages** | the folder where modules you install are put |
| **invocation** | one start of a program |
| **administrator** | the person who looks after the computer |
| **module** | a Python file whose functions and values other files can use |
| **GNU Readline** | the library that lets you edit a line as you type it |

### Names and commands

| Name | What it means |
|---|---|
| `F1` | in the new shell, opens Python's help |
| `F2` | in the new shell, shows the lines you typed earlier |
| `F3` | in the new shell, starts and ends paste mode |
| `pydoc` | the module that shows Python's documentation in the terminal |
| `exit`, `quit` | end the interactive session |
| `PYTHON_BASIC_REPL` | an environment variable; when it is set, Python uses the older, plainer shell |
| `try` | runs code that may go wrong |
| `except` | says which error to catch and what to do then |
| `KeyboardInterrupt` | the error raised when someone presses Control-C |
| `#!` | at the very start of a file, tells Linux and macOS which program runs it |
| `PATH` | the environment variable listing the folders the shell searches for commands |
| `'\n'` | the newline character, which ends a line on Linux and macOS |
| `'\r\n'` | the two characters that end a line on Windows |
| `'#'` | starts a comment |
| `.pyw` | the ending of a Python file that Windows runs without a console window |
| `python.exe` | Python itself, on Windows |
| `PYTHONSTARTUP` | an environment variable naming a file to run each time you start Python interactively |
| `.profile` | a file of commands the shell runs when you log in |
| `/dev/tty` | a special file name on Linux and macOS that means "this terminal" |
| `sys.ps1`, `sys.ps2` | the texts of the `>>>` and `...` prompts |
| `if os.path.isfile('.pythonrc.py'): exec(open('.pythonrc.py').read())` | if a file called `.pythonrc.py` is in this folder, read it and run it |
| `usercustomize.py` | the file you make to run your own code at every start |
| `-s` | an option for Python that leaves out your own site-packages folder |
| `site` | the module that sets up the folders for installed modules when Python starts |

---

## 16.1. Interactive Mode

There are two variants of the interactive [REPL](<https://docs.python.org/3/glossary.html#term-REPL>).  The classic basic interpreter is supported on all platforms with minimal line control capabilities.

Since Python 3.13, a new interactive shell is used by default. This one supports color, multiline editing, history browsing, and paste mode.  To disable color, see [Controlling color](<https://docs.python.org/3/using/cmdline.html#using-on-controlling-color>) for details.  Function keys provide some additional functionality. `F1` enters the interactive help browser [`pydoc`](<https://docs.python.org/3/library/pydoc.html#module-pydoc>). `F2` allows for browsing command-line history with neither output nor the [\>\>\>](<https://docs.python.org/3/glossary.html#term-0>) and […](<https://docs.python.org/3/glossary.html#term-...>) prompts. `F3` enters “paste mode”, which makes pasting larger blocks of code easier. Press `F3` to return to the regular prompt.

When using the new interactive shell, exit the shell by typing `exit` or `quit`. Adding call parentheses after those commands is not required.

If the new interactive shell is not desired, it can be disabled via the [`PYTHON_BASIC_REPL`](<https://docs.python.org/3/using/cmdline.html#envvar-PYTHON_BASIC_REPL>) environment variable.

### 16.1.1. Error Handling

When an error occurs, the interpreter prints an error message and a stack trace. In interactive mode, it then returns to the primary prompt; when input came from a file, it exits with a nonzero exit status after printing the stack trace. (Exceptions handled by an [`except`](<https://docs.python.org/3/reference/compound_stmts.html#except>) clause in a [`try`](<https://docs.python.org/3/reference/compound_stmts.html#try>) statement are not errors in this context.)  Some errors are unconditionally fatal and cause an exit with a nonzero exit status; this applies to internal inconsistencies and some cases of running out of memory.  All error messages are written to the standard error stream; normal output from executed commands is written to standard output.

Typing the interrupt character (usually `Control`-`C` or `Delete`) to the primary or secondary prompt cancels the input and returns to the primary prompt.  \[1\] Typing an interrupt while a command is executing raises the [`KeyboardInterrupt`](<https://docs.python.org/3/builtins/exceptions.html#KeyboardInterrupt>) exception, which may be handled by a [`try`](<https://docs.python.org/3/reference/compound_stmts.html#try>) statement.

### 16.1.2. Executable Python Scripts

On BSD’ish Unix systems, Python scripts can be made directly executable, like shell scripts, by putting the line

```python
#!/usr/bin/env python3
```

(assuming that the interpreter is on the user’s `PATH`) at the beginning of the script and giving the file an executable mode.  The `#!` must be the first two characters of the file.  On some platforms, this first line must end with a Unix-style line ending (`'\n'`), not a Windows (`'\r\n'`) line ending.  Note that the hash, or pound, character, `'#'`, is used to start a comment in Python.

The script can be given an executable mode, or permission, using the **chmod** command.

```console
$ chmod +x myscript.py
```

On Windows systems, there is no notion of an “executable mode”.  The Python installer automatically associates `.py` files with `python.exe` so that a double-click on a Python file will run it as a script.  The extension can also be `.pyw`, in that case, the console window that normally appears is suppressed.

### 16.1.3. The Interactive Startup File

When you use Python interactively, it is frequently handy to have some standard commands executed every time the interpreter is started.  You can do this by setting an environment variable named [`PYTHONSTARTUP`](<https://docs.python.org/3/using/cmdline.html#envvar-PYTHONSTARTUP>) to the name of a file containing your start-up commands.  This is similar to the `.profile` feature of the Unix shells.

This file is only read in interactive sessions, not when Python reads commands from a script, and not when `/dev/tty` is given as the explicit source of commands (which otherwise behaves like an interactive session).  It is executed in the same namespace where interactive commands are executed, so that objects that it defines or imports can be used without qualification in the interactive session. You can also change the prompts `sys.ps1` and `sys.ps2` in this file.

If you want to read an additional start-up file from the current directory, you can program this in the global start-up file using code like `if os.path.isfile('.pythonrc.py'): exec(open('.pythonrc.py').read())`. If you want to use the startup file in a script, you must do this explicitly in the script:

```python
import os
filename = os.environ.get('PYTHONSTARTUP')
if filename and os.path.isfile(filename):
    with open(filename) as fobj:
        startup_file = fobj.read()
    exec(startup_file)
```

### 16.1.4. The Customization Modules

Python provides two hooks to let you customize it: sitecustomize and usercustomize.  To see how it works, you need first to find the location of your user site-packages directory.  Start Python and run this code:

```pycon
>>> import site
>>> site.getusersitepackages()
'/home/user/.local/lib/python3.x/site-packages'
```

Now you can create a file named `usercustomize.py` in that directory and put anything you want in it.  It will affect every invocation of Python, unless it is started with the [`-s`](<https://docs.python.org/3/using/cmdline.html#cmdoption-s>) option to disable the automatic import.

sitecustomize works in the same way, but is typically created by an administrator of the computer in the global site-packages directory, and is imported before usercustomize.  See the documentation of the [`site`](<https://docs.python.org/3/library/site.html#module-site>) module for more details.

**Footnotes**

\[1\] A problem with the GNU Readline package may prevent this.
