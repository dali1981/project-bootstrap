//! HTTP-level tests: drive the real router with `tower::ServiceExt::oneshot`.

use axum::body::Body;
use axum::http::{Request, StatusCode};
use http_body_util::BodyExt;
use tower::ServiceExt;

async fn get(uri: &str) -> (StatusCode, String) {
    let app = greet_web::app();
    let res = app
        .oneshot(Request::builder().uri(uri).body(Body::empty()).unwrap())
        .await
        .unwrap();
    let status = res.status();
    let body = res.into_body().collect().await.unwrap().to_bytes();
    (status, String::from_utf8(body.to_vec()).unwrap())
}

#[tokio::test]
async fn greet_returns_title_case() {
    let (status, body) = get("/greet?name=Ada").await;
    assert_eq!(status, StatusCode::OK);
    assert_eq!(body, "Hello, Ada!");
}

#[tokio::test]
async fn greet_shout_returns_uppercase() {
    let (_, body) = get("/greet?name=Ada&shout=true").await;
    assert_eq!(body, "HELLO, ADA!");
}

#[tokio::test]
async fn greet_without_name_is_world() {
    let (_, body) = get("/greet").await;
    assert_eq!(body, "Hello, world!");
}

#[tokio::test]
async fn greet_by_path_returns_title_case() {
    let (status, body) = get("/greet/Ada").await;
    assert_eq!(status, StatusCode::OK);
    assert_eq!(body, "Hello, Ada!");
}

#[tokio::test]
async fn health_returns_ok() {
    let (status, _) = get("/health").await;
    assert_eq!(status, StatusCode::OK);
}
