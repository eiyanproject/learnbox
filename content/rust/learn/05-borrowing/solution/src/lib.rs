pub fn first_word(s: &str) -> &str {
    // char_indices gives byte positions, safe to slice at.
    for (i, ch) in s.char_indices() {
        if ch == ' ' {
            return &s[..i]; // a view into s: nothing is copied
        }
    }
    s
}

pub fn sum(nums: &[i32]) -> i32 {
    let mut total = 0;
    for n in nums {
        total += *n;
    }
    total
}

pub fn double_all(nums: &mut [i32]) {
    for n in nums.iter_mut() {
        *n *= 2; // * writes through the reference
    }
}

pub fn append_greeting(buf: &mut String, name: &str) {
    buf.push_str("Hello, ");
    buf.push_str(name);
    buf.push('\n');
}
