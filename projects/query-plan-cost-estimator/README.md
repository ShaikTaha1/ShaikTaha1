# Query Plan Cost Estimator

Rule-based relational query-plan estimator comparing **naive full-table scans / nested loops** against **partition-pruned scans, predicate pushdown, and hash joins**, emitting estimated I/O cost units and speedup factor.

## Quick Start

```bash
python3 -m query_cost.cli compare --left-rows 500000 --right-rows 50000 --selectivity 0.05
python3 -m unittest discover -s tests -v
```
