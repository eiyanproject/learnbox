// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// Two values of the same type. Already written: read it first.
#[derive(Debug, PartialEq)]
pub struct Pair<T> {
    pub a: T,
    pub b: T,
}

/// One value of any type.
pub struct Wrapper<T> {
    pub value: T,
}

/// Drill 1: Write `Pair::new(a, b)`, which builds a pair. Example: `Pair::new(1, 2)` gives `Pair { a: 1, b: 2 }`.
/// Uses: an `impl<T>` block on a generic struct
impl<T> Pair<T> {
    pub fn new(a: T, b: T) -> Self {
        todo!()
    }
}

/// Drill 2: Return the pair with its two values swapped. Example: `Pair { a: 1, b: 2 }.swap()` gives `Pair { a: 2, b: 1 }`.
/// Uses: a `self` method that moves both values
impl<T> Pair<T> {
    pub fn swap(self) -> Pair<T> {
        todo!()
    }
}

/// Drill 3: Return the larger of the pair's two values. Example: `Pair { a: 3, b: 9 }.larger()` gives `9`.
/// Uses: an `impl` with bounds: `impl<T: PartialOrd + Copy>`
impl<T: PartialOrd + Copy> Pair<T> {
    pub fn larger(&self) -> T {
        todo!()
    }
}

/// Drill 4: Return a reference to the wrapped value. Example: `Wrapper { value: 5 }.get()` gives `&5`.
/// Uses: returning a reference to a field: `&self.value`
impl<T> Wrapper<T> {
    pub fn get(&self) -> &T {
        todo!()
    }
}

/// Drill 5: Return the first item, or `None` for an empty list. Example: `first(&[4, 5])` gives `Some(4)`.
/// Uses: a generic function: `fn first<T: Copy>`
pub fn first<T: Copy>(items: &[T]) -> Option<T> {
    todo!()
}

/// Drill 6: Return the shorter of two texts, or the first one if they are the same length. Example: `shorter("hi", "hello")` gives `"hi"`.
/// Uses: a signature with a lifetime: both inputs and the result are `&'a str`
pub fn shorter<'a>(a: &'a str, b: &'a str) -> &'a str {
    todo!()
}

/// Drill 7: Return the text before the first comma, or all of it if there is no comma. Example: `before_comma("red, green")` gives `"red"`.
/// Uses: `text.find(',')` and the slice `&text[..i]`
pub fn before_comma(text: &str) -> &str {
    todo!()
}

/// Drill 8: Return the text up to and including the first colon, or all of it if there is no colon. Example: `through_colon("key: value")` gives `"key:"`.
/// Uses: the inclusive slice `&text[..=i]`
pub fn through_colon(text: &str) -> &str {
    todo!()
}
