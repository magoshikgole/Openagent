import unittest
from openagent import orchestrate, Provider

class Tests(unittest.TestCase):
    def test_workflow(self):
        calls = []
        def writer(prompt):
            calls.append(prompt)
            return "draft" if len(calls) == 1 else "final"
        result = orchestrate("task", writer, lambda prompt: "review")
        self.assertEqual(result, {"draft":"draft","review":"review","final":"final"})
        self.assertIn("review", calls[1])
    def test_empty(self):
        with self.assertRaises(ValueError):
            orchestrate(" ", str, str)
    def test_remote_http(self):
        with self.assertRaises(ValueError):
            Provider("http://example.com/v1", "model")
    def test_local(self):
        self.assertEqual(Provider("http://localhost:8000/v1/", "model").url, "http://localhost:8000/v1")
