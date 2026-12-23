"""Loading the plugins folder."""
import importlib.util
from pathlib import Path


def load_plugins(folder) -> tuple[dict, dict[str, str]]:
    """Run every plugin file in the folder.

    A plugin is a .py file whose name does not start with "_". Load them in
    order of name, each as a module called "plugins.<name without .py>".

    Return two dictionaries, both by name without .py:
      the modules that loaded     {"http": <module>}
      what went wrong with others {"broken": "RuntimeError: some text"}

    One broken plugin must not stop the rest.

    Practises: Pro 9, A plugin architecture.
    """
    raise NotImplementedError("load_plugins() in watchpost/plugins.py")
