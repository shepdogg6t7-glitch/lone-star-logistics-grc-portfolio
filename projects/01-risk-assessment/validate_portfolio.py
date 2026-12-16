#!/usr/bin/env python3
"""Validate risk, ISO 27001 gap, and supplier assessment artifacts."""

import csv
import re
import sys
from collections import Counter
from pathlib import Path


RATING_BANDS = (
    (1, 6, "Low"),
    (7, 14, "Medium"),
    (15, 20, "High"),
    (21, 25, "Critical"),
)
RISK_COLUMNS = (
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
)
GAP_COLUMNS = (
    "Control ID",
    "Control Name",
    "Status",
    "Existing Evidence",
    "Gap or Finding",
    "Recommended Action",
    "Owner",
    "Target Date",
    "Priority",
)
GAP_STATUSES = (
    "Implemented",
    "Partially implemented",
    "Not implemented",
    "Not applicable",
)
VALID_ANNEX_A_IDS = {
    f"A.{domain}.{number}"
    for domain, highest_number in ((5, 37), (6, 8), (7, 14), (8, 34))
    for number in range(1, highest_number + 1)
}
EXPECTED_SUPPLIER_DOMAINS = 7


def rating_for(score: int) -> str:
    for lower, upper, rating in RATING_BANDS:
        if lower <= score <= upper:
            return rating
    raise ValueError(f"Score outside supported range: {score}")


def read_csv(
    path: Path, expected_columns: tuple[str, ...]
) -> tuple[list[dict[str, str]], list[str]]:
    errors = []
    rows = []
    try:
        with path.open(newline="", encoding="utf-8") as data_file:
            reader = csv.DictReader(data_file, strict=True)
            if reader.fieldnames != list(expected_columns):
                return [], [f"{path}: CSV headers do not match the expected schema."]

            for line_number, row in enumerate(reader, start=2):
                label = row.get(expected_columns[0]) or f"line {line_number}"
                if None in row or any(value is None for value in row.values()):
                    errors.append(
                        f"{path}: {label}: row {line_number} has the wrong number "
                        "of columns."
                    )
                    continue
                empty_columns = [
                    column for column in expected_columns if not row[column].strip()
                ]
                if empty_columns:
                    errors.append(
                        f"{path}: {label}: row {line_number} has empty values in "
                        f"{', '.join(empty_columns)}."
                    )
                    continue
                rows.append(row)
    except (OSError, UnicodeError, csv.Error) as error:
        errors.append(f"{path}: could not read CSV: {error}")
    return rows, errors


def validate_risk_register(root: Path) -> list[str]:
    project = root / "projects/01-risk-assessment"
    register_path = project / "risk-register.csv"
    rows, errors = read_csv(register_path, RISK_COLUMNS)
    if not rows:
        errors.append(f"{register_path}: risk register contains no valid data rows.")

    seen_ids = set()
    for row in rows:
        risk_id = row["Risk ID"].strip()
        if risk_id in seen_ids:
            errors.append(f"{register_path}: duplicate Risk ID {risk_id}.")
        seen_ids.add(risk_id)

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
                    f"{register_path}: {risk_id}: {likelihood_column}, "
                    f"{impact_column}, and {score_column} must be integers."
                )
                continue

            if not 1 <= likelihood <= 5 or not 1 <= impact <= 5:
                errors.append(
                    f"{register_path}: {risk_id}: {likelihood_column} and "
                    f"{impact_column} must each be between 1 and 5."
                )
                continue

            expected_score = likelihood * impact
            if recorded_score != expected_score:
                errors.append(
                    f"{register_path}: {risk_id}: {score_column} is "
                    f"{recorded_score}; expected {expected_score}."
                )

            expected_rating = rating_for(expected_score)
            if row[rating_column] != expected_rating:
                errors.append(
                    f"{register_path}: {risk_id}: {rating_column} is "
                    f"'{row[rating_column]}'; score {expected_score} maps to "
                    f"'{expected_rating}'."
                )

    readme_path = project / "README.md"
    try:
        readme = readme_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        errors.append(f"{readme_path}: could not read rating methodology: {error}")
        return errors

    documented_bands = re.search(
        r"score of (\d+)-(\d+) is Low,\s*(\d+)-(\d+) Medium,\s*"
        r"(\d+)-(\d+) High,\s*and (\d+)-(\d+) Critical",
        readme,
    )
    expected_bands = tuple(
        number
        for lower, upper, _rating in RATING_BANDS
        for number in (lower, upper)
    )
    if (
        not documented_bands
        or tuple(map(int, documented_bands.groups())) != expected_bands
    ):
        errors.append(
            f"{readme_path}: documented risk-rating bands do not match "
            "the validator."
        )
    return errors


def validate_gap_assessment(root: Path) -> list[str]:
    project = root / "projects/02-iso27001-gap-assessment"
    assessment_path = project / "gap-assessment.csv"
    rows, errors = read_csv(assessment_path, GAP_COLUMNS)
    if not rows:
        errors.append(f"{assessment_path}: gap assessment contains no valid rows.")
        return errors

    seen_ids = set()
    for row in rows:
        control_id = row["Control ID"].strip()
        if control_id not in VALID_ANNEX_A_IDS:
            errors.append(
                f"{assessment_path}: invalid ISO/IEC 27001:2022 Annex A "
                f"control ID {control_id}."
            )
        if control_id in seen_ids:
            errors.append(f"{assessment_path}: duplicate control ID {control_id}.")
        seen_ids.add(control_id)
        if row["Status"] not in GAP_STATUSES:
            errors.append(
                f"{assessment_path}: {control_id}: unknown status '{row['Status']}'."
            )

    actual_counts = Counter(row["Status"] for row in rows)
    expected_counts = {status: actual_counts.get(status, 0) for status in GAP_STATUSES}
    statement_path = project / "statement-of-applicability.md"
    try:
        statement = statement_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        errors.append(f"{statement_path}: could not read status summary: {error}")
        return errors

    documented_counts = {}
    count_rows = re.findall(
        r"^\|\s*(Implemented|Partially implemented|Not implemented|Not applicable)"
        r"\s*\|\s*(\d+)\s*\|",
        statement,
        flags=re.MULTILINE,
    )
    for status, count in count_rows:
        if status in documented_counts:
            errors.append(f"{statement_path}: duplicate count for {status}.")
        documented_counts[status] = int(count)
    if documented_counts != expected_counts:
        errors.append(
            f"{statement_path}: status counts {documented_counts} do not match "
            f"the gap assessment {expected_counts}."
        )
    return errors


def validate_supplier_assessment(root: Path) -> list[str]:
    assessment_path = (
        root / "projects/03-third-party-risk/supplier-assessment.md"
    )
    errors = []
    try:
        assessment = assessment_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        return [f"{assessment_path}: could not read supplier assessment: {error}"]

    domain_table = re.search(
        r"^\| Domain \| Score \(1-5\) \| Finding \|$\n"
        r"^\|[-| :]+\|$\n(?P<rows>(?:^\|.*\|$\n?)+)",
        assessment,
        flags=re.MULTILINE,
    )
    scores = []
    if domain_table:
        for line in domain_table.group("rows").splitlines():
            match = re.fullmatch(r"\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|\s*[^|]+\s*\|", line)
            if match:
                domain, score_text = match.groups()
                score = int(score_text)
                if not 1 <= score <= 5:
                    errors.append(
                        f"{assessment_path}: {domain} score {score} is outside 1-5."
                    )
                scores.append(score)
    if not scores:
        errors.append(f"{assessment_path}: no scored supplier domains found.")
        return errors
    if len(scores) != EXPECTED_SUPPLIER_DOMAINS:
        errors.append(
            f"{assessment_path}: found {len(scores)} supplier domains; "
            f"expected {EXPECTED_SUPPLIER_DOMAINS}."
        )

    reported = re.search(
        r"\*\*Composite score:\*\*\s*(\d+)\s*/\s*(\d+)", assessment
    )
    if not reported:
        errors.append(f"{assessment_path}: composite score is missing.")
        return errors

    reported_score, reported_maximum = map(int, reported.groups())
    expected_score = sum(scores)
    expected_maximum = len(scores) * 5
    if (reported_score, reported_maximum) != (expected_score, expected_maximum):
        errors.append(
            f"{assessment_path}: composite score is "
            f"{reported_score}/{reported_maximum}; expected "
            f"{expected_score}/{expected_maximum}."
        )
    return errors


def validate_portfolio(root: Path) -> list[str]:
    return (
        validate_risk_register(root)
        + validate_gap_assessment(root)
        + validate_supplier_assessment(root)
    )


def main() -> int:
    root = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[2]
    )
    errors = validate_portfolio(root)
    if errors:
        print("Portfolio validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Portfolio validation passed: risk, ISO gap, and supplier artifacts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
