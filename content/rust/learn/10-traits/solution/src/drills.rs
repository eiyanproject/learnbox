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

/// Drill 1: Make `Dog` an `Animal` whose sound is `"woof"`. Example: `Dog.sound()` gives `"woof"`.
/// Uses: implementing a trait: `impl Animal for Dog { ... }`
impl Animal for Dog {
    fn sound(&self) -> String {
        "woof".to_string()
    }
}

/// Drill 2: Make `Cat` an `Animal` whose sound is `"meow"`. Example: `Cat.sound()` gives `"meow"`.
/// Uses: the same trait, a second type
impl Animal for Cat {
    fn sound(&self) -> String {
        "meow".to_string()
    }
}

/// Drill 3: Write the trait's default method `loud`, once: the animal's sound in capitals with `!` added. Example: an animal that says `moo` gets `loud()` giving `"MOO!"`.
/// Uses: a default method in a trait, calling `self.sound()`
pub trait Loud: Animal {
    fn loud(&self) -> String {
        self.sound().to_uppercase() + "!"
    }
}

/// Drill 4: Return any animal's sound twice, with a space between. Example: `twice(&Dog)` gives `"woof woof"`.
/// Uses: a generic parameter: `animal: &impl Animal`
pub fn twice(animal: &impl Animal) -> String {
    let s = animal.sound();
    format!("{s} {s}")
}

/// Drill 5: Return the larger of two values of any comparable type. Example: `bigger(3, 8)` gives `8`; it works for `f64` and `&str` too.
/// Uses: a generic function with a bound: `<T: PartialOrd>`
pub fn bigger<T: PartialOrd>(a: T, b: T) -> T {
    if a > b { a } else { b }
}

/// Drill 6: Return the sound of every animal in the list, in order. Example: `chorus(&[Box::new(Dog), Box::new(Cat)])` gives `vec!["woof", "meow"]`.
/// Uses: a list of trait objects: `&[Box<dyn Animal>]`
pub fn chorus(animals: &[Box<dyn Animal>]) -> Vec<String> {
    let mut out = Vec::new();
    for a in animals {
        out.push(a.sound());
    }
    out
}

/// Drill 7: Make a `Dog` print as `a dog`. Example: `format!("{}", Dog)` gives `"a dog"`.
/// Uses: implementing `fmt::Display` with `write!(f, ...)`
impl fmt::Display for Dog {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "a dog")
    }
}

/// Drill 8: Return the number as text with exactly two decimal places. Example: `two_decimals(3.14159)` gives `"3.14"`.
/// Uses: `format!("{x:.2}")`
pub fn two_decimals(x: f64) -> String {
    format!("{x:.2}")
}

/// Drill 9: Return the sum of all the numbers. Example: `sum_all(&[1.5, 2.5])` gives `4.0`.
/// Uses: `.iter().sum()`
pub fn sum_all(values: &[f64]) -> f64 {
    values.iter().sum()
}
