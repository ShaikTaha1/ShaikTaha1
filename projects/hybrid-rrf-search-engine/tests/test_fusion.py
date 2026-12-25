import unittest

from hybrid_rrf.fusion import reciprocal_rank_fusion


class TestHybridRRF(unittest.TestCase):
    def test_rewards_consensus_documents(self) -> None:
        bm25 = ["doc-a", "doc-b", "doc-c"]
        dense = ["doc-b", "doc-d", "doc-a"]
        fused = reciprocal_rank_fusion([bm25, dense], k=60, top_n=3)
        # doc-b: 1/62 + 1/61 = 0.032522 > doc-a: 1/61 + 1/63 = 0.032266
        self.assertEqual(fused[0]["doc_id"], "doc-b")
        self.assertEqual(fused[1]["doc_id"], "doc-a")
