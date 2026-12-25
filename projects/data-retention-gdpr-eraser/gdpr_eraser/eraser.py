from __future__ import annotations
import hashlib
from typing import Any

def erase_subject(tables: dict[str, list[dict[str, Any]]], subject_id: str, id_col: str = "customer_id") -> dict[str, Any]:
    counts: dict[str, int] = {}
    cleaned: dict[str, list[dict[str, Any]]] = {}
    for tname, rows in tables.items():
        kept = [r for r in rows if r.get(id_col) != subject_id]
        counts[tname] = len(rows) - len(kept)
        cleaned[tname] = kept
    receipt_hash = hashlib.sha256(f"{subject_id}:{sorted(counts.items())}".encode("utf-8")).hexdigest()[:16]
    return {"subject_token": receipt_hash, "erased_per_table": counts, "total_erased": sum(counts.values()), "tables": cleaned}
