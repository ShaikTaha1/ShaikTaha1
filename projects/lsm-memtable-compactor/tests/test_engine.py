import unittest
from lsm_store.engine import MiniLSMEngine

class TestMiniLSM(unittest.TestCase):
    def test_wal_flush_tombstone_and_compaction(self) -> None:
        db = MiniLSMEngine(flush_threshold=2)
        db.put("a", "1")
        db.put("b", "2")
        db.put("a", "updated")
        db.delete("b")
        self.assertEqual(db.get("a"), "updated")
        self.assertIsNone(db.get("b"))
        live_count = db.compact()
        self.assertEqual(live_count, 1)
        self.assertEqual(len(db.sstables), 1)
        self.assertEqual(db.get("a"), "updated")
