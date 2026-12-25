import unittest
from incident_corr.correlator import correlate_root_causes

class TestIncidentCorrelator(unittest.TestCase):
    def test_collapses_downstream_alert_storm(self) -> None:
        graph = {"raw_orders": ["stg_orders"], "stg_orders": ["fact_orders"], "fact_orders": ["mart_rev", "bi_dash"]}
        roots = correlate_root_causes(graph, {"stg_orders", "fact_orders", "mart_rev", "bi_dash"})
        self.assertEqual(roots, ["stg_orders"])
