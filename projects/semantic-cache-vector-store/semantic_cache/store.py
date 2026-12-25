"""In-memory cosine-similarity semantic cache with TTL expiry and LRU eviction."""

from __future__ import annotations

import math
import re
import time
from collections import Counter, OrderedDict
from dataclasses import dataclass
from typing import Any

_TOK_RE = re.compile(r"[a-z0-9]+")


def _vectorize(text: str) -> Counter[str]:
    toks = _TOK_RE.findall(text.lower())
    feats = list(toks) + [f"{toks[i]}_{toks[i+1]}" for i in range(len(toks) - 1)]
    return Counter(feats)


def cosine_similarity(a: Counter[str], b: Counter[str]) -> float:
    if not a or not b:
        return 0.0
    common = set(a.keys()) & set(b.keys())
    dot = sum(a[k] * b[k] for k in common)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / max(1e-9, na * nb)


@dataclass
class _Entry:
    query: str
    vec: Counter[str]
    response: str
    expires_at: float


class SemanticCache:
    def __init__(self, threshold: float = 0.65, max_items: int = 128, ttl_sec: float = 3600.0) -> None:
        self.threshold = threshold
        self.max_items = max_items
        self.ttl_sec = ttl_sec
        self._store: OrderedDict[str, _Entry] = OrderedDict()
        self.hits = 0
        self.misses = 0

    def put(self, query: str, response: str, now: float | None = None) -> None:
        ts = time.monotonic() if now is None else now
        if query in self._store:
            self._store.move_to_end(query)
        self._store[query] = _Entry(query=query, vec=_vectorize(query), response=response, expires_at=ts + self.ttl_sec)
        while len(self._store) > self.max_items:
            self._store.popitem(last=False)

    def get(self, query: str, now: float | None = None) -> dict[str, Any] | None:
        ts = time.monotonic() if now is None else now
        expired = [k for k, v in self._store.items() if v.expires_at <= ts]
        for k in expired:
            del self._store[k]

        q_vec = _vectorize(query)
        best_key, best_sim = None, 0.0
        for key, entry in self._store.items():
            sim = cosine_similarity(q_vec, entry.vec)
            if sim > best_sim:
                best_key, best_sim = key, sim

        if best_key is not None and best_sim >= self.threshold:
            self._store.move_to_end(best_key)
            self.hits += 1
            return {"hit": True, "similarity": round(best_sim, 4), "matched_query": best_key, "response": self._store[best_key].response}
        self.misses += 1
        return None

    def stats(self) -> dict[str, Any]:
        total = self.hits + self.misses
        return {"entries": len(self._store), "hits": self.hits, "misses": self.misses, "hit_rate": round(self.hits / total, 4) if total else 0.0}
