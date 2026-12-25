import unittest

from query_cost.estimator import compare_plans


class TestQueryCost(unittest.TestCase):
    def test_pruned_hash_join_beats_naive(self) -> None:
        res = compare_plans(500_000, 50_000, selectivity=0.05, partitions=30)
        self.assertGreater(res["estimated_speedup_x"], 10.0)
        self.assertLess(res["optimized_plan"]["cost_units"], res["naive_plan"]["cost_units"])


if __name__ == "__main__":
    unittest.main()
