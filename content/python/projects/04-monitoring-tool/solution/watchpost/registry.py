"""Which class checks which kind of service."""
from collections.abc import Callable

from watchpost.models import Service


class Registry:
    def __init__(self) -> None:
        self.kinds: dict[str, type] = {}

    def register(self, kind: str) -> Callable[[type], type]:
        """A decorator that adds a class to self.kinds under the name `kind`.

            @registry.register("http")
            class HttpCheck: ...

        The class itself comes back unchanged. Raise ValueError when another
        class already has that kind. The same class twice is allowed.

        Practises: Pro 9, A plugin architecture, and Intermediate 3,
        Decorators.
        """
        def add(cls):
            if self.kinds.get(kind, cls) is not cls:
                raise ValueError(f"kind {kind!r} is already {self.kinds[kind].__name__}")
            self.kinds[kind] = cls
            return cls  # or the class's name would end up as None
        return add

    def create(self, service: Service):
        """Make the check for a service."""
        if service.kind not in self.kinds:
            known = ", ".join(sorted(self.kinds)) or "none"
            raise ValueError(f"no plugin for kind {service.kind!r} (known: {known})")
        return self.kinds[service.kind](service)


registry = Registry()  # the one the plugins add themselves to
