# Schema Registry Compatibility Engine

Confluent-style schema compatibility evaluator (`BACKWARD`, `FORWARD`, `FULL`, `NONE`) verifying versioned JSON schemas for breaking vs. safe evolution, type widening (`int` → `float`), nullability changes, and required-field default rules.

## Quick Start

```bash
python3 -m schema_reg.cli check --old sample_data/v1.json --new sample_data/v2_breaking.json --mode FULL
python3 -m unittest discover -s tests -v
```
