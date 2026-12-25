import unittest
from ground_check.verifier import verify_numeric_grounding

class TestCitationGrounding(unittest.TestCase):
    def test_catches_hallucinated_metric(self) -> None:
        ev = "Latency was 47 minutes with 14 duplicate order IDs."
        self.assertTrue(verify_numeric_grounding("Lag hit 47 minutes due to 14 duplicates.", ev)["grounded"])
        bad = verify_numeric_grounding("Lag hit 99 minutes due to 14 duplicates.", ev)
        self.assertFalse(bad["grounded"])
        self.assertEqual(bad["ungrounded_numbers"], ["99"])
