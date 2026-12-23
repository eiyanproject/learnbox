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
