# Parquet Partition Compaction Planner

First-fit decreasing bin-packing planner identifying small Parquet/Delta files for rewrite compaction to target chunk size.

## Quick Start

```bash
python3 -m unittest discover -s tests -v
```

- **ADR:** [`docs/ADR-001.md`](docs/ADR-001.md) · [`SECURITY.md`](SECURITY.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md)
