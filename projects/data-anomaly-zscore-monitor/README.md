# Data Anomaly & Observability Monitor

Time-series data observability detector running **Modified Z-score (MAD — robust to extreme spikes)** and **IQR fence** checks across row counts, freshness lag, null rates, and revenue metrics, emitting structured `INFO` / `WARN` / `CRITICAL` alerts.

## Quick Start

```bash
python3 -m anomaly_monitor.cli check --series 1000,1020,995,1010,1005,420
python3 -m unittest discover -s tests -v
```
