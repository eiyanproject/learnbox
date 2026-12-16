// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// The point the drills below work on. Already written: read it first.
#[derive(Debug, Clone, PartialEq)]
pub struct Point {
    pub x: i32,
    pub y: i32,
}

/// Drill 1: Return the point at x 0, y 0. Example: `origin()` gives `Point { x: 0, y: 0 }`.
/// Uses: creating a struct: `Point { x: 0, y: 0 }`
pub fn origin() -> Point {
    Point { x: 0, y: 0 }
}

/// Drill 2: Return a point with the given x and y. Example: `point(3, 4)` gives `Point { x: 3, y: 4 }`.
/// Uses: field init shorthand: `Point { x, y }`
pub fn point(x: i32, y: i32) -> Point {
    Point { x, y }
}

/// Drill 3: Return the point's x plus its y. Example: for `Point { x: 3, y: 4 }` it gives `7`.
/// Uses: reading fields through a `&Point`
pub fn sum_of(p: &Point) -> i32 {
    p.x + p.y
}

/// Drill 4: Move the point one step right: add 1 to its x. Example: `Point { x: 3, y: 4 }` becomes `Point { x: 4, y: 4 }`.
/// Uses: changing a field: `p.x += 1`
pub fn move_right(p: &mut Point) {
    p.x += 1;
}

/// Drill 5: Write `Point::new(x, y)`, which builds a point from x and y. Example: `Point::new(1, 2)` gives `Point { x: 1, y: 2 }`.
/// Uses: an associated function returning `Self`
impl Point {
    pub fn new(x: i32, y: i32) -> Self {
        Self { x, y }
    }
}

/// Drill 6: Return how far the point is from the origin moving only along the grid: x without its sign plus y without its sign. Example: `Point { x: -3, y: 4 }.distance()` gives `7`.
/// Uses: a `&self` method; `self.x.abs()`
impl Point {
    pub fn distance(&self) -> i32 {
        self.x.abs() + self.y.abs()
    }
}

/// Drill 7: Move the point by `dx` across and `dy` up. Example: `Point { x: 1, y: 1 }.shift(2, -1)` makes it `Point { x: 3, y: 0 }`.
/// Uses: a `&mut self` method
impl Point {
    pub fn shift(&mut self, dx: i32, dy: i32) {
        self.x += dx;
        self.y += dy;
    }
}

/// Drill 8: Turn the point into a tuple `(x, y)`, using the point up. Example: `Point { x: 1, y: 2 }.into_pair()` gives `(1, 2)`.
/// Uses: a `self` method: the point is moved
impl Point {
    pub fn into_pair(self) -> (i32, i32) {
        (self.x, self.y)
    }
}

/// Drill 9: Return the point's debug text. Example: for `Point { x: 1, y: 2 }` it gives `"Point { x: 1, y: 2 }"`.
/// Uses: debug formatting: `format!("{p:?}")`
pub fn debug_text(p: &Point) -> String {
    format!("{p:?}")
}
