use smart_pointers::*;

#[test]
fn expression_eval() {
    let e = mul(add(num(1.0), num(2.0)), neg(num(3.0)));
    assert_eq!(e.eval(), -9.0, "e.eval() should return -9.0");
    assert_eq!(num(2.5).eval(), 2.5, "num(2.5).eval() should return 2.5");
}

#[test]
fn expression_display() {
    let e = mul(add(num(1.0), num(2.0)), neg(num(3.0)));
    assert_eq!(e.to_string(), "((1 + 2) * -3)", "e.to_string() should return \"((1 + 2) * -3)\": bracket every Add and Mul, with spaces around the operator");
    assert_eq!(add(num(0.5), mul(num(2.0), num(4.0))).to_string(), "(0.5 + (2 * 4))", "add(num(0.5), mul(num(2.0), num(4.0))).to_string() should return \"(0.5 + (2 * 4))\"");
}

#[test]
fn deep_expression() {
    let mut e = num(0.0);
    for i in 1..=1000 {
        e = add(e, num(i as f64));
    }
    assert_eq!(e.eval(), 500500.0, "e.eval() should return 500500.0");
}

#[test]
fn shared_log_handles_see_the_same_entries() {
    let log = SharedLog::new();
    let a = log.clone_handle();
    let b = a.clone_handle();
    assert_eq!(log.handle_count(), 3, "log.handle_count() should return 3: Rc::strong_count of the shared Rc");
    a.push("from a");
    b.push("from b");
    log.push("from log");
    assert_eq!(log.entries(), ["from a", "from b", "from log"], "log.entries() should return [\"from a\", \"from b\", \"from log\"]");
    drop(a);
    assert_eq!(b.handle_count(), 2, "b.handle_count() should return 2");
}

#[test]
fn try_push_does_not_panic_while_borrowed() {
    let log = SharedLog::new();
    let other = log.clone_handle();
    log.push("first");
    let pushed_during_borrow = log.with_entries(|entries| {
        assert_eq!(entries.len(), 1, "entries.len() should return 1");
        other.try_push("while reading")
    });
    assert!(!pushed_during_borrow, "expected pushed_during_borrow to be false");
    assert!(other.try_push("after"), "expected other.try_push(\"after\") to be true: the borrow has ended, so this push should work");
    assert_eq!(log.entries(), ["first", "after"], "log.entries() should return [\"first\", \"after\"]");
}
