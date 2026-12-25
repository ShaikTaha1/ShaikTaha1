from __future__ import annotations

def tick(clock: dict[str, int], node: str) -> dict[str, int]:
    out = dict(clock)
    out[node] = out.get(node, 0) + 1
    return out

def merge(local: dict[str, int], incoming: dict[str, int], node: str) -> dict[str, int]:
    keys = set(local) | set(incoming) | {node}
    merged = {k: max(local.get(k, 0), incoming.get(k, 0)) for k in keys}
    merged[node] = merged.get(node, 0) + 1
    return merged

def compare_clocks(a: dict[str, int], b: dict[str, int]) -> str:
    keys = set(a) | set(b)
    a_le_b = all(a.get(k, 0) <= b.get(k, 0) for k in keys)
    b_le_a = all(b.get(k, 0) <= a.get(k, 0) for k in keys)
    if a_le_b and b_le_a:
        return "EQUAL"
    if a_le_b:
        return "BEFORE"
    if b_le_a:
        return "AFTER"
    return "CONCURRENT"
