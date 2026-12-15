// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

use std::collections::HashMap;

/// Drill 1: `one_two_three()` is `vec![1, 2, 3]`
/// Uses: the `vec![...]` macro
pub fn one_two_three() -> Vec<i32> {
    todo!()
}

/// Drill 2: `with_extra(vec![1], 2)` is `vec![1, 2]`
/// Uses: `v.push(x)` on a `mut` vector
pub fn with_extra(mut v: Vec<i32>, x: i32) -> Vec<i32> {
    todo!()
}

/// Drill 3: `last_out(vec![1, 2])` is `Some(2)`; an empty vector gives `None`
/// Uses: `v.pop()`
pub fn last_out(mut v: Vec<i32>) -> Option<i32> {
    todo!()
}

/// Drill 4: `safe_get(&[10, 20], 1)` is `Some(&20)`; past the end is `None`
/// Uses: `v.get(i)`, which never panics
pub fn safe_get(v: &[i32], i: usize) -> Option<&i32> {
    todo!()
}

/// Drill 5: `sorted(vec![3, 1, 2])` is `vec![1, 2, 3]`
/// Uses: `v.sort()`
pub fn sorted(mut v: Vec<i32>) -> Vec<i32> {
    todo!()
}

/// Drill 6: `words(" a  b ")` is `vec!["a", "b"]`
/// Uses: `text.split_whitespace().collect()`
pub fn words(text: &str) -> Vec<&str> {
    todo!()
}

/// Drill 7: `join_words(&["a", "b"])` is `"a b"`
/// Uses: `words.join(" ")`
pub fn join_words(words: &[&str]) -> String {
    todo!()
}

/// Drill 8: `quiet("HeLLo")` is `"hello"`
/// Uses: `s.to_lowercase()`
pub fn quiet(s: &str) -> String {
    todo!()
}

/// Drill 9: `ages()` is a map with `"ana"` → `30` and `"bo"` → `25`
/// Uses: `HashMap::new()` and `map.insert(k, v)`
pub fn ages() -> HashMap<String, u32> {
    todo!()
}

/// Drill 10: `letter_counts("aab")` maps `'a'` → `2` and `'b'` → `1`
/// Uses: the counting idiom: `*counts.entry(c).or_insert(0) += 1`
pub fn letter_counts(text: &str) -> HashMap<char, usize> {
    todo!()
}
