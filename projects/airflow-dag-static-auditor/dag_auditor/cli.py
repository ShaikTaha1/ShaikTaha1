"""CLI for Airflow DAG static auditing."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .rules import audit_directory


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="dag-audit", description="Audit Apache Airflow DAG Python files via AST.")
    sub = parser.add_subparsers(dest="command", required=True)
    cmd = sub.add_parser("audit", help="Scan a DAGs folder and output JSON findings.")
    cmd.add_argument("--dags-dir", type=Path, required=True)
    cmd.add_argument("--allow-findings", action="store_true", help="Exit 0 even when findings are reported.")
    args = parser.parse_args(argv)

    result = audit_directory(args.dags_dir)
    print(json.dumps(result, indent=2))
    if result["status"] == "FAIL" and not args.allow_findings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
