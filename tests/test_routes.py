"""Tests for the accounts service routes."""
from unittest import TestCase

from service import app


class TestRoutes(TestCase):
    """Route tests."""

    def setUp(self):
        self.client = app.test_client()

    def test_index(self):
        """It should return the service name and version."""
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.get_json()["name"], "Accounts REST API Service")

    def test_health(self):
        """It should report that the service is healthy."""
        resp = self.client.get("/health")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.get_json(), {"status": "OK"})

    def test_unknown_route(self):
        """It should return 404 for an unknown route."""
        resp = self.client.get("/does-not-exist")
        self.assertEqual(resp.status_code, 404)
