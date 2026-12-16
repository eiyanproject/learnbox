use std::borrow::Cow;

use strings_and_text::*;

#[test]
fn counts_chars_not_bytes() {
    assert_eq!(char_count("hello"), 5, "char_count(\"hello\") should return 5");
    assert_eq!(char_count("héllo"), 5, "char_count(\"héllo\") should return 5");
    assert_eq!(char_count("日本語"), 3, "char_count(\"日本語\") should return 3: count chars, not bytes");
    assert_eq!(char_count(""), 0, "char_count(\"\") should return 0");
}

#[test]
fn truncates_on_char_boundaries() {
    assert_eq!(truncate_chars("héllo", 2), "hé", "truncate_chars(\"héllo\", 2) should return \"hé\": cut at s.char_indices().nth(n)");
    assert_eq!(truncate_chars("日本語テキスト", 3), "日本語", "truncate_chars(\"日本語テキスト\", 3) should return \"日本語\"");
    assert_eq!(truncate_chars("short", 10), "short", "truncate_chars(\"short\", 10) should return \"short\"");
    assert_eq!(truncate_chars("abc", 0), "", "truncate_chars(\"abc\", 0) should return \"\"");
}

#[test]
fn truncate_returns_a_slice() {
    let text = String::from("borrowed");
    assert_eq!(truncate_chars(&text, 3).as_ptr(), text.as_ptr(), "return a slice of s, not a new String");
}

#[test]
fn capitalizes() {
    assert_eq!(capitalize_words("hello brave world"), "Hello Brave World", "capitalize_words(\"hello brave world\") should return \"Hello Brave World\"");
    assert_eq!(capitalize_words("élan vital"), "Élan Vital", "capitalize_words(\"élan vital\") should return \"Élan Vital\"");
    assert_eq!(capitalize_words("ßtraße"), "SStraße", "capitalize_words(\"ßtraße\") should return \"SStraße\": to_uppercase on a char may give several chars");
    assert_eq!(capitalize_words("a  b"), "A  B", "capitalize_words(\"a  b\") should return \"A  B\": split on ' ' to keep the spaces");
}

#[test]
fn rgb() {
    assert_eq!(parse_rgb("#ff8000"), Some((255, 128, 0)), "parse_rgb(\"#ff8000\") should return Some((255, 128, 0))");
    assert_eq!(parse_rgb("#000000"), Some((0, 0, 0)), "parse_rgb(\"#000000\") should return Some((0, 0, 0))");
    assert_eq!(parse_rgb("#FFffFF"), Some((255, 255, 255)), "parse_rgb(\"#FFffFF\") should return Some((255, 255, 255))");
}

#[test]
fn rgb_rejects() {
    for bad in ["ff8000", "#ff800", "#ff80000", "#gg0000", "#ff80é", "", "#"] {
        assert_eq!(parse_rgb(bad), None, "parse_rgb({bad:?}) should return None");
    }
}

#[test]
fn normalize_borrows_when_clean() {
    assert!(matches!(normalize_spaces("already clean"), Cow::Borrowed("already clean")), "clean text should come back as Cow::Borrowed(s), not a copy");
}

#[test]
fn normalize_collapses_runs() {
    let out = normalize_spaces("too   many  spaces");
    assert!(matches!(out, Cow::Owned(_)), "changed text should be Cow::Owned");
    assert_eq!(out, "too many spaces", "out should be \"too many spaces\"");
    assert_eq!(normalize_spaces("  padded  "), "padded", "normalize_spaces(\"  padded  \") should return \"padded\"");
}
