import json
import unittest
from pathlib import Path

from dbt_profiler.profiler import profile_models

SAMPLE = Path(__file__).resolve().parent.parent / "sample_data" / "models.json"


class TestDbtProfiler(unittest.TestCase):
    def test_critical_path_and_hotspot(self) -> None:
        res = profile_models(json.loads(SAMPLE.read_text()))
        self.assertFalse(res["has_cycle"])
        self.assertEqual(res["critical_path_depth"], 3)
        self.assertEqual(res["models"][0]["model"], "int_orders_enriched")
        self.assertTrue(res["models"][0]["hotspot"])

    def test_detects_cycle(self) -> None:
        res = profile_models([{"name": "a", "depends_on": ["b"]}, {"name": "b", "depends_on": ["a"]}])
        self.assertTrue(res["has_cycle"])


if __name__ == "__main__":
    unittest.main()
