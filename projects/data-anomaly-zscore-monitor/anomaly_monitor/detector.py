"""Robust MAD (modified Z-score) and IQR anomaly detection over numeric metric series."""

from __future__ import annotations

import statistics
from typing import Any


def detect_anomalies(series: list[float], z_warn: float = 3.5, z_crit: float = 6.0) -> dict[str, Any]:
    if len(series) < 5:
        raise ValueError("Series requires at least 5 observations.")
    baseline = series[:-1]
    latest = series[-1]
    med = statistics.median(baseline)
    abs_devs = [abs(x - med) for x in baseline]
    mad = statistics.median(abs_devs)

    if mad == 0.0:
        modified_z = 0.0 if latest == med else 999.0
    else:
        modified_z = 0.6745 * (latest - med) / mad

    sorted_b = sorted(baseline)
    q1 = sorted_b[len(sorted_b) // 4]
    q3 = sorted_b[(3 * len(sorted_b)) // 4]
    iqr = q3 - q1
    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr
    outside_iqr = latest < lower_fence or latest > upper_fence

    abs_z = abs(modified_z)
    if abs_z >= z_crit:
        severity = "CRITICAL"
    elif abs_z >= z_warn or outside_iqr:
        severity = "WARN"
    else:
        severity = "OK"

    return {
        "latest": latest,
        "baseline_median": round(med, 3),
        "baseline_mad": round(mad, 3),
        "modified_z_score": round(modified_z, 3),
        "iqr_bounds": [round(lower_fence, 3), round(upper_fence, 3)],
        "outside_iqr": outside_iqr,
        "severity": severity,
    }
