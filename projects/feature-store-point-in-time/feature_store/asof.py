"""Leakage-free ASOF feature joins (feature_ts <= label_ts) with optional max-age TTL."""

from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timezone
from typing import Any


def _parse_ts(raw: str) -> datetime:
    s = raw[:-1] + "+00:00" if raw.endswith("Z") else raw
    dt = datetime.fromisoformat(s)
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def point_in_time_join(
    labels: list[dict[str, Any]],
    features: list[dict[str, Any]],
    entity_key: str = "customer_id",
    max_age_seconds: float | None = None,
) -> list[dict[str, Any]]:
    by_entity: dict[Any, list[tuple[datetime, dict[str, Any]]]] = defaultdict(list)
    for feat in features:
        by_entity[feat[entity_key]].append((_parse_ts(feat["event_ts"]), feat))
    for rows in by_entity.values():
        rows.sort(key=lambda item: item[0])

    joined: list[dict[str, Any]] = []
    for lbl in labels:
        entity = lbl[entity_key]
        label_dt = _parse_ts(lbl["label_ts"])
        best: tuple[datetime, dict[str, Any]] | None = None
        for feat_dt, feat in by_entity.get(entity, []):
            if feat_dt <= label_dt:
                best = (feat_dt, feat)
            else:
                break

        row = dict(lbl)
        if best is not None:
            age_sec = (label_dt - best[0]).total_seconds()
            if max_age_seconds is None or age_sec <= max_age_seconds:
                for k, v in best[1].items():
                    if k not in {entity_key, "event_ts"}:
                        row[k] = v
                row["feature_ts"] = best[1]["event_ts"]
                row["feature_age_sec"] = age_sec
            else:
                row["feature_ts"] = None
                row["feature_age_sec"] = None
        else:
            row["feature_ts"] = None
            row["feature_age_sec"] = None
        joined.append(row)
    return joined
