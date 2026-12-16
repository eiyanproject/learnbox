pub fn fizzbuzz(n: u32) -> String {
    // Divisible by both first: a chain stops at the first match.
    if n % 15 == 0 {
        "FizzBuzz".to_string()
    } else if n % 3 == 0 {
        "Fizz".to_string()
    } else if n % 5 == 0 {
        "Buzz".to_string()
    } else {
        n.to_string()
    }
}

pub fn sum_of_multiples(limit: u32) -> u32 {
    let mut total = 0;
    // 1..limit stops before limit: the task says "below".
    for n in 1..limit {
        if n % 3 == 0 || n % 5 == 0 {
            total += n;
        }
    }
    total
}

pub fn collatz_steps(n: u64) -> u32 {
    let mut n = n; // parameters are immutable, so shadow it
    let mut steps = 0;
    while n != 1 {
        n = if n % 2 == 0 { n / 2 } else { 3 * n + 1 };
        steps += 1;
    }
    steps
}

pub fn is_prime(n: u32) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    // A factor above the square root pairs with one below it.
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}
