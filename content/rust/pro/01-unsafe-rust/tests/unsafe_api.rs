use unsafe_rust::*;

#[test]
fn splits_into_two_mutable_halves() {
    let mut data = [1, 2, 3, 4, 5];
    let (left, right) = split_at_mut(&mut data, 2);
    assert_eq!(left, [1, 2], "left should be [1, 2]");
    assert_eq!(right, [3, 4, 5], "right should be [3, 4, 5]");
    left[0] = 10;
    right[2] = 50;
    assert_eq!(data, [10, 2, 3, 4, 50], "data should be [10, 2, 3, 4, 50]");
}

#[test]
fn splits_at_the_edges() {
    let mut data = [1, 2];
    let (l, r) = split_at_mut(&mut data, 0);
    assert!(l.is_empty() && r.len() == 2, "expected l.is_empty() && r.len() == 2 to be true: mid 0 gives an empty left half");
    let (l, r) = split_at_mut(&mut data, 2);
    assert!(l.len() == 2 && r.is_empty(), "expected l.len() == 2 && r.is_empty() to be true: mid == len gives an empty right half");
    let mut empty: [i32; 0] = [];
    let (l, r) = split_at_mut(&mut empty, 0);
    assert!(l.is_empty() && r.is_empty(), "expected l.is_empty() && r.is_empty() to be true: an empty slice splits into two empty halves");
}

#[test]
#[should_panic]
fn split_past_the_end_panics() {
    let mut data = [1, 2, 3];
    split_at_mut(&mut data, 4);
}

#[test]
fn swaps_by_pointer() {
    let mut data = [1, 2, 3];
    unsafe {
        swap_unchecked(&mut data, 0, 2);
        swap_unchecked(&mut data, 1, 1);
    }
    assert_eq!(data, [3, 2, 1], "data should be [3, 2, 1]");
}

#[test]
fn buffer_grows_by_doubling() {
    let mut b = Buffer::new();
    assert_eq!((b.len(), b.capacity()), (0, 0), "(b.len(), b.capacity()) should return (0, 0): a new Buffer has capacity 0");
    for byte in b"hello" {
        b.push(*byte);
    }
    assert_eq!(b.len(), 5, "b.len() should return 5");
    assert_eq!(b.capacity(), 8, "b.capacity() should return 8: grow to 8 from 0, then double");
    for _ in 0..4 {
        b.push(b'!');
    }
    assert_eq!(b.len(), 9, "b.len() should return 9");
    assert_eq!(b.capacity(), 16, "b.capacity() should return 16: grow to 8 from 0, then double");
}

#[test]
fn buffer_as_str() {
    let mut b = Buffer::new();
    b.extend("héllo".bytes());
    assert_eq!(b.as_bytes().len(), 6, "b.as_bytes().len() should return 6");
    assert_eq!(b.as_str(), Some("héllo"), "b.as_str() should return Some(\"héllo\"): check with std::str::from_utf8");
    assert_eq!(unsafe { b.as_str_unchecked() }, "héllo", "unsafe {{ b.as_str_unchecked() }} should return \"héllo\"");

    let mut bad = Buffer::new();
    bad.push(0xff);
    assert_eq!(bad.as_str(), None, "bad.as_str() should return None: invalid UTF-8 gives None");
}

#[test]
fn unsafe_blocks_are_justified() {
    let src = std::fs::read_to_string(concat!(env!("CARGO_MANIFEST_DIR"), "/src/lib.rs")).unwrap();
    let blocks = src.matches("unsafe {").count();
    let comments = src.to_uppercase().matches("SOUND").count() + src.to_uppercase().matches("SAFETY:").count();
    assert!(blocks > 0, "no unsafe blocks at all?");
    assert!(comments >= blocks, "every unsafe block needs a comment saying why it is sound");
}
