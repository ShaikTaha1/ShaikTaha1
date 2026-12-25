import unittest
from cluster_adv.advisor import recommend_cluster_keys

class TestClusterAdvisor(unittest.TestCase):
    def test_ranks_most_filtered_columns(self) -> None:
        qs = [
            "SELECT a FROM fact WHERE order_date >= '2026-12-01' AND region = 'CA'",
            "SELECT b FROM fact WHERE order_date = '2026-12-02'",
            "SELECT c FROM fact WHERE order_date BETWEEN '2026-12-01' AND '2026-12-05' AND region = 'US'",
        ]
        top = recommend_cluster_keys(qs, top_n=2)
        self.assertEqual([t["column"] for t in top], ["order_date", "region"])
