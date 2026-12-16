#!/usr/bin/env python3
"""Validate risk register columns, scoring math, and rating bands."""

import csv
import sys
from pathlib import Path


EXPECTED_COLUMNS = [
    "Risk ID",
    "Risk Scenario",
    "Asset/Process",
    "Threat or Cause",
    "Likelihood",
    "Impact",
    "Inherent Score",
    "Inherent Rating",
    "Existing Controls or Evidence",
    "Residual Likelihood",
    "Residual Impact",
    "Residual Score",
    "Residual Rating",
    "Treatment Plan",
    "Owner",
    "Target Date",
    "Framework Mapping",
    "Status",
]


def rating_for(score: int) -> str:
    if score <= 6:
        return "Low"
    if score <= 14:
        return "Medium"
    if score <= 20:
        return "High"
    return "Critical"


def validate(path: Path) -> list[str]:
    errors = []
    seen_ids = set()

    try:
        with path.open(newline="", encoding="utf-8") as register_file:
            reader = csv.DictReader(register_file, strict=True)
            if reader.fieldnames != EXPECTED_COLUMNS:
                return [
                    "CSV headers do not match the expected risk-register schema."
                ]

            for line_number, row in enumerate(reader, start=2):
                risk_id = row.get("Risk ID") or f"line {line_number}"
                if None in row or any(value is None for value in row.values()):
                    errors.append(
                        f"{risk_id}: row {line_number} has the wrong number of columns."
                    )
                    continue
                if not row["Risk ID"].strip():
                    errors.append(f"line {line_number}: Risk ID is required.")
                elif row["Risk ID"] in seen_ids:
                    errors.append(f"{risk_id}: duplicate Risk ID.")
                seen_ids.add(row["Risk ID"])

                for likelihood_column, impact_column, score_column, rating_column in (
                    ("Likelihood", "Impact", "Inherent Score", "Inherent Rating"),
                    (
                        "Residual Likelihood",
                        "Residual Impact",
                        "Residual Score",
                        "Residual Rating",
                    ),
                ):
                    try:
                        likelihood = int(row[likelihood_column])
                        impact = int(row[impact_column])
                        recorded_score = int(row[score_column])
                    except ValueError:
                        errors.append(
                            f"{risk_id}: {likelihood_column}, {impact_column}, "
                            f"and {score_column} must be integers."
                        )
                        continue

                    if not 1 <= likelihood <= 5 or not 1 <= impact <= 5:
                        errors.append(
                            f"{risk_id}: {likelihood_column} and {impact_column} "
                            "must each be between 1 and 5."
                        )
                        continue

                    expected_score = likelihood * impact
                    if recorded_score != expected_score:
                        errors.append(
                            f"{risk_id}: {score_column} is {recorded_score}; "
                            f"expected {expected_score}."
                        )

                    expected_rating = rating_for(expected_score)
                    if row[rating_column] != expected_rating:
                        errors.append(
                            f"{risk_id}: {rating_column} is '{row[rating_column]}'; "
                            f"score {expected_score} maps to '{expected_rating}'."
                        )
    except (OSError, UnicodeError, csv.Error) as error:
        errors.append(f"Could not read {path}: {error}")

    if not seen_ids:
        errors.append("Risk register contains no data rows.")
    return errors


def main() -> int:
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("risk-register.csv")
    )
    errors = validate(path)
    if errors:
        print("Risk register validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Risk register validation passed: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
