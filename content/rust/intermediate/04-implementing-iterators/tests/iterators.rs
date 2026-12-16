use custom_iterators::*;

#[test]
fn fibonacci_start() {
    let v: Vec<u64> = Fibonacci::new().take(10).collect();
    assert_eq!(v, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34], "v should be [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]");
}

#[test]
fn fibonacci_ends_before_overflow() {
    let all: Vec<u64> = Fibonacci::new().collect();
    assert_eq!(all.len(), 94, "all.len() should return 94: end with None when checked_add overflows, after handing out the values you hold");
    assert_eq!(*all.last().unwrap(), 12200160415121876738, "*all.last().unwrap() should return 12200160415121876738");
}

#[test]
fn fibonacci_works_with_adapters() {
    let even_sum: u64 = Fibonacci::new().take_while(|&x| x < 4_000_000).filter(|x| x % 2 == 0).sum();
    assert_eq!(even_sum, 4613732, "even_sum should be 4613732");
}

#[test]
fn countdown_forward_and_back() {
    assert_eq!(Countdown::new(3).collect::<Vec<_>>(), [3, 2, 1], "Countdown::new(3).collect::<Vec<_>>() should return [3, 2, 1]");
    assert_eq!(Countdown::new(3).rev().collect::<Vec<_>>(), [1, 2, 3], "Countdown::new(3).rev().collect::<Vec<_>>() should return [1, 2, 3]: implement next_back for .rev()");
    assert_eq!(Countdown::new(0).count(), 0, "Countdown::new(0).count() should return 0");
}

#[test]
fn countdown_meets_in_the_middle() {
    let mut c = Countdown::new(4);
    assert_eq!(c.next(), Some(4), "c.next() should return Some(4)");
    assert_eq!(c.next_back(), Some(1), "c.next_back() should return Some(1)");
    assert_eq!(c.size_hint(), (2, Some(2)), "c.size_hint() should return (2, Some(2)): front - back + 1 items are left");
    assert_eq!(c.next(), Some(3), "c.next() should return Some(3)");
    assert_eq!(c.next_back(), Some(2), "c.next_back() should return Some(2)");
    assert_eq!(c.next(), None, "c.next() should return None");
    assert_eq!(c.next_back(), None, "c.next_back() should return None");
}

#[test]
fn ring_for_loops() {
    let ring = Ring { items: vec![String::from("a"), String::from("b")] };
    let mut seen = Vec::new();
    for s in &ring {
        seen.push(s.len());
    }
    assert_eq!(seen, [1, 1], "seen should be [1, 1]: for s in &ring needs IntoIterator for &Ring<T>");
    let owned: Vec<String> = ring.into_iter().collect();
    assert_eq!(owned, ["a", "b"], "owned should be [\"a\", \"b\"]");
}

#[test]
fn every_nth_on_any_iterator() {
    assert_eq!((0..10).every_nth(3).collect::<Vec<_>>(), [0, 3, 6, 9], "(0..10).every_nth(3).collect::<Vec<_>>() should return [0, 3, 6, 9]: yield positions 0, n, 2n, ...");
    assert_eq!("abcdef".chars().every_nth(2).collect::<String>(), "ace", "\"abcdef\".chars().every_nth(2).collect::<String>() should return \"ace\"");
    assert_eq!(Fibonacci::new().every_nth(1).take(3).collect::<Vec<_>>(), [0, 1, 1], "Fibonacci::new().every_nth(1).take(3).collect::<Vec<_>>() should return [0, 1, 1]");
}
