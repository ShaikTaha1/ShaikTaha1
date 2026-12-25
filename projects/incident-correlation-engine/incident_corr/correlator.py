from __future__ import annotations
from collections import deque

def correlate_root_causes(lineage_downstream: dict[str, list[str]], firing_assets: set[str]) -> list[str]:
    covered: set[str] = set()
    for asset in firing_assets:
        q = deque(lineage_downstream.get(asset, []))
        seen = set(q)
        while q:
            nxt = q.popleft()
            if nxt in firing_assets:
                covered.add(nxt)
            for child in lineage_downstream.get(nxt, []):
                if child not in seen:
                    seen.add(child)
                    q.append(child)
    return sorted(firing_assets - covered)
