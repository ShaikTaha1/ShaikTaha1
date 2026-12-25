import json
import unittest
from pathlib import Path

from schema_reg.compat import check_compatibility

DATA = Path(__file__).resolve().parent.parent / "sample_data"


class TestSchemaCompat(unittest.TestCase):
    def test_safe_backward_widening_and_default(self) -> None:
        old = json.loads((DATA / "v1.json").read_text())
        new = json.loads((DATA / "v2_safe.json").read_text())
        res = check_compatibility(old, new, "BACKWARD")
        self.assertTrue(res["compatible"])

    def test_breaking_full_detects_violations(self) -> None:
        old = json.loads((DATA / "v1.json").read_text())
        new = json.loads((DATA / "v2_breaking.json").read_text())
        res = check_compatibility(old, new, "FULL")
        self.assertFalse(res["compatible"])
        rules = {i["rule"] for i in res["issues"]}
        self.assertTrue({"NEW_REQUIRED_NO_DEFAULT", "INCOMPATIBLE_TYPE", "REMOVED_REQUIRED_FIELD", "NULLABILITY_WIDENED"}.issubset(rules))


if __name__ == "__main__":
    unittest.main()
