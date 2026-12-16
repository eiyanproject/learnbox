pub mod shapes; // public: users may write modules_lesson::shapes::...
// Private: only this crate uses units.
mod units;

// The re-export: modules_lesson::Circle names the same type.
pub use shapes::circle::Circle;
