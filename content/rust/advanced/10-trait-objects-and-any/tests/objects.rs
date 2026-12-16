use std::any::Any;

use trait_objects::*;

fn registry() -> Registry {
    let mut r = Registry::new();
    r.register(Box::new(Counter { calls: 0 }));
    r.register(Box::new(Uppercase));
    r.register(Box::new(Suffix("!".into())));
    r
}

#[test]
fn names_in_order() {
    assert_eq!(registry().names(), ["counter", "upper", "suffix"], "registry().names() should return [\"counter\", \"upper\", \"suffix\"]: names in registration order");
}

#[test]
fn pipeline_through_trait_objects() {
    let mut r = registry();
    assert_eq!(r.run_all("hello"), "HELLO!", "r.run_all(\"hello\") should return \"HELLO!\": each plugin gets the previous one's output");
    assert_eq!(r.run_all("again"), "AGAIN!", "r.run_all(\"again\") should return \"AGAIN!\"");
}

#[test]
fn find_by_concrete_type() {
    let mut r = registry();
    r.run_all("a");
    r.run_all("b");
    let counter: &Counter = r.find::<Counter>().expect("a Counter is registered");
    assert_eq!(counter.calls, 2, "counter.calls should be 2: Counter adds 1 on each run");
    assert_eq!(r.find::<Suffix>().map(|s| s.0.as_str()), Some("!"), "r.find::<Suffix>().map(|s| s.0.as_str()) should return Some(\"!\"): downcast_ref through as_any");
}

#[test]
fn find_missing_type() {
    let mut r = Registry::new();
    r.register(Box::new(Uppercase));
    assert!(r.find::<Counter>().is_none(), "expected r.find::<Counter>().is_none() to be true: no plugin of that type gives None");
    assert_eq!(Registry::new().run_all("unchanged"), "unchanged", "Registry::new().run_all(\"unchanged\") should return \"unchanged\": no plugins: the input comes back unchanged");
}

#[test]
fn user_defined_plugins_work() {
    struct Reverse;
    impl Plugin for Reverse {
        fn name(&self) -> &str {
            "reverse"
        }
        fn run(&mut self, input: &str) -> String {
            input.chars().rev().collect()
        }
        fn as_any(&self) -> &dyn Any {
            self
        }
    }
    let mut r = registry();
    r.register(Box::new(Reverse));
    assert_eq!(r.run_all("ab"), "!BA", "r.run_all(\"ab\") should return \"!BA\"");
}

#[test]
fn describe_any() {
    assert_eq!(describe_value(&42i32), "i32 42", "describe_value(&42i32) should return \"i32 42\"");
    assert_eq!(describe_value(&String::from("hello")), "String hello", "describe_value(&String::from(\"hello\")) should return \"String hello\"");
    assert_eq!(describe_value(&"hi"), "&str hi", "describe_value(&\"hi\") should return \"&str hi\": a &str is a different type from String");
    assert_eq!(describe_value(&4.5f64), "something else", "describe_value(&4.5f64) should return \"something else\": any other type is something else");
}
