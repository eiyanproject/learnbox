// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

use std::fmt;

/// Something that makes a sound. Already written: read it first.
pub trait Animal {
    fn sound(&self) -> String;
}

pub struct Dog;
pub struct Cat;

/// Drill 1: `Dog.sound()` is `"woof"`
/// Uses: implementing a trait: `impl Animal for Dog { ... }`
impl Animal for Dog {
    fn sound(&self) -> String {
        "woof".to_string()
    }
}

/// Drill 2: `Cat.sound()` is `"meow"`
/// Uses: the same trait, a second type
impl Animal for Cat {
    fn sound(&self) -> String {
        "meow".to_string()
    }
}

/// Drill 3: an animal that says `moo` gets `loud()` for free, giving `"MOO!"`: write the trait's **default** method once
/// Uses: a default method in a trait, calling `self.sound()`
pub trait Loud: Animal {
    fn loud(&self) -> String {
        self.sound().to_uppercase() + "!"
    }
}

/// Drill 4: `twice(&Dog)` is `"woof woof"`; any animal works
/// Uses: a generic parameter: `animal: &impl Animal`
pub fn twice(animal: &impl Animal) -> String {
    let s = animal.sound();
    format!("{s} {s}")
}

/// Drill 5: `bigger(3, 8)` is `8`, and works for `f64` and `&str` too
/// Uses: a generic function with a bound: `<T: PartialOrd>`
pub fn bigger<T: PartialOrd>(a: T, b: T) -> T {
    if a > b { a } else { b }
}

/// Drill 6: `chorus(&[Box::new(Dog), Box::new(Cat)])` is `vec!["woof", "meow"]`; any animals work
/// Uses: a list of trait objects: `&[Box<dyn Animal>]`
pub fn chorus(animals: &[Box<dyn Animal>]) -> Vec<String> {
    let mut out = Vec::new();
    for a in animals {
        out.push(a.sound());
    }
    out
}

/// Drill 7: `format!("{}", Dog)` is `"a dog"`
/// Uses: implementing `fmt::Display` with `write!(f, ...)`
impl fmt::Display for Dog {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "a dog")
    }
}

/// Drill 8: `two_decimals(3.14159)` is `"3.14"`
/// Uses: `format!("{x:.2}")`
pub fn two_decimals(x: f64) -> String {
    format!("{x:.2}")
}

/// Drill 9: `sum_all(&[1.5, 2.5])` is `4.0`
/// Uses: `.iter().sum()`
pub fn sum_all(values: &[f64]) -> f64 {
    values.iter().sum()
}
