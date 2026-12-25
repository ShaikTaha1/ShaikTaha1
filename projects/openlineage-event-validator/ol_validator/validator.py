from __future__ import annotations
from typing import Any

_VALID_TYPES = frozenset({"START", "RUNNING", "COMPLETE", "FAIL", "ABORT"})

def validate_event(event: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    for req in ("eventType", "eventTime", "producer", "run", "job"):
        if req not in event or not event[req]:
            errors.append(f"Missing required field: {req}")
    et = event.get("eventType")
    if et and et not in _VALID_TYPES:
        errors.append(f"Invalid eventType: {et}")
    if isinstance(event.get("run"), dict) and not event["run"].get("runId"):
        errors.append("run.runId is required")
    if isinstance(event.get("job"), dict) and (not event["job"].get("namespace") or not event["job"].get("name")):
        errors.append("job.namespace and job.name are required")
    return {"valid": len(errors) == 0, "errors": errors}
