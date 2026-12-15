// Practice drills. You write each one in the lesson text, in the box under
// the part that teaches it; this file is where they are saved. Keep the
// `/// Drill N:` lines: they mark where each drill starts. The hidden tests
// read this file directly, so it needs no `mod` line.

/// A traffic light. Already written: read it first.
#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Light {
    Red,
    Yellow,
    Green,
}

/// A pet; two of the variants carry data.
#[derive(Debug, PartialEq)]
pub enum Pet {
    Dog(String),
    Cat { lives: u32 },
    Fish,
}

/// Drill 1: `next_light(Light::Red)` is `Light::Green`; green goes to yellow, yellow to red
/// Uses: a `match` with one arm per variant
pub fn next_light(light: Light) -> Light {
    todo!()
}

/// Drill 2: `seconds(&Light::Red)` is `30`; yellow `5`, green `25`
/// Uses: `match` producing a number
pub fn seconds(light: &Light) -> u32 {
    todo!()
}

/// Drill 3: `lives(&Pet::Cat { lives: 9 })` is `9`; any other pet `1`
/// Uses: binding a named field: `Pet::Cat { lives } => *lives`
pub fn lives(pet: &Pet) -> u32 {
    todo!()
}

/// Drill 4: `pet_text(&Pet::Dog("rex".into()))` is `"dog rex"`; a cat with 9 lives is `"cat with 9 lives"`; a fish is `"fish"`
/// Uses: binding variant data in each arm, and `format!`
pub fn pet_text(pet: &Pet) -> String {
    todo!()
}

/// Drill 5: `size_word(0)` is `"none"`, 1 to 3 `"few"`, more `"many"`
/// Uses: an arm with a guard: `n if n <= 3 => ...`, and `_`
pub fn size_word(n: u32) -> String {
    todo!()
}

/// Drill 6: `dog_name(&pet)` is the dog's name, or `""` for any other pet
/// Uses: `if let Pet::Dog(name) = pet { ... } else { ... }`
pub fn dog_name(pet: &Pet) -> String {
    todo!()
}

/// Drill 7: `can_go(&Light::Green)` is `true`, anything else `false`
/// Uses: `matches!(light, Light::Green)`
pub fn can_go(light: &Light) -> bool {
    todo!()
}

/// Drill 8: `is_fish(&Pet::Fish)` is `true`
/// Uses: `matches!` on a variant with no data
pub fn is_fish(pet: &Pet) -> bool {
    todo!()
}

/// Drill 9: `Light::Red.is_red()` is `true`
/// Uses: a method on an enum: `impl Light { ... }`
impl Light {
    pub fn is_red(&self) -> bool {
        todo!()
    }
}
