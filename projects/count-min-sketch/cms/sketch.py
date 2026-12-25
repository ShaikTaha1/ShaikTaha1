from __future__ import annotations
import hashlib, math

class CountMinSketch:
    def __init__(self, epsilon: float = 0.01, delta: float = 0.01) -> None:
        self.width = math.ceil(math.e / epsilon)
        self.depth = math.ceil(math.log(1.0 / delta))
        self.table = [[0] * self.width for _ in range(self.depth)]

    def _indices(self, item: str) -> list[int]:
        raw = item.encode("utf-8")
        out = []
        for row in range(self.depth):
            d = hashlib.blake2b(raw, digest_size=8, person=f"cms{row}".encode("ascii")[:16]).digest()
            out.append(int.from_bytes(d, "big") % self.width)
        return out

    def add(self, item: str, count: int = 1) -> None:
        for r, c in enumerate(self._indices(item)):
            self.table[r][c] += count

    def estimate(self, item: str) -> int:
        return min(self.table[r][c] for r, c in enumerate(self._indices(item)))
