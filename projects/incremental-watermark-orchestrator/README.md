# Incremental Watermark Orchestrator

Lightweight DAG & watermark state machine with topological execution, **bounded retries**, and **strict watermark monotonicity** (never advances high-watermark past a failed task/partition!).

## Quick Start

```bash
python3 -m watermark_orch.cli run --watermark 2026-12-01
python3 -m unittest discover -s tests -v
```
