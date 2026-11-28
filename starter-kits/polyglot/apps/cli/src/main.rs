use std::env;
use std::process::ExitCode;

fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();

    if args.iter().any(|a| a == "--help" || a == "-h") {
        print_usage();
        return ExitCode::SUCCESS;
    }

    match parse_args(&args) {
        Ok((name, shout)) => {
            let greeting = if shout {
                greetlib::shout(&name)
            } else {
                greetlib::greet(&name)
            };
            println!("{greeting}");
            ExitCode::SUCCESS
        }
        Err(message) => {
            eprintln!("error: {message}");
            print_usage();
            ExitCode::from(2)
        }
    }
}

/// Parse `[--shout|-s] [NAME]`. Unknown `-`-prefixed flags are an error.
fn parse_args(args: &[String]) -> Result<(String, bool), String> {
    let mut name = String::new();
    let mut shout = false;
    for arg in args {
        match arg.as_str() {
            "--shout" | "-s" => shout = true,
            other if other.starts_with('-') => return Err(format!("unknown flag: {other}")),
            other => {
                if name.is_empty() {
                    name = other.to_string();
                } else {
                    return Err(format!("unexpected argument: {other}"));
                }
            }
        }
    }
    Ok((name, shout))
}

fn print_usage() {
    println!("usage: greet [--shout|-s] [NAME]");
}
