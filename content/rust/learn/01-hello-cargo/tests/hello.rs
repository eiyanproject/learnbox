use hello_cargo::*;

#[test]
fn greets_by_name() {
    assert_eq!(greeting("Ana"), "Hello, Ana!", "greeting(\"Ana\"): Hello, a comma and a space, the name, then !");
}

#[test]
fn greets_another_name() {
    assert_eq!(greeting("Rustacean"), "Hello, Rustacean!", "greeting must use the name it is given, not a fixed one");
}

#[test]
fn banner_short_title() {
    assert_eq!(banner("hi"), "==\nhi\n==", "banner(\"hi\"): a line of =, the title, a line of =, joined with \\n and no \\n at the end");
}

#[test]
fn banner_long_title() {
    assert_eq!(banner("learnbox"), "========\nlearnbox\n========", "each = line must be as long as the title: \"=\".repeat(title.len())");
}
