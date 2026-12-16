import drills


def test_drill_01_json_line():
    import json
    got = drills.json_line("info", "started", port=80)
    assert "\n" not in got, "a JSON line must be one line"
    assert json.loads(got) == {"level": "info", "msg": "started", "port": 80}, "json_line gave " + repr(got)


def test_drill_02_with_request_id():
    got = drills.with_request_id("r1", drills.request_id.get)
    assert got == "r1", "inside, request_id.get() gave " + repr(got)
    assert drills.request_id.get() == "-", "afterwards request_id is " + repr(drills.request_id.get())
    def boom():
        raise RuntimeError
    try:
        drills.with_request_id("r2", boom)
    except RuntimeError:
        pass
    assert drills.request_id.get() == "-", "after an error request_id is " + repr(drills.request_id.get()) + ": reset in finally"
