from __future__ import annotations

import argparse
import json
import sys

from .detector import detect_anomalies


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="anomaly-monitor")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--series", required=True, help="Comma-separated numeric values (oldest..latest).")
    args = p.parse_args(argv)
    values = [float(x.strip()) for x in args.series.split(",") if x.strip()]
    res = detect_anomalies(values)
    print(json.dumps(res, indent=2))
    return 1 if res["severity"] == "CRITICAL" else 0


if __name__ == "__main__":
    sys.exit(main())
