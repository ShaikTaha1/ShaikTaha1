import unittest
from chunk_bench.chunker import measure_duplication_ratio, sliding_chunks

class TestChunkBench(unittest.TestCase):
    def test_overlap_and_duplication_ratio(self) -> None:
        text = " ".join(f"w{i}" for i in range(100))
        chunks = sliding_chunks(text, chunk_words=30, overlap_words=10)
        self.assertGreaterEqual(len(chunks), 4)
        self.assertGreater(measure_duplication_ratio(text, chunks), 1.0)
