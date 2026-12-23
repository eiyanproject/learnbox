### Terms

| Term | Meaning |
|---|---|
| **syntax error**, **parsing error** | the code breaks the rules of the language, so Python cannot run it |
| **syntactically** | according to the rules for how code must be written |
| **exception** | an error that happens while a program runs, which the program can deal with |
| **parser** | the part of Python that reads your code and works out its structure |
| **offending line** | the line that caused the problem |
| **execution**, **execute**, **executed** | running |
| **fatal** | ending the program |
| **handled**, **handle**, **handling** | caught and dealt with, so the program can go on |
| **handler**, **exception handler** | the `except` part that deals with an exception |
| **built-in exception**, **builtin exception** | a kind of exception that comes with Python |
| **user-defined exception** | a kind of exception you make yourself |
| **identifier** | a name in code |
| **reserved keyword** | a word that belongs to the language, such as `if`; you cannot use it as a name |
| **convention** | a habit people agree on; Python does not enforce it |
| **stack traceback**, **traceback** | the report that shows which calls led to the error; read its last line first |
| **standard input** | where a program reads its input from, usually the keyboard |
| **interrupt**, **interruption** | stopping a running program from the keyboard |
| **raise**, **raised**, **raising** | report an error, which stops the normal flow until something handles it |
| **re-raise**, **re-raised**, **reraised** | report the same exception again, after looking at it |
| **try clause** | the lines between `try` and `except`, which may go wrong |
| **except clause** | an `except` line and the lines under it, which run when a matching error happens |
| **else clause** | the lines that run when the `try` lines caused no exception |
| **clause** | one part of a longer statement |
| **unhandled exception** | an exception that nothing caught; it ends the program |
| **class**, **classes** | a design for a kind of object; every kind of exception is a class |
| **instance** | one object made from a class |
| **derived class** | a class built on another one, which it extends |
| **derived**, **derives** | built on another class |
| **base class** | the class that another one is built on |
| **subclass**, **subclasses** | a class built on another one |
| **arguments** | the values handed to something; an exception stores the ones it was given, usually a message |
| **attribute** | a value that belongs to an object, reached with a dot |
| **bound** | tied: the name now refers to that value |
| **wildcard** | something that fits everything |
| **propagate** | move on outward, from call to call, until something handles it |
| **log** | write a note about what happened, for someone to read later |
| **caller** | the code that called this function |
| **instantiated** | made into an object |
| **constructor** | the call that makes a new object from a class |
| **exception chaining**, **chaining** | keeping the first exception attached to a second one, so the report shows both |
| **direct consequence** | caused by it |
| **idiom** | a usual way of writing something |
| **clean-up action** | work that must be done at the end, such as closing a file |
| **compiler** | the part of Python that turns your code into a form it can run |
| **PEP 765** | a numbered document that proposes a change to Python; PEP stands for Python Enhancement Proposal |
| **external resource** | something outside the program that it borrows, such as a file or a connection |
| **indeterminate** | not known |
| **concurrency framework** | a library for doing several tasks at the same time |
| **in parallel** | at the same time |
| **exception group** | one exception that carries several others inside it |
| **nested** | placed inside another of the same kind |
| **initialized** | set up with starting values |
| **rendering** | the way something is written out for you to see |

### Names

| Name | What it means |
|---|---|
| `<stdin>` | the "file name" Python shows for code you typed at the prompt; short for standard input |
| `try` | runs code that may go wrong |
| `except` | says which kind of error to catch and what to do then |
| `else` | after `try`, runs when no exception happened |
| `finally` | runs at the end in every case |
| `raise` | reports an error on purpose; alone, it reports the current one again |
| `from` | after `raise`, names the exception that caused this one |
| `from None` | after `raise`, hides the first exception from the report |
| `except*` | catches only the matching exceptions inside a group; the others go on |
| `with` | uses something, such as a file, and cleans it up at the end, even after an error |
| `__str__()` | the method that gives an object's text; `print()` uses it |
| `.args` | the values stored in an exception |
| `add_note(note)` | adds a line of explanation to an exception |
| `break` | leaves the loop at once |
| `continue` | goes on with the next pass of the loop |
| `return` | ends the function and hands back a value |
| `sys.exit()` | ends the program |

### Errors

| Error | Means |
|---|---|
| `ZeroDivisionError` | a number was divided by zero |
| `NameError` | a name was used that has no value yet; often a typing mistake |
| `TypeError` | the value is of the wrong kind for this operation |
| `KeyboardInterrupt` | someone pressed Control-C to stop the program |
| `BaseException` | the base class of every exception |
| `Exception` | the base class of all exceptions that a program would normally handle |
| `SystemExit` | raised by `sys.exit()` to end the program |
| `ExceptionGroup` | holds several exceptions, so they can be raised together |
| `SyntaxWarning` | a warning about code that is allowed but is probably a mistake |
