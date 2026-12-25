import unittest

from semantic_cache.store import SemanticCache


class TestSemanticCache(unittest.TestCase):
    def test_semantic_hit_ttl_and_lru(self) -> None:
        cache = SemanticCache(threshold=0.55, max_items=2, ttl_sec=60.0)
        cache.put("How do Snowflake Dynamic Tables work?", "They automate incremental SQL pipelines.", now=0.0)
        hit = cache.get("How do Snowflake Dynamic Tables run?", now=10.0)
        self.assertIsNotNone(hit)
        assert hit is not None
        self.assertTrue(hit["hit"])
        # Expired after TTL
        self.assertIsNone(cache.get("How do Snowflake Dynamic Tables work?", now=120.0))
        self.assertEqual(cache.stats()["hit_rate"], 0.5)

        cache.put("q1", "a1", now=200.0)
        cache.put("q2", "a2", now=200.0)
        cache.put("q3", "a3", now=200.0)
        self.assertEqual(cache.stats()["entries"], 2)


if __name__ == "__main__":
    unittest.main()
