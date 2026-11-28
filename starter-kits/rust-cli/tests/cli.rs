//! Integration tests for the `greet` binary (stdlib only, no external crates).

use std::process::Command;

#[test]
fn cli_greets_a_named_person() {
    let exe = env!("CARGO_BIN_EXE_greet");
    let out = Command::new(exe).arg("Ada").output().unwrap();
    assert!(out.status.success());
    let stdout = String::from_utf8(out.stdout).unwrap();
    assert_eq!(stdout.trim(), "Hello, Ada!");
}

#[test]
fn cli_greets_world_when_no_name() {
    let exe = env!("CARGO_BIN_EXE_greet");
    let out = Command::new(exe).output().unwrap();
    assert!(out.status.success());
    let stdout = String::from_utf8(out.stdout).unwrap();
    assert_eq!(stdout.trim(), "Hello, world!");
}
