"""DAG task runner with retries and safe atomic watermark advancement."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class TaskSpec:
    task_id: str
    depends_on: tuple[str, ...]
    fn: Callable[[], None]
    retries: int = 1


def run_dag(tasks: list[TaskSpec], current_watermark: str, target_watermark: str) -> dict[str, Any]:
    task_map = {t.task_id: t for t in tasks}
    state: dict[str, str] = {}
    attempts: dict[str, int] = {}
    pending = [t.task_id for t in tasks]

    while pending:
        progressed = False
        for tid in list(pending):
            spec = task_map[tid]
            if any(state.get(dep) == "FAILED" for dep in spec.depends_on):
                state[tid] = "UPSTREAM_FAILED"
                pending.remove(tid)
                progressed = True
                continue
            if not all(state.get(dep) == "SUCCESS" for dep in spec.depends_on):
                continue
            progressed = True
            pending.remove(tid)
            last_err = None
            for attempt in range(1, spec.retries + 2):
                attempts[tid] = attempt
                try:
                    spec.fn()
                    state[tid] = "SUCCESS"
                    last_err = None
                    break
                except Exception as exc:
                    last_err = exc
            if last_err is not None:
                state[tid] = "FAILED"
        if not progressed:
            raise ValueError("Cycle or missing dependency detected in DAG.")

    all_ok = all(v == "SUCCESS" for v in state.values())
    next_wm = target_watermark if (all_ok and target_watermark >= current_watermark) else current_watermark
    return {"status": "SUCCESS" if all_ok else "FAILED", "previous_watermark": current_watermark, "watermark": next_wm, "tasks": state, "attempts": attempts}
