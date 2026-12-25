import unittest
from ol_validator.validator import validate_event

class TestOpenLineageValidator(unittest.TestCase):
    def test_valid_and_invalid_events(self) -> None:
        ok = validate_event({"eventType": "COMPLETE", "eventTime": "2026-12-25T00:00:00Z", "producer": "p", "run": {"runId": "r1"}, "job": {"namespace": "ns", "name": "j"}})
        self.assertTrue(ok["valid"])
        bad = validate_event({"eventType": "BOGUS", "run": {}, "job": {}})
        self.assertFalse(bad["valid"])
        self.assertGreaterEqual(len(bad["errors"]), 3)
