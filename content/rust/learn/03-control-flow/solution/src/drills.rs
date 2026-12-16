// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: Return `"negative"`, `"zero"` or `"positive"`, whichever describes `n`. Example: `sign(-4)` gives `"negative"`.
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

/// Drill 2: Return `true` if `n` is even, `false` if it is odd. Example: `is_even(6)` gives `true`.
/// Uses: `n % 2 == 0`
pub fn is_even(n: u32) -> bool {
    n % 2 == 0
}

/// Drill 3: Return the number written as text. Example: `number_text(42)` gives `"42"`.
/// Uses: `n.to_string()`
pub fn number_text(n: u32) -> String {
    n.to_string()
}

/// Drill 4: Return `"Fizz"` if `n` divides by 3, otherwise the number as text. Example: `fizz(9)` gives `"Fizz"` and `fizz(4)` gives `"4"`.
/// Uses: drills 1, 2 and 3 together: `if`, `%`, `to_string`
pub fn fizz(n: u32) -> String {
    if n % 3 == 0 {
        "Fizz".to_string()
    } else {
        n.to_string()
    }
}

/// Drill 5: Return the first multiple of 7 that is equal to or greater than `start`. Example: `next_multiple_of_7(10)` gives `14`.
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

/// Drill 6: Return how many times you can halve `n` (whole division) before it reaches 1. Example: `halvings(8)` gives `3`: 8, 4, 2, 1.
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

/// Drill 7: Return the sum of the whole numbers from 1 to `n`. Example: `sum_to(4)` gives `10`, which is 1 + 2 + 3 + 4.
/// Uses: `for i in 1..=n` with a `let mut total`
pub fn sum_to(n: u32) -> u32 {
    let mut total = 0;
    for i in 1..=n {
        total += i;
    }
    total
}

/// Drill 8: Return the numbers from `n` down to 1 in a vector. Example: `count_down(3)` gives `vec![3, 2, 1]`.
/// Uses: `(1..=n).rev().collect()`
pub fn count_down(n: u32) -> Vec<u32> {
    (1..=n).rev().collect()
}

/// Drill 9: Return the even numbers from 0 up to, but not including, `n`. Example: `evens_below(7)` gives `vec![0, 2, 4, 6]`.
/// Uses: `(0..n).step_by(2)`
pub fn evens_below(n: u32) -> Vec<u32> {
    (0..n).step_by(2).collect()
}
