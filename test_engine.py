import unittest
from engine import Engine

class EngineTests(unittest.TestCase):
    def test_lifecycle(self):
        e=Engine(limit=2)
        a=e.ingest("monitor","host","cpu")
        self.assertEqual(a["status"],"created")
        self.assertEqual(e.ingest("monitor","host","cpu","critical")["id"],a["id"])
        self.assertEqual(e.list()[0]["severity"],"critical")
        self.assertEqual(e.ingest("monitor","host","cpu")["status"],"suppressed")
        self.assertTrue(e.resolve(a["id"]))
        self.assertEqual(e.list()[0]["status"],"resolved")
    def test_window(self):
        now=[0]
        e=Engine(window=10,limit=1,clock=lambda:now[0])
        e.ingest("a","b","c")
        now[0]=11
        self.assertEqual(e.ingest("a","b","c")["status"],"created")
    def test_validation(self):
        with self.assertRaises(ValueError):
            Engine().ingest("","b","c")

if __name__=="__main__":
    unittest.main()
