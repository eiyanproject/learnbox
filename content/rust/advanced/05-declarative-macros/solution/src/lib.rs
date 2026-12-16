#[macro_export]
macro_rules! hashmap {
    // One rule covers no pairs, several pairs, and a trailing comma.
    ($($key:expr => $value:expr),* $(,)?) => {{
        #[allow(unused_mut)]
        let mut map = ::std::collections::HashMap::new();
        $( map.insert($key, $value); )*
        map
    }};
}

#[macro_export]
macro_rules! max_of {
    ($x:expr $(,)?) => {
        $x
    };
    ($x:expr, $($rest:expr),+ $(,)?) => {{
        // Evaluate each argument once into a local, then compare.
        let a = $x;
        let b = $crate::max_of!($($rest),+);
        if a > b { a } else { b }
    }};
}

#[macro_export]
macro_rules! count {
    () => {
        0usize
    };
    // One for the first token tree, plus the count of the rest.
    ($head:tt $($tail:tt)*) => {
        1usize + $crate::count!($($tail)*)
    };
}

#[macro_export]
macro_rules! newtype {
    ($name:ident, $inner:ty) => {
        #[derive(Debug, Clone, Copy, PartialEq)]
        pub struct $name(pub $inner);

        impl From<$inner> for $name {
            fn from(value: $inner) -> Self {
                $name(value)
            }
        }
    };
}
