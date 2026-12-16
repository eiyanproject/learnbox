---
title: A plugin architecture
summary: Discover and load modules at runtime with importlib, validate them against a Protocol, and isolate failures so one bad plugin cannot break the app.
order: 9
files: [drills.py, loader.py, plugins/shout.py, plugins/reverse.py]
run: python loader.py
hints:
  - "Each function matches one section: `discover` is *Discovering plugins*, `load_module` is the three `importlib` steps, `TextPlugin` is *Defining the contract*, and `load_plugins` adds *Failure isolation* around them. Finish the two plugin files too."
  - "`discover(folder)`: `sorted(p for p in Path(folder).glob(\"*.py\") if not p.name.startswith(\"_\"))`."
  - "`load_module(path)`: `spec = importlib.util.spec_from_file_location(f\"plugins.{path.stem}\", path)`, `module = importlib.util.module_from_spec(spec)`, `spec.loader.exec_module(module)`, return it."
  - "`load_plugins`: for each path, `try:` load it, and on `except Exception as e:` set `errors[path.stem] = f\"{type(e).__name__}: {e}\"` and `continue`. Then `plugin = getattr(module, \"plugin\", None)`; store it under `plugin.name` if `isinstance(plugin, TextPlugin)`, else record an error."
  - "`run_pipeline(text, plugins, order)`: `for name in order: text = plugins[name].transform(text)`, then `return text`. An unknown name raises `KeyError` by itself."
---

## What you'll learn

Editors, test runners and site generators grow new features when you drop
a file into a folder. This lesson builds that: a host that finds, loads and
checks plugins, and survives broken ones.

After this lesson you can:

- find plugin files with `Path.glob` in a fixed order;
- load a Python file chosen at run time with `importlib.util`;
- check that a plugin has the expected shape with a runtime-checkable
  `Protocol`;
- keep one broken plugin from stopping the rest, and report what went
  wrong.

Builds on: Beginner lesson 11, *Files and data* (paths), Intermediate
lesson 8, *Modules and packages*, and Advanced lesson 4, *Type hints and
protocols*.

This lesson covers plugins loaded from a folder you control. It does not
cover running untrusted code safely; *Security note* says why that needs a
separate process.

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **plugin** | a file that extends a program without editing it |
| **plugin architecture** | the host discovers plugin files, loads them while it runs, checks them, and survives broken ones |
| **host** | the program that loads the plugins |
| **discover** | find the plugin files, here a directory listing |
| **glob pattern** | a file-name pattern such as `*.py` |
| **private file** | one whose name starts with `_`, skipped by convention |
| **stem** | a file name without its extension |
| **module spec** | a description of a module to load: its name and where its code is |
| **runtime loading** | loading a file chosen while the program runs, not written into an `import` |
| **entry point** | a package's declaration "I provide a plugin for this app", listed by the host |
| **contract** | what each plugin must provide: an object `plugin` with `name` and `transform` |
| **Protocol** | an interface checked by shape, not inheritance (structural typing) |
| **failure isolation** | one broken plugin means one missing feature, not a crashed program |
| **boundary** | where your code meets code you do not control; the right place for a broad `except` |
| **sandboxing** | restricting what code can do; impossible for a Python module inside Python |
| **pipeline** | applying plugins one after another, each to the result of the one before |

### Python names and functions

| Name | What it does |
|---|---|
| `Path(folder).glob("*.py")` | every `.py` file in the folder |
| `p.name.startswith("_")`, `p.stem` | the private-file check; the name without `.py` |
| `tempfile.mkdtemp()` | an empty scratch folder |
| `importlib.util.spec_from_file_location(name, path)` | a module spec for that file |
| `importlib.util.module_from_spec(spec)` | a new, empty module |
| `spec.loader.exec_module(module)` | runs the file's code inside the module |
| `importlib.import_module("pkg.mod")` | `import` with the name as a string |
| `importlib.metadata.entry_points(group=...)` | the plugins installed packages advertise |
| `@runtime_checkable class TextPlugin(Protocol):` | the contract, checkable with `isinstance` (attributes exist; signatures are not checked) |
| `getattr(module, "plugin")`, `hasattr` | reads or checks the module's `plugin` |
| `except Exception as e:` | catches any ordinary error at the boundary (Ctrl+C still gets through) |
| `f"{type(e).__name__}: {e}"` | an error string such as `RuntimeError: boom at import` |
| `text[::-1]`, `text.upper()` | reversed text; upper case |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python loader.py` | loads the plugins and runs the pipeline |

### Errors

| Error | Means |
|---|---|
| `SyntaxError` | a plugin file that is not valid Python |
| `RuntimeError` | an example of a plugin raising at import |
| `KeyError` | an unknown plugin name in the pipeline order |
| `AttributeError` | a module with no `plugin` attribute |

---

Many programs are extended by dropping a file into a folder: editors,
static site generators, test runners, CI tools. Nobody edits the program
itself; it notices the new file and picks up what it offers. This is a
**plugin architecture**. The host program **discovers** the files and
**loads** them as modules while it runs. It checks they provide what it
expects, and keeps going if one of them is broken.

Each of those steps uses something from earlier in the course. Paths come
from Beginner lesson 11, modules from Intermediate lesson 8, and protocols
from Advanced lesson 4. Exception handling at a boundary is new here.

## Discovering plugins

Discovery is a directory listing. `Path.glob("*.py")` finds every file in
a folder matching a pattern, here every `.py` file. Files whose names start
with `_`, such as `__init__.py` or `_helpers.py`, are private by convention
and skipped. The operating system lists files in no guaranteed order.
Sorting the result makes the load order the same on every machine:

```pycon
>>> from pathlib import Path
>>> import tempfile
>>> folder = Path(tempfile.mkdtemp())            # an empty scratch folder
>>> for name in ["b.py", "a.py", "_private.py", "notes.txt"]:
...     _ = (folder / name).write_text("")
...
>>> sorted(p.name for p in folder.glob("*.py") if not p.name.startswith("_"))
['a.py', 'b.py']
```

## Loading a module from a path

`import name` only finds modules in the folders on `sys.path`
(Intermediate lesson 8). The name must also be known when you write the
code. To load any file, chosen while the program runs, use `importlib`
directly:

```python
import importlib.util
from pathlib import Path

def load_module(path: Path):
    spec = importlib.util.spec_from_file_location(f"plugins.{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)        # runs the file's top-level code
    return module
```

The three steps are what `import` does internally, done by hand:

1. `spec_from_file_location(name, path)` creates a **module spec**: a
   description of the module to load, with the name it will have and where
   its code is. The name here is `plugins.` plus the file's stem, its name
   without `.py`.
2. `module_from_spec(spec)` creates a new, empty module object.
3. `spec.loader.exec_module(module)` runs the file's code inside that
   module, top to bottom, the way an import would. Whatever the file
   defines becomes an attribute of the module.

```pycon
>>> _ = (folder / "answer.py").write_text("VALUE = 6 * 7\n")
>>> import importlib.util
>>> spec = importlib.util.spec_from_file_location("plugins.answer", folder / "answer.py")
>>> module = importlib.util.module_from_spec(spec)
>>> spec.loader.exec_module(module)
>>> module.VALUE
42
```

Because the file is run, every error in it surfaces at step 3: a syntax
error, or an exception raised by its top-level code.

> Try it: write a file `greet.py` containing `def hello(): return "hi"` to
> the scratch folder, load it the same way, and call `module.hello()`.
> What is `module.__name__`?

Some modules **are** importable by name: installed packages, or a package
directory on `sys.path`. For those, `importlib.import_module("myapp.plugins.csv")`
is shorter: it is `import` with the name given as a string.

Installed packages advertise plugins through **entry points**. A package
declares in its `pyproject.toml` "I provide a plugin for `myapp`". The host
lists them with `importlib.metadata.entry_points(group="myapp.plugins")`.
That is how pytest finds its plugins, without any of them living in one
shared folder.

::drill 1

## Defining the contract

Tell plugin authors exactly what to provide. A `Protocol` documents it and
lets you check it at runtime:

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class TextPlugin(Protocol):
    name: str
    def transform(self, text: str) -> str: ...
```

The contract in words: each plugin module exposes an object called
`plugin`. It has a `name` attribute, a string, and a `transform` method
that takes text and returns text. Plugins do not need to import or inherit
anything from the host. Matching the shape is enough: structural typing,
from Advanced lesson 4.

`isinstance(obj, TextPlugin)` with a runtime-checkable protocol checks that
the attributes and methods **exist**. It cannot check signatures or types.
So a `transform` that takes the wrong arguments still passes; check what
matters to you separately:

```pycon
>>> from typing import Protocol, runtime_checkable
>>> @runtime_checkable
... class TextPlugin(Protocol):
...     name: str
...     def transform(self, text: str) -> str: ...
...
>>> class Upper:
...     name = "upper"
...     def transform(self, text):
...         return text.upper()
...
>>> isinstance(Upper(), TextPlugin)
True
>>> isinstance("not a plugin", TextPlugin)      # a str has no transform
False
```

> Try it: predict `isinstance(Upper, TextPlugin)`, passing the class
> instead of an instance. Then define a class with a `transform` method but
> no `name`, and predict whether its instance passes.

## Failure isolation

Loading a plugin runs someone else's code. It can have syntax errors, raise
at import, or provide the wrong thing. None of that should stop the
application. One broken plugin should mean one missing feature and a clear
message, not a program that refuses to start.

```python
errors = {}
try:
    module = load_module(path)
except Exception as e:           # deliberately broad: this is a boundary
    errors[path.stem] = f"{type(e).__name__}: {e}"
```

Elsewhere in this course the advice has been to catch the specific
exception you expect. Here you cannot know what to expect: a plugin can
fail in any way at all. Catching broadly is right **at a boundary** like
this, where your code meets code you do not control. The failure must still
be recorded and reported, not swallowed. `except Exception` still lets
Ctrl+C through, which derives from `BaseException`. Recording
`type(e).__name__` along with the message gives errors like
`RuntimeError: boom at import`. They tell the plugin's author what kind of
failure it was, and why.

::drill 2

```pycon
>>> _ = (folder / "raises.py").write_text("raise RuntimeError('boom at import')\n")
>>> spec = importlib.util.spec_from_file_location("plugins.raises", folder / "raises.py")
>>> try:
...     spec.loader.exec_module(importlib.util.module_from_spec(spec))
... except Exception as e:
...     print(f"{type(e).__name__}: {e}")
...
RuntimeError: boom at import
```

## Security note

> Try it: write `"def broken(:\n"` to `syntax.py` in the scratch folder,
> load it inside the same `try`, and predict the first word printed.

Loading a plugin runs its code with your program's permissions. It can
read and delete your files, open network connections: anything your
program could do. Only load plugins from locations you control. There is
no sandboxing a Python module from inside Python. If untrusted code must
run, it needs a separate, restricted process or machine.

## Your turn

The workspace has `loader.py` and a `plugins/` folder. The tests add
folders of their own, with plugins that work and plugins broken in each of
the ways *Failure isolation* lists.

- `TextPlugin` is a runtime-checkable `Protocol` with `name: str` and
  `transform(text) -> str`.
- `discover(folder)` returns the sorted `.py` paths in the folder. It skips
  names that start with `_`, and any file that is not `.py`.
- `load_module(path)` loads one file as a module with `importlib.util`, and
  returns the module.
- `load_plugins(folder)` returns two dicts, `(plugins, errors)`:
  - `plugins` maps each `plugin.name` to the plugin object;
  - `errors` maps a file's stem to an error string for every file that
    failed to load, has no `plugin` attribute, or whose `plugin` does not
    satisfy `TextPlugin`.

  For a file that raised, the string starts with the exception's class name
  and contains its message, such as `"RuntimeError: boom at import"`. A
  syntax error gives a string starting with `SyntaxError`. A broken file
  must not stop the others from loading.
- `run_pipeline(text, plugins, order)` applies the plugins named in
  `order`, one after another, each to the result of the one before. It
  returns the final text. An empty `order` returns the text unchanged; an
  unknown name raises `KeyError`.
- Finish `plugins/shout.py`, named `"shout"`, which upper-cases the text
  and adds `!`. Finish `plugins/reverse.py`, named `"reverse"`, which
  reverses the text. So `"hello"` through `["reverse", "shout"]` returns
  `"OLLEH!"`.

Press **Run** to load the bundled plugins and run the pipeline, then
press **Check**. You pass when every test passes.

## Key points

- Discover plugins with `Path.glob("*.py")`, skip `_` names, and sort
  for a fixed load order.
- `spec_from_file_location`, `module_from_spec` and `exec_module` load a
  file chosen at run time; errors in it surface at `exec_module`.
- A runtime-checkable `Protocol` checks that a plugin has the right
  attributes, not their signatures.
- At a boundary, catch `Exception`, record `type(e).__name__` and the
  message, and carry on; only load plugins from places you control.

Next: lesson 10, *Capstone: a persistent key-value store*, brings the
Pro track together in one larger program.
