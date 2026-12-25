"""Estimate relative I/O + CPU cost for naive vs optimized warehouse join plans."""

from __future__ import annotations

from typing import Any


def compare_plans(left_rows: int, right_rows: int, selectivity: float = 0.1, partitions: int = 30) -> dict[str, Any]:
    if left_rows <= 0 or right_rows <= 0 or not (0.0 < selectivity <= 1.0):
        raise ValueError("Invalid row counts or selectivity.")
    pruned_left = max(1, int(left_rows * max(selectivity, 1.0 / max(1, partitions))))

    naive_scan_cost = left_rows + right_rows
    naive_join_cost = left_rows * right_rows * 0.001  # nested loop penalty factor
    naive_total = naive_scan_cost + naive_join_cost

    opt_scan_cost = pruned_left + right_rows
    opt_join_cost = (pruned_left + right_rows) * 1.2  # hash join O(N+M)
    opt_total = opt_scan_cost + opt_join_cost

    speedup = round(naive_total / max(opt_total, 1.0), 2)
    return {
        "naive_plan": {"strategy": "FULL_SCAN + NESTED_LOOP", "rows_read": naive_scan_cost, "cost_units": round(naive_total, 1)},
        "optimized_plan": {"strategy": "PARTITION_PRUNE + PUSHDOWN + HASH_JOIN", "rows_read": opt_scan_cost, "cost_units": round(opt_total, 1)},
        "estimated_speedup_x": speedup,
    }
