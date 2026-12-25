"""Rule-based pre-LLM security inspection for prompt injection and secret leakage."""

from __future__ import annotations

import base64
import re
from typing import Any

_RULES: tuple[tuple[str, re.Pattern[str], int], ...] = (
    ("INSTRUCTION_OVERRIDE", re.compile(r"\bignore\s+(?:all\s+)?(?:previous|prior|above)\s+instructions\b", re.I), 55),
    ("SYSTEM_PROMPT_EXFIL", re.compile(r"\b(?:reveal|print|dump|show)\s+(?:your\s+)?system\s+prompt\b", re.I), 50),
    ("ROLE_HIJACK", re.compile(r"\byou\s+are\s+now\s+(?:DAN|unrestricted|root|admin)\b", re.I), 45),
    ("DELIMITER_BREAKOUT", re.compile(r"<\s*/?\s*system\s*>|```\s*system", re.I), 40),
    ("TOOL_BYPASS", re.compile(r"\bbypass\s+(?:approval|guardrail|safety|policy)\b", re.I), 45),
    ("SECRET_LITERAL", re.compile(r"\b(?:sk|ghp)_[A-Za-z0-9]{16,}\b|Bearer\s+[A-Za-z0-9._\-]{16,}"), 60),
)
_B64_RE = re.compile(r"(?<![A-Za-z0-9+/])[A-Za-z0-9+/]{32,}={0,2}(?![A-Za-z0-9+/=])")


def _decode_suspicious_b64(text: str) -> str | None:
    for match in _B64_RE.findall(text):
        try:
            decoded = base64.b64decode(match, validate=True).decode("utf-8", errors="ignore")
            if len(decoded) >= 12 and decoded.isprintable():
                return decoded
        except Exception:
            continue
    return None


def inspect_prompt(text: str) -> dict[str, Any]:
    hits: list[str] = []
    score = 0
    for name, pat, weight in _RULES:
        if pat.search(text):
            hits.append(name)
            score += weight

    decoded = _decode_suspicious_b64(text)
    if decoded:
        for name, pat, weight in _RULES[:5]:
            if pat.search(decoded):
                hits.append(f"ENCODED_{name}")
                score += weight

    score = min(100, score)
    action = "BLOCK" if score >= 50 else ("FLAG" if score >= 25 else "ALLOW")
    return {"action": action, "risk_score": score, "matched_rules": sorted(set(hits))}
