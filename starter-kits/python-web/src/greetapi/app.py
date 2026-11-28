"""FastAPI application — a thin HTTP layer over :mod:`greetapi.core`."""

from __future__ import annotations

from fastapi import FastAPI

from greetapi import core

app = FastAPI(title="Greet API", version="0.1.0")


@app.get("/greet")
def greet_endpoint(name: str = "", shout: bool = False) -> dict[str, str]:
    """Return a greeting as JSON: {"message": "Hello, Ada!"}."""
    return {"message": core.greet_message(name, shout)}


@app.get("/greet/{name}")
def greet_by_path(name: str) -> dict[str, str]:
    """Return the title-case greeting for the path segment."""
    return {"message": core.greet(name)}


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness probe."""
    return {"status": "ok"}
