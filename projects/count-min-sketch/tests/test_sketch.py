import unittest
from cms.sketch import CountMinSketch

class TestCountMinSketch(unittest.TestCase):
    def test_never_underestimates_heavy_hitters(self) -> None:
        s = CountMinSketch(epsilon=0.01, delta=0.01)
        for _ in range(50):
            s.add("hot-key")
        for i in range(200):
            s.add(f"cold-{i}")
        self.assertGreaterEqual(s.estimate("hot-key"), 50)
        self.assertLess(s.estimate("cold-5"), 10)
