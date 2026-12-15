// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

use std::num::ParseIntError;

/// Drill 1: `half_if_even(8)` is `Some(4)`; an odd number gives `None`
/// Uses: returning `Some(...)` or `None`
pub fn half_if_even(n: i32) -> Option<i32> {
    if n % 2 == 0 {
        Some(n / 2)
    } else {
        None
    }
}

/// Drill 2: `check_age(30)` is `Ok(30)`; outside 0 to 150 is `Err("bad age: 200")`
/// Uses: returning `Ok(...)` or `Err(format!(...))`
pub fn check_age(n: i32) -> Result<i32, String> {
    if n < 0 || n > 150 {
        Err(format!("bad age: {n}"))
    } else {
        Ok(n)
    }
}

/// Drill 3: `or_zero(Some(5))` is `5`, `or_zero(None)` is `0`
/// Uses: `opt.unwrap_or(0)`
pub fn or_zero(opt: Option<i32>) -> i32 {
    opt.unwrap_or(0)
}

/// Drill 4: `doubled(Some(3))` is `Some(6)`, `doubled(None)` is `None`
/// Uses: `opt.map(|n| n * 2)`
pub fn doubled(opt: Option<i32>) -> Option<i32> {
    opt.map(|n| n * 2)
}

/// Drill 5: `has_value(Some(1))` is `true`
/// Uses: `opt.is_some()`
pub fn has_value(opt: Option<i32>) -> bool {
    opt.is_some()
}

/// Drill 6: `parse_opt(" 12 ")` is `Some(12)`, `parse_opt("x")` is `None`
/// Uses: `s.trim().parse().ok()`
pub fn parse_opt(s: &str) -> Option<i32> {
    s.trim().parse().ok()
}

/// Drill 7: `parse_or_zero("7")` is `7`, `parse_or_zero("seven")` is `0`
/// Uses: `.parse::<i32>().unwrap_or_default()`
pub fn parse_or_zero(s: &str) -> i32 {
    s.parse::<i32>().unwrap_or_default()
}

/// Drill 8: `parse_message("x")` is `Err("invalid digit found in string")`; `"5"` is `Ok(5)`
/// Uses: `.map_err(|e| e.to_string())`
pub fn parse_message(s: &str) -> Result<i32, String> {
    s.parse::<i32>().map_err(|e| e.to_string())
}

/// Drill 9: `position_of(&[5, 7, 9], 9)` is `Some(2)`
/// Uses: `items.iter().position(|x| *x == target)`
pub fn position_of(items: &[i32], target: i32) -> Option<usize> {
    items.iter().position(|x| *x == target)
}

/// Drill 10: `double_text("21")` is `Ok(42)`; bad text passes the parse error up
/// Uses: `let n: i32 = s.parse()?;` then `Ok(n * 2)`
pub fn double_text(s: &str) -> Result<i32, ParseIntError> {
    let n: i32 = s.parse()?;
    Ok(n * 2)
}
