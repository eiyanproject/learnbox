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

/// Drill 1: `origin()` is the point `(0, 0)`
/// Uses: creating a struct: `Point { x: 0, y: 0 }`
pub fn origin() -> Point {
    Point { x: 0, y: 0 }
}

/// Drill 2: `point(3, 4)` is `Point { x: 3, y: 4 }`
/// Uses: field init shorthand: `Point { x, y }`
pub fn point(x: i32, y: i32) -> Point {
    Point { x, y }
}

/// Drill 3: `sum_of(&p)` is `p.x + p.y`
/// Uses: reading fields through a `&Point`
pub fn sum_of(p: &Point) -> i32 {
    p.x + p.y
}

/// Drill 4: `move_right(&mut p)` adds 1 to `p.x`
/// Uses: changing a field: `p.x += 1`
pub fn move_right(p: &mut Point) {
    p.x += 1;
}

/// Drill 5: `Point::new(1, 2)` builds a point
/// Uses: an associated function returning `Self`
impl Point {
    pub fn new(x: i32, y: i32) -> Self {
        Self { x, y }
    }
}

/// Drill 6: `p.distance()` is `|x| + |y|`: `Point { x: -3, y: 4 }.distance()` is `7`
/// Uses: a `&self` method; `self.x.abs()`
impl Point {
    pub fn distance(&self) -> i32 {
        self.x.abs() + self.y.abs()
    }
}

/// Drill 7: `p.shift(2, -1)` moves the point by that much
/// Uses: a `&mut self` method
impl Point {
    pub fn shift(&mut self, dx: i32, dy: i32) {
        self.x += dx;
        self.y += dy;
    }
}

/// Drill 8: `p.into_pair()` is `(x, y)`; it uses up the point
/// Uses: a `self` method: the point is moved
impl Point {
    pub fn into_pair(self) -> (i32, i32) {
        (self.x, self.y)
    }
}

/// Drill 9: `debug_text(&p)` is `"Point { x: 1, y: 2 }"`
/// Uses: debug formatting: `format!("{p:?}")`
pub fn debug_text(p: &Point) -> String {
    format!("{p:?}")
}
