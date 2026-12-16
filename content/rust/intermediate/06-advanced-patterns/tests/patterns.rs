use patterns_in_depth::*;

#[test]
fn slices() {
    assert_eq!(describe_slice(&[]), "nothing", "describe_slice(&[]) should return \"nothing\"");
    assert_eq!(describe_slice(&["a"]), "only a", "describe_slice(&[\"a\"]) should return \"only a\"");
    assert_eq!(describe_slice(&["a", "b"]), "a to b (2 items)", "describe_slice(&[\"a\", \"b\"]) should return \"a to b (2 items)\": two items match [first, .., last] with .. covering nothing");
    assert_eq!(describe_slice(&["a", "b", "c"]), "a to c (3 items)", "describe_slice(&[\"a\", \"b\", \"c\"]) should return \"a to c (3 items)\"");
}

#[test]
fn ages() {
    assert_eq!(classify_age(0), "newborn", "classify_age(0) should return \"newborn\"");
    assert_eq!(classify_age(1), "child", "classify_age(1) should return \"child\"");
    assert_eq!(classify_age(12), "child", "classify_age(12) should return \"child\"");
    assert_eq!(classify_age(13), "teenager aged 13", "classify_age(13) should return \"teenager aged 13\": bind the age with teen @ 13..=19");
    assert_eq!(classify_age(19), "teenager aged 19", "classify_age(19) should return \"teenager aged 19\"");
    assert_eq!(classify_age(20), "adult", "classify_age(20) should return \"adult\"");
}

#[test]
fn key_values() {
    assert_eq!(parse_kv("name = Ana"), Some(("name", "Ana")), "parse_kv(\"name = Ana\") should return Some((\"name\", \"Ana\"))");
    assert_eq!(parse_kv("url=http://x?a=b"), Some(("url", "http://x?a=b")), "parse_kv(\"url=http://x?a=b\") should return Some((\"url\", \"http://x?a=b\")): split_once splits at the first =");
    assert_eq!(parse_kv("empty ="), Some(("empty", "")), "parse_kv(\"empty =\") should return Some((\"empty\", \"\"))");
    assert_eq!(parse_kv("no equals"), None, "parse_kv(\"no equals\") should return None");
    assert_eq!(parse_kv("  = value"), None, "parse_kv(\"  = value\") should return None: an empty key after trim gives None");
}

#[test]
fn pairs() {
    assert_eq!(sum_pairs(&[1, 2, 3, 4, 5]), [3, 7, 5], "sum_pairs(&[1, 2, 3, 4, 5]) should return [3, 7, 5]: an odd item left at the end stays as it is");
    assert_eq!(sum_pairs(&[1, 2, 3, 4]), [3, 7], "sum_pairs(&[1, 2, 3, 4]) should return [3, 7]");
    assert_eq!(sum_pairs(&[]), Vec::<i32>::new(), "sum_pairs(&[]) should return Vec::<i32>::new()");
}

fn order(items: usize, destination: Destination) -> Order {
    Order { id: 1, items: vec!["x".to_string(); items], destination }
}

#[test]
fn shipping() {
    let orders = vec![
        order(1, Destination::Domestic { express: true }),
        order(2, Destination::Domestic { express: false }),
        order(1, Destination::International { country: "SG".into() }),
        order(3, Destination::International { country: "JP".into() }),
        order(0, Destination::International { country: "JP".into() }),
        order(0, Destination::Domestic { express: true }),
    ];
    assert_eq!(total_shipping(&orders), 15 + 5 + 20 + 30, "total_shipping(&orders) should return 15 + 5 + 20 + 30: an order with no items costs 0 whatever its destination");
    assert_eq!(total_shipping(&[]), 0, "total_shipping(&[]) should return 0");
}
