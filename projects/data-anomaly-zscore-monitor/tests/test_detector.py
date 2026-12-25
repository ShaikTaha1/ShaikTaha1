import unittest

from anomaly_monitor.detector import detect_anomalies


class TestAnomalyMonitor(unittest.TestCase):
    def test_detects_critical_drop(self) -> None:
        res = detect_anomalies([1000, 1020, 995, 1010, 1005, 420])
        self.assertEqual(res["severity"], "CRITICAL")
        self.assertTrue(res["outside_iqr"])

    def test_normal_value_is_ok(self) -> None:
        res = detect_anomalies([1000, 1020, 995, 1010, 1005, 1012])
        self.assertEqual(res["severity"], "OK")


if __name__ == "__main__":
    unittest.main()
