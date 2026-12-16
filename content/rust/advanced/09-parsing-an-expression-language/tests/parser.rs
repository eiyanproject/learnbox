use expression_parser::*;

#[test]
fn tokens() {
    assert_eq!(
        tokenize("2 * (3 + 4.5)").unwrap(),
        [Token::Num(2.0), Token::Star, Token::LParen, Token::Num(3.0), Token::Plus, Token::Num(4.5), Token::RParen],
        "tokenize(\"2 * (3 + 4.5)\") should give these tokens, spaces dropped"
    );
    assert_eq!(tokenize("   ").unwrap(), [], "tokenize(\"   \").unwrap() should return []: only whitespace gives no tokens");
}

#[test]
fn tokenizer_errors() {
    assert_eq!(tokenize("1 + $"), Err(ParseError::UnexpectedChar('$', 4)), "tokenize(\"1 + $\") should return Err(ParseError::UnexpectedChar('$', 4)): the position is the byte index");
    assert_eq!(tokenize("1.2.3"), Err(ParseError::InvalidNumber("1.2.3".into())), "tokenize(\"1.2.3\") should return Err(ParseError::InvalidNumber(\"1.2.3\".into())): keep the text as written");
}

#[test]
fn precedence_and_associativity() {
    assert_eq!(calculate("1 + 2 * 3"), Ok(7.0), "calculate(\"1 + 2 * 3\") should return Ok(7.0): * binds tighter than +");
    assert_eq!(calculate("(1 + 2) * 3"), Ok(9.0), "calculate(\"(1 + 2) * 3\") should return Ok(9.0)");
    assert_eq!(calculate("8 - 3 - 2"), Ok(3.0), "calculate(\"8 - 3 - 2\") should return Ok(3.0): loop, do not recurse: left associativity");
    assert_eq!(calculate("16 / 4 / 2"), Ok(2.0), "calculate(\"16 / 4 / 2\") should return Ok(2.0): loop, do not recurse: left associativity");
    assert_eq!(calculate("2 * 3 + 4 * 5"), Ok(26.0), "calculate(\"2 * 3 + 4 * 5\") should return Ok(26.0)");
}

#[test]
fn unary_minus_and_decimals() {
    assert_eq!(calculate("-3 + 5"), Ok(2.0), "calculate(\"-3 + 5\") should return Ok(2.0)");
    assert_eq!(calculate("--4"), Ok(4.0), "calculate(\"--4\") should return Ok(4.0): unary minus can repeat");
    assert_eq!(calculate("-(1.5 * 2)"), Ok(-3.0), "calculate(\"-(1.5 * 2)\") should return Ok(-3.0)");
    assert_eq!(calculate("0.1 + 0.2 * 10"), Ok(2.1), "calculate(\"0.1 + 0.2 * 10\") should return Ok(2.1)");
}

#[test]
fn tree_shape() {
    let tree = parse(&tokenize("1 - 2 - 3").unwrap()).unwrap();
    let expected = Expr::Binary(
        Box::new(Expr::Binary(Box::new(Expr::Num(1.0)), Token::Minus, Box::new(Expr::Num(2.0)))),
        Token::Minus,
        Box::new(Expr::Num(3.0)),
    );
    assert_eq!(tree, expected, "tree should be expected: 1 - 2 - 3 groups as (1 - 2) - 3");
}

#[test]
fn parse_errors() {
    assert_eq!(parse(&tokenize("1 +").unwrap()), Err(ParseError::UnexpectedEnd), "parse(&tokenize(\"1 +\").unwrap()) should return Err(ParseError::UnexpectedEnd)");
    assert_eq!(parse(&tokenize("(1 + 2").unwrap()), Err(ParseError::UnexpectedEnd), "parse(&tokenize(\"(1 + 2\").unwrap()) should return Err(ParseError::UnexpectedEnd): a missing ) is UnexpectedEnd");
    assert_eq!(parse(&tokenize("* 2").unwrap()), Err(ParseError::UnexpectedToken(Token::Star)), "parse(&tokenize(\"* 2\").unwrap()) should return Err(ParseError::UnexpectedToken(Token::Star))");
    assert_eq!(parse(&tokenize("1 2").unwrap()), Err(ParseError::TrailingInput), "parse(&tokenize(\"1 2\").unwrap()) should return Err(ParseError::TrailingInput): tokens left after a complete expression");
    assert_eq!(parse(&tokenize("(1))").unwrap()), Err(ParseError::TrailingInput), "parse(&tokenize(\"(1))\").unwrap()) should return Err(ParseError::TrailingInput)");
    assert_eq!(parse(&[]), Err(ParseError::UnexpectedEnd), "parse(&[]) should return Err(ParseError::UnexpectedEnd): no tokens at all is UnexpectedEnd");
}

#[test]
fn evaluation_errors() {
    assert_eq!(calculate("1 / (2 - 2)"), Err("DivisionByZero".to_string()), "calculate(\"1 / (2 - 2)\") should return Err(\"DivisionByZero\".to_string()): check the divisor before dividing");
    assert_eq!(calculate("1 + #"), Err("UnexpectedChar('#', 4)".to_string()), "calculate(\"1 + #\") should return Err(\"UnexpectedChar('#', 4)\".to_string())");
}
