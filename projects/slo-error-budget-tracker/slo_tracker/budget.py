from __future__ import annotations

def evaluate_slo(slo_target: float, good_events: int, total_events: int, window_hours: float = 1.0) -> dict[str, float | str]:
    if total_events <= 0 or not (0.0 < slo_target < 1.0):
        raise ValueError("Invalid SLO parameters")
    bad_rate = (total_events - good_events) / total_events
    allowed_bad_rate = 1.0 - slo_target
    burn_rate = bad_rate / allowed_bad_rate
    remaining_pct = max(0.0, (1.0 - bad_rate / allowed_bad_rate) * 100.0)
    alert = "CRITICAL_PAGE" if (window_hours <= 1.0 and burn_rate >= 14.4) else ("TICKET_WARN" if burn_rate >= 6.0 else "OK")
    return {"sli": round(good_events / total_events, 6), "burn_rate": round(burn_rate, 2), "budget_remaining_pct": round(remaining_pct, 2), "alert": alert}
