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
