import unittest

from cost_router.router import route_request


class TestCostRouter(unittest.TestCase):
    def test_routes_simple_to_small_with_high_savings(self) -> None:
        res = route_request("Classify sentiment: Love it!", est_output_tokens=20)
        self.assertEqual(res["selected_tier"], "small")
        self.assertGreater(res["savings_pct"], 90.0)

    def test_downgrades_when_budget_exceeded(self) -> None:
        res = route_request("Design a distributed architecture RFC", est_output_tokens=500, max_cost_usd=0.001)
        self.assertEqual(res["selected_tier"], "small")
        self.assertTrue(res["downgraded_for_budget"])


if __name__ == "__main__":
    unittest.main()
