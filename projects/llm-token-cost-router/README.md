# LLM Token & Cost Router

FinOps model-routing engine classifying prompts into `small`, `medium`, or `frontier` tiers, estimating input/output token cost, enforcing per-request budgets, and reporting **savings vs. frontier-only baseline**.

## Quick Start

```bash
python3 -m cost_router.cli route --prompt "Classify sentiment: Great product!" --output-tokens 40
python3 -m unittest discover -s tests -v
```
