def total(*numbers, start=0):
    # numbers is a tuple, possibly empty; sum(()) is 0, so total() is start.
    return start + sum(numbers)


def describe(name, **attributes):
    if not attributes:
        return name  # no brackets at all when there is nothing to list
    # Sort the keys so the output does not depend on the call's order.
    parts = ", ".join(f"{key}={attributes[key]}" for key in sorted(attributes))
    return f"{name} ({parts})"


def make_tag(tag, text, *, cls=None, id=None):
    # The bare * makes cls and id keyword-only: make_tag("p", "hi", "note")
    # is a TypeError instead of a silent mistake.
    attrs = ""
    if cls is not None:
        attrs += f' class="{cls}"'
    if id is not None:
        attrs += f' id="{id}"'
    return f"<{tag}{attrs}>{text}</{tag}>"


def apply_all(funcs, value):
    # f is each function in turn; f(value) calls it.
    return [f(value) for f in funcs]


def sort_people(people):
    # sorted returns a new list, so the caller's list is left alone.
    # -age sorts oldest first; the name breaks ties in normal order.
    return sorted(people, key=lambda p: (-p[1], p[0]))
