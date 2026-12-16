use collections_in_depth::*;

#[test]
fn leaderboard_order() {
    let scores = [("citra", 75), ("budi", 90), ("ana", 90), ("dewi", 60)];
    assert_eq!(leaderboard(&scores), ["90: ana, budi", "75: citra", "60: dewi"], "leaderboard(&scores) should return [\"90: ana, budi\", \"75: citra\", \"60: dewi\"]: highest score first, names sorted and joined by \", \"");
    assert!(leaderboard(&[]).is_empty(), "expected leaderboard(&[]).is_empty() to be true");
}

#[test]
fn set_operations() {
    let a = ["rust", "web", "cli", "rust"];
    let b = ["cli", "python", "rust"];
    assert_eq!(common_tags(&a, &b), ["cli", "rust"], "common_tags(&a, &b) should return [\"cli\", \"rust\"]: de-duplicate with HashSet, then sort");
    assert_eq!(unique_to_first(&a, &b), ["web"], "unique_to_first(&a, &b) should return [\"web\"]");
    assert!(common_tags(&["x"], &["y"]).is_empty(), "expected common_tags(&[\"x\"], &[\"y\"]).is_empty() to be true");
}

#[test]
fn top_k() {
    let words = ["b", "a", "c", "b", "a", "b", "d", "c"];
    assert_eq!(top_k_frequent(&words, 2), ["b", "a"], "top_k_frequent(&words, 2) should return [\"b\", \"a\"]: ties go alphabetically: (count, Reverse(word))");
    assert_eq!(top_k_frequent(&words, 3), ["b", "a", "c"], "top_k_frequent(&words, 3) should return [\"b\", \"a\", \"c\"]");
    assert_eq!(top_k_frequent(&["x"], 5), ["x"], "top_k_frequent(&[\"x\"], 5) should return [\"x\"]");
}

#[test]
fn bfs_shortest_path() {
    let edges = [("a", "b"), ("b", "c"), ("c", "d"), ("a", "e"), ("e", "d"), ("x", "y")];
    assert_eq!(shortest_path(&edges, "a", "d"), Some(2), "shortest_path(&edges, \"a\", \"d\") should return Some(2)");
    assert_eq!(shortest_path(&edges, "d", "b"), Some(2), "shortest_path(&edges, \"d\", \"b\") should return Some(2): edges go both ways");
    assert_eq!(shortest_path(&edges, "a", "a"), Some(0), "shortest_path(&edges, \"a\", \"a\") should return Some(0): start == goal is Some(0)");
    assert_eq!(shortest_path(&edges, "a", "y"), None, "shortest_path(&edges, \"a\", \"y\") should return None");
    assert_eq!(shortest_path(&edges, "a", "nowhere"), None, "shortest_path(&edges, \"a\", \"nowhere\") should return None");
}
