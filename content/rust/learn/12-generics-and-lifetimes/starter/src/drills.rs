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

/// Drill 1: `Pair::new(1, 2)` is `Pair { a: 1, b: 2 }`
/// Uses: an `impl<T>` block on a generic struct
impl<T> Pair<T> {
    pub fn new(a: T, b: T) -> Self {
        todo!()
    }
}

/// Drill 2: `Pair { a: 1, b: 2 }.swap()` is `Pair { a: 2, b: 1 }`
/// Uses: a `self` method that moves both values
impl<T> Pair<T> {
    pub fn swap(self) -> Pair<T> {
        todo!()
    }
}

/// Drill 3: `Pair { a: 3, b: 9 }.larger()` is `9`
/// Uses: an `impl` with bounds: `impl<T: PartialOrd + Copy>`
impl<T: PartialOrd + Copy> Pair<T> {
    pub fn larger(&self) -> T {
        todo!()
    }
}

/// Drill 4: `Wrapper { value: 5 }.get()` is `&5`
/// Uses: returning a reference to a field: `&self.value`
impl<T> Wrapper<T> {
    pub fn get(&self) -> &T {
        todo!()
    }
}

/// Drill 5: `first(&[4, 5])` is `Some(4)`; an empty slice gives `None`
/// Uses: a generic function: `fn first<T: Copy>`
pub fn first<T: Copy>(items: &[T]) -> Option<T> {
    todo!()
}

/// Drill 6: `shorter("hi", "hello")` is `"hi"`; on a tie, the first
/// Uses: a signature with a lifetime: both inputs and the result are `&'a str`
pub fn shorter<'a>(a: &'a str, b: &'a str) -> &'a str {
    todo!()
}

/// Drill 7: `before_comma("red, green")` is `"red"`; no comma gives all the text
/// Uses: `text.find(',')` and the slice `&text[..i]`
pub fn before_comma(text: &str) -> &str {
    todo!()
}

/// Drill 8: `through_colon("key: value")` is `"key:"`, the colon included
/// Uses: the inclusive slice `&text[..=i]`
pub fn through_colon(text: &str) -> &str {
    todo!()
}
