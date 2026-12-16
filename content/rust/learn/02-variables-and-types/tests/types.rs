use variables_and_types::*;

fn close(a: f64, b: f64) -> bool {
    (a - b).abs() < 1e-9
}

#[test]
fn freezing_and_boiling() {
    assert!(close(celsius_to_fahrenheit(0.0), 32.0), "0 C should be 32 F, got {}", celsius_to_fahrenheit(0.0));
    assert!(close(celsius_to_fahrenheit(100.0), 212.0), "100 C should be 212 F, got {}", celsius_to_fahrenheit(100.0));
}

#[test]
fn body_temperature_keeps_the_fraction() {
    assert!(close(celsius_to_fahrenheit(37.0), 98.6), "37 C should be 98.6 F, got {}: use 9.0 / 5.0, since 9 / 5 in integers is 1", celsius_to_fahrenheit(37.0));
    assert!(close(celsius_to_fahrenheit(-40.0), -40.0), "-40 C should be -40 F, got {}", celsius_to_fahrenheit(-40.0));
}

#[test]
fn hms_basic() {
    assert_eq!(seconds_to_hms(3725), (1, 2, 5), "3725 s is 1 hour, 2 minutes and 5 seconds");
}

#[test]
fn hms_edges() {
    assert_eq!(seconds_to_hms(0), (0, 0, 0), "0 s is (0, 0, 0)");
    assert_eq!(seconds_to_hms(59), (0, 0, 59), "59 s is (0, 0, 59)");
    assert_eq!(seconds_to_hms(86399), (23, 59, 59), "86399 s is (23, 59, 59): minutes are (total % 3600) / 60");
}

#[test]
fn average_with_fraction() {
    assert!(close(average(3, 4), 3.5), "average(3, 4) should be 3.5, got {}: convert to f64 before dividing", average(3, 4));
    assert!(close(average(-3, 3), 0.0), "average(-3, 3) should be 0.0, got {}", average(-3, 3));
}

#[test]
fn average_does_not_overflow() {
    assert!(close(average(i32::MAX, i32::MAX), i32::MAX as f64), "average(i32::MAX, i32::MAX) should be i32::MAX: convert each to f64 before adding");
}

#[test]
fn sums_an_array() {
    assert_eq!(sum_array([1, 2, 3, 4, 5]), 15, "1 + 2 + 3 + 4 + 5 is 15");
    assert_eq!(sum_array([-10, 10, 0, 0, 7]), 7, "negative values count too: the sum is 7");
}
