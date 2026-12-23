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
