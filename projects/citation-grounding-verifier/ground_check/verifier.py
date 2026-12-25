from __future__ import annotations

import re

_NUM_RE = re.compile(r"\b\d+(?:\.\d+)?\b")


def verify_numeric_grounding(claim_text: str, evidence_text: str) -> dict[str, object]:
    claimed = sorted(set(_NUM_RE.findall(claim_text)))
    evidenced = set(_NUM_RE.findall(evidence_text))
    ungrounded = [n for n in claimed if n not in evidenced]
    return {
        "grounded": len(ungrounded) == 0,
        "claimed_numbers": claimed,
        "ungrounded_numbers": ungrounded,
    }
