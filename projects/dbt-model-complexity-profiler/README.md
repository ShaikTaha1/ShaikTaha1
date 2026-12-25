# dbt Model Complexity Profiler

Static DAG & complexity profiler for dbt-style projects (`ref()`, `source()`). Detects **dependency cycles**, computes **longest critical path**, **fan-in / fan-out bottlenecks**, **join & CTE depth**, and flags refactoring candidates.

## Quick Start

```bash
python3 -m dbt_profiler.cli profile --manifest sample_data/models.json
python3 -m unittest discover -s tests -v
```
