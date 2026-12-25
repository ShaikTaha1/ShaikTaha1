import unittest
from compactor.planner import plan_compaction

class TestCompactionPlanner(unittest.TestCase):
    def test_bin_packs_small_files_only(self) -> None:
        files = [{"path": f"p{i}.parquet", "size_mb": 30} for i in range(5)] + [{"path": "big.parquet", "size_mb": 200}]
        plan = plan_compaction(files, target_mb=128)
        self.assertLess(plan["files_after"], plan["files_before"])
        self.assertEqual(plan["files_after"], 3)
