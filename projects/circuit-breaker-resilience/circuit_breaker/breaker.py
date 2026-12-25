from __future__ import annotations
import time
from typing import Callable, TypeVar

T = TypeVar("T")

class CircuitBreakerOpen(RuntimeError):
    pass

class CircuitBreaker:
    def __init__(self, failure_threshold: int = 3, recovery_timeout_sec: float = 10.0) -> None:
        self.failure_threshold = failure_threshold
        self.recovery_timeout_sec = recovery_timeout_sec
        self.state = "CLOSED"
        self.failures = 0
        self.opened_at = 0.0

    def call(self, fn: Callable[[], T], now: float | None = None) -> T:
        ts = time.monotonic() if now is None else now
        if self.state == "OPEN":
            if ts - self.opened_at >= self.recovery_timeout_sec:
                self.state = "HALF_OPEN"
            else:
                raise CircuitBreakerOpen("Circuit breaker is OPEN")
        try:
            result = fn()
        except Exception:
            self.failures += 1
            if self.state == "HALF_OPEN" or self.failures >= self.failure_threshold:
                self.state = "OPEN"
                self.opened_at = ts
            raise
        self.failures = 0
        self.state = "CLOSED"
        return result
