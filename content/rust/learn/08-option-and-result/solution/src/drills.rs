// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

use std::num::ParseIntError;

/// Drill 1: Return half of `n` in `Some` if `n` is even, or `None` if it is odd. Example: `half_if_even(8)` gives `Some(4)`.
/// Uses: returning `Some(...)` or `None`
pub fn half_if_even(n: i32) -> Option<i32> {
    if n % 2 == 0 {
        Some(n / 2)
    } else {
        None
    }
}

/// Drill 2: Return `Ok(n)` for an age from 0 to 150, otherwise `Err` with the text `bad age: <n>`. Example: `check_age(200)` gives `Err("bad age: 200")`.
/// Uses: returning `Ok(...)` or `Err(format!(...))`
pub fn check_age(n: i32) -> Result<i32, String> {
    if n < 0 || n > 150 {
        Err(format!("bad age: {n}"))
    } else {
        Ok(n)
    }
}

/// Drill 3: Return the number inside the `Option`, or 0 if there is none. Example: `or_zero(Some(5))` gives `5`, `or_zero(None)` gives `0`.
/// Uses: `opt.unwrap_or(0)`
pub fn or_zero(opt: Option<i32>) -> i32 {
    opt.unwrap_or(0)
}

/// Drill 4: Double the number inside the `Option`, if there is one. Example: `doubled(Some(3))` gives `Some(6)`, `doubled(None)` gives `None`.
/// Uses: `opt.map(|n| n * 2)`
pub fn doubled(opt: Option<i32>) -> Option<i32> {
    opt.map(|n| n * 2)
}

/// Drill 5: Return `true` if the `Option` holds a value. Example: `has_value(Some(1))` gives `true`.
/// Uses: `opt.is_some()`
pub fn has_value(opt: Option<i32>) -> bool {
    opt.is_some()
}

/// Drill 6: Turn text into a number, ignoring spaces at the ends, or `None` if it is not one. Example: `parse_opt(" 12 ")` gives `Some(12)`.
/// Uses: `s.trim().parse().ok()`
pub fn parse_opt(s: &str) -> Option<i32> {
    s.trim().parse().ok()
}

/// Drill 7: Turn text into a number, or 0 if it is not one. Example: `parse_or_zero("7")` gives `7`, `parse_or_zero("seven")` gives `0`.
/// Uses: `.parse::<i32>().unwrap_or_default()`
pub fn parse_or_zero(s: &str) -> i32 {
    s.parse::<i32>().unwrap_or_default()
}

/// Drill 8: Turn text into a number, or an `Err` holding the parse error's message. Example: `parse_message("x")` gives `Err("invalid digit found in string")`.
/// Uses: `.map_err(|e| e.to_string())`
pub fn parse_message(s: &str) -> Result<i32, String> {
    s.parse::<i32>().map_err(|e| e.to_string())
}

/// Drill 9: Return the position of `target` in the list, or `None` if it is not there. Example: `position_of(&[5, 7, 9], 9)` gives `Some(2)`.
/// Uses: `items.iter().position(|x| *x == target)`
pub fn position_of(items: &[i32], target: i32) -> Option<usize> {
    items.iter().position(|x| *x == target)
}

/// Drill 10: Turn text into a number and double it; pass a parse error back to the caller. Example: `double_text("21")` gives `Ok(42)`.
/// Uses: `let n: i32 = s.parse()?;` then `Ok(n * 2)`
pub fn double_text(s: &str) -> Result<i32, ParseIntError> {
    let n: i32 = s.parse()?;
    Ok(n * 2)
}
