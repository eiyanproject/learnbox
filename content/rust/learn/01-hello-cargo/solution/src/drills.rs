// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: Return the number that comes after `n`, that is `n + 1`. Example: `plus_one(4)` gives `5`.
/// Uses: the last expression, with no `;`, is the return value
pub fn plus_one(n: i32) -> i32 {
    n + 1
}

/// Drill 2: Return the area of a rectangle: its width times its height. Example: `area(3, 4)` gives `12`.
/// Uses: two parameters, each with its type
pub fn area(width: i32, height: i32) -> i32 {
    width * height
}

/// Drill 3: Return the word with `!` added to the end. Example: `shout("hi")` gives `"hi!"`.
/// Uses: `format!("{word}!")`
pub fn shout(word: &str) -> String {
    format!("{word}!")
}

/// Drill 4: Return the first and last name with one space between them. Example: `full_name("Ada", "Lovelace")` gives `"Ada Lovelace"`.
/// Uses: `format!` with two values
pub fn full_name(first: &str, last: &str) -> String {
    format!("{first} {last}")
}

/// Drill 5: Return the name, a colon and a space, then the score right-aligned in 5 characters. Example: `score_line("Ana", 92)` gives `"Ana:    92"`.
/// Uses: a format specification: `{score:>5}`
pub fn score_line(name: &str, score: i32) -> String {
    format!("{name}: {score:>5}")
}

/// Drill 6: Return the text `hello` as a `String` (not a `&str`). Example: `hello()` gives `"hello"`.
/// Uses: `"hello".to_string()` turns a `&str` into a `String`
pub fn hello() -> String {
    "hello".to_string()
}

/// Drill 7: Return how many letters the word has. Example: `letters("cargo")` gives `5`.
/// Uses: `word.len()`, the length (a `usize`)
pub fn letters(word: &str) -> usize {
    word.len()
}

/// Drill 8: Return a row of `n` stars. Example: `stars(3)` gives `"***"`.
/// Uses: `"*".repeat(n)`
pub fn stars(n: usize) -> String {
    "*".repeat(n)
}

/// Drill 9: Return the two words on two lines: the first, a line break, then the second. Example: `two_lines("a", "b")` gives `"a\nb"`.
/// Uses: `\n` inside a `format!` string
pub fn two_lines(top: &str, bottom: &str) -> String {
    format!("{top}\n{bottom}")
}

/// Drill 10: Return the word, a line break, then a line of `-` exactly as long as the word. Example: `underline("hi")` gives `"hi\n--"`.
/// Uses: drills 7, 8 and 9 together: `len`, `repeat` and `\n`
pub fn underline(word: &str) -> String {
    let line = "-".repeat(word.len());
    format!("{word}\n{line}")
}
