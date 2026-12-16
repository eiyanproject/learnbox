use enums_and_match::*;

fn close(a: f64, b: f64) -> bool {
    (a - b).abs() < 1e-9
}

#[test]
fn circle_area() {
    assert!(close(Shape::Circle { radius: 2.0 }.area(), std::f64::consts::PI * 4.0), "Shape::Circle {{ radius: 2.0 }}.area() should be about std::f64::consts::PI * 4.0");
}

#[test]
fn square_and_rectangle_area() {
    assert!(close(Shape::Square(3.0).area(), 9.0), "Shape::Square(3.0).area() should be about 9.0");
    assert!(close(Shape::Rectangle { width: 2.5, height: 4.0 }.area(), 10.0), "Shape::Rectangle {{ width: 2.5, height: 4.0 }}.area() should be about 10.0");
}

#[test]
fn coins() {
    let total: u32 = [Coin::Penny, Coin::Nickel, Coin::Dime, Coin::Quarter]
        .into_iter()
        .map(value_in_cents)
        .sum();
    assert_eq!(total, 41, "total should be 41: penny 1, nickel 5, dime 10, quarter 25 add up to 41");
    assert_eq!(value_in_cents(Coin::Quarter), 25, "value_in_cents(Coin::Quarter) should return 25");
}

#[test]
fn classify_numbers() {
    assert_eq!(classify(-7), "negative", "classify(-7) should return \"negative\"");
    assert_eq!(classify(0), "zero", "classify(0) should return \"zero\"");
    assert_eq!(classify(1), "small", "classify(1) should return \"small\"");
    assert_eq!(classify(9), "small", "classify(9) should return \"small\": 1..=9 includes 9");
    assert_eq!(classify(10), "large", "classify(10) should return \"large\": 10 and above are large");
}

#[test]
fn describe_commands() {
    assert_eq!(describe(&Command::Move { x: 3, y: -1 }), "move to 3,-1", "describe(&Command::Move {{ x: 3, y: -1 }}) should return \"move to 3,-1\": no space after the comma");
    assert_eq!(describe(&Command::Say("hello".to_string())), "say hello", "describe(&Command::Say(\"hello\".to_string())) should return \"say hello\"");
    assert_eq!(describe(&Command::Quit), "quit", "describe(&Command::Quit) should return \"quit\"");
}
