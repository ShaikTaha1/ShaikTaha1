from __future__ import annotations
from typing import Any

class OutboxIdempotencyEngine:
    def __init__(self, ttl_sec: float = 3600.0) -> None:
        self.ttl_sec = ttl_sec
        self._idem_keys: dict[str, tuple[float, Any]] = {}
        self.records: dict[str, Any] = {}
        self.outbox: list[dict[str, Any]] = []

    def apply_with_outbox(self, idempotency_key: str, entity_id: str, payload: dict[str, Any], now: float = 0.0) -> dict[str, Any]:
        # Expire stale keys
        self._idem_keys = {k: v for k, v in self._idem_keys.items() if now - v[0] < self.ttl_sec}
        if idempotency_key in self._idem_keys:
            return {"duplicate": True, "result": self._idem_keys[idempotency_key][1]}
        self.records[entity_id] = payload
        event = {"entity_id": entity_id, "payload": payload, "published": False}
        self.outbox.append(event)
        res = {"entity_id": entity_id, "status": "COMMITTED"}
        self._idem_keys[idempotency_key] = (now, res)
        return {"duplicate": False, "result": res}

    def publish_pending(self) -> int:
        sent = 0
        for ev in self.outbox:
            if not ev["published"]:
                ev["published"] = True
                sent += 1
        return sent
