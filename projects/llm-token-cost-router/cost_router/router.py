"""Complexity-aware LLM routing and token budget enforcement."""

from __future__ import annotations

from typing import Any

# Illustrative pricing in USD per 1M tokens for FinOps simulation
TIERS: dict[str, dict[str, float]] = {
    "small": {"in_per_1m": 0.15, "out_per_1m": 0.60},
    "medium": {"in_per_1m": 1.00, "out_per_1m": 4.00},
    "frontier": {"in_per_1m": 5.00, "out_per_1m": 15.00},
}


def estimate_tokens(text: str) -> int:
    return max(1, (len(text) + 3) // 4)


def _cost_usd(tier: str, in_tok: int, out_tok: int) -> float:
    p = TIERS[tier]
    return (in_tok / 1_000_000.0) * p["in_per_1m"] + (out_tok / 1_000_000.0) * p["out_per_1m"]


def route_request(prompt: str, est_output_tokens: int = 200, max_cost_usd: float | None = None) -> dict[str, Any]:
    in_tok = estimate_tokens(prompt)
    lower = prompt.lower()
    if any(kw in lower for kw in ("architecture", "prove", "multi-step", "rfc", "security audit", "distributed")):
        tier = "frontier"
    elif in_tok > 300 or any(kw in lower for kw in ("sql", "debug", "refactor", "compare", "summarize")):
        tier = "medium"
    else:
        tier = "small"

    chosen_cost = _cost_usd(tier, in_tok, est_output_tokens)
    downgraded = False
    if max_cost_usd is not None and chosen_cost > max_cost_usd:
        for fallback in ("medium", "small"):
            fc = _cost_usd(fallback, in_tok, est_output_tokens)
            if fc <= max_cost_usd:
                tier = fallback
                chosen_cost = fc
                downgraded = True
                break

    baseline = _cost_usd("frontier", in_tok, est_output_tokens)
    return {
        "selected_tier": tier,
        "downgraded_for_budget": downgraded,
        "est_input_tokens": in_tok,
        "est_output_tokens": est_output_tokens,
        "est_cost_usd": round(chosen_cost, 6),
        "frontier_baseline_usd": round(baseline, 6),
        "savings_pct": round(((baseline - chosen_cost) / max(baseline, 1e-12)) * 100, 1),
    }
