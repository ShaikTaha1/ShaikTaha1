import unittest

from feature_store.asof import point_in_time_join


class TestPointInTimeJoin(unittest.TestCase):
    def test_prevents_future_data_leakage_and_respects_ttl(self) -> None:
        labels = [
            {"customer_id": "C-1", "label_ts": "2026-12-02T10:00:00Z", "churned": 1},
            {"customer_id": "C-2", "label_ts": "2026-12-10T10:00:00Z", "churned": 0},
        ]
        features = [
            {"customer_id": "C-1", "event_ts": "2026-12-01T09:00:00Z", "orders_30d": 3},
            {"customer_id": "C-1", "event_ts": "2026-12-02T11:00:00Z", "orders_30d": 99},  # FUTURE LEAK
            {"customer_id": "C-2", "event_ts": "2026-12-01T09:00:00Z", "orders_30d": 5},   # TOO STALE
        ]
        res = point_in_time_join(labels, features, max_age_seconds=86400 * 3)
        self.assertEqual(res[0]["orders_30d"], 3)
        self.assertIsNone(res[1]["feature_ts"])


if __name__ == "__main__":
    unittest.main()
