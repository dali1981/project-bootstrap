//! Minimal stdlib-only HTTP server exposing `GET /greet?name=<name>&shout=<bool>`.
//!
//! This deliberately uses only `std` so the whole workspace builds and runs
//! offline. For production, swap the body of `handle` into a framework such as
//! `axum` — the routing/handler shape is the same, and `greetlib` stays the
//! single source of truth.

use std::io::{Read, Write};
use std::net::TcpListener;

fn main() -> std::io::Result<()> {
    let addr = "127.0.0.1:8080";
    let listener = TcpListener::bind(addr)?;
    println!("Serving on http://{addr}");

    for stream in listener.incoming() {
        let mut stream = stream?;
        let mut buf = [0u8; 1024];
        let n = stream.read(&mut buf)?;
        let request = String::from_utf8_lossy(&buf[..n]);
        let body = handle(&request);
        let response = format!(
            "HTTP/1.1 200 OK\r\nContent-Type: text/plain; charset=utf-8\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{}",
            body.len(),
            body
        );
        stream.write_all(response.as_bytes())?;
    }
    Ok(())
}

/// Extract `name` and `shout` from the request line and greet accordingly.
fn handle(request: &str) -> String {
    let request_line = request.lines().next().unwrap_or("");
    let name = request_line
        .split("name=")
        .nth(1)
        .and_then(|rest| rest.split([' ', '&']).next())
        .unwrap_or("");
    let shout = request_line.to_lowercase().contains("shout=true");
    if shout {
        greetlib::shout(name)
    } else {
        greetlib::greet(name)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn parses_name_from_request_line() {
        let req = "GET /greet?name=Ada HTTP/1.1\r\nHost: localhost";
        assert_eq!(handle(req), "Hello, Ada!");
    }

    #[test]
    fn missing_name_greets_world() {
        let req = "GET /greet HTTP/1.1\r\nHost: localhost";
        assert_eq!(handle(req), "Hello, world!");
    }

    #[test]
    fn shout_param_uppercases() {
        let req = "GET /greet?name=Ada&shout=true HTTP/1.1\r\nHost: localhost";
        assert_eq!(handle(req), "HELLO, ADA!");
    }

    #[test]
    fn shout_false_keeps_title_case() {
        let req = "GET /greet?name=Ada&shout=false HTTP/1.1\r\nHost: localhost";
        assert_eq!(handle(req), "Hello, Ada!");
    }
}
