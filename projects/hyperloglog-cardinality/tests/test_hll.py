import unittest
from hll_est.hll import HyperLogLog

class TestHyperLogLog(unittest.TestCase):
    def test_estimates_distinct_within_tolerance(self) -> None:
        hll = HyperLogLog(p=12)
        for i in range(10_000):
            hll.add(f"user-{i}")
            hll.add(f"user-{i}")  # duplicates ignored
        est = hll.count()
        self.assertGreater(est, 9200)
        self.assertLess(est, 10800)
