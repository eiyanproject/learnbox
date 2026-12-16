use advanced_traits::*;

#[test]
fn lending_iterator_yields_mutable_windows() {
    let mut data = [1, 2, 3, 4];
    let mut windows = WindowsMut::new(&mut data, 2);
    while let Some(window) = windows.next() {
        window[0] += 10;
    }
    assert_eq!(data, [11, 12, 13, 4], "data should be [11, 12, 13, 4]: add 10 to each window's first element");
}

#[test]
fn window_edges() {
    let mut data = [1, 2, 3];
    assert!(WindowsMut::new(&mut data, 4).next().is_none(), "expected WindowsMut::new(&mut data, 4).next().is_none() to be true: a window larger than the slice yields nothing");
    assert!(WindowsMut::new(&mut data, 0).next().is_none(), "expected WindowsMut::new(&mut data, 0).next().is_none() to be true: a size of 0 yields nothing");
    let mut three = WindowsMut::new(&mut data, 3);
    assert_eq!(three.next().map(|w| w.to_vec()), Some(vec![1, 2, 3]), "three.next().map(|w| w.to_vec()) should return Some(vec![1, 2, 3])");
    assert!(three.next().is_none(), "expected three.next().is_none() to be true");
}

#[test]
fn window_count() {
    let mut data = [0; 10];
    let mut w = WindowsMut::new(&mut data, 3);
    let mut seen = 0;
    while w.next().is_some() {
        seen += 1;
    }
    assert_eq!(seen, 8, "seen should be 8: windows of 3 over 10 elements");
}

#[test]
fn pipeline_returns_impl_iterator() {
    let p = Simple { steps: vec!["read".into(), "transform".into(), "write".into()] };
    assert_eq!(p.steps().collect::<Vec<_>>(), ["read", "transform", "write"], "p.steps().collect::<Vec<_>>() should return [\"read\", \"transform\", \"write\"]");
    assert_eq!(p.describe(), "read -> transform -> write", "p.describe() should return \"read -> transform -> write\": steps joined with \" -> \"");
}

#[test]
fn repository_works_as_a_trait_object() {
    let repos: Vec<Box<dyn Repository>> = vec![
        Box::new(MemoryRepo { name: "users".into(), items: vec!["ana".into(), "budi".into()] }),
        Box::new(MemoryRepo { name: "posts".into(), items: vec!["hello".into()] }),
    ];
    assert_eq!(repos[0].name(), "users", "repos[0].name() should return \"users\"");
    assert_eq!(repos[0].find(1), Some("budi".to_string()), "repos[0].find(1) should return Some(\"budi\".to_string())");
    assert_eq!(repos[1].find(9), None, "repos[1].find(9) should return None: a missing position gives None");
    assert_eq!(repos[0].all().collect::<Vec<_>>(), ["ana", "budi"], "repos[0].all().collect::<Vec<_>>() should return [\"ana\", \"budi\"]");
    assert_eq!(count_all(&repos), 3, "count_all(&repos) should return 3: the total over all repositories");
}

#[test]
fn associated_type_bounds() {
    assert_eq!(total_len(["ab", "cde"]), 5, "total_len([\"ab\", \"cde\"]) should return 5");
    assert_eq!(total_len(vec![String::from("hello")]), 5, "total_len(vec![String::from(\"hello\")]) should return 5");
    assert_eq!(total_len(Vec::<String>::new()), 0, "total_len(Vec::<String>::new()) should return 0");
    let owned: Vec<Box<str>> = vec!["xy".into()];
    assert_eq!(total_len(owned), 2, "total_len(owned) should return 2: Box<str> items work too");
}
