from __future__ import annotations

import argparse
import json
import sys

from .firewall import inspect_prompt


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="prompt-firewall")
    sub = p.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("inspect")
    i.add_argument("--text", required=True)
    args = p.parse_args(argv)
    res = inspect_prompt(args.text)
    print(json.dumps(res, indent=2))
    return 1 if res["action"] == "BLOCK" else 0


if __name__ == "__main__":
    sys.exit(main())
