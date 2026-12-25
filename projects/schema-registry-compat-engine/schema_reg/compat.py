"""Evaluate BACKWARD, FORWARD, and FULL compatibility between schema versions."""

from __future__ import annotations

from typing import Any

_WIDENING_OK = {("int", "float"), ("int", "double"), ("float", "double")}


def _check_backward(old_fields: dict[str, dict[str, Any]], new_fields: dict[str, dict[str, Any]]) -> list[dict[str, str]]:
    """New schema (reader) must read data written with old schema (writer)."""
    issues: list[dict[str, str]] = []
    for name, nspec in new_fields.items():
        if name not in old_fields:
            if not nspec.get("nullable", False) and "default" not in nspec:
                issues.append({"field": name, "rule": "NEW_REQUIRED_NO_DEFAULT", "message": f"New required field '{name}' lacks a default value."})
            continue
        ospec = old_fields[name]
        ot, nt = ospec["type"], nspec["type"]
        if ot != nt and (ot, nt) not in _WIDENING_OK:
            issues.append({"field": name, "rule": "INCOMPATIBLE_TYPE", "message": f"Type change {ot} -> {nt} is not backward-compatible."})
        if ospec.get("nullable", False) and not nspec.get("nullable", False) and "default" not in nspec:
            issues.append({"field": name, "rule": "NULLABILITY_TIGHTENED", "message": f"Field '{name}' became non-nullable without a default."})
    return issues


def _check_forward(old_fields: dict[str, dict[str, Any]], new_fields: dict[str, dict[str, Any]]) -> list[dict[str, str]]:
    """Old schema (reader) must read data written with new schema (writer)."""
    issues: list[dict[str, str]] = []
    for name, ospec in old_fields.items():
        if name not in new_fields:
            if not ospec.get("nullable", False) and "default" not in ospec:
                issues.append({"field": name, "rule": "REMOVED_REQUIRED_FIELD", "message": f"Removed required field '{name}' without default breaks old readers."})
            continue
        nspec = new_fields[name]
        ot, nt = ospec["type"], nspec["type"]
        if ot != nt and (nt, ot) not in _WIDENING_OK:
            issues.append({"field": name, "rule": "INCOMPATIBLE_TYPE_FORWARD", "message": f"Type change {ot} -> {nt} breaks old readers expecting {ot}."})
        if not ospec.get("nullable", False) and nspec.get("nullable", False):
            issues.append({"field": name, "rule": "NULLABILITY_WIDENED", "message": f"Field '{name}' became nullable, breaking old non-null readers."})
    return issues


def check_compatibility(old_schema: dict[str, Any], new_schema: dict[str, Any], mode: str = "BACKWARD") -> dict[str, Any]:
    mode = mode.upper()
    if mode not in {"NONE", "BACKWARD", "FORWARD", "FULL"}:
        raise ValueError(f"Unsupported compatibility mode: {mode}")
    old_fields = {f["name"]: f for f in old_schema["fields"]}
    new_fields = {f["name"]: f for f in new_schema["fields"]}
    issues: list[dict[str, str]] = []
    if mode in {"BACKWARD", "FULL"}:
        issues.extend(_check_backward(old_fields, new_fields))
    if mode in {"FORWARD", "FULL"}:
        issues.extend(_check_forward(old_fields, new_fields))
    return {"mode": mode, "compatible": len(issues) == 0, "issues": issues}
