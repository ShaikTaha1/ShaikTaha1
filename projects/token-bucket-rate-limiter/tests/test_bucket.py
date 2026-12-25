import unittest
from rate_limiter.bucket import TokenBucket

class TestTokenBucket(unittest.TestCase):
    def test_burst_throttle_and_refill(self) -> None:
        tb = TokenBucket(capacity=2, refill_per_sec=1)
        tb.last_ts = 0.0
        self.assertTrue(tb.allow(1, now=0.0)["allowed"])
        self.assertTrue(tb.allow(1, now=0.0)["allowed"])
        denied = tb.allow(1, now=0.0)
        self.assertFalse(denied["allowed"])
        self.assertEqual(denied["retry_after_sec"], 1.0)
        self.assertTrue(tb.allow(1, now=1.2)["allowed"])
