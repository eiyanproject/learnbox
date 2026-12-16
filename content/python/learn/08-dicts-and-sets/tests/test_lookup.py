from lookup import common_friends, group_by_first_letter, invert, word_counts


def test_word_counts_plain_words():
    got = word_counts("a b a")
    assert got == {"a": 2, "b": 1}, f"word_counts('a b a') returned {got!r}; expected {{'a': 2, 'b': 1}}"


def test_word_counts_ignores_case_and_punctuation():
    got = word_counts("The cat. The hat!  the BAT?")
    assert got == {"the": 3, "cat": 1, "hat": 1, "bat": 1}, (
        f"word_counts('The cat. The hat!  the BAT?') returned {got!r}; expected "
        "{'the': 3, 'cat': 1, 'hat': 1, 'bat': 1}. Lower-case each word and "
        "strip .,!?;: from its ends before counting"
    )


def test_word_counts_empty():
    got = word_counts("")
    assert got == {}, f"word_counts('') returned {got!r}; no words means an empty dict, {{}}"


def test_invert():
    got = invert({"a": 1, "b": 2})
    assert got == {1: "a", 2: "b"}, (
        f"invert({{'a': 1, 'b': 2}}) returned {got!r}; expected {{1: 'a', 2: 'b'}}: "
        "each value becomes a key"
    )
    got = invert({})
    assert got == {}, f"invert({{}}) returned {got!r}; expected {{}}"


def test_group_by_first_letter():
    words = ["Apple", "banana", "avocado", "Blueberry", "cherry"]
    got = group_by_first_letter(words)
    assert got == {
        "a": ["Apple", "avocado"],
        "b": ["banana", "Blueberry"],
        "c": ["cherry"],
    }, (
        f"group_by_first_letter returned {got!r}; keys must be lower-case "
        "letters, and the words keep their own spelling and order"
    )


def test_common_friends():
    got = common_friends(["dewi", "ana", "budi"], ["budi", "eka", "ana"])
    assert got == ["ana", "budi"], (
        f"common_friends returned {got!r}; expected ['ana', 'budi']: the names "
        "in both lists, as a sorted list"
    )


def test_common_friends_none_and_duplicates():
    got = common_friends(["a"], ["b"])
    assert got == [], f"common_friends(['a'], ['b']) returned {got!r}; nobody is in both: []"
    got = common_friends(["x", "x"], ["x"])
    assert got == ["x"], (
        f"common_friends(['x', 'x'], ['x']) returned {got!r}; each name once: "
        "['x']. A set drops duplicates"
    )
