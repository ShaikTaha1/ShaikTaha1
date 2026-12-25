# Bloom Filter Dedup Engine

Compact bit-packed Bloom filter using Kirsch-Mitzenmacher double hashing (`SHA-256` + `BLAKE2b`) for streaming duplicate screening.

## Quick Start

```bash
python3 -m unittest discover -s tests -v
```

- **ADR:** [`docs/ADR-001.md`](docs/ADR-001.md) · [`SECURITY.md`](SECURITY.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md)
