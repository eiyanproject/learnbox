import json
import threading

from kvstore import KVStore, main


def test_basic_operations(tmp_path):
    with KVStore(tmp_path / "db") as db:
        db.set("name", "Ana")
        db.set("profile", {"age": 31, "tags": ["a", "b"]})
        assert db.get("name") == "Ana", f"get('name') returned {db.get('name')!r}, expected 'Ana'"
        assert db.get("profile") == {"age": 31, "tags": ["a", "b"]}, f"get('profile') returned {db.get('profile')!r}"
        assert db.get("missing") is None, "get of a missing key should return None"
        assert db.get("missing", 0) == 0, "get('missing', 0) should return the default, 0"
        assert "name" in db and "missing" not in db, "`in` should say whether a key is present; add __contains__"
        assert len(db) == 2, f"len(db) is {len(db)}, expected 2"
        assert db.keys() == ["name", "profile"], f"keys() returned {db.keys()!r}, expected a sorted list"


def test_delete(tmp_path):
    with KVStore(tmp_path / "db") as db:
        db.set("a", 1)
        assert db.delete("a") is True, "deleting a key that exists should return True"
        assert db.delete("a") is False, "deleting a missing key should return False"
        assert "a" not in db, "a deleted key should not be in the store"
        n = db.log_entries()
        assert n == 2, f"the log has {n} lines, expected 2: deleting a missing key must not write"


def test_persists_across_reopen(tmp_path):
    path = tmp_path / "db"
    with KVStore(path) as db:
        db.set("a", 1)
        db.set("b", 2)
        db.set("a", 3)
        db.delete("b")
    with KVStore(path) as db:
        assert db.get("a") == 3, f"after reopening, get('a') is {db.get('a')!r}, expected 3; replay the log on open"
        assert "b" not in db, "after reopening, the deleted key 'b' came back; apply del entries in the replay"
        n = db.log_entries()
        assert n == 4, f"the log has {n} lines, expected 4"


def test_log_is_json_lines(tmp_path):
    path = tmp_path / "db"
    with KVStore(path) as db:
        db.set("k", "v")
        db.delete("k")
    lines = [json.loads(line) for line in path.read_text().splitlines()]
    want = [{"op": "set", "key": "k", "value": "v"}, {"op": "del", "key": "k"}]
    assert lines == want, f"the log file holds {lines}, expected {want}"


def test_recovers_from_torn_final_line(tmp_path):
    path = tmp_path / "db"
    with KVStore(path) as db:
        db.set("safe", "yes")
    with open(path, "a") as f:
        f.write('{"op": "set", "key": "half", "va')
    with KVStore(path) as db:
        assert db.get("safe") == "yes", "the complete line before a torn one should still be applied"
        assert "half" not in db, "the torn last line should be ignored"


def test_compaction(tmp_path):
    path = tmp_path / "db"
    with KVStore(path) as db:
        for i in range(100):
            db.set("counter", i)
        db.set("other", "x")
        db.set("gone", 1)
        db.delete("gone")
        n = db.log_entries()
        assert n == 103, f"before compacting the log has {n} lines, expected 103"
        db.compact()
        n = db.log_entries()
        assert n == 2, f"after compacting the log has {n} lines, expected 2: one per live key"
        db.set("after", True)
    with KVStore(path) as db:
        got = (db.get("counter"), db.get("other"), db.get("after"))
        assert got == (99, "x", True), f"after compact and reopen, counter, other, after are {got}; reopen the append handle after os.replace"
        assert "gone" not in db, "a deleted key came back after compacting"
    assert not (tmp_path / "db.tmp").exists(), "db.tmp was left behind; os.replace it over the log"


def test_thread_safe_writes(tmp_path):
    path = tmp_path / "db"
    with KVStore(path) as db:

        def writer(n):
            for i in range(200):
                db.set(f"t{n}-{i}", i)

        threads = [threading.Thread(target=writer, args=(n,)) for n in range(6)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        assert len(db) == 1200, f"six threads wrote 1200 keys, but len(db) is {len(db)}"
    with KVStore(path) as db:
        assert len(db) == 1200, f"after reopening there are {len(db)} keys, expected 1200; lines may have interleaved"
        n = db.log_entries()
        assert n == 1200, f"the log has {n} lines, expected 1200; hold the lock while writing"


def test_cli(tmp_path, capsys):
    db = str(tmp_path / "cli.db")
    for argv in (["set", "greeting", "hello world"], ["get", "greeting"], ["set", "a", "1"], ["keys"], ["del", "a"], ["del", "a"]):
        code = main([db, *argv])
        assert code == 0, f"main([db, {', '.join(map(repr, argv))}]) returned {code!r}, expected 0"
    out = capsys.readouterr().out
    want = "OK\nhello world\nOK\na\ngreeting\n1\n0\n"
    assert out == want, f"the commands printed {out!r}, expected {want!r}"
    code = main([db, "get", "nope"])
    assert code == 1, f"get of a missing key returned {code!r}, expected 1"
    err = capsys.readouterr().err
    assert "not found: nope" in err, f"stderr was {err!r}; print 'not found: nope' with file=sys.stderr"
    assert main([db, "compact"]) == 0, "compact should return 0"
    out = capsys.readouterr().out
    assert out == "compacted 3 -> 1\n", f"compact printed {out!r}, expected 'compacted 3 -> 1'"
