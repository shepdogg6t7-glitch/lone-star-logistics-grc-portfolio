#!/usr/bin/env python3
"""Check that a supplier assessment's decision follows scoring-thresholds.md.

Reads the seven domain scores and the recorded decision from
supplier-assessment.md, applies the decision rules, and fails if they disagree.
Standard library only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOMAIN_COUNT = 7


def composite_band(total: int) -> str:
    if total >= 30:
        return "Low"
    if total >= 24:
        return "Moderate"
    if total >= 17:
        return "High"
    return "Critical"


def expected_decision(scores: list) -> str:
    total, band = sum(scores), composite_band(sum(scores))
    if min(scores) == 1 or band == "Critical":
        return "Do not approve"
    if min(scores) <= 2 or band == "High":
        return "Conditional approval"
    if band == "Moderate":
        return "Approve with monitoring"
    return "Approve"


def validate_decision(path: Path):
    f = path.name
    if not path.exists():
        return [(f, 0, "file not found")]
    text = path.read_text(encoding="utf-8")
    scores = [int(m.group(1)) for m in re.finditer(r"^\|\s*[A-Za-z][A-Za-z ]*?\s*\|\s*([1-5])\s*\|", text, re.MULTILINE)]
    if len(scores) != DOMAIN_COUNT:
        return [(f, 1, f"expected {DOMAIN_COUNT} domain scores but found {len(scores)}")]
    m = re.search(r"\*\*Decision:\*\*\s*([^\n.]+)", text)
    if not m:
        return [(f, 1, "no '**Decision:**' line found")]
    recorded, expected = m.group(1).strip(), expected_decision(scores)
    if recorded.lower() != expected.lower():
        return [(f, 1, f"recorded decision is '{recorded}' but scores {scores} (composite {sum(scores)}, "
                       f"{composite_band(sum(scores))} risk, lowest domain {min(scores)}) give '{expected}'")]
    return []


def main() -> int:
    errors = validate_decision(HERE / "supplier-assessment.md")
    for file, line, msg in errors:
        print(f"::error file=projects/03-third-party-risk/{file},line={max(line, 1)}::{msg}")
    if errors:
        print(f"FAILED: {len(errors)} problem(s) found.")
        return 1
    print("Supplier decision matches the scoring thresholds.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
