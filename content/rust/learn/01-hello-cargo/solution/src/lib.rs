/// "Hello, <name>!"
pub fn greeting(name: &str) -> String {
    // format! returns the text; the last expression is the return value.
    format!("Hello, {name}!")
}

/// The title between two lines of '=' the same length as the title.
pub fn banner(title: &str) -> String {
    // len() counts bytes, which for these titles is one per letter.
    let line = "=".repeat(title.len());
    format!("{line}\n{title}\n{line}")
}
