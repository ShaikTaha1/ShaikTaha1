from __future__ import annotations
import hashlib, math

class BloomFilter:
    def __init__(self, expected_items: int, false_positive_rate: float = 0.01) -> None:
        if expected_items <= 0 or not (0.0 < false_positive_rate < 1.0):
            raise ValueError("Invalid bloom parameters")
        self.m = max(8, int(-expected_items * math.log(false_positive_rate) / (math.log(2) ** 2)))
        self.k = max(1, round((self.m / expected_items) * math.log(2)))
        self._bits = bytearray((self.m + 7) // 8)
        self.count = 0

    def _hashes(self, item: str) -> list[int]:
        raw = item.encode("utf-8")
        h1 = int.from_bytes(hashlib.sha256(raw).digest()[:8], "big")
        h2 = int.from_bytes(hashlib.blake2b(raw, digest_size=8).digest(), "big") | 1
        return [(h1 + i * h2) % self.m for i in range(self.k)]

    def add(self, item: str) -> None:
        for pos in self._hashes(item):
            self._bits[pos // 8] |= 1 << (pos % 8)
        self.count += 1

    def __contains__(self, item: str) -> bool:
        return all((self._bits[pos // 8] & (1 << (pos % 8))) != 0 for pos in self._hashes(item))

    def estimated_fp_rate(self) -> float:
        return round((1.0 - math.exp(-self.k * self.count / self.m)) ** self.k, 5)
