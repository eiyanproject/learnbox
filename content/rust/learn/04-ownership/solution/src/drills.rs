// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: `make_greeting()` is the `String` `"hello"`
/// Uses: `String::from("hello")`
pub fn make_greeting() -> String {
    String::from("hello")
}

/// Drill 2: `count_then_keep(words)` is `(how many, the same words)`
/// Uses: read `words.len()` first, then move `words` into the tuple
pub fn count_then_keep(words: Vec<String>) -> (usize, Vec<String>) {
    let n = words.len();
    (n, words)
}

/// Drill 3: `copy_of(&s)` is a new `String` equal to `s`
/// Uses: `s.clone()`
pub fn copy_of(s: &String) -> String {
    s.clone()
}

/// Drill 4: `both_ways(s)` is `(s, s)`: two separate `String`s
/// Uses: clone once, then move the original
pub fn both_ways(s: String) -> (String, String) {
    let copy = s.clone();
    (copy, s)
}

/// Drill 5: `first_copy(&names)` is a copy of the first name, leaving `names` as it was
/// Uses: `names[0].clone()`
pub fn first_copy(names: &Vec<String>) -> String {
    names[0].clone()
}

/// Drill 6: `take_first(names)` moves the first name out and returns it
/// Uses: `names.remove(0)` on a `mut` vector you own
pub fn take_first(mut names: Vec<String>) -> String {
    names.remove(0)
}

/// Drill 7: `total_length(&words)` is the sum of the words' lengths: `["ab", "cde"]` gives `5`
/// Uses: `for w in words` over a borrowed `&Vec`, so nothing moves
pub fn total_length(words: &Vec<String>) -> usize {
    let mut total = 0;
    for w in words {
        total += w.len();
    }
    total
}

/// Drill 8: `add_question_mark("why")` is `"why?"`
/// Uses: a `mut` parameter you own, and `s.push('?')`
pub fn add_question_mark(mut s: String) -> String {
    s.push('?');
    s
}
