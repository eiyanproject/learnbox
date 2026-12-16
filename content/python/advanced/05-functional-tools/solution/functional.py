import functools
import operator


def compose(*funcs):
    # Fold the functions into one, starting from "do nothing", so compose()
    # with no functions returns its argument. g(f(x)) keeps left-to-right order.
    return functools.reduce(lambda f, g: lambda x: g(f(x)), funcs, lambda x: x)


# A partial, not a def or lambda: it shows its settings and can be pickled.
parse_bits = functools.partial(int, base=2)


# The undecorated version is the fallback: any type not registered.
@functools.singledispatch
def to_json_like(value):
    raise TypeError(f"cannot convert {type(value).__name__}")


@to_json_like.register
def _(value: dict):
    # Calling to_json_like on each value handles nesting at any depth.
    items = ", ".join(f"{to_json_like(str(k))}: {to_json_like(v)}" for k, v in sorted(value.items()))
    return "{" + items + "}"


@to_json_like.register
def _(value: list):
    return "[" + ", ".join(to_json_like(v) for v in value) + "]"


@to_json_like.register
def _(value: str):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


@to_json_like.register(int)
@to_json_like.register(float)
def _(value):
    return repr(value)


# bool is a subclass of int; this more specific registration wins for it.
@to_json_like.register
def _(value: bool):
    return "true" if value else "false"


# None is not a class, so register its type.
@to_json_like.register(type(None))
def _(value):
    return "null"


def by_fields(*names):
    return operator.attrgetter(*names)


class Report:
    def __init__(self, rows):
        self.rows = rows
        self.computations = 0

    @functools.cached_property
    def summary(self):
        self.computations += 1  # runs only on the first read, or after del
        return {"count": len(self.rows), "total": sum(self.rows)}
