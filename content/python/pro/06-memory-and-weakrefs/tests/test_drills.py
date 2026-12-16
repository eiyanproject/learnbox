import drills


def test_drill_01_registry():
    import gc
    class Thing:
        pass
    r = drills.Registry()
    t = Thing()
    r.add("a", t)
    assert r.get("a") is t, "get('a') should return the object while it is alive"
    del t
    gc.collect()
    assert r.get("a") is None, "get('a') still returns the object after it was deleted: hold it weakly"


def test_drill_02_on_free():
    import gc
    class Thing:
        pass
    log = []
    t = Thing()
    drills.on_free(t, log)
    assert log == [], "the log changed before the object was freed: " + repr(log)
    del t
    gc.collect()
    assert log == ["freed"], "after del the log is " + repr(log) + ", expected ['freed']"
