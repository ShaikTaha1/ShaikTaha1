from __future__ import annotations

import argparse
import json
import sys

from .estimator import compare_plans


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="query-cost")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("compare")
    c.add_argument("--left-rows", type=int, default=500000)
    c.add_argument("--right-rows", type=int, default=50000)
    c.add_argument("--selectivity", type=float, default=0.05)
    c.add_argument("--partitions", type=int, default=30)
    args = p.parse_args(argv)
    print(json.dumps(compare_plans(args.left_rows, args.right_rows, args.selectivity, args.partitions), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
