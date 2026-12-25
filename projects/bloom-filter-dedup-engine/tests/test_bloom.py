import unittest
from bloom_dedup.bloom import BloomFilter

class TestBloomFilter(unittest.TestCase):
    def test_zero_false_negatives_and_low_fp(self) -> None:
        bf = BloomFilter(expected_items=500, false_positive_rate=0.02)
        for i in range(500):
            bf.add(f"event-{i}")
        for i in range(500):
            self.assertIn(f"event-{i}", bf)
        fps = sum(1 for i in range(500, 1500) if f"event-{i}" in bf)
        self.assertLess(fps / 1000.0, 0.06)
