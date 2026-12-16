import gc
import weakref

from memory import ImageCache, Node, peak_allocation, track_cleanup


class Image:
    def __init__(self, key):
        self.key = key


def test_cache_returns_same_live_object():
    cache = ImageCache(Image)
    a = cache.get("logo")
    b = cache.get("logo")
    assert a is b, "two gets of a live key should return the same object"
    assert cache.loads == 1, f"the loader ran {cache.loads} times for one live key, expected 1"


def test_cache_does_not_keep_objects_alive():
    cache = ImageCache(Image)
    img = cache.get("banner")
    probe = weakref.ref(img)
    del img
    gc.collect()
    assert probe() is None, "the cache kept the image alive; store values in a weakref.WeakValueDictionary"
    cache.get("banner")
    assert cache.loads == 2, f"after the image was freed, loads is {cache.loads}, expected 2 (load it again)"


def test_node_parent_links():
    root = Node("root")
    child = root.add(Node("child"))
    assert child is not None, "add(child) should return the child"
    assert child.parent is root, "after root.add(child), child.parent should be root"
    assert root.children == [child], f"root.children is {root.children!r}, expected [child]"
    assert root.parent is None, "a node with no parent should have parent None"


def test_node_parent_constructor_argument():
    root = Node("root")
    leaf = Node("leaf", parent=root)
    assert leaf.parent is root, "Node('leaf', parent=root) should set leaf.parent to root"


def test_tree_is_freed_without_cycle_collector():
    gc.disable()
    try:
        root = Node("root")
        child = root.add(Node("child"))
        root_ref = weakref.ref(root)
        del root
        assert root_ref() is None, "root survived: the child holds a strong reference to its parent; store weakref.ref(parent)"
        assert child.parent is None, f"after the root was freed, child.parent is {child.parent!r}, expected None"
    finally:
        gc.enable()


def test_track_cleanup():
    log = []
    img = Image("x")
    track_cleanup(img, log, "image x gone")
    assert log == [], f"the cleanup ran too early: log is {log!r} while the image is alive"
    del img
    gc.collect()
    assert log == ["image x gone"], f"after the image was freed, log is {log!r}; use weakref.finalize(obj, log.append, label)"


def test_peak_allocation():
    small = peak_allocation(lambda: [0] * 10)
    big = peak_allocation(lambda: [str(i) for i in range(200_000)])
    assert isinstance(big, int) and big > 5_000_000, f"200,000 strings peaked at {big!r} bytes, expected over 5,000,000"
    assert small < big / 100, f"a 10-item list peaked at {small} bytes, close to the big one; measure only while func runs"
