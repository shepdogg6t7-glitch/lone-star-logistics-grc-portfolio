#!/usr/bin/env python3
"""Validate the TX-RAMP control family crosswalk.

Checks that every family appears once, that per-family and total control
counts match Appendix A of TX-RAMP Program Manual 4.0, and that readiness
statuses use the allowed vocabulary. Standard library only.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Appendix A, TX-RAMP Program Manual 4.0: family -> (NIST ID, Level 1, Level 2)
BASELINE = {
    "Access Control": ("AC", 9, 33),
    "Audit and Accountability": ("AU", 10, 11),
    "Awareness and Training": ("AT", 4, 6),
    "Configuration Management": ("CM", 9, 21),
    "Contingency Planning": ("CP", 6, 11),
    "Identification and Authentication": ("IA", 10, 16),
    "Incident Response": ("IR", 7, 10),
    "Maintenance": ("MA", 4, 9),
    "Media Protection": ("MP", 4, 7),
    "Personnel Security": ("PS", 8, 8),
    "Physical and Environmental Protection": ("PE", 9, 17),
    "Planning": ("PL", 3, 5),
    "Risk Assessment": ("RA", 6, 8),
    "Security Assessment and Authorization": ("CA", 8, 9),
    "System and Communications Protection": ("SC", 8, 23),
    "System and Information Integrity": ("SI", 6, 13),
    "System and Services Acquisition": ("SA", 6, 16),
}
TOTAL_L1, TOTAL_L2 = 117, 223
STATUSES = {"Gap", "Partial", "Not assessed"}
COLUMNS = [
    "TX-RAMP Family", "NIST 800-53 Family", "Level 1 Controls", "Level 2 Controls",
    "Portfolio Evidence", "Indicative ISO 27001 Annex A", "Readiness Status", "Gap Summary",
]


def validate_crosswalk(path: Path):
    errors = []
    if not path.exists():
        return [(str(path), 0, "file not found")]
    with path.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            return [(path.name, 1, f"missing columns: {', '.join(missing)}")]
        rows = list(enumerate(reader, start=2))

    seen, sum_l1, sum_l2 = set(), 0, 0
    for line, row in rows:
        fam = row["TX-RAMP Family"].strip()
        if fam not in BASELINE:
            errors.append((path.name, line, f"{fam!r} is not a TX-RAMP control family in Appendix A"))
            continue
        if fam in seen:
            errors.append((path.name, line, f"{fam}: duplicate family"))
        seen.add(fam)
        nist, l1, l2 = BASELINE[fam]
        if row["NIST 800-53 Family"].strip() != nist:
            errors.append((path.name, line, f"{fam}: NIST family should be {nist}"))
        try:
            got1, got2 = int(row["Level 1 Controls"]), int(row["Level 2 Controls"])
        except ValueError:
            errors.append((path.name, line, f"{fam}: control counts must be whole numbers"))
            continue
        if got1 != l1:
            errors.append((path.name, line, f"{fam}: Level 1 count is {got1} but Appendix A says {l1}"))
        if got2 != l2:
            errors.append((path.name, line, f"{fam}: Level 2 count is {got2} but Appendix A says {l2}"))
        sum_l1 += got1
        sum_l2 += got2
        if row["Readiness Status"].strip() not in STATUSES:
            errors.append((path.name, line, f"{fam}: Readiness Status {row['Readiness Status']!r} not in {sorted(STATUSES)}"))
        for col in ("Portfolio Evidence", "Gap Summary"):
            if not row[col].strip():
                errors.append((path.name, line, f"{fam}: {col} is empty"))

    for fam in sorted(set(BASELINE) - seen):
        errors.append((path.name, 1, f"{fam}: family missing from crosswalk"))
    if (sum_l1, sum_l2) != (TOTAL_L1, TOTAL_L2) and not errors:
        errors.append((path.name, 1, f"totals are {sum_l1}/{sum_l2} but Appendix A says {TOTAL_L1}/{TOTAL_L2}"))
    return errors


def validate_readme_totals(path: Path):
    if not path.exists():
        return [(path.name, 0, "file not found")]
    text = path.read_text(encoding="utf-8")
    errors = []
    for n in (TOTAL_L1, TOTAL_L2):
        if not re.search(rf"\b{n}\b", text):
            errors.append((path.name, 1, f"README does not state the baseline total {n}"))
    return errors


def main() -> int:
    errors = validate_crosswalk(HERE / "control-family-crosswalk.csv")
    errors += validate_readme_totals(HERE / "README.md")
    for file, line, msg in errors:
        print(f"::error file=projects/04-tx-ramp-mapping/{file},line={max(line, 1)}::{msg}")
    if errors:
        print(f"FAILED: {len(errors)} problem(s) found.")
        return 1
    print("TX-RAMP crosswalk validation passed: 17 families, 117 Level 1 and 223 Level 2 controls.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
