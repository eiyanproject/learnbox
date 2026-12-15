// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Drill 1: `call_twice(|x| x + 3, 1)` is `7`
/// Uses: a closure parameter: `F: Fn(i32) -> i32`
pub fn call_twice<F: Fn(i32) -> i32>(f: F, x: i32) -> i32 {
    f(f(x))
}

/// Drill 2: `multiplier(3)` is a closure: `multiplier(3)(5)` is `15`
/// Uses: `move |x| x * n`, returned as `impl Fn(i32) -> i32`
pub fn multiplier(n: i32) -> impl Fn(i32) -> i32 {
    move |x| x * n
}

/// Drill 3: `word_lengths("a bb  ccc")` is `vec![1, 2, 3]`
/// Uses: `text.split_whitespace().map(|w| w.len())`
pub fn word_lengths(text: &str) -> Vec<usize> {
    text.split_whitespace().map(|w| w.len()).collect()
}

/// Drill 4: `vowels("banana")` is `3`
/// Uses: `s.chars().filter(|c| matches!(c, 'a' | 'e' | 'i' | 'o' | 'u')).count()`
pub fn vowels(s: &str) -> usize {
    s.chars().filter(|c| matches!(c, 'a' | 'e' | 'i' | 'o' | 'u')).count()
}

/// Drill 5: `doubled(&[1, 2, 3])` is `vec![2, 4, 6]`
/// Uses: `.iter().map(|n| n * 2).collect()`
pub fn doubled(nums: &[i32]) -> Vec<i32> {
    nums.iter().map(|n| n * 2).collect()
}

/// Drill 6: `sum_of_squares(&[1, 2, 3])` is `14`
/// Uses: `.map(...)` then `.sum()`
pub fn sum_of_squares(nums: &[i32]) -> i32 {
    nums.iter().map(|n| n * n).sum()
}

/// Drill 7: `positives(&[3, -1, 0, 5])` is `vec![3, 5]`
/// Uses: `.filter(|n| **n > 0)` then `.copied()`
pub fn positives(nums: &[i32]) -> Vec<i32> {
    nums.iter().filter(|n| **n > 0).copied().collect()
}

/// Drill 8: `count_odd(&[1, 2, 3])` is `2`
/// Uses: `.filter(...).count()`
pub fn count_odd(nums: &[i32]) -> usize {
    nums.iter().filter(|n| *n % 2 != 0).count()
}

/// Drill 9: `product(&[2, 3, 4])` is `24`; an empty slice gives `1`
/// Uses: `.fold(1, |acc, n| acc * n)`
pub fn product(nums: &[i32]) -> i32 {
    nums.iter().fold(1, |acc, n| acc * n)
}
