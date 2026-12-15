// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: `sign(-4)` is `"negative"`; also `"zero"` and `"positive"`
/// Uses: `if` ... `else if` ... `else`, each branch giving a `String`
pub fn sign(n: i32) -> String {
    if n < 0 {
        "negative".to_string()
    } else if n == 0 {
        "zero".to_string()
    } else {
        "positive".to_string()
    }
}

/// Drill 2: `is_even(6)` is `true`
/// Uses: `n % 2 == 0`
pub fn is_even(n: u32) -> bool {
    n % 2 == 0
}

/// Drill 3: `number_text(42)` is `"42"`
/// Uses: `n.to_string()`
pub fn number_text(n: u32) -> String {
    n.to_string()
}

/// Drill 4: `fizz(9)` is `"Fizz"`, `fizz(4)` is `"4"`
/// Uses: drills 1, 2 and 3 together: `if`, `%`, `to_string`
pub fn fizz(n: u32) -> String {
    if n % 3 == 0 {
        "Fizz".to_string()
    } else {
        n.to_string()
    }
}

/// Drill 5: `next_multiple_of_7(10)` is `14`: the first multiple of 7 at or after `start`
/// Uses: `loop` with `break value`
pub fn next_multiple_of_7(start: u32) -> u32 {
    let mut n = start;
    loop {
        if n % 7 == 0 {
            break n;
        }
        n += 1;
    }
}

/// Drill 6: `halvings(8)` is `3`: how many halvings to get from `n` down to 1
/// Uses: `while n > 1`, after `let mut n = n;`
pub fn halvings(n: u32) -> u32 {
    let mut n = n;
    let mut count = 0;
    while n > 1 {
        n /= 2;
        count += 1;
    }
    count
}

/// Drill 7: `sum_to(4)` is `10`: 1 + 2 + 3 + 4
/// Uses: `for i in 1..=n` with a `let mut total`
pub fn sum_to(n: u32) -> u32 {
    let mut total = 0;
    for i in 1..=n {
        total += i;
    }
    total
}

/// Drill 8: `count_down(3)` is `vec![3, 2, 1]`
/// Uses: `(1..=n).rev().collect()`
pub fn count_down(n: u32) -> Vec<u32> {
    (1..=n).rev().collect()
}

/// Drill 9: `evens_below(7)` is `vec![0, 2, 4, 6]`
/// Uses: `(0..n).step_by(2)`
pub fn evens_below(n: u32) -> Vec<u32> {
    (0..n).step_by(2).collect()
}
