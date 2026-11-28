use std::env;

fn main() {
    // First positional argument is the name; default to the world greeting.
    let name = env::args().nth(1).unwrap_or_default();
    println!("{}", greetlib::greet(&name));
}
