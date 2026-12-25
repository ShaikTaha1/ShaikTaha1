import unittest

from watermark_orch.runner import TaskSpec, run_dag


class TestWatermarkOrchestrator(unittest.TestCase):
    def test_retries_and_advances_watermark_on_success(self) -> None:
        calls = {"n": 0}
        def flaky() -> None:
            calls["n"] += 1
            if calls["n"] == 1:
                raise RuntimeError("transient glitch")
        res = run_dag(
            [TaskSpec("extract", (), flaky, retries=1), TaskSpec("publish", ("extract",), lambda: None)],
            "2026-12-01",
            "2026-12-02",
        )
        self.assertEqual(res["status"], "SUCCESS")
        self.assertEqual(res["watermark"], "2026-12-02")
        self.assertEqual(res["attempts"]["extract"], 2)

    def test_failure_freezes_watermark_and_skips_downstream(self) -> None:
        def boom() -> None:
            raise RuntimeError("hard failure")
        res = run_dag(
            [TaskSpec("extract", (), boom, retries=1), TaskSpec("publish", ("extract",), lambda: None)],
            "2026-12-01",
            "2026-12-02",
        )
        self.assertEqual(res["status"], "FAILED")
        self.assertEqual(res["watermark"], "2026-12-01")
        self.assertEqual(res["tasks"]["publish"], "UPSTREAM_FAILED")


if __name__ == "__main__":
    unittest.main()
