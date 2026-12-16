use generics_typestate::*;

#[test]
fn associated_constants() {
    assert_eq!(Triangle::SIDES, 3, "Triangle::SIDES should return 3");
    assert_eq!(<Square as Shape>::name(), "square", "<Square as Shape>::name() should return \"square\"");
    assert_eq!(total_sides::<Triangle, Square>(), 7);
    assert_eq!(total_sides::<Square, Square>(), 8);
}

#[test]
fn tagged_meters() {
    let h: Meters<Height> = Meters::new(2.0);
    let w: Meters<Width> = Meters::new(3.5);
    assert_eq!(h.value(), 2.0, "h.value() should return 2.0");
    assert_eq!(area(h, w), 7.0, "area(h, w) should return 7.0");
    assert_eq!(std::mem::size_of::<Meters<Height>>(), std::mem::size_of::<f64>(), "std::mem::size_of::<Meters<Height>>() should return std::mem::size_of::<f64>(): the tag must be PhantomData, which takes no space");
}

#[test]
fn request_builder() {
    let r = Request::new().url("https://example.com").header("Accept", "json").header("X-Id", "7");
    assert_eq!(r.send(), "GET https://example.com [Accept: json, X-Id: 7]", "r.send() should return \"GET https://example.com [Accept: json, X-Id: 7]\": headers in the order added, joined by \", \"");
    assert_eq!(Request::new().url("/health").send(), "GET /health []", "Request::new().url(\"/health\").send() should return \"GET /health []\": no headers prints []");
}

#[test]
fn typestate_types() {
    fn is_ready(_: &Request<HasUrl>) {}
    let r = Request::new().url("/x");
    is_ready(&r);
    let _empty: Request<Empty> = Request::new();
}

#[test]
fn largest_by_key() {
    let words = ["pear", "fig", "banana", "kiwi"];
    assert_eq!(largest_by(&words, |w| w.len()), Some(&"banana"), "largest_by(&words, |w| w.len()) should return Some(&\"banana\"): keep the first item with the largest key");
    assert_eq!(largest_by(&[3.5, -1.0, 9.25], |x| *x), Some(&9.25), "largest_by(&[3.5, -1.0, 9.25], |x| *x) should return Some(&9.25)");
    assert_eq!(largest_by(&words, |w| w.chars().last()), Some(&"pear"), "largest_by(&words, |w| w.chars().last()) should return Some(&\"pear\")");
    let empty: [i32; 0] = [];
    assert_eq!(largest_by(&empty, |x| *x), None, "largest_by(&empty, |x| *x) should return None: an empty slice gives None");
}

#[test]
fn invalid_transitions_do_not_compile() {
    // Request::new().send() and Request::new().header(..) must not exist.
    // Checked from the source, since a test cannot contain code that fails to compile.
    let src = std::fs::read_to_string(concat!(env!("CARGO_MANIFEST_DIR"), "/src/lib.rs")).unwrap();
    let empty_impl = src.split("impl Request<Empty>").nth(1).expect("impl Request<Empty> block");
    let empty_block = &empty_impl[..empty_impl.find("\nimpl").unwrap_or(empty_impl.len())];
    assert!(!empty_block.contains("fn send"), "send belongs only to Request<HasUrl>");
    assert!(!empty_block.contains("fn header"), "header belongs only to Request<HasUrl>");
}
