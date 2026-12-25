from __future__ import annotations
import math

def compute_psi(expected_probs: list[float], actual_probs: list[float], eps: float = 1e-6) -> dict[str, float | str]:
    if len(expected_probs) != len(actual_probs) or not expected_probs:
        raise ValueError("Distributions must have identical non-empty length.")
    psi = 0.0
    for e, a in zip(expected_probs, actual_probs):
        e_c = max(e, eps)
        a_c = max(a, eps)
        psi += (a_c - e_c) * math.log(a_c / e_c)
    status = "CRITICAL_DRIFT" if psi >= 0.25 else ("MODERATE_SHIFT" if psi >= 0.10 else "STABLE")
    return {"psi": round(psi, 4), "status": status}
