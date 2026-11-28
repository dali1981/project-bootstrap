//! Greeting logic + the Axum router — the single source of truth for the API.

use axum::{
    extract::{Path, Query},
    http::StatusCode,
    response::IntoResponse,
    routing::get,
    Router,
};
use serde::Deserialize;

/// Return a title-case greeting for `name` (empty/whitespace → world).
pub fn greet(name: &str) -> String {
    let trimmed = name.trim();
    if trimmed.is_empty() {
        return "Hello, world!".to_string();
    }
    format!("Hello, {}!", trimmed)
}

/// Return [`greet`]'s output uppercased.
pub fn shout(name: &str) -> String {
    greet(name).to_uppercase()
}

/// Dispatch on the `shout` flag. Kept pure so it is unit-testable without HTTP.
pub fn greet_message(name: &str, uppercase: bool) -> String {
    if uppercase {
        shout(name)
    } else {
        greet(name)
    }
}

#[derive(Debug, Deserialize)]
struct GreetParams {
    name: Option<String>,
    shout: Option<bool>,
}

async fn greet_handler(Query(params): Query<GreetParams>) -> impl IntoResponse {
    let name = params.name.unwrap_or_default();
    let shout = params.shout.unwrap_or(false);
    greet_message(&name, shout)
}

/// `GET /greet/{name}` — title-case greeting for the path segment.
async fn greet_by_path(Path(name): Path<String>) -> impl IntoResponse {
    greet(&name)
}

async fn health() -> impl IntoResponse {
    (StatusCode::OK, "ok")
}

/// Build the router. Shared by `main` and the integration tests.
pub fn app() -> Router {
    Router::new()
        .route("/greet", get(greet_handler))
        .route("/greet/:name", get(greet_by_path))
        .route("/health", get(health))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn greet_named() {
        assert_eq!(greet("Ada"), "Hello, Ada!");
    }

    #[test]
    fn greet_empty_is_world() {
        assert_eq!(greet(""), "Hello, world!");
    }

    #[test]
    fn shout_uppercases() {
        assert_eq!(shout("Ada"), "HELLO, ADA!");
    }

    #[test]
    fn message_default_is_title_case() {
        assert_eq!(greet_message("Ada", false), "Hello, Ada!");
    }

    #[test]
    fn message_shout_is_uppercase() {
        assert_eq!(greet_message("Ada", true), "HELLO, ADA!");
    }

    #[test]
    fn message_shout_empty_is_world() {
        assert_eq!(greet_message("", true), "HELLO, WORLD!");
    }
}
