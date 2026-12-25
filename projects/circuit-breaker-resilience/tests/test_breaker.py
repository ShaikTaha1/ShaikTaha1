import unittest
from circuit_breaker.breaker import CircuitBreaker, CircuitBreakerOpen

class TestCircuitBreaker(unittest.TestCase):
    def test_open_half_open_and_recovery(self) -> None:
        cb = CircuitBreaker(failure_threshold=2, recovery_timeout_sec=5.0)
        def fail() -> None:
            raise RuntimeError("down")
        for _ in range(2):
            with self.assertRaises(RuntimeError):
                cb.call(fail, now=0.0)
        self.assertEqual(cb.state, "OPEN")
        with self.assertRaises(CircuitBreakerOpen):
            cb.call(lambda: "ok", now=1.0)
        self.assertEqual(cb.call(lambda: "ok", now=6.0), "ok")
        self.assertEqual(cb.state, "CLOSED")
