//! Core greeting logic — the single source of truth for greeting behavior.

/// Return a greeting for `name`.
///
/// Whitespace is trimmed. An empty (or whitespace-only) name yields the
/// world greeting. This is the contract; the tests below pin it.
pub fn greet(name: &str) -> String {
    let trimmed = name.trim();
    if trimmed.is_empty() {
        return "Hello, world!".to_string();
    }
    format!("Hello, {}!", trimmed)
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
}
