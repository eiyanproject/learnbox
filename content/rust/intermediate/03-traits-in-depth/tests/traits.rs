use traits_in_depth::*;

#[test]
fn money_arithmetic() {
    let a = Money::new(1250);
    let b = Money::new(300);
    assert_eq!(a + b, Money::new(1550), "a + b should return Money::new(1550): impl Add for Money");
    assert_eq!(a - b, Money::new(950), "a - b should return Money::new(950)");
    assert_eq!(b * 3, Money::new(900), "b * 3 should return Money::new(900): impl Mul<i64> for Money");
    assert_eq!(-a, Money::new(-1250), "-a should return Money::new(-1250): impl Neg for Money");
    let mut c = a;
    c += b;
    c += b;
    assert_eq!(c, Money::new(1850), "c should be Money::new(1850): impl AddAssign for Money");
}

#[test]
fn money_display() {
    assert_eq!(Money::new(1234).to_string(), "12.34", "Money::new(1234).to_string() should return \"12.34\"");
    assert_eq!(Money::new(5).to_string(), "0.05", "Money::new(5).to_string() should return \"0.05\": pad the cents to two digits: {{:02}}");
    assert_eq!(Money::new(-50).to_string(), "-0.50", "Money::new(-50).to_string() should return \"-0.50\": print the sign, then format cents.abs()");
    assert_eq!(Money::new(100000).to_string(), "1000.00", "Money::new(100000).to_string() should return \"1000.00\"");
}

#[test]
fn stack_container() {
    let s = Stack { items: vec!["a", "b"] };
    assert_eq!(s.get(1), Some(&"b"), "s.get(1) should return Some(&\"b\")");
    assert_eq!(s.get(5), None, "s.get(5) should return None");
    assert_eq!(s.first(), Some(&"a"), "s.first() should return Some(&\"a\")");
    assert_eq!(s.len(), 2, "s.len() should return 2");
    assert!(!s.is_empty(), "expected s.is_empty() to be false");
    let empty: Stack<i32> = Stack { items: vec![] };
    assert!(empty.is_empty() && empty.first().is_none(), "expected empty.is_empty() && empty.first().is_none() to be true");
}

struct Pair(u8, u8);

impl Container for Pair {
    type Item = u8;
    fn get(&self, i: usize) -> Option<&u8> {
        match i {
            0 => Some(&self.0),
            1 => Some(&self.1),
            _ => None,
        }
    }
    fn len(&self) -> usize {
        2
    }
}

#[test]
fn defaults_work_for_other_implementors() {
    assert_eq!(Pair(7, 9).first(), Some(&7), "Pair(7, 9).first() should return Some(&7): first must be a default method built on get");
    assert_eq!(total_len(&Pair(1, 2), &Stack { items: vec![1.0, 2.0, 3.0] }), 5, "total_len(&Pair(1, 2), &Stack {{ items: vec![1.0, 2.0, 3.0] }}) should return 5");
}

#[test]
fn blanket_describe() {
    assert_eq!(42.describe(), "<42>", "42.describe() should return \"<42>\": a blanket impl<T: Display> Describe for T");
    assert_eq!("hi".describe(), "<hi>", "\"hi\".describe() should return \"<hi>\"");
    assert_eq!(Money::new(199).describe(), "<1.99>", "Money::new(199).describe() should return \"<1.99>\"");
}
