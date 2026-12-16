use iterators_and_closures::*;

#[test]
fn squares_of_evens() {
    assert_eq!(evens_squared(&[1, 2, 3, 4, -6]), vec![4, 16, 36], "evens_squared(&[1, 2, 3, 4, -6]) should return vec![4, 16, 36]: filter the evens, then map to n * n");
    assert_eq!(evens_squared(&[1, 3]), Vec::<i32>::new(), "evens_squared(&[1, 3]) should return Vec::<i32>::new()");
}

#[test]
fn long_words() {
    assert_eq!(count_long_words("a quick brown fox jumps", 5), 3, "count_long_words(\"a quick brown fox jumps\", 5) should return 3: at least min_len: use >=");
    assert_eq!(count_long_words("", 1), 0, "count_long_words(\"\", 1) should return 0");
    assert_eq!(count_long_words("a bb ccc", 0), 3, "count_long_words(\"a bb ccc\", 0) should return 3");
}

#[test]
fn totals() {
    assert_eq!(running_totals(&[1, 2, 3, 4]), vec![1, 3, 6, 10], "running_totals(&[1, 2, 3, 4]) should return vec![1, 3, 6, 10]");
    assert_eq!(running_totals(&[5, -5, 5]), vec![5, 0, 5], "running_totals(&[5, -5, 5]) should return vec![5, 0, 5]");
    assert_eq!(running_totals(&[]), Vec::<i32>::new(), "running_totals(&[]) should return Vec::<i32>::new()");
}

#[test]
fn adders() {
    let add5 = make_adder(5);
    let sub2 = make_adder(-2);
    assert_eq!(add5(10), 15, "add5(10) should return 15: move |x| x + n");
    assert_eq!(sub2(10), 8, "sub2(10) should return 8");
    assert_eq!(add5(sub2(0)), 3, "add5(sub2(0)) should return 3");
}

#[test]
fn apply_repeatedly() {
    assert_eq!(apply_n(|x| x * 2, 10, 1), 1024, "apply_n(|x| x * 2, 10, 1) should return 1024");
    assert_eq!(apply_n(|x| x + 1, 0, 7), 7, "apply_n(|x| x + 1, 0, 7) should return 7: 0 times returns x unchanged");
    assert_eq!(apply_n(make_adder(3), 4, 0), 12, "apply_n(make_adder(3), 4, 0) should return 12");
}
