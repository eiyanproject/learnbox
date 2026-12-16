use conversions::*;

#[test]
fn port_try_from() {
    assert_eq!(Port::try_from(8080u16), Ok(Port(8080)), "Port::try_from(8080u16) should return Ok(Port(8080))");
    assert_eq!(Port::try_from(0u16), Err(PortError::Zero), "Port::try_from(0u16) should return Err(PortError::Zero): 0 is not a valid port");
    let p: Result<Port, _> = 443u16.try_into();
    assert_eq!(p, Ok(Port(443)), "p should be Ok(Port(443))");
}

#[test]
fn rgb_parse() {
    assert_eq!("rgb(255, 128, 0)".parse::<Rgb>(), Ok(Rgb { r: 255, g: 128, b: 0 }), "\"rgb(255, 128, 0)\".parse::<Rgb>() should return Ok(Rgb {{ r: 255, g: 128, b: 0 }})");
    assert_eq!("rgb(1,2,3)".parse::<Rgb>(), Ok(Rgb { r: 1, g: 2, b: 3 }), "\"rgb(1,2,3)\".parse::<Rgb>() should return Ok(Rgb {{ r: 1, g: 2, b: 3 }}): trim each part: spaces are optional");
}

#[test]
fn rgb_parse_errors() {
    for bad in ["rgb(256, 0, 0)", "rgb(1, 2)", "rgb(1, 2, 3, 4)", "(1, 2, 3)", "rgb(1, 2, 3", "rgb(a, b, c)", ""] {
        assert_eq!(bad.parse::<Rgb>(), Err(ParseRgbError), "{bad:?}.parse::<Rgb>() should return Err(ParseRgbError)");
    }
}

#[test]
fn rgb_into_string() {
    let s: String = Rgb { r: 255, g: 128, b: 0 }.into();
    assert_eq!(s, "#ff8000", "s should be \"#ff8000\": each channel as {{:02x}}");
    assert_eq!(String::from(Rgb { r: 0, g: 10, b: 171 }), "#000aab", "String::from(Rgb {{ r: 0, g: 10, b: 171 }}) should return \"#000aab\": pad each channel to two digits");
}

#[test]
fn temperature_round_trip() {
    let f: Fahrenheit = Celsius(100.0).into();
    assert_eq!(f, Fahrenheit(212.0), "f should be Fahrenheit(212.0): F = C * 9 / 5 + 32");
    let c: Celsius = Fahrenheit(-40.0).into();
    assert_eq!(c, Celsius(-40.0), "c should be Celsius(-40.0): C = (F - 32) * 5 / 9");
}

#[test]
fn as_ref_accepts_many_string_types() {
    let owned = vec![String::from("ab"), String::from("cde")];
    let borrowed = ["x", "yz"];
    assert_eq!(total_len(&owned), 5, "total_len(&owned) should return 5: use item.as_ref().len()");
    assert_eq!(total_len(&borrowed), 3, "total_len(&borrowed) should return 3");
    let empty: [&str; 0] = [];
    assert_eq!(total_len(&empty), 0, "total_len(&empty) should return 0");
}

#[test]
fn non_empty_vec() {
    assert!(NonEmptyVec::<i32>::new(vec![]).is_none(), "expected NonEmptyVec::<i32>::new(vec![]).is_none() to be true: an empty vector gives None");
    let v = NonEmptyVec::new(vec![3, 1, 2]).unwrap();
    let first: &i32 = v.first();
    assert_eq!(*first, 3, "*first should return 3: first returns &T, not Option<&T>");
    assert_eq!(v.len(), 3, "v.len() should return 3: Deref to [T] gives len()");
    assert_eq!(v.iter().max(), Some(&3), "v.iter().max() should return Some(&3)");
    assert!(v.contains(&2), "expected v.contains(&2) to be true");
}
