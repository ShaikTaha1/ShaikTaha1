import unittest
from hash_ring.ring import ConsistentHashRing

class TestConsistentHashRing(unittest.TestCase):
    def test_minimal_rebalance_on_node_add(self) -> None:
        ring = ConsistentHashRing(["shard-a", "shard-b", "shard-c"], vnodes=120)
        keys = [f"order-{i}" for i in range(1000)]
        moved = ring.rebalance_fraction(keys, "shard-d")
        self.assertGreater(moved, 0.15)
        self.assertLess(moved, 0.35)
        target = ring.get_node("order-42")
        ring.remove_node(target)
        self.assertNotEqual(ring.get_node("order-42"), target)
