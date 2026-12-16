use lifetimes_in_depth::*;

#[test]
fn tokens_outlive_the_tokenizer() {
    let text = String::from("  let x =\t42 ;\n");
    let tokens: Vec<&str> = {
        let t = Tokenizer::new(&text);
        t.collect()
    };
    assert_eq!(tokens, ["let", "x", "=", "42", ";"], "tokens should be [\"let\", \"x\", \"=\", \"42\", \";\"]: split on any whitespace, tabs and newlines included");
}

#[test]
fn tokens_are_slices_of_input() {
    let text = String::from("héllo wörld");
    let mut t = Tokenizer::new(&text);
    let first = t.next().unwrap();
    let second = t.next().unwrap();
    assert_eq!((first, second), ("héllo", "wörld"), "(first, second) should return (\"héllo\", \"wörld\")");
    assert_eq!(first.as_ptr(), text.as_ptr(), "first.as_ptr() should return text.as_ptr(): return a slice of the input, not a new String");
    assert_eq!(t.next(), None, "t.next() should return None");
    assert_eq!(Tokenizer::new("   ").next(), None, "Tokenizer::new(\"   \").next() should return None: only whitespace yields nothing");
}

#[test]
fn longest() {
    assert_eq!(longest_line("a\nbbb\ncc\nddd"), "bbb", "longest_line(\"a\\nbbb\\ncc\\nddd\") should return \"bbb\": on a tie keep the first: use > not >=");
    assert_eq!(longest_line(""), "", "longest_line(\"\") should return \"\"");
}

#[test]
fn pick_first_is_tied_only_to_first() {
    let kept = String::from("kept");
    let result;
    {
        let temporary = String::from("temporary value");
        result = pick_first(&kept, &temporary);
    }
    assert_eq!(result, "kept", "result should be \"kept\": give _b its own lifetime, unrelated to the result");
}

#[test]
fn registry_of_static_names() {
    let mut r = Registry::new();
    r.register("zeta");
    r.register("alpha");
    let name: &'static str = r.names()[0];
    assert_eq!(name, "alpha", "name should be \"alpha\"");
    assert_eq!(r.names(), ["alpha", "zeta"], "r.names() should return [\"alpha\", \"zeta\"]: sort a copy of the names");
}
