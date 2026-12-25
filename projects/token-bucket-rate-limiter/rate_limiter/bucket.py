from __future__ import annotations
import time

class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float) -> None:
        if capacity <= 0 or refill_per_sec <= 0:
            raise ValueError("capacity and refill_per_sec must be positive")
        self.capacity = float(capacity)
        self.refill_per_sec = float(refill_per_sec)
        self.tokens = float(capacity)
        self.last_ts = time.monotonic()

    def _refill(self, now: float) -> None:
        elapsed = max(0.0, now - self.last_ts)
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_per_sec)
        self.last_ts = now

    def allow(self, cost: float = 1.0, now: float | None = None) -> dict[str, float | bool]:
        ts = time.monotonic() if now is None else now
        self._refill(ts)
        if self.tokens >= cost:
            self.tokens -= cost
            return {"allowed": True, "remaining": round(self.tokens, 3), "retry_after_sec": 0.0}
        deficit = cost - self.tokens
        return {"allowed": False, "remaining": round(self.tokens, 3), "retry_after_sec": round(deficit / self.refill_per_sec, 3)}
