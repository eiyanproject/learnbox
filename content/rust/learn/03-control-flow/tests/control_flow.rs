use control_flow::*;

#[test]
fn fizzbuzz_numbers() {
    assert_eq!(fizzbuzz(1), "1", "fizzbuzz(1) should return \"1\"");
    assert_eq!(fizzbuzz(7), "7", "fizzbuzz(7) should return \"7\"");
}

#[test]
fn fizzbuzz_words() {
    assert_eq!(fizzbuzz(9), "Fizz", "fizzbuzz(9) should return \"Fizz\"");
    assert_eq!(fizzbuzz(10), "Buzz", "fizzbuzz(10) should return \"Buzz\"");
    assert_eq!(fizzbuzz(30), "FizzBuzz", "fizzbuzz(30) should return \"FizzBuzz\": check divisible by both first");
}

#[test]
fn multiples_below_ten() {
    assert_eq!(sum_of_multiples(10), 23, "sum_of_multiples(10) should return 23: count numbers below limit that divide by 3 or 5");
}

#[test]
fn multiples_edges() {
    assert_eq!(sum_of_multiples(0), 0, "sum_of_multiples(0) should return 0");
    assert_eq!(sum_of_multiples(3), 0, "sum_of_multiples(3) should return 0");
    assert_eq!(sum_of_multiples(1000), 233168, "sum_of_multiples(1000) should return 233168");
}

#[test]
fn collatz() {
    assert_eq!(collatz_steps(1), 0, "collatz_steps(1) should return 0");
    assert_eq!(collatz_steps(6), 8, "collatz_steps(6) should return 8");
    assert_eq!(collatz_steps(27), 111, "collatz_steps(27) should return 111: halve even n, turn odd n into 3n + 1, count until 1");
}

#[test]
fn primes() {
    for p in [2, 3, 5, 7, 11, 97, 7919] {
        assert!(is_prime(p), "{p} is prime");
    }
}

#[test]
fn not_primes() {
    for n in [0, 1, 4, 9, 25, 100, 7917] {
        assert!(!is_prime(n), "{n} is not prime");
    }
}
