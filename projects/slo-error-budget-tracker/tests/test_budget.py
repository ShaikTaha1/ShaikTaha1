import unittest
from slo_tracker.budget import evaluate_slo

class TestSloBudget(unittest.TestCase):
    def test_fast_burn_pages_and_healthy_is_ok(self) -> None:
        self.assertEqual(evaluate_slo(0.999, 980, 1000, window_hours=1.0)["alert"], "CRITICAL_PAGE")
        self.assertEqual(evaluate_slo(0.999, 1000, 1000, window_hours=1.0)["alert"], "OK")
