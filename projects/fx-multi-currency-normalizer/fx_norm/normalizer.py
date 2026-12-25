from __future__ import annotations
from decimal import Decimal, ROUND_HALF_UP

def convert_to_usd(amount: str | float, currency: str, tx_date: str, rates: list[dict[str, str | float]]) -> dict[str, str]:
    cur = currency.upper()
    amt = Decimal(str(amount))
    if cur == "USD":
        return {"usd_amount": str(amt.quantize(Decimal("0.01"), ROUND_HALF_UP)), "rate_date": tx_date, "rate_used": "1.0"}
    candidates = [r for r in rates if str(r["currency"]).upper() == cur and str(r["rate_date"]) <= tx_date]
    if not candidates:
        raise ValueError(f"No FX rate for {cur} on or before {tx_date}")
    best = max(candidates, key=lambda r: str(r["rate_date"]))
    rate = Decimal(str(best["usd_per_unit"]))
    converted = (amt * rate).quantize(Decimal("0.01"), ROUND_HALF_UP)
    return {"usd_amount": str(converted), "rate_date": str(best["rate_date"]), "rate_used": str(rate)}
