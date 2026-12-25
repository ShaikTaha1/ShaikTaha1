import unittest
from vclock.clock import compare_clocks, merge, tick

class TestVectorClock(unittest.TestCase):
    def test_causal_and_concurrent_ordering(self) -> None:
        a = tick({}, "A")
        b = tick({}, "B")
        self.assertEqual(compare_clocks(a, b), "CONCURRENT")
        a2 = merge(a, b, "A")
        self.assertEqual(compare_clocks(b, a2), "BEFORE")
        self.assertEqual(compare_clocks(a2, b), "AFTER")
