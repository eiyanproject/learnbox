// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: Return the length of a borrowed `String`. Example: for `"hello"` it gives `5`.
/// Uses: a `&String` parameter and `s.len()`
pub fn length(s: &String) -> usize {
    s.len()
}

/// Drill 2: Add `!` to the end of the caller's `String`; return nothing. Example: `"hi"` becomes `"hi!"`.
/// Uses: `s.push('!')` through a `&mut String`
pub fn exclaim(s: &mut String) {
    s.push('!');
}

/// Drill 3: Add `line` and then a line break to the end of `buf`. Example: with `buf` = `"a\n"`, `add_line(&mut buf, "b")` makes it `"a\nb\n"`.
/// Uses: `buf.push_str(line)` and `buf.push('\n')`
pub fn add_line(buf: &mut String, line: &str) {
    buf.push_str(line);
    buf.push('\n');
}

/// Drill 4: Add one to the caller's number. Example: `n` = `4` becomes `5`.
/// Uses: `*n += 1` through a `&mut i32`
pub fn add_one(n: &mut i32) {
    *n += 1;
}

/// Drill 5: Flip the sign of every number in the vector, in place. Example: `[1, -2]` becomes `[-1, 2]`.
/// Uses: `for n in nums.iter_mut()` and `*n = -*n`
pub fn negate_all(nums: &mut [i32]) {
    for n in nums.iter_mut() {
        *n = -*n;
    }
}

/// Drill 6: Return the first three characters of the text, as a slice. Example: `first_three("rustacean")` gives `"rus"`.
/// Uses: `&s[0..3]`
pub fn first_three(s: &str) -> &str {
    &s[0..3]
}

/// Drill 7: Return the text without its first character. Example: `after_first("xhello")` gives `"hello"`.
/// Uses: `&s[1..]`: from position 1 to the end
pub fn after_first(s: &str) -> &str {
    &s[1..]
}

/// Drill 8: Return every item except the first and the last. Example: `middle(&[1, 2, 3, 4])` gives `[2, 3]`.
/// Uses: a slice of a slice: `&v[1..v.len() - 1]`
pub fn middle(v: &[i32]) -> &[i32] {
    &v[1..v.len() - 1]
}

/// Drill 9: Return the position of the first space, or `None` if there is no space. Example: `space_at("hi there")` gives `Some(2)`.
/// Uses: `s.find(' ')`
pub fn space_at(s: &str) -> Option<usize> {
    s.find(' ')
}

/// Drill 10: Return how many characters the text has (not bytes). Example: `char_count("héllo")` gives `5`, though it is 6 bytes.
/// Uses: `s.chars().count()`
pub fn char_count(s: &str) -> usize {
    s.chars().count()
}
