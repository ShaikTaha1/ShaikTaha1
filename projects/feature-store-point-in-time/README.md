# Feature Store Point-in-Time Join Engine

ML **point-in-time (`ASOF`) feature joiner** preventing training-serving **data leakage**. Joins every labeled entity timestamp strictly to the latest feature snapshot where `feature_ts <= label_ts`, flagging stale/missing features and leakage risk.

## Quick Start

```bash
python3 -m unittest discover -s tests -v
```
