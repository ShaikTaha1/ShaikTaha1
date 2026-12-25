# Circuit Breaker Resilience Guard

State-machine circuit breaker (`CLOSED` -> `OPEN` -> `HALF_OPEN`) protecting upstream warehouse/LLM API calls from cascading failures.

## Quick Start

```bash
python3 -m unittest discover -s tests -v
```

- **ADR:** [`docs/ADR-001.md`](docs/ADR-001.md) · [`SECURITY.md`](SECURITY.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md)
