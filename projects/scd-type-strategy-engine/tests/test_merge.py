import unittest
from scd_engine.merge import apply_scd

class TestScdEngine(unittest.TestCase):
    def test_type1_vs_type2_hash_diff(self) -> None:
        base = apply_scd({}, [{"id": "C1", "tier": "free"}], "id", ("tier",), mode="type2")["current"]
        r1 = apply_scd(base, [{"id": "C1", "tier": "pro"}], "id", ("tier",), mode="type1")
        self.assertEqual(len(r1["history"]), 0)
        self.assertEqual(r1["current"]["C1"]["tier"], "pro")
        r2 = apply_scd(base, [{"id": "C1", "tier": "enterprise"}], "id", ("tier",), mode="type2")
        self.assertEqual(len(r2["history"]), 1)
        self.assertEqual(r2["current"]["C1"]["_version"], 2)
