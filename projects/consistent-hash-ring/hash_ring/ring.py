from __future__ import annotations
import bisect, hashlib

class ConsistentHashRing:
    def __init__(self, nodes: list[str] | None = None, vnodes: int = 100) -> None:
        self.vnodes = vnodes
        self._keys: list[int] = []
        self._map: dict[int, str] = {}
        self._nodes: set[str] = set()
        for n in nodes or []:
            self.add_node(n)

    @staticmethod
    def _hash(token: str) -> int:
        return int.from_bytes(hashlib.blake2b(token.encode("utf-8"), digest_size=8).digest(), "big")

    def add_node(self, node: str) -> None:
        if node in self._nodes:
            return
        self._nodes.add(node)
        for i in range(self.vnodes):
            h = self._hash(f"{node}#{i}")
            if h not in self._map:
                bisect.insort(self._keys, h)
                self._map[h] = node

    def remove_node(self, node: str) -> None:
        if node not in self._nodes:
            return
        self._nodes.remove(node)
        self._keys = [k for k in self._keys if self._map[k] != node]
        self._map = {k: v for k, v in self._map.items() if v != node}

    def get_node(self, key: str) -> str:
        if not self._keys:
            raise ValueError("Hash ring is empty.")
        idx = bisect.bisect_left(self._keys, self._hash(key))
        if idx == len(self._keys):
            idx = 0
        return self._map[self._keys[idx]]

    def rebalance_fraction(self, keys: list[str], new_node: str) -> float:
        before = {k: self.get_node(k) for k in keys}
        self.add_node(new_node)
        moved = sum(1 for k in keys if self.get_node(k) != before[k])
        return moved / max(1, len(keys))
