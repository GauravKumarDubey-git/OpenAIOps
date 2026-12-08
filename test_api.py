import unittest
from app import app
from engine import Engine
import app as module

class ApiTests(unittest.TestCase):
    def setUp(self):
        module.engine = Engine()
        self.client = app.test_client()
    def test_event_lifecycle(self):
        event = dict(source="demo", resource="host", signature="cpu")
        first = self.client.post("/events", json=event)
        self.assertEqual(first.status_code, 200)
        ident = first.json["id"]
        self.assertEqual(self.client.post("/events", json=event).json["id"], ident)
        self.assertEqual(self.client.get("/incidents").json[0]["count"], 2)
        self.assertEqual(self.client.post(f"/incidents/{ident}/resolve").status_code, 200)
        self.assertEqual(self.client.get("/incidents").json[0]["status"], "resolved")
    def test_invalid(self):
        self.assertEqual(self.client.post("/events", json=[]).status_code, 400)
        self.assertEqual(self.client.post("/events", json={}).status_code, 400)
        self.assertEqual(self.client.post("/incidents/missing/resolve").status_code, 404)
