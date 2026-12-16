use generics_and_lifetimes::*;

#[test]
fn longest_picks_longer() {
    assert_eq!(longest("hello", "hi"), "hello", "longest(\"hello\", \"hi\") should return \"hello\"");
    assert_eq!(longest("a", "abc"), "abc", "longest(\"a\", \"abc\") should return \"abc\"");
}

#[test]
fn longest_prefers_first_on_tie() {
    let a = String::from("same");
    let b = String::from("size");
    assert_eq!(longest(&a, &b).as_ptr(), a.as_ptr(), "on a tie, return a itself: use > not >= when picking b");
}

#[test]
fn stack_of_numbers() {
    let mut s = Stack::new();
    assert!(s.is_empty(), "expected s.is_empty() to be true");
    s.push(1);
    s.push(2);
    assert_eq!(s.len(), 2, "s.len() should return 2");
    assert_eq!(s.peek(), Some(&2), "s.peek() should return Some(&2): peek returns a reference to the top item: self.items.last()");
    assert_eq!(s.pop(), Some(2), "s.pop() should return Some(2): pop returns the top item, last pushed first");
    assert_eq!(s.pop(), Some(1), "s.pop() should return Some(1): pop returns the top item, last pushed first");
    assert_eq!(s.pop(), None, "s.pop() should return None: pop returns the top item, last pushed first");
    assert!(s.is_empty(), "expected s.is_empty() to be true");
}

#[test]
fn stack_of_strings() {
    let mut s: Stack<String> = Stack::new();
    s.push("a".to_string());
    assert_eq!(s.peek().map(|x| x.as_str()), Some("a"), "s.peek().map(|x| x.as_str()) should return Some(\"a\")");
    assert_eq!(s.len(), 1, "s.len() should return 1");
}

#[test]
fn first_sentence_borrows_original() {
    let text = String::from("Rust is fast. It is also safe.");
    let first;
    {
        let e = Excerpt { text: &text };
        first = e.first_sentence();
    }
    assert_eq!(first, "Rust is fast.", "slice up to and including the first '.', borrowed from the original text");
}

#[test]
fn first_sentence_without_dot() {
    assert_eq!(Excerpt { text: "no dot here" }.first_sentence(), "no dot here", "Excerpt {{ text: \"no dot here\" }}.first_sentence() should return \"no dot here\": no '.' returns the whole text");
    assert_eq!(Excerpt { text: "" }.first_sentence(), "", "Excerpt {{ text: \"\" }}.first_sentence() should return \"\"");
}
