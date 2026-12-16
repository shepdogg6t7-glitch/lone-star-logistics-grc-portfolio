#!/usr/bin/env python3
"""Validate the structure of the fictional TX-RAMP practice mapping."""

import csv
import re
import sys
from pathlib import Path


EXPECTED_COLUMNS = (
    "NIST SP 800-53 Control ID(s)",
    "TX-RAMP Family",
    "TX-RAMP Family Name",
    "Mapping Status",
    "Assessment Context",
    "Evidence / Evidence Needed",
    "Mapping Notes",
)
KNOWN_FAMILIES = {
    "RA": "Risk Assessment",
    "SI": "System and Information Integrity",
    "CM": "Configuration Management",
    "SA": "System and Services Acquisition",
    "SR": "Supply Chain Risk Management",
}
ALLOWED_STATUSES = {"Proposed", "Inferred-Pending-Workbook"}
NIST_CONTROL_ID = re.compile(r"^[A-Z]{2}-\d+(?:\(\d+\))*$")


def validate(path: Path) -> list[str]:
    errors = []
    row_count = 0
    try:
        with path.open(newline="", encoding="utf-8") as mapping_file:
            reader = csv.DictReader(mapping_file, strict=True)
            if reader.fieldnames != list(EXPECTED_COLUMNS):
                return [f"{path}: CSV headers do not match the expected schema."]

            for line_number, row in enumerate(reader, start=2):
                row_count += 1
                label = row.get(EXPECTED_COLUMNS[0]) or f"line {line_number}"
                if None in row or any(value is None for value in row.values()):
                    errors.append(
                        f"{path}: {label}: line {line_number} has the wrong number "
                        "of columns."
                    )
                    continue

                for column in EXPECTED_COLUMNS:
                    if not row[column].strip():
                        errors.append(
                            f"{path}: {label}: {column} must not be empty."
                        )

                control_ids = re.split(
                    r"\s*(?:/|;)\s*", row["NIST SP 800-53 Control ID(s)"].strip()
                )
                if not control_ids or any(
                    not NIST_CONTROL_ID.fullmatch(control_id)
                    for control_id in control_ids
                ):
                    errors.append(
                        f"{path}: {label}: invalid NIST control ID format "
                        f"'{row['NIST SP 800-53 Control ID(s)']}'."
                    )

                family = row["TX-RAMP Family"].strip()
                family_name = row["TX-RAMP Family Name"].strip()
                if family not in KNOWN_FAMILIES:
                    errors.append(f"{path}: {label}: unknown TX-RAMP family '{family}'.")
                elif KNOWN_FAMILIES[family] != family_name:
                    errors.append(
                        f"{path}: {label}: TX-RAMP family name '{family_name}' "
                        f"does not match '{family}'."
                    )

                status = row["Mapping Status"].strip()
                if status not in ALLOWED_STATUSES:
                    errors.append(
                        f"{path}: {label}: unknown mapping status '{status}'."
                    )
    except (OSError, UnicodeError, csv.Error) as error:
        errors.append(f"{path}: could not read CSV: {error}")

    if row_count == 0:
        errors.append(f"{path}: mapping contains no data rows.")
    return errors


def main() -> int:
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("control-mapping.csv")
    )
    errors = validate(path)
    if errors:
        print("TX-RAMP mapping validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"TX-RAMP mapping validation passed: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
