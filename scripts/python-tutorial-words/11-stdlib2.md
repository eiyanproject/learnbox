### Terms

| Term | Meaning |
|---|---|
| **module** | a Python file whose functions and values other files can use |
| **abbreviated** | shortened |
| **nested** | placed one inside another |
| **container** | a value that holds other values, such as a list or a dictionary |
| **interpreter** | the program that reads Python code and runs it |
| **pretty printer** | a tool that lays data out over several lines so people can read it |
| **data structure** | a way to organise values, such as a list or a dictionary |
| **culture specific** | different from country to country |
| **attribute** | a value that belongs to something, reached with a dot |
| **group separator** | the sign between groups of digits, as in 1,234,567 |
| **templating**, **template** | filling values into a ready-made text with gaps |
| **syntax** | the rules for how something must be written |
| **end-user** | the person who uses the program, as opposed to its programmer |
| **placeholder** | a mark in a text that a value will replace |
| **identifier** | a name you choose in code |
| **alphanumeric** | letters and digits |
| **braces** | the signs `{` and `}` |
| **escaped** | written so that it stands for the sign itself, not for its special meaning |
| **dictionary** | a store that finds a value by its key |
| **keyword argument** | an argument given by name |
| **mail-merge** | sending one letter to many people, each with their own name filled in |
| **subclass**, **subclasses** | a class built on another one |
| **delimiter** | the sign that marks where something starts or ends |
| **batch** | many at once |
| **program logic** | the part that decides and calculates, as opposed to how results look |
| **binary**, **binary record** | stored as raw bytes, not as text |
| **variable length** | not always the same size |
| **header information** | the first bytes of a file, which describe what follows |
| **pack code** | a letter that says how a number is stored as bytes |
| **unsigned number**, **unsigned** | a number that cannot be negative |
| **little-endian** | stored with the smallest part of the number first |
| **byte order** | which end of a number is stored first |
| **byte**, **bytes** | the unit of memory: one byte is a number from 0 to 255 |
| **threading** | running several parts of a program at the same time |
| **thread** | one line of work inside a program; several can run side by side |
| **multi-threading**, **multi-threaded** | using several threads |
| **decoupling** | separating, so that one need not wait for the other |
| **sequentially dependent** | needing to run one after another |
| **responsiveness** | how quickly a program reacts to you |
| **in the background** | while the main program carries on |
| **I/O** | input/output: reading and writing, for example files or the network |
| **in parallel** | at the same time |
| **synchronization primitive** | a basic tool that makes threads wait for each other |
| **lock** | lets only one thread at a time go past |
| **event** | a signal that one thread sends and others wait for |
| **condition variable** | lets a thread wait until something has become true |
| **semaphore** | lets a fixed number of threads go past at once |
| **resource** | something threads share, such as a file |
| **inter-thread communication** | threads handing data to each other |
| **logging** | writing down what a program does while it runs |
| **suppressed** | left out, not shown |
| **standard error** | the separate way out for warnings and errors, usually the screen |
| **routing** | sending each message to the right place |
| **datagram** | a small message sent over a network without checking that it arrives |
| **socket** | one end of a network connection between two programs |
| **HTTP Server** | a program that answers web requests |
| **priority** | how important a message is |
| **configuration file** | a file of settings that a program reads when it starts |
| **weak reference** | a link to an object that does not keep the object alive |
| **reference** | a link to an object, for example from a variable |
| **automatic memory management** | Python frees memory by itself when nothing uses it |
| **reference counting** | counting the links to each object and freeing it when none are left |
| **garbage collection** | finding and freeing objects that only refer to each other |
| **cycle** | objects that refer to each other in a ring |
| **freed** | given back, so it can be used again |
| **callback** | a function you hand over to be called later, when something happens |
| **caching** | keeping a finished result so the work need not be repeated |
| **trade-off** | gaining one thing by giving up another |
| **homogeneous** | all of the same kind |
| **typecode** | a letter that says which kind of number an array holds |
| **array** | a row of numbers of one kind, stored close together |
| **lookup** | finding an item by its position |
| **queue** | a waiting line: the first item in is the first out |
| **breadth first tree search**, **breadth first tree searches** | a search that looks at everything near the start before going deeper |
| **heap** | a list arranged so that the smallest item is always first |
| **sort** | put in order |
| **decimal floating-point** | numbers stored in tenths, as people write them, so 0.1 is exact |
| **binary floating point** | numbers stored in halves, as computers do, so 0.1 is only very close |
| **precision** | how many digits are kept |
| **rounding** | replacing a number by a near one with fewer digits |
| **regulatory requirement** | a rule set by law or an authority |
| **significant decimal places** | digits that carry information, including zeros at the end such as in 0.70 |
| **multiplicand** | a number that is being multiplied |
| **modulo** | the remainder of a division |
| **equality test** | checking whether two values are equal |

### Names and signs

| Name | What it means |
|---|---|
| `repr()` | turns a value into text as you would write it in code |
| `reprlib` | a module whose `repr()` shortens long values |
| `pprint` | the module that prints large data over several tidy lines |
| `textwrap` | the module that breaks text into lines of a given width |
| `locale` | the module for each country's way of writing numbers and dates |
| `string` | a module with extra tools for text |
| `Template` | a kind of text with gaps marked by `$` |
| `$` | starts a gap in a template |
| `$$` | stands for one ordinary dollar sign |
| `substitute()` | fills the gaps, and stops with an error if a value is missing |
| `safe_substitute()` | fills the gaps it can and leaves the others as they are |
| `struct` | the module that turns numbers into raw bytes and back |
| `pack()` | turns values into bytes |
| `unpack()` | turns bytes back into values |
| `zipfile` | the module for reading and making `.zip` files |
| `"H"` | a whole number stored in two bytes, 0 to 65535 |
| `"I"` | a whole number stored in four bytes, 0 to about 4.3 billion |
| `"<"` | smallest part first, in standard sizes |
| `threading` | the module for running several threads |
| `queue` | the module with safe waiting lines for handing work between threads |
| `Queue` | one such waiting line |
| `sys.stderr` | the standard error output as a file object |
| `DEBUG` | the lowest level: details for finding mistakes |
| `INFO` | normal progress |
| `WARNING` | something unexpected, but the program goes on |
| `ERROR` | something failed |
| `CRITICAL` | the program may not be able to go on |
| `weakref` | the module for weak references |
| `collections` | a module with more container types |
| `deque` | a list-like type that is fast at both ends; say "deck" |
| `bisect` | the module for finding and inserting in a list that is already in order |
| `heapq` | the module that keeps the smallest item of a list first |
| `decimal` | the module for exact decimal numbers |
| `Decimal` | a number that stores decimals such as 0.1 exactly |
| `float` | Python's usual type for numbers with a decimal point |
| `KeyError` | the error when a key is not in the dictionary |
