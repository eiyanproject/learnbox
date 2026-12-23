### Terms

| Term | Meaning |
|---|---|
| **interpreter** | the program that reads Python code and runs it |
| **definition** | code that creates a function, class or variable |
| **script** | a Python file that you run as a program |
| **module** | a Python file whose functions and values other files can use |
| **main module** | the file you started, or what you type at the prompt |
| **imported**, **import**, **importing** | loading a module so that you can use what is in it |
| **interactive** | typed line by line at the Python prompt |
| **top level** | not inside any function or class |
| **calculator mode** | typing at the Python prompt |
| **suffix** | the ending of a name |
| **global variable** | a variable made at the top level of a file |
| **current directory** | the folder you are working in now |
| **directory**, **directories** | a folder |
| **namespace** | a set of names and what each one refers to; the same name can exist in two of them without a clash |
| **private namespace** | the module's own set of names, separate from every other file's |
| **global namespace** | the names at the top level of a module |
| **local namespace** | the names in use at this place in the code |
| **executable statement** | a line that does something when it runs, unlike a line that only defines something |
| **initialize**, **initialized**, **initialization** | set up with starting values |
| **lazy import** | an import that waits: the module is loaded only when you first use it |
| **module scope** | the top level of a file, outside functions and classes |
| **bound** | tied: the name now refers to that thing |
| **interpreter session** | the time from starting Python to closing it |
| **command line** | the line in the terminal where you type a command |
| **parse**, **parses** | read text and split it into meaningful parts |
| **user interface** | the way a person uses a program |
| **test suite** | a collection of tests that is run together |
| **built-in module** | a module that is part of the interpreter itself, with no `.py` file |
| **search path**, **module search path** | the list of folders Python looks in, in order, to find a module |
| **installation-dependent** | different from one Python installation to another |
| **by convention** | because people agree to do it that way |
| **file system**, **filesystem** | how the computer stores files in folders |
| **symlink** | a file that only points to another file or folder |
| **standard library** | the large set of modules that comes with Python |
| **standard module** | a module that comes with Python |
| **caches**, **cache**, **cached** | keep a finished result so the work need not be repeated |
| **compiled**, **recompiled** | translated from your code into a form Python loads faster |
| **CPython** | the usual Python, the one from python.org, written in C |
| **release** | one published version |
| **platform-independent** | the same on every kind of computer |
| **architecture** | the kind of processor a computer has |
| **distribution** | a program packed for other people to install |
| **switches**, **switch** | an option typed after a command, such as `-O` |
| **assert statement** | a check in the code that stops the program when something is not true |
| **optimized**, **optimization** | made smaller or faster |
| **primitives**, **primitive** | the most basic operations, from which others are built |
| **system call** | a request from a program to the operating system |
| **configuration option** | something chosen when Python itself is built |
| **underlying platform** | the kind of computer and operating system Python runs on |
| **primary and secondary prompts** | the `>>>` and `...` signs Python shows when it waits for you |
| **environment variable** | a named setting that the shell hands to the programs it starts |
| **package** | a folder of modules that is imported as one unit |
| **submodule** | a module inside a package |
| **subpackage** | a package inside a package |
| **dotted module name** | a name such as `A.B`: module `B` inside package `A` |
| **hierarchical** | arranged in levels, folders inside folders |
| **namespace package** | a package without an `__init__.py` file, whose parts may sit in different folders |
| **prefix** | something put in front |
| **exception** | an error that happens while a program runs, which the program can deal with |
| **side-effect** | something that happens besides the thing you asked for |
| **explicit**, **explicitly** | written out, not left to be guessed |
| **shadowed** | hidden by another thing with the same name |
| **production code** | code that people really use, not an experiment |
| **absolute import** | an import that names the full path from the top package |
| **relative import** | an import that starts from the current package, written with dots |
| **sibling**, **siblings** | next to each other inside the same parent |
| **parent package** | the package that contains this one |

### Names and commands

| Name | What it means |
|---|---|
| `.py` | the ending of a Python file |
| `__name__` | the module's own name as text; Python sets it for you |
| `"__main__"` | the value of `__name__` in the file you started, and only there |
| `import` | loads a module so you can use what is in it |
| `from` | with `import`, takes single names out of a module |
| `*` | after `import`, means "every public name" |
| `as` | gives the imported thing another name in your file |
| `modname.itemname` | the thing called `itemname` inside the module `modname` |
| `_` | at the start of a name, marks it as private to its module |
| `importlib.reload()`, `import importlib; importlib.reload(modulename)` | loads a module again after you changed its file |
| `sys` | a module about Python itself: its settings, the arguments it was given, its input and output |
| `sys.path` | the list of folders Python searches for modules |
| `sys.builtin_module_names` | the names of all modules that are part of the interpreter |
| `PYTHONPATH` | an environment variable listing extra folders to search for modules |
| `PATH` | the environment variable listing the folders the shell searches for commands |
| `site-packages` | the folder where modules you install are put |
| `site` | the module that adds `site-packages` to the search path when Python starts |
| `__pycache__` | the folder in which Python keeps compiled modules; you can ignore it |
| `.pyc`, `module.version.pyc` | a compiled module, which loads faster than the `.py` file |
| `-O` | an option for Python that leaves out assert statements; it is a capital letter O |
| `-OO` | like `-O`, and leaves out docstrings, the built-in descriptions, too |
| `compileall` | a module that compiles every Python file in a folder |
| `winreg` | a module for the Windows registry, where Windows keeps its settings |
| `sys.ps1` | the text of the `>>>` prompt; you can change it |
| `sys.ps2` | the text of the `...` prompt; you can change it |
| `dir()` | lists the names a module defines, or your own names if you give it none |
| `builtins` | the module that holds the names Python always has, such as `print` |
| `__init__.py` | the file that makes a folder a package; it runs when the package is imported and may be empty |
| `__all__` | a list of the names that `import *` should bring in |
| `try`, `except`, `finally` | the parts of a statement that deals with errors; chapter 8 explains them |
| `ImportError` | the error when an import cannot find or load something |
