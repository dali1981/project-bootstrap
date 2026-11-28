use std::net::SocketAddr;

#[tokio::main]
async fn main() {
    let app = greet_web::app();
    let addr = SocketAddr::from(([127, 0, 0, 1], 8080));
    let listener = tokio::net::TcpListener::bind(addr).await.expect("bind");
    println!("Serving on http://{addr}");
    axum::serve(listener, app).await.expect("serve");
}
