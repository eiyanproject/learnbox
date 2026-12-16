// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

use std::collections::HashMap;

/// Drill 1: Return a vector holding 1, 2 and 3. Example: `one_two_three()` gives `vec![1, 2, 3]`.
/// Uses: the `vec![...]` macro
pub fn one_two_three() -> Vec<i32> {
    vec![1, 2, 3]
}

/// Drill 2: Return the vector with `x` added to the end. Example: `with_extra(vec![1], 2)` gives `vec![1, 2]`.
/// Uses: `v.push(x)` on a `mut` vector
pub fn with_extra(mut v: Vec<i32>, x: i32) -> Vec<i32> {
    v.push(x);
    v
}

/// Drill 3: Take the last item off the vector and return it, or `None` if it is empty. Example: `last_out(vec![1, 2])` gives `Some(2)`.
/// Uses: `v.pop()`
pub fn last_out(mut v: Vec<i32>) -> Option<i32> {
    v.pop()
}

/// Drill 4: Return the item at position `i`, or `None` if there is none. Example: `safe_get(&[10, 20], 1)` gives `Some(&20)`.
/// Uses: `v.get(i)`, which never panics
pub fn safe_get(v: &[i32], i: usize) -> Option<&i32> {
    v.get(i)
}

/// Drill 5: Return the numbers sorted from smallest to largest. Example: `sorted(vec![3, 1, 2])` gives `vec![1, 2, 3]`.
/// Uses: `v.sort()`
pub fn sorted(mut v: Vec<i32>) -> Vec<i32> {
    v.sort();
    v
}

/// Drill 6: Return the words in the text, without any of the spaces. Example: `words(" a  b ")` gives `vec!["a", "b"]`.
/// Uses: `text.split_whitespace().collect()`
pub fn words(text: &str) -> Vec<&str> {
    text.split_whitespace().collect()
}

/// Drill 7: Return the words joined into one `String` with a space between each. Example: `join_words(&["a", "b"])` gives `"a b"`.
/// Uses: `words.join(" ")`
pub fn join_words(words: &[&str]) -> String {
    words.join(" ")
}

/// Drill 8: Return the text in lower case. Example: `quiet("HeLLo")` gives `"hello"`.
/// Uses: `s.to_lowercase()`
pub fn quiet(s: &str) -> String {
    s.to_lowercase()
}

/// Drill 9: Return a `HashMap` of two ages: `"ana"` is 30 and `"bo"` is 25. Example: `ages()["ana"]` gives `30`.
/// Uses: `HashMap::new()` and `map.insert(k, v)`
pub fn ages() -> HashMap<String, u32> {
    let mut map = HashMap::new();
    map.insert("ana".to_string(), 30);
    map.insert("bo".to_string(), 25);
    map
}

/// Drill 10: Return a `HashMap` counting how many times each letter appears. Example: `letter_counts("aab")` maps `'a'` to `2` and `'b'` to `1`.
/// Uses: the counting idiom: `*counts.entry(c).or_insert(0) += 1`
pub fn letter_counts(text: &str) -> HashMap<char, usize> {
    let mut counts = HashMap::new();
    for c in text.chars() {
        *counts.entry(c).or_insert(0) += 1;
    }
    counts
}
