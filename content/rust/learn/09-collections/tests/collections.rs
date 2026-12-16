use std::collections::HashMap;

use vec_string_hashmap::*;

#[test]
fn counts_words_ignoring_case() {
    let counts = word_counts("the cat The hat  THE bat");
    let expected: HashMap<String, usize> =
        [("the", 3), ("cat", 1), ("hat", 1), ("bat", 1)].into_iter().map(|(k, v)| (k.to_string(), v)).collect();
    assert_eq!(counts, expected, "split on any whitespace and count the lower-cased words");
}

#[test]
fn counts_nothing() {
    assert!(word_counts("   ").is_empty(), "expected word_counts(\"   \").is_empty() to be true: no words gives an empty map");
}

#[test]
fn dedups_and_sorts() {
    assert_eq!(dedup_sorted(vec![3, 1, 3, 2, 1]), vec![1, 2, 3], "dedup_sorted(vec![3, 1, 3, 2, 1]) should return vec![1, 2, 3]");
    assert_eq!(dedup_sorted(vec![]), Vec::<i32>::new(), "dedup_sorted(vec![]) should return Vec::<i32>::new()");
}

#[test]
fn groups_keep_order() {
    let groups = group_by_length(&["ant", "bee", "wasp", "fly", "moth"]);
    assert_eq!(groups.len(), 2, "two lengths: 3 and 4");
    assert_eq!(groups[&3], vec!["ant", "bee", "fly"], "the 3-letter words, in the order they appear");
    assert_eq!(groups[&4], vec!["wasp", "moth"], "groups[&4] should return vec![\"wasp\", \"moth\"]");
}

#[test]
fn reverses_words() {
    assert_eq!(reverse_words("one two  three"), "three two one", "reverse_words(\"one two  three\") should return \"three two one\": split_whitespace, then rev, then join with one space");
    assert_eq!(reverse_words("solo"), "solo", "reverse_words(\"solo\") should return \"solo\"");
    assert_eq!(reverse_words(""), "", "reverse_words(\"\") should return \"\"");
}
