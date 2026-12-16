pub fn celsius_to_fahrenheit(c: f64) -> f64 {
    // Float literals throughout: 9 / 5 in integers would be 1.
    c * 9.0 / 5.0 + 32.0
}

/// (hours, minutes, seconds)
pub fn seconds_to_hms(total: u32) -> (u32, u32, u32) {
    (total / 3600, (total % 3600) / 60, total % 60)
}

pub fn average(a: i32, b: i32) -> f64 {
    // Convert first: a + b in i32 overflows near i32::MAX.
    (a as f64 + b as f64) / 2.0
}

pub fn sum_array(values: [i64; 5]) -> i64 {
    let mut total = 0;
    for n in values {
        total += n;
    }
    total
}
