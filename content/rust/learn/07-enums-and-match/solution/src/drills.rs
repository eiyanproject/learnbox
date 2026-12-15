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
    match light {
        Light::Red => Light::Green,
        Light::Green => Light::Yellow,
        Light::Yellow => Light::Red,
    }
}

/// Drill 2: `seconds(&Light::Red)` is `30`; yellow `5`, green `25`
/// Uses: `match` producing a number
pub fn seconds(light: &Light) -> u32 {
    match light {
        Light::Red => 30,
        Light::Yellow => 5,
        Light::Green => 25,
    }
}

/// Drill 3: `lives(&Pet::Cat { lives: 9 })` is `9`; any other pet `1`
/// Uses: binding a named field: `Pet::Cat { lives } => *lives`
pub fn lives(pet: &Pet) -> u32 {
    match pet {
        Pet::Cat { lives } => *lives,
        _ => 1,
    }
}

/// Drill 4: `pet_text(&Pet::Dog("rex".into()))` is `"dog rex"`; a cat with 9 lives is `"cat with 9 lives"`; a fish is `"fish"`
/// Uses: binding variant data in each arm, and `format!`
pub fn pet_text(pet: &Pet) -> String {
    match pet {
        Pet::Dog(name) => format!("dog {name}"),
        Pet::Cat { lives } => format!("cat with {lives} lives"),
        Pet::Fish => "fish".to_string(),
    }
}

/// Drill 5: `size_word(0)` is `"none"`, 1 to 3 `"few"`, more `"many"`
/// Uses: an arm with a guard: `n if n <= 3 => ...`, and `_`
pub fn size_word(n: u32) -> String {
    match n {
        0 => "none".to_string(),
        n if n <= 3 => "few".to_string(),
        _ => "many".to_string(),
    }
}

/// Drill 6: `dog_name(&pet)` is the dog's name, or `""` for any other pet
/// Uses: `if let Pet::Dog(name) = pet { ... } else { ... }`
pub fn dog_name(pet: &Pet) -> String {
    if let Pet::Dog(name) = pet {
        name.clone()
    } else {
        "".to_string()
    }
}

/// Drill 7: `can_go(&Light::Green)` is `true`, anything else `false`
/// Uses: `matches!(light, Light::Green)`
pub fn can_go(light: &Light) -> bool {
    matches!(light, Light::Green)
}

/// Drill 8: `is_fish(&Pet::Fish)` is `true`
/// Uses: `matches!` on a variant with no data
pub fn is_fish(pet: &Pet) -> bool {
    matches!(pet, Pet::Fish)
}

/// Drill 9: `Light::Red.is_red()` is `true`
/// Uses: a method on an enum: `impl Light { ... }`
impl Light {
    pub fn is_red(&self) -> bool {
        matches!(self, Light::Red)
    }
}
