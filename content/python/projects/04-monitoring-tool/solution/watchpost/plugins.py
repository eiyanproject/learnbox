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
    modules, errors = {}, {}
    for path in sorted(Path(folder).glob("*.py")):
        if path.name.startswith("_"):
            continue
        spec = importlib.util.spec_from_file_location(f"plugins.{path.stem}", path)
        module = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(module)  # runs the file
        except Exception as e:  # broad on purpose: a plugin can fail any way
            errors[path.stem] = f"{type(e).__name__}: {e}"
        else:
            modules[path.stem] = module
    return modules, errors
