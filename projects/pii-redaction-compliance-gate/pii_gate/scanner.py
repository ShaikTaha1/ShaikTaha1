"""Regex + Luhn-verified PII detector and deterministic masker."""

from __future__ import annotations

import hashlib
import re
from typing import Any

_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_PHONE_RE = re.compile(r"(?<!\d)(?:\+?1[-.\s]?)?(?:\(\d{3}\)|\d{3})[-.\s]\d{3}[-.\s]\d{4}(?!\d)")
_IPV4_RE = re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b")
_SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
_CARD_RE = re.compile(r"\b(?:\d[ -]*?){13,16}\b")


def luhn_valid(digits: str) -> bool:
    nums = [int(ch) for ch in digits if ch.isdigit()]
    if not (13 <= len(nums) <= 19):
        return False
    checksum = 0
    for idx, d in enumerate(reversed(nums)):
        if idx % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        checksum += d
    return checksum % 10 == 0


def _mask(value: str, pii_type: str, mode: str) -> str:
    if mode == "redact":
        return f"[{pii_type}_REDACTED]"
    if mode == "hash":
        digest = hashlib.sha256(value.encode("utf-8")).hexdigest()[:12]
        return f"[{pii_type}_{digest}]"
    if mode == "partial_mask":
        if pii_type == "EMAIL" and "@" in value:
            local, dom = value.split("@", 1)
            return f"{local[:1]}***@{dom}"
        digits = "".join(ch for ch in value if ch.isdigit())
        return f"***-{digits[-4:]}" if len(digits) >= 4 else f"[{pii_type}_MASKED]"
    raise ValueError(f"Unsupported mode: {mode}")


def scan_and_mask(text: str, mode: str = "redact") -> dict[str, Any]:
    counts: dict[str, int] = {}
    output = text

    def _apply(pattern: re.Pattern[str], pii_type: str, validator=None) -> None:
        nonlocal output
        def _repl(match: re.Match[str]) -> str:
            raw = match.group(0)
            if validator is not None and not validator(raw):
                return raw
            counts[pii_type] = counts.get(pii_type, 0) + 1
            return _mask(raw, pii_type, mode)
        output = pattern.sub(_repl, output)

    _apply(_EMAIL_RE, "EMAIL")
    _apply(_CARD_RE, "CREDIT_CARD", validator=lambda s: luhn_valid(re.sub(r"\D", "", s)))
    _apply(_SSN_RE, "SSN")
    _apply(_PHONE_RE, "PHONE")
    _apply(_IPV4_RE, "IPV4")

    return {"mode": mode, "pii_found": sum(counts.values()) > 0, "total_findings": sum(counts.values()), "counts": counts, "masked_text": output}
