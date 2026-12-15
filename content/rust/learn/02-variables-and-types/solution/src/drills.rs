// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: `plus_ten(5)` is `15`, using a `let mut` variable and `+=`
/// Uses: `let mut total = n;` then `total += 10;`
pub fn plus_ten(n: i32) -> i32 {
    let mut total = n;
    total += 10;
    total
}

/// Drill 2: `parse_number("42")` is `42`
/// Uses: `text.parse().unwrap()`
pub fn parse_number(text: &str) -> i32 {
    text.parse().unwrap()
}

/// Drill 3: `to_float(3)` is `3.0`
/// Uses: `n as f64`
pub fn to_float(n: i32) -> f64 {
    n as f64
}

/// Drill 4: `whole_part(3.9)` is `3`
/// Uses: `x as i32` cuts off the fraction
pub fn whole_part(x: f64) -> i32 {
    x as i32
}

/// Drill 5: `half(5.0)` is `2.5`
/// Uses: a float literal: `2.0`, not `2`
pub fn half(x: f64) -> f64 {
    x / 2.0
}

/// Drill 6: `minutes_and_seconds(125)` is `(2, 5)`
/// Uses: `/` (whole division) and `%` (remainder)
pub fn minutes_and_seconds(total: u32) -> (u32, u32) {
    (total / 60, total % 60)
}

/// Drill 7: `biggest_u8()` is `255`, the largest `u8`
/// Uses: `u8::MAX`, like `i32::MAX`
pub fn biggest_u8() -> u8 {
    u8::MAX
}

/// Drill 8: `swap((1, 2))` is `(2, 1)`
/// Uses: a tuple's parts: `pair.0`, `pair.1`
pub fn swap(pair: (i32, i32)) -> (i32, i32) {
    (pair.1, pair.0)
}

/// Drill 9: `first([7, 8, 9])` is `7`
/// Uses: array indexing: `values[0]`
pub fn first(values: [i32; 3]) -> i32 {
    values[0]
}

/// Drill 10: `zeros()` is `[0, 0, 0, 0]`
/// Uses: `[0; 4]`, an array of four zeros
pub fn zeros() -> [i32; 4] {
    [0; 4]
}
