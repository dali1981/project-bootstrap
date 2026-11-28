//! Integration tests for the `greet` binary (stdlib only, no external crates).

use std::process::Command;

fn greet(args: &[&str]) -> (bool, String, String) {
    let exe = env!("CARGO_BIN_EXE_greet");
    let out = Command::new(exe).args(args).output().unwrap();
    (
        out.status.success(),
        String::from_utf8(out.stdout).unwrap(),
        String::from_utf8(out.stderr).unwrap(),
    )
}

#[test]
fn cli_greets_a_named_person() {
    let (ok, stdout, _) = greet(&["Ada"]);
    assert!(ok);
    assert_eq!(stdout.trim(), "Hello, Ada!");
}

#[test]
fn cli_greets_world_when_no_name() {
    let (ok, stdout, _) = greet(&[]);
    assert!(ok);
    assert_eq!(stdout.trim(), "Hello, world!");
}

#[test]
fn cli_shout_long_flag() {
    let (ok, stdout, _) = greet(&["--shout", "Ada"]);
    assert!(ok);
    assert_eq!(stdout.trim(), "HELLO, ADA!");
}

#[test]
fn cli_shout_short_flag() {
    let (ok, stdout, _) = greet(&["-s", "Grace"]);
    assert!(ok);
    assert_eq!(stdout.trim(), "HELLO, GRACE!");
}

#[test]
fn cli_shout_without_name() {
    let (ok, stdout, _) = greet(&["--shout"]);
    assert!(ok);
    assert_eq!(stdout.trim(), "HELLO, WORLD!");
}

#[test]
fn cli_unknown_flag_errors() {
    let (ok, _, stderr) = greet(&["--bogus"]);
    assert!(!ok);
    assert!(stderr.contains("unknown flag"));
}
