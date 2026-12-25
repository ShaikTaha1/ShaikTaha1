import unittest
from psi_drift.drift import compute_psi

class TestPsiDrift(unittest.TestCase):
    def test_stable_and_drifted_distributions(self) -> None:
        self.assertEqual(compute_psi([0.2, 0.3, 0.5], [0.2, 0.3, 0.5])["status"], "STABLE")
        self.assertEqual(compute_psi([0.1, 0.2, 0.7], [0.5, 0.3, 0.2])["status"], "CRITICAL_DRIFT")
