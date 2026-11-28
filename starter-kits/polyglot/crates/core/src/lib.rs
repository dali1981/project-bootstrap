//! Core greeting logic.
//!
//! This crate is the single source of truth for the greeting behavior. Both the
//! CLI (`apps/cli`) and the web app (`apps/web`) depend on it, so the behavior
//! is defined once and cannot drift between surfaces.

/// Return a greeting for `name`.
///
/// Whitespace is trimmed. An empty (or whitespace-only) name yields the
/// world greeting. This is the *contract*; the tests below pin it.
pub fn greet(name: &str) -> String {
    let trimmed = name.trim();
    if trimmed.is_empty() {
        return "Hello, world!".to_string();
    }
    format!("Hello, {}!", trimmed)
}

/// Return [`greet`]'s output uppercased.
///
/// Same name handling as [`greet`]; the world fallback applies before uppercasing.
pub fn shout(name: &str) -> String {
    greet(name).to_uppercase()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn greets_a_named_person() {
        assert_eq!(greet("Ada"), "Hello, Ada!");
    }

    #[test]
    fn trims_surrounding_whitespace() {
        assert_eq!(greet("  Ada  "), "Hello, Ada!");
    }

    #[test]
    fn empty_name_falls_back_to_world() {
        assert_eq!(greet("   "), "Hello, world!");
        assert_eq!(greet(""), "Hello, world!");
    }

    #[test]
    fn shout_uppercases() {
        assert_eq!(shout("Ada"), "HELLO, ADA!");
    }

    #[test]
    fn shout_trims_before_uppercasing() {
        assert_eq!(shout("  Ada  "), "HELLO, ADA!");
    }

    #[test]
    fn shout_empty_is_world() {
        assert_eq!(shout(""), "HELLO, WORLD!");
        assert_eq!(shout("   "), "HELLO, WORLD!");
    }
}
