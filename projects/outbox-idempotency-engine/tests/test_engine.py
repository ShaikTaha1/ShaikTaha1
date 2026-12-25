import unittest
from outbox_idem.engine import OutboxIdempotencyEngine

class TestOutboxIdempotency(unittest.TestCase):
    def test_dedupes_retries_and_publishes_once(self) -> None:
        eng = OutboxIdempotencyEngine(ttl_sec=60.0)
        first = eng.apply_with_outbox("req-1", "ORD-1", {"amt": 50}, now=0.0)
        dup = eng.apply_with_outbox("req-1", "ORD-1", {"amt": 50}, now=10.0)
        self.assertFalse(first["duplicate"])
        self.assertTrue(dup["duplicate"])
        self.assertEqual(eng.publish_pending(), 1)
        self.assertEqual(eng.publish_pending(), 0)
