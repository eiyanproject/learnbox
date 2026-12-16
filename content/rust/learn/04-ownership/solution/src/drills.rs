// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: Return a new `String` holding `hello`. Example: `make_greeting()` gives `"hello"`.
/// Uses: `String::from("hello")`
pub fn make_greeting() -> String {
    String::from("hello")
}

/// Drill 2: Return how many words there are, together with the words themselves. Example: for `vec!["a", "b"]` it gives `(2, vec!["a", "b"])`.
/// Uses: read `words.len()` first, then move `words` into the tuple
pub fn count_then_keep(words: Vec<String>) -> (usize, Vec<String>) {
    let n = words.len();
    (n, words)
}

/// Drill 3: Return a new `String` with the same text as `s`, leaving `s` usable. Example: `copy_of(&s)` with `s` = `"hi"` gives `"hi"`.
/// Uses: `s.clone()`
pub fn copy_of(s: &String) -> String {
    s.clone()
}

/// Drill 4: Return two separate `String`s, both with the text of `s`. Example: `both_ways("hi".to_string())` gives `("hi", "hi")`.
/// Uses: clone once, then move the original
pub fn both_ways(s: String) -> (String, String) {
    let copy = s.clone();
    (copy, s)
}

/// Drill 5: Return a copy of the first name, leaving the vector as it was. Example: for `["ana", "bo"]` it gives `"ana"`.
/// Uses: `names[0].clone()`
pub fn first_copy(names: &Vec<String>) -> String {
    names[0].clone()
}

/// Drill 6: Take the first name out of the vector and return it. Example: for `["ana", "bo"]` it gives `"ana"`.
/// Uses: `names.remove(0)` on a `mut` vector you own
pub fn take_first(mut names: Vec<String>) -> String {
    names.remove(0)
}

/// Drill 7: Return the total number of letters in all the words, without taking ownership of them. Example: `["ab", "cde"]` gives `5`.
/// Uses: `for w in words` over a borrowed `&Vec`, so nothing moves
pub fn total_length(words: &Vec<String>) -> usize {
    let mut total = 0;
    for w in words {
        total += w.len();
    }
    total
}

/// Drill 8: Return the text with `?` added to the end. Example: `add_question_mark("why".to_string())` gives `"why?"`.
/// Uses: a `mut` parameter you own, and `s.push('?')`
pub fn add_question_mark(mut s: String) -> String {
    s.push('?');
    s
}
