use std::num::ParseIntError;

pub fn find_index(items: &[&str], target: &str) -> Option<usize> {
    for (i, item) in items.iter().enumerate() {
        if *item == target {
            return Some(i);
        }
    }
    None
}

pub fn parse_age(s: &str) -> Result<u8, String> {
    // i64, so "-3" parses and is reported as out of range, not "not a number".
    let n: i64 = s.trim().parse().map_err(|_| format!("not a number: {s}"))?;
    if !(0..=150).contains(&n) {
        return Err(format!("out of range: {n}"));
    }
    Ok(n as u8)
}

pub fn add_strings(a: &str, b: &str) -> Result<i64, ParseIntError> {
    // Each ? hands a ParseIntError straight to the caller.
    Ok(a.trim().parse::<i64>()? + b.trim().parse::<i64>()?)
}

pub fn safe_divide(a: i32, b: i32) -> Option<i32> {
    a.checked_div(b) // None for b == 0, instead of a panic
}
