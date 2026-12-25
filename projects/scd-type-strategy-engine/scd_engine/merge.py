from __future__ import annotations
import hashlib, json
from typing import Any

def _row_hash(rec: dict[str, Any], tracked_cols: tuple[str, ...]) -> str:
    payload = {c: rec.get(c) for c in tracked_cols}
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()[:16]

def apply_scd(current: dict[str, dict[str, Any]], incoming: list[dict[str, Any]], key: str, tracked_cols: tuple[str, ...], mode: str = "type2") -> dict[str, Any]:
    history: list[dict[str, Any]] = []
    updated = {k: dict(v) for k, v in current.items()}
    for rec in incoming:
        ek = rec[key]
        h = _row_hash(rec, tracked_cols)
        if ek not in updated:
            updated[ek] = {**rec, "_hash": h, "_version": 1}
            continue
        if updated[ek].get("_hash") == h:
            continue
        if mode == "type1":
            updated[ek] = {**rec, "_hash": h, "_version": updated[ek].get("_version", 1)}
        elif mode in {"type2", "type4"}:
            history.append({**updated[ek], "_is_current": False})
            updated[ek] = {**rec, "_hash": h, "_version": updated[ek].get("_version", 1) + 1}
        else:
            raise ValueError(f"Unsupported SCD mode: {mode}")
    return {"mode": mode, "current": updated, "history": history}
