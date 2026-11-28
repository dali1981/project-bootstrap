"""HTTP-level tests for the FastAPI app (needs fastapi + httpx: make install)."""

from __future__ import annotations

import unittest

from fastapi.testclient import TestClient

from greetapi.app import app


class TestApp(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_greet_returns_title_case(self) -> None:
        res = self.client.get("/greet", params={"name": "Ada"})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["message"], "Hello, Ada!")

    def test_greet_shout_returns_uppercase(self) -> None:
        res = self.client.get("/greet", params={"name": "Ada", "shout": True})
        self.assertEqual(res.json()["message"], "HELLO, ADA!")

    def test_greet_without_name_is_world(self) -> None:
        res = self.client.get("/greet")
        self.assertEqual(res.json()["message"], "Hello, world!")

    def test_greet_by_path_returns_title_case(self) -> None:
        res = self.client.get("/greet/Ada")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["message"], "Hello, Ada!")

    def test_health_returns_ok(self) -> None:
        res = self.client.get("/health")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["status"], "ok")


if __name__ == "__main__":
    unittest.main()
