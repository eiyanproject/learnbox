import drills


def test_drill_01_replay():
    import json
    log = [json.dumps(r) for r in [
        {"op": "set", "key": "a", "value": 1},
        {"op": "set", "key": "a", "value": 2},
        {"op": "set", "key": "b", "value": 3},
        {"op": "del", "key": "b"},
        {"op": "del", "key": "missing"},
    ]]
    got = drills.replay(log)
    assert got == {"a": 2}, "replay gave " + repr(got) + ", expected {'a': 2}"


def test_drill_02_compact():
    import json
    got = drills.compact({"b": 1, "a": 2})
    assert [json.loads(x) for x in got] == [{"op": "set", "key": "a", "value": 2}, {"op": "set", "key": "b", "value": 1}], "compact gave " + repr(got)
    assert drills.compact({}) == [], "compact({}) should be []"
