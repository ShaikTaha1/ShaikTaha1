"""AST-based static rule checker for Airflow DAG Python files (never imports or executes DAG code)."""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Any

_TOP_LEVEL_IO_NAMES = frozenset({"requests", "urllib", "psycopg2", "boto3", "snowflake", "pyodbc"})
_SECRET_VAR_HINTS = ("api_key", "password", "secret", "token")


def _call_name(node: ast.Call) -> str:
    if isinstance(node.func, ast.Name):
        return node.func.id
    if isinstance(node.func, ast.Attribute):
        return node.func.attr
    return ""


def _kwarg_map(node: ast.Call) -> dict[str, ast.AST]:
    return {kw.arg: kw.value for kw in node.keywords if kw.arg is not None}


def audit_dag_file(path: Path) -> list[dict[str, Any]]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    findings: list[dict[str, Any]] = []
    seen_task_ids: dict[str, int] = {}

    def add(rule: str, severity: str, line: int, message: str) -> None:
        findings.append({"file": path.name, "line": line, "rule": rule, "severity": severity, "message": message})

    # 1. Top-level network/DB calls slow down or break Airflow scheduler parsing
    for stmt in tree.body:
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
            func = stmt.value.func
            if isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name) and func.value.id in _TOP_LEVEL_IO_NAMES:
                add("TOP_LEVEL_IO", "HIGH", stmt.lineno, f"Top-level call on '{func.value.id}' runs on every scheduler parse cycle.")

    for node in ast.walk(tree):
        # 2. Hardcoded secret-like assignments
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            val = node.value.value.strip()
            for tgt in node.targets:
                if isinstance(tgt, ast.Name) and any(h in tgt.id.lower() for h in _SECRET_VAR_HINTS) and val:
                    add("HARDCODED_SECRET", "CRITICAL", node.lineno, f"Variable '{tgt.id}' appears to contain a hardcoded secret literal.")

        if not isinstance(node, ast.Call):
            continue

        name = _call_name(node)
        kwargs = _kwarg_map(node)

        # 3. DAG configuration checks
        if name in {"DAG", "dag"}:
            if "catchup" in kwargs and isinstance(kwargs["catchup"], ast.Constant) and kwargs["catchup"].value is True:
                add("CATCHUP_ENABLED", "MEDIUM", node.lineno, "catchup=True can trigger unintended historical backfills on deploy.")
            if "tags" not in kwargs:
                add("MISSING_TAGS", "LOW", node.lineno, "DAG is missing tags=[...] for catalog filtering and ownership.")
            if "start_date" in kwargs and isinstance(kwargs["start_date"], ast.Call) and _call_name(kwargs["start_date"]) in {"now", "today"}:
                add("DYNAMIC_START_DATE", "HIGH", node.lineno, "Dynamic start_date (now()/today()) breaks Airflow scheduling semantics.")
            if "default_args" in kwargs and isinstance(kwargs["default_args"], ast.Dict):
                keys = {k.value for k in kwargs["default_args"].keys if isinstance(k, ast.Constant) and isinstance(k.value, str)}
                if "retries" not in keys:
                    add("MISSING_RETRIES", "MEDIUM", node.lineno, "default_args omits 'retries'; transient failures will not auto-retry.")
                if "owner" not in keys:
                    add("MISSING_OWNER", "LOW", node.lineno, "default_args omits 'owner'.")
            elif "default_args" not in kwargs:
                add("MISSING_DEFAULT_ARGS", "MEDIUM", node.lineno, "DAG does not specify default_args (owner/retries/timeouts).")

        # 4. Duplicate task_id check
        if "task_id" in kwargs and isinstance(kwargs["task_id"], ast.Constant) and isinstance(kwargs["task_id"].value, str):
            tid = kwargs["task_id"].value
            if tid in seen_task_ids:
                add("DUPLICATE_TASK_ID", "HIGH", node.lineno, f"Duplicate task_id '{tid}' (first seen on line {seen_task_ids[tid]}).")
            else:
                seen_task_ids[tid] = node.lineno

    findings.sort(key=lambda f: (f["line"], f["rule"]))
    return findings


def audit_directory(dags_dir: Path) -> dict[str, Any]:
    all_findings: list[dict[str, Any]] = []
    files = sorted(dags_dir.rglob("*.py"))
    for path in files:
        all_findings.extend(audit_dag_file(path))
    return {
        "files_scanned": len(files),
        "finding_count": len(all_findings),
        "status": "PASS" if not all_findings else "FAIL",
        "findings": all_findings,
    }
