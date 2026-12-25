from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .compat import check_compatibility


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="schema-reg")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--old", type=Path, required=True)
    c.add_argument("--new", type=Path, required=True)
    c.add_argument("--mode", choices=["NONE", "BACKWARD", "FORWARD", "FULL"], default="BACKWARD")
    args = p.parse_args(argv)
    res = check_compatibility(json.loads(args.old.read_text()), json.loads(args.new.read_text()), args.mode)
    print(json.dumps(res, indent=2))
    return 0 if res["compatible"] else 1


if __name__ == "__main__":
    sys.exit(main())
