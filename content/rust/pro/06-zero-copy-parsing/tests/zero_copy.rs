use std::borrow::Cow;

use zero_copy::*;

const LOG: &str = "\
2026-09-18T01:20:56Z INFO web: started on :8080
2026-09-18T01:21:02Z ERROR db: connection lost: timeout after 30s
not a log line
2026-09-18T01:21:05Z WARN cache: 90% full
2026-09-18T01:21:09Z ERROR web: upstream 503
";

#[test]
fn parses_one_line() {
    let e = parse_line("2026-09-18T01:20:56Z ERROR db: connection lost").unwrap();
    assert_eq!(e.timestamp, "2026-09-18T01:20:56Z", "e.timestamp should be \"2026-09-18T01:20:56Z\"");
    assert_eq!(e.level, "ERROR", "e.level should be \"ERROR\"");
    assert_eq!(e.target, "db", "e.target should be \"db\"");
    assert_eq!(e.message, "connection lost", "e.message should be \"connection lost\": the message is everything after the first \": \"");
}

#[test]
fn message_keeps_spaces_and_colons() {
    let e = parse_line("t L target: a: b c").unwrap();
    assert_eq!(e.message, "a: b c", "e.message should be \"a: b c\": the message is everything after the first \": \"");
}

#[test]
fn rejects_malformed() {
    for bad in ["", "only-one-field", "ts LEVEL no-colon", "ts LEVEL two words: x"] {
        assert!(parse_line(bad).is_none(), "{bad:?}");
    }
}

#[test]
fn fields_borrow_from_the_input() {
    let line = String::from("ts LEVEL target: message");
    let e = parse_line(&line).unwrap();
    assert_eq!(e.timestamp.as_ptr(), line.as_ptr(), "parse without allocating");
}

#[test]
fn filters_errors() {
    let errors = errors_only(LOG);
    assert_eq!(errors.len(), 2, "errors.len() should return 2: only valid lines with level exactly ERROR");
    assert_eq!(errors[0].target, "db", "errors[0].target should return \"db\"");
    assert_eq!(errors[0].message, "connection lost: timeout after 30s", "errors[0].message should return \"connection lost: timeout after 30s\"");
    assert_eq!(errors[1].message, "upstream 503", "errors[1].message should return \"upstream 503\"");
}

#[test]
fn query_borrows_plain_values() {
    let pairs = parse_query("a=1&b=plain&c=");
    assert_eq!(pairs.len(), 3, "pairs.len() should return 3");
    assert!(matches!(pairs[0], ("a", Cow::Borrowed("1"))), "expected matches!(pairs[0], (\"a\", Cow::Borrowed(\"1\"))) to be true: values with no + or % are borrowed");
    assert!(matches!(pairs[1], ("b", Cow::Borrowed("plain"))), "expected matches!(pairs[1], (\"b\", Cow::Borrowed(\"plain\"))) to be true: values with no + or % are borrowed");
    assert_eq!(pairs[2].1, "", "pairs[2].1 should return \"\": c= gives an empty value");
}

#[test]
fn query_decodes_when_needed() {
    let pairs = parse_query("q=hello+world&path=%2Fusr%2Fbin&flag");
    assert!(matches!(pairs[0].1, Cow::Owned(_)), "expected matches!(pairs[0].1, Cow::Owned(_)) to be true: decoded values are owned");
    assert_eq!(pairs[0].1, "hello world", "pairs[0].1 should return \"hello world\": + decodes to a space");
    assert_eq!(pairs[1].1, "/usr/bin", "pairs[1].1 should return \"/usr/bin\": %2F decodes to /");
    assert_eq!(pairs[2], ("flag", Cow::Borrowed("")), "pairs[2] should return (\"flag\", Cow::Borrowed(\"\")): a key with no = gives an empty borrowed value");
}

#[test]
fn csv_rows_and_columns() {
    let text = "name, score\nana, 90\nbudi, 75\n";
    let csv = Csv::new(text, ',');
    assert_eq!(csv.rows().collect::<Vec<_>>(), [vec!["name", "score"], vec!["ana", "90"], vec!["budi", "75"]], "csv.rows().collect::<Vec<_>>() should return [vec![\"name\", \"score\"], vec![\"ana\", \"90\"], vec![\"budi\", \"75\"]]: each field trimmed, empty lines skipped");
    assert_eq!(csv.column("score"), ["90", "75"], "csv.column(\"score\") should return [\"90\", \"75\"]: every row after the header");
    assert_eq!(csv.column("missing"), Vec::<&str>::new(), "csv.column(\"missing\") should return Vec::<&str>::new(): no such column gives an empty Vec");
    assert!(Csv::new("", ',').column("x").is_empty(), "expected Csv::new(\"\", ',').column(\"x\").is_empty() to be true: no text gives an empty Vec");
}

#[test]
fn csv_values_point_into_the_text() {
    let text = String::from("a,b\nc,d\n");
    let csv = Csv::new(&text, ',');
    let first = csv.rows().next().unwrap()[0];
    assert_eq!(first.as_ptr(), text.as_ptr(), "first.as_ptr() should return text.as_ptr(): fields must be slices of the text");
}

#[test]
fn longest() {
    assert_eq!(longest_field("a,bbb\ncc,d", ','), "bbb", "longest_field(\"a,bbb\\ncc,d\", ',') should return \"bbb\"");
    assert_eq!(longest_field("", ','), "", "longest_field(\"\", ',') should return \"\": empty text gives \"\"");
}
