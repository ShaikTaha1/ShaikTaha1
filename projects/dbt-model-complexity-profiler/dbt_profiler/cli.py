from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .profiler import profile_models


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="dbt-profiler")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("profile")
    c.add_argument("--manifest", type=Path, required=True)
    args = p.parse_args(argv)
    res = profile_models(json.loads(args.manifest.read_text()))
    print(json.dumps(res, indent=2))
    return 1 if res["has_cycle"] else 0


if __name__ == "__main__":
    sys.exit(main())
