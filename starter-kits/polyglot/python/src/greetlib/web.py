"""Web front-end for greetlib (FastAPI).

Requires the optional ``web`` extra::

    pip install -e ".[web]"
    uvicorn greetlib.web:app --reload

Then open http://127.0.0.1:8000/greet?name=Ada&shout=true
"""

from __future__ import annotations

from fastapi import FastAPI

from greetlib import core

app = FastAPI(title="Greet API", version="0.1.0")


@app.get("/greet")
def greet_endpoint(name: str = "", shout: bool = False) -> dict[str, str]:
    """Return a greeting as JSON: {"message": "Hello, Ada!"}."""
    message = core.shout(name) if shout else core.greet(name)
    return {"message": message}
