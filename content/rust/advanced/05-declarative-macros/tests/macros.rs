use std::cell::Cell;
use std::collections::HashMap;

use declarative_macros::{count, hashmap, max_of, newtype};

#[test]
fn hashmap_literal() {
    let m = hashmap! { "a" => 1, "b" => 2, "c" => 3 };
    assert_eq!(m.len(), 3, "m.len() should return 3");
    assert_eq!(m["b"], 2, "m[\"b\"] should return 2");
    let trailing = hashmap! { 1 => "one", };
    assert_eq!(trailing[&1], "one", "trailing[&1] should return \"one\"");
    let empty: HashMap<String, u8> = hashmap! {};
    assert!(empty.is_empty(), "expected empty.is_empty() to be true: hashmap!{{}} should build an empty map");
}

#[test]
fn hashmap_is_hygienic() {
    let map = "caller's own variable";
    let m = hashmap! { "k" => map };
    assert_eq!(m["k"], "caller's own variable", "m[\"k\"] should return \"caller's own variable\": the macro's own map must not clash with the caller's map");
}

#[test]
fn max_of_many() {
    assert_eq!(max_of!(7), 7, "max_of!(7) should return 7");
    assert_eq!(max_of!(3, 9, 2), 9, "max_of!(3, 9, 2) should return 9");
    assert_eq!(max_of!(1.5, -2.0, 0.25, 1.75), 1.75, "max_of!(1.5, -2.0, 0.25, 1.75) should return 1.75");
    assert_eq!(max_of!("pear", "apple"), "pear", "max_of!(\"pear\", \"apple\") should return \"pear\"");
}

#[test]
fn max_of_evaluates_each_argument_once() {
    let calls = Cell::new(0);
    let next = |v: i32| {
        calls.set(calls.get() + 1);
        v
    };
    assert_eq!(max_of!(next(1), next(5), next(3)), 5, "max_of!(next(1), next(5), next(3)) should return 5");
    assert_eq!(calls.get(), 3, "calls.get() should return 3: evaluate each argument once, into a local first");
}

#[test]
fn count_tokens() {
    const N: usize = count!(a b c d);
    assert_eq!(N, 4, "N should be 4: count! should give a usize usable in a const");
    assert_eq!(count!(), 0, "count!() should return 0");
    assert_eq!(count!((nested group) [counts] {as one}), 3, "count!((nested group) [counts] {{as one}}) should return 3: each bracketed group is one token tree");
}

newtype!(UserId, u64);
newtype!(Celsius, f64);

#[test]
fn newtypes() {
    let id = UserId(42);
    let copy = id;
    assert_eq!(id, copy, "id should be copy");
    assert_eq!(UserId::from(7).0, 7, "UserId::from(7).0 should return 7");
    let t: Celsius = 21.5.into();
    assert_eq!(format!("{t:?}"), "Celsius(21.5)", "format!(\"{{t:?}}\") should return \"Celsius(21.5)\": derive Debug on the newtype");
}
