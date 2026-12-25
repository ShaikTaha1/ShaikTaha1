from __future__ import annotations

import argparse
import json
import sys

from .runner import TaskSpec, run_dag


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="watermark-orch")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--watermark", default="2026-12-01")
    r.add_argument("--target", default="2026-12-02")
    args = p.parse_args(argv)
    tasks = [
        TaskSpec("extract", (), lambda: None),
        TaskSpec("transform", ("extract",), lambda: None),
        TaskSpec("dq_gate", ("transform",), lambda: None),
    ]
    print(json.dumps(run_dag(tasks, args.watermark, args.target), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
