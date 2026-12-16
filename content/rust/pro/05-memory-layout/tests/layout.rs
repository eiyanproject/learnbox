use std::alloc::{GlobalAlloc, Layout, System};
use std::borrow::Cow;
use std::mem::size_of;
use std::cell::Cell;

use memory_layout::*;

struct Counting;

// Counted per thread, so the numbers hold even when tests run in parallel.
thread_local! {
    static ALLOCATIONS: Cell<usize> = const { Cell::new(0) };
}

fn bump() {
    // try_with: the counter may already be gone during thread teardown.
    let _ = ALLOCATIONS.try_with(|c| c.set(c.get() + 1));
}

unsafe impl GlobalAlloc for Counting {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        bump();
        unsafe { System.alloc(layout) }
    }
    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        unsafe { System.dealloc(ptr, layout) }
    }
    unsafe fn realloc(&self, ptr: *mut u8, layout: Layout, new_size: usize) -> *mut u8 {
        bump();
        unsafe { System.realloc(ptr, layout, new_size) }
    }
}

#[global_allocator]
static ALLOC: Counting = Counting;

fn allocations(f: impl FnOnce()) -> usize {
    let before = ALLOCATIONS.with(|c| c.get());
    f();
    ALLOCATIONS.with(|c| c.get()) - before
}

#[test]
fn field_order_removes_padding() {
    assert_eq!(size_of::<Wasteful>(), 24, "size_of::<Wasteful>() should return 24");
    assert_eq!(size_of::<Packed>(), 16, "size_of::<Packed>() should return 16: put the largest fields first");
}

#[test]
fn packed_still_holds_every_field() {
    let p = Packed::new(1, 2, 3, 4);
    assert_eq!((p.a, p.b, p.c, p.d), (1, 2, 3, 4), "(p.a, p.b, p.c, p.d) should return (1, 2, 3, 4): new keeps its parameter order");
}

#[test]
fn sum_digits_is_correct_and_allocation_free() {
    assert_eq!(sum_digits("a1b2c3"), 6, "sum_digits(\"a1b2c3\") should return 6");
    assert_eq!(sum_digits("no digits"), 0, "sum_digits(\"no digits\") should return 0");
    assert_eq!(sum_digits("2026-09-18"), 2 + 0 + 2 + 6 + 0 + 9 + 1 + 8, "sum_digits(\"2026-09-18\") should return 2 + 0 + 2 + 6 + 0 + 9 + 1 + 8");
    let text = "order 66 shipped 1234 units".repeat(20);
    assert_eq!(allocations(|| { std::hint::black_box(sum_digits(&text)); }), 0, "allocations(|| {{ std::hint::black_box(sum_digits(&text)); }}) should return 0: loop over s.bytes(); collect nothing");
}

#[test]
fn join_allocates_once() {
    assert_eq!(join_with_capacity(&["a", "b", "c"], ", "), "a, b, c", "join_with_capacity(&[\"a\", \"b\", \"c\"], \", \") should return \"a, b, c\"");
    assert_eq!(join_with_capacity(&[], "-"), "", "join_with_capacity(&[], \"-\") should return \"\": no parts gives an empty string");
    assert_eq!(join_with_capacity(&["solo"], "-"), "solo", "join_with_capacity(&[\"solo\"], \"-\") should return \"solo\"");
    let parts: Vec<&str> = "the quick brown fox jumps over the lazy dog".split(' ').collect();
    assert_eq!(allocations(|| { std::hint::black_box(join_with_capacity(&parts, " ")); }), 1, "allocations(|| {{ std::hint::black_box(join_with_capacity(&parts, \" \")); }}) should return 1: add up the lengths first, then String::with_capacity");
}

#[test]
fn normalize_borrows_when_possible() {
    assert!(matches!(normalize("already lower"), Cow::Borrowed("already lower")), "expected matches!(normalize(\"already lower\"), Cow::Borrowed(\"already lower\")) to be true: text needing no change is borrowed");
    assert!(matches!(normalize("  padded  "), Cow::Borrowed("padded")), "expected matches!(normalize(\"  padded  \"), Cow::Borrowed(\"padded\")) to be true: trimming alone still borrows a slice");
    let upper = normalize("  Mixed Case  ");
    assert!(matches!(upper, Cow::Owned(_)), "expected matches!(upper, Cow::Owned(_)) to be true: upper-case letters need an owned copy");
    assert_eq!(upper, "mixed case", "upper should be \"mixed case\"");
    assert_eq!(allocations(|| { std::hint::black_box(normalize("plain text")); }), 0, "allocations(|| {{ std::hint::black_box(normalize(\"plain text\")); }}) should return 0: borrowed text allocates nothing");
}

#[test]
fn buffer_is_reused() {
    let lines = ["one two", "  three  ", "", "four five six"];
    assert_eq!(count_words_reusing_buffer(&lines), [2, 1, 0, 3], "count_words_reusing_buffer(&lines) should return [2, 1, 0, 3]");
    let many: Vec<&str> = std::iter::repeat("a b c").take(200).collect();
    let allocs = allocations(|| { std::hint::black_box(count_words_reusing_buffer(&many)); });
    assert!(allocs <= 4, "allocated {allocs} times; reuse one buffer");
}
