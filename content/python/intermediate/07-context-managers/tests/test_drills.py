import drills


def test_drill_01_recorder():
    with drills.Recorder() as r:
        assert r.events == ["enter"], "inside the block, events is " + repr(r.events) + ", expected ['enter']"
    assert r.events == ["enter", "exit"], "after the block, events is " + repr(r.events) + ", expected ['enter', 'exit']"
    rec = drills.Recorder()
    try:
        with rec:
            1 / 0
    except ZeroDivisionError:
        pass
    else:
        assert False, "the ZeroDivisionError was hidden: __exit__ should return False"
    assert rec.events == ["enter", "exit"], "after an error, events is " + repr(rec.events)


def test_drill_02_tagged():
    log = []
    with drills.tagged(log, "p"):
        log.append("text")
    assert log == ["<p>", "text", "</p>"], "log is " + repr(log) + ", expected ['<p>', 'text', '</p>']"
    log = []
    try:
        with drills.tagged(log, "b"):
            1 / 0
    except ZeroDivisionError:
        pass
    assert log == ["<b>", "</b>"], "after an error the log is " + repr(log) + ": put yield in try/finally"
