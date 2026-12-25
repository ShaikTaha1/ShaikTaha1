from __future__ import annotations

import re
from collections import Counter

_PRED_RE = re.compile(r"\bWHERE\s+([a-zA-Z_]\w*)\s*(?:=|>=|<=|>|<|BETWEEN|IN)", re.IGNORECASE)
_AND_PRED_RE = re.compile(r"\bAND\s+([a-zA-Z_]\w*)\s*(?:=|>=|<=|>|<|BETWEEN|IN)", re.IGNORECASE)


def recommend_cluster_keys(queries: list[str], top_n: int = 2) -> list[dict[str, int | str]]:
    counts: Counter[str] = Counter()
    for q in queries:
        for col in _PRED_RE.findall(q) + _AND_PRED_RE.findall(q):
            counts[col.lower()] += 1
    return [{"column": col, "filter_hits": cnt} for col, cnt in counts.most_common(top_n)]
