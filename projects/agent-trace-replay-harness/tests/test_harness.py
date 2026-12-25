import unittest
from trace_replay.harness import compare_traces

class TestTraceReplay(unittest.TestCase):
    def test_detects_tool_sequence_regression(self) -> None:
        ok = compare_traces(["get_incident", "inspect_lineage"], ["get_incident", "inspect_lineage"])
        self.assertTrue(ok["exact_match"])
        reg = compare_traces(["get_incident", "inspect_lineage"], ["get_incident", "propose_backfill"])
        self.assertFalse(reg["exact_match"])
        self.assertEqual(reg["unexpected_tools"], ["propose_backfill"])
