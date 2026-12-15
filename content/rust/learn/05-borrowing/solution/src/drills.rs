// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: `length(&s)` is the length of a borrowed `String`
/// Uses: a `&String` parameter and `s.len()`
pub fn length(s: &String) -> usize {
    s.len()
}

/// Drill 2: `exclaim(&mut s)` adds `!` to the end of the caller's `String`
/// Uses: `s.push('!')` through a `&mut String`
pub fn exclaim(s: &mut String) {
    s.push('!');
}

/// Drill 3: `add_line(&mut buf, "b")` turns `"a\n"` into `"a\nb\n"`
/// Uses: `buf.push_str(line)` and `buf.push('\n')`
pub fn add_line(buf: &mut String, line: &str) {
    buf.push_str(line);
    buf.push('\n');
}

/// Drill 4: `add_one(&mut n)` adds one to the caller's `n`
/// Uses: `*n += 1` through a `&mut i32`
pub fn add_one(n: &mut i32) {
    *n += 1;
}

/// Drill 5: `negate_all(&mut v)` turns `[1, -2]` into `[-1, 2]`, in place
/// Uses: `for n in nums.iter_mut()` and `*n = -*n`
pub fn negate_all(nums: &mut [i32]) {
    for n in nums.iter_mut() {
        *n = -*n;
    }
}

/// Drill 6: `first_three("rustacean")` is `"rus"`, a slice of the text
/// Uses: `&s[0..3]`
pub fn first_three(s: &str) -> &str {
    &s[0..3]
}

/// Drill 7: `after_first("xhello")` is `"hello"`
/// Uses: `&s[1..]`: from position 1 to the end
pub fn after_first(s: &str) -> &str {
    &s[1..]
}

/// Drill 8: `middle(&[1, 2, 3, 4])` is `[2, 3]`: all but the first and last
/// Uses: a slice of a slice: `&v[1..v.len() - 1]`
pub fn middle(v: &[i32]) -> &[i32] {
    &v[1..v.len() - 1]
}

/// Drill 9: `space_at("hi there")` is `Some(2)`; no space gives `None`
/// Uses: `s.find(' ')`
pub fn space_at(s: &str) -> Option<usize> {
    s.find(' ')
}

/// Drill 10: `char_count("héllo")` is `5`, though it is 6 bytes
/// Uses: `s.chars().count()`
pub fn char_count(s: &str) -> usize {
    s.chars().count()
}
