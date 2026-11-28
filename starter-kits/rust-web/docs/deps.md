# Dependency Log

Every dependency gets a row: what it replaces and why the builtin wasn't enough.

| Dependency | Where | Replaces | Why the builtin wasn't enough |
|---|---|---|---|
| axum | src/ | stdlib `TcpListener` | ergonomic routing, extractors, and typed handlers |
| tokio | src/ | — | async runtime for the server |
| serde | src/ | — | query-param deserialization |
| tower, http-body-util | dev | — | drive the router in tests without a real socket |
