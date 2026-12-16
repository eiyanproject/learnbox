// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: Return `n` plus 10, by adding 10 to a `let mut` variable. Example: `plus_ten(5)` gives `15`.
/// Uses: `let mut total = n;` then `total += 10;`
pub fn plus_ten(n: i32) -> i32 {
    todo!()
}

/// Drill 2: Turn text holding a whole number into that number. Example: `parse_number("42")` gives `42`.
/// Uses: `text.parse().unwrap()`
pub fn parse_number(text: &str) -> i32 {
    todo!()
}

/// Drill 3: Return the same whole number as a float. Example: `to_float(3)` gives `3.0`.
/// Uses: `n as f64`
pub fn to_float(n: i32) -> f64 {
    todo!()
}

/// Drill 4: Return the float with its fractional part cut off, as an `i32`. Example: `whole_part(3.9)` gives `3`.
/// Uses: `x as i32` cuts off the fraction
pub fn whole_part(x: f64) -> i32 {
    todo!()
}

/// Drill 5: Return half of a float. Example: `half(5.0)` gives `2.5`.
/// Uses: a float literal: `2.0`, not `2`
pub fn half(x: f64) -> f64 {
    todo!()
}

/// Drill 6: Split a number of seconds into whole minutes and the seconds left over. Example: `minutes_and_seconds(125)` gives `(2, 5)`.
/// Uses: `/` (whole division) and `%` (remainder)
pub fn minutes_and_seconds(total: u32) -> (u32, u32) {
    todo!()
}

/// Drill 7: Return the largest value a `u8` can hold. Example: `biggest_u8()` gives `255`.
/// Uses: `u8::MAX`, like `i32::MAX`
pub fn biggest_u8() -> u8 {
    todo!()
}

/// Drill 8: Return the pair with its two values swapped. Example: `swap((1, 2))` gives `(2, 1)`.
/// Uses: a tuple's parts: `pair.0`, `pair.1`
pub fn swap(pair: (i32, i32)) -> (i32, i32) {
    todo!()
}

/// Drill 9: Return the first item of the array. Example: `first([7, 8, 9])` gives `7`.
/// Uses: array indexing: `values[0]`
pub fn first(values: [i32; 3]) -> i32 {
    todo!()
}

/// Drill 10: Return an array of four zeros. Example: `zeros()` gives `[0, 0, 0, 0]`.
/// Uses: `[0; 4]`, an array of four zeros
pub fn zeros() -> [i32; 4] {
    todo!()
}
