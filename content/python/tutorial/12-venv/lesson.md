---
title: "12. Virtual Environments and Packages"
summary: "Introduction; Creating Virtual Environments; Managing Packages with pip"
order: 12
files: ["try.py"]
run: "python -i try.py"
source: "[12. Virtual Environments and Packages](https://docs.python.org/3/tutorial/venv.html) from the Python 3.15.3 documentation, © 2001 Python Software Foundation, under the [PSF License Version 2](https://docs.python.org/3/license.html). Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."
---

## Chapter 0: the words in this lesson

The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it).

### Terms

| Term | Meaning |
|---|---|
| **package** | code by other people that you can install; in Python, a folder of modules |
| **module** | a Python file whose functions and values other files can use |
| **standard library** | the large set of modules that comes with Python |
| **library** | ready-made code that your program can use |
| **obsolete** | old and replaced by something newer |
| **interface** | the functions and names a library offers |
| **in conflict** | impossible to satisfy both at once |
| **virtual environment** | a folder with its own Python and its own installed packages, separate from every other project |
| **self-contained** | complete by itself |
| **directory tree** | a folder with everything inside it |
| **directory**, **directories** | a folder |
| **directory path** | the text that says where a folder is, such as `projects/tutorial-env` |
| **upgraded**, **upgrade** | changed to a newer version |
| **script** | a file that you run as a program |
| **interpreter** | the program that reads Python code and runs it |
| **hidden** | not shown in a normal file list, because the name starts with a dot |
| **shell** | the program in the terminal that reads your commands and runs them |
| **bash** | the usual shell on Linux; csh and fish are others |
| **csh**, **fish** | two other shells |
| **environment variable** | a named setting that the shell hands to the programs it starts |
| **tooling** | the programs that help you write other programs |
| **activate**, **activating**, **activated** | make this terminal use the environment's Python and packages |
| **deactivate** | go back to the computer's own Python |
| **prompt** | the text the shell shows when it is ready for a command |
| **incompatible** | not able to work together |
| **pip** | Python's program for installing packages |
| **Python Package Index** | the website pypi.org, where people publish Python packages |
| **subcommand** | a word after a command that says which of its jobs to do: `install` in `pip install` |
| **version control** | a system, such as Git, that keeps every earlier version of your files |
| **committed** | saved as a version in version control |
| **shipped** | sent out to users |

### Names and commands

| Name | What it means |
|---|---|
| `venv` | the module that makes virtual environments; you run it with `python -m venv` and a folder name |
| `--version` | an option that prints which version of Python this is |
| `python3.12` | the command for one exact version of Python |
| `tutorial-env` | the example's folder name; you can choose any name |
| `.venv` | the usual folder name for a virtual environment |
| `.env` | a file of settings that some tools read; not the same as `.venv` |
| `activate.csh`, `activate.fish` | the activate scripts for two other shells |
| `PYTHONPATH` | an environment variable listing extra folders in which Python looks for modules |
| `unset PYTHONPATH` | removes that variable in this terminal |
| `python` | the command that starts the interpreter |
| `pip` | Python's program for installing packages |
| `==` | after a package name, asks for exactly this version: `requests==2.6.0` |
| `python -m pip install` | installs a package. The `-m` tells Python to run the module `pip` as a program |
| `python -m pip install --upgrade` | installs the newest version over an older one |
| `python -m pip uninstall` | removes a package |
| `python -m pip show` | shows details of one package |
| `python -m pip list` | lists every installed package |
| `python -m pip freeze` | lists every installed package with its exact version |
| `requirements.txt` | a text file listing the packages a project needs |
| `install -r` | installs everything listed in a file; the "r" stands for "requirements" |

---

## 12.1. Introduction

Python applications will often use packages and modules that don’t come as part of the standard library.  Applications will sometimes need a specific version of a library, because the application may require that a particular bug has been fixed or the application may be written using an obsolete version of the library’s interface.

This means it may not be possible for one Python installation to meet the requirements of every application.  If application A needs version 1.0 of a particular module but application B needs version 2.0, then the requirements are in conflict and installing either version 1.0 or 2.0 will leave one application unable to run.

The solution for this problem is to create a [virtual environment](<https://docs.python.org/3/glossary.html#term-virtual-environment>), a self-contained directory tree that contains a Python installation for a particular version of Python, plus a number of additional packages.

Different applications can then use different virtual environments. To resolve the earlier example of conflicting requirements, application A can have its own virtual environment with version 1.0 installed while application B has another virtual environment with version 2.0. If application B requires a library be upgraded to version 3.0, this will not affect application A’s environment.

## 12.2. Creating Virtual Environments

The module used to create and manage virtual environments is called [`venv`](<https://docs.python.org/3/library/venv.html#module-venv>).  [`venv`](<https://docs.python.org/3/library/venv.html#module-venv>) will install the Python version from which the command was run (as reported by the [`--version`](<https://docs.python.org/3/using/cmdline.html#cmdoption-version>) option). For instance, executing the command with `python3.12` will install version 3.12.

To create a virtual environment, decide upon a directory where you want to place it, and run the [`venv`](<https://docs.python.org/3/library/venv.html#module-venv>) module as a script with the directory path:

```python
python -m venv tutorial-env
```

This will create the `tutorial-env` directory if it doesn’t exist, and also create directories inside it containing a copy of the Python interpreter and various supporting files.

A common directory location for a virtual environment is `.venv`. This name keeps the directory typically hidden in your shell and thus out of the way while giving it a name that explains why the directory exists. It also prevents clashing with `.env` environment variable definition files that some tooling supports.

Once you’ve created a virtual environment, you may activate it.

On Windows, run:

```python
tutorial-env\Scripts\activate
```

On Unix or MacOS, run:

```python
source tutorial-env/bin/activate
```

(This script is written for the bash shell.  If you use the **csh** or **fish** shells, there are alternate `activate.csh` and `activate.fish` scripts you should use instead.)

Activating the virtual environment will change your shell’s prompt to show what virtual environment you’re using, and modify the environment so that running `python` will get you that particular version and installation of Python. For example:

```console
$ source ~/envs/tutorial-env/bin/activate
(tutorial-env) $ python
Python 3.5.1 (default, May  6 2016, 10:59:36)
  ...
>>> import sys
>>> sys.path
['', '/usr/local/lib/python35.zip', ...,
'~/envs/tutorial-env/lib/python3.5/site-packages']
>>>
```

Note that the activated virtual environment does not alter the `PYTHONPATH` variable in any way. This may lead to unexpected results if the path includes references to code which is incompatible with the Python version the virtual environment is using. The best practice is to `unset PYTHONPATH` in bash or the equivalent for the shell you are using.

To deactivate a virtual environment, type:

```python
deactivate
```

into the terminal.

## 12.3. Managing Packages with pip

You can install, upgrade, and remove packages using a program called **pip**.  By default `pip` will install packages from the [Python Package Index](<https://pypi.org>).  You can browse the Python Package Index by going to it in your web browser.

`pip` has a number of subcommands: “install”, “uninstall”, “freeze”, etc.  (Consult the [Installing Python modules](<https://docs.python.org/3/installing/index.html#installing-index>) guide for complete documentation for `pip`.)

You can install the latest version of a package by specifying a package’s name:

```console
(tutorial-env) $ python -m pip install novas
Collecting novas
  Downloading novas-3.1.1.3.tar.gz (136kB)
Installing collected packages: novas
  Running setup.py install for novas
Successfully installed novas-3.1.1.3
```

You can also install a specific version of a package by giving the package name  followed by `==` and the version number:

```console
(tutorial-env) $ python -m pip install requests==2.6.0
Collecting requests==2.6.0
  Using cached requests-2.6.0-py2.py3-none-any.whl
Installing collected packages: requests
Successfully installed requests-2.6.0
```

If you re-run this command, `pip` will notice that the requested version is already installed and do nothing.  You can supply a different version number to get that version, or you can run `python -m pip install --upgrade` to upgrade the package to the latest version:

```console
(tutorial-env) $ python -m pip install --upgrade requests
Collecting requests
Installing collected packages: requests
  Found existing installation: requests 2.6.0
    Uninstalling requests-2.6.0:
      Successfully uninstalled requests-2.6.0
Successfully installed requests-2.7.0
```

`python -m pip uninstall` followed by one or more package names will remove the packages from the virtual environment.

`python -m pip show` will display information about a particular package:

```console
(tutorial-env) $ python -m pip show requests
---
Metadata-Version: 2.0
Name: requests
Version: 2.7.0
Summary: Python HTTP for Humans.
Home-page: http://python-requests.org
Author: Kenneth Reitz
Author-email: me@kennethreitz.com
License: Apache 2.0
Location: /Users/akuchling/envs/tutorial-env/lib/python3.4/site-packages
Requires:
```

`python -m pip list` will display all of the packages installed in the virtual environment:

```console
(tutorial-env) $ python -m pip list
novas (3.1.1.3)
numpy (1.9.2)
pip (7.0.3)
requests (2.7.0)
setuptools (16.0)
```

`python -m pip freeze` will produce a similar list of the installed packages, but the output uses the format that `python -m pip install` expects. A common convention is to put this list in a `requirements.txt` file:

```console
(tutorial-env) $ python -m pip freeze > requirements.txt
(tutorial-env) $ cat requirements.txt
novas==3.1.1.3
numpy==1.9.2
requests==2.7.0
```

The `requirements.txt` can then be committed to version control and shipped as part of an application.  Users can then install all the necessary packages with `install -r`:

```console
(tutorial-env) $ python -m pip install -r requirements.txt
Collecting novas==3.1.1.3 (from -r requirements.txt (line 1))
  ...
Collecting numpy==1.9.2 (from -r requirements.txt (line 2))
  ...
Collecting requests==2.7.0 (from -r requirements.txt (line 3))
  ...
Installing collected packages: novas, numpy, requests
  Running setup.py install for novas
Successfully installed novas-3.1.1.3 numpy-1.9.2 requests-2.7.0
```

`pip` has many more options.  Consult the [Installing Python modules](<https://docs.python.org/3/installing/index.html#installing-index>) guide for complete documentation for `pip`.  When you’ve written a package and want to make it available on the Python Package Index, consult the [Python packaging user guide](<https://packaging.python.org/en/latest/tutorials/packaging-projects/>).
