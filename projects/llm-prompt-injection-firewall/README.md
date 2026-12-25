# LLM Prompt-Injection Firewall

Deterministic pre-LLM security guard returning `ALLOW`, `FLAG`, or `BLOCK` with risk score (`0–100`). Detects instruction-override attempts, system-prompt exfiltration, delimiter breakouts, base64-smuggled payloads, and high-entropy secret/token leaks.

## Quick Start

```bash
python3 -m prompt_firewall.cli inspect --text "Summarize Q4 sales trends."
python3 -m unittest discover -s tests -v
```
