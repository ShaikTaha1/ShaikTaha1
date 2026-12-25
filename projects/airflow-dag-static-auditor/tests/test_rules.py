import unittest
from pathlib import Path

from dag_auditor.rules import audit_dag_file

SAMPLE_DIR = Path(__file__).resolve().parent.parent / "sample_dags"


class TestDagAuditor(unittest.TestCase):
    def test_bad_dag_triggers_expected_rules(self) -> None:
        rules = {f["rule"] for f in audit_dag_file(SAMPLE_DIR / "bad_dag.py")}
        self.assertEqual(
            rules,
            {"TOP_LEVEL_IO", "DYNAMIC_START_DATE", "CATCHUP_ENABLED", "MISSING_TAGS", "MISSING_RETRIES", "DUPLICATE_TASK_ID"},
        )

    def test_good_dag_has_zero_findings(self) -> None:
        self.assertEqual(audit_dag_file(SAMPLE_DIR / "good_dag.py"), [])


if __name__ == "__main__":
    unittest.main()
