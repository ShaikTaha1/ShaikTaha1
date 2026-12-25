from __future__ import annotations

import argparse
import json
import sys

from .scanner import scan_and_mask


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="pii-gate")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan")
    s.add_argument("--text", required=True)
    s.add_argument("--mode", choices=["redact", "hash", "partial_mask"], default="redact")
    args = p.parse_args(argv)
    print(json.dumps(scan_and_mask(args.text, args.mode), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
