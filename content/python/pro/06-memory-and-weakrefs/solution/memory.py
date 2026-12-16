import tracemalloc
import weakref


class ImageCache:
    def __init__(self, loader):
        self.loader = loader
        self.loads = 0
        # Values held weakly: an entry vanishes once nobody else uses it.
        self._items = weakref.WeakValueDictionary()

    def get(self, key):
        # One .get into a local, not `in` then [key]: the entry could vanish
        # between the two. The local name also keeps the object alive.
        item = self._items.get(key)
        if item is None:
            item = self.loader(key)
            self._items[key] = item
            self.loads += 1
        return item


class Node:
    def __init__(self, name, parent=None):
        self.name = name
        self._parent = None
        self.parent = parent  # goes through the setter, so it is weak too
        self.children = []

    @property
    def parent(self):
        # Calling a weak reference gives the object, or None once it is freed.
        return self._parent() if self._parent is not None else None

    @parent.setter
    def parent(self, node):
        self._parent = weakref.ref(node) if node is not None else None

    def add(self, child):
        child.parent = self
        self.children.append(child)
        return child


def track_cleanup(obj, log, label):
    # The callback mentions log and label, never obj, so obj can still die.
    weakref.finalize(obj, log.append, label)


def peak_allocation(func):
    tracemalloc.start()
    try:
        func()
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()  # stop tracing even if func raises
    return peak
