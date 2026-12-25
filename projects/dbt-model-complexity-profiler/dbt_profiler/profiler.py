"""Analyze dbt-like model DAGs for cycles, critical paths, fan-in/fan-out, and SQL complexity."""

from __future__ import annotations

from collections import deque
from typing import Any


def profile_models(models: list[dict[str, Any]]) -> dict[str, Any]:
    names = {m["name"] for m in models}
    deps = {m["name"]: [d for d in m.get("depends_on", []) if d in names] for m in models}
    downstream: dict[str, list[str]] = {n: [] for n in names}
    in_degree: dict[str, int] = {n: len(deps[n]) for n in names}
    for node, parents in deps.items():
        for p in parents:
            downstream[p].append(node)

    queue = deque(sorted(n for n, deg in in_degree.items() if deg == 0))
    topo: list[str] = []
    dist: dict[str, int] = {n: 1 for n in names}
    while queue:
        u = queue.popleft()
        topo.append(u)
        for v in sorted(downstream[u]):
            dist[v] = max(dist[v], dist[u] + 1)
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)

    has_cycle = len(topo) != len(names)
    scores = []
    for m in models:
        name = m["name"]
        fan_in = len(deps[name])
        fan_out = len(downstream[name])
        joins = int(m.get("join_count", 0))
        ctes = int(m.get("cte_count", 0))
        complexity = fan_in * 3 + fan_out * 2 + joins * 4 + ctes * 2
        scores.append({
            "model": name,
            "fan_in": fan_in,
            "fan_out": fan_out,
            "join_count": joins,
            "cte_count": ctes,
            "complexity_score": complexity,
            "hotspot": complexity >= 20,
        })
    scores.sort(key=lambda s: (-s["complexity_score"], s["model"]))
    return {
        "model_count": len(models),
        "has_cycle": has_cycle,
        "critical_path_depth": 0 if has_cycle else (max(dist.values()) if dist else 0),
        "top_order": [] if has_cycle else topo,
        "models": scores,
    }
