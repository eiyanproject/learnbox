// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: `plus_one(4)` is `5`
/// Uses: the last expression, with no `;`, is the return value
pub fn plus_one(n: i32) -> i32 {
    todo!()
}

/// Drill 2: `area(3, 4)` is `12`
/// Uses: two parameters, each with its type
pub fn area(width: i32, height: i32) -> i32 {
    todo!()
}

/// Drill 3: `shout("hi")` is `"hi!"`
/// Uses: `format!("{word}!")`
pub fn shout(word: &str) -> String {
    todo!()
}

/// Drill 4: `full_name("Ada", "Lovelace")` is `"Ada Lovelace"`
/// Uses: `format!` with two values
pub fn full_name(first: &str, last: &str) -> String {
    todo!()
}

/// Drill 5: `score_line("Ana", 92)` is `"Ana:    92"`: the score right-aligned in 5 characters
/// Uses: a format specification: `{score:>5}`
pub fn score_line(name: &str, score: i32) -> String {
    todo!()
}

/// Drill 6: `hello()` is the `String` `"hello"`
/// Uses: `"hello".to_string()` turns a `&str` into a `String`
pub fn hello() -> String {
    todo!()
}

/// Drill 7: `letters("cargo")` is `5`
/// Uses: `word.len()`, the length (a `usize`)
pub fn letters(word: &str) -> usize {
    todo!()
}

/// Drill 8: `stars(3)` is `"***"`
/// Uses: `"*".repeat(n)`
pub fn stars(n: usize) -> String {
    todo!()
}

/// Drill 9: `two_lines("a", "b")` is `"a\nb"`: `a`, a line break, `b`
/// Uses: `\n` inside a `format!` string
pub fn two_lines(top: &str, bottom: &str) -> String {
    todo!()
}

/// Drill 10: `underline("hi")` is `"hi\n--"`: the word, then a line of `-` as long as it
/// Uses: drills 7, 8 and 9 together: `len`, `repeat` and `\n`
pub fn underline(word: &str) -> String {
    todo!()
}
