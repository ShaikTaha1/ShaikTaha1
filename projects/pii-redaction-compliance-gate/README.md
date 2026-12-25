# PII Redaction & Compliance Gate

PHIPA/HIPAA/GDPR-oriented PII scanner and masker supporting **emails, phone numbers, IPv4 addresses, SSN/SIN patterns, and credit cards validated via real Luhn checksum**. Supports `redact`, `hash`, and `partial_mask` strategies plus compliance audit JSON reports.

## Quick Start

```bash
python3 -m pii_gate.cli scan --text "Contact alice@example.com or 416-555-0199" --mode partial_mask
python3 -m unittest discover -s tests -v
```
