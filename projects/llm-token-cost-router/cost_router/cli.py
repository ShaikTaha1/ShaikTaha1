from __future__ import annotations

import argparse
import json
import sys

from .router import route_request


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="cost-router")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("route")
    r.add_argument("--prompt", required=True)
    r.add_argument("--output-tokens", type=int, default=200)
    r.add_argument("--max-cost", type=float, default=None)
    args = p.parse_args(argv)
    print(json.dumps(route_request(args.prompt, args.output_tokens, args.max_cost), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
