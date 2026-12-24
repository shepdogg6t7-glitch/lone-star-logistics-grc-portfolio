#!/usr/bin/env python3
"""Stdlib-only CI validator for the purview-dlp-privacy design lab module."""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
XML_PATH = ROOT / "custom-3pl-sits.xml"
JSON_PATH = ROOT / "configs" / "sensitivity-labels.json"
YAML_PATH = ROOT / "configs" / "dlp-policy-rules.yaml"
PS1_PATH = ROOT / "New-3PLDLPPolicies.ps1"

MCE_NS = {"mce": "http://microsoft.com"}
EXPECTED_SITS = {
    "3PL-Driver-CDL-Profile",
    "3PL-Customs-Manifest-Sensitive",
}
EXPECTED_LABELS = [
    "Public",
    "Internal",
    "Confidential-PII",
    "Restricted-Regulated",
]


def validate_xml(errors: list[str]) -> set[str]:
    if not XML_PATH.is_file():
        errors.append(f"Missing SIT XML file: {XML_PATH}")
        return set()

    try:
        tree = ET.parse(XML_PATH)
    except ET.ParseError as exc:
        errors.append(f"XML parse error in {XML_PATH.name}: {exc}")
        return set()

    root = tree.getroot()
    if root.tag != "{http://microsoft.com}RulePackage":
        errors.append(f"{XML_PATH.name} must use root namespace http://microsoft.com")

    regex_els = root.findall(".//mce:Regex", MCE_NS)
    if not regex_els:
        errors.append(f"No <Regex> definitions found in {XML_PATH.name}")

    for regex_el in regex_els:
        pattern = (regex_el.text or "").strip()
        try:
            re.compile(pattern)
        except re.error as exc:
            errors.append(f"Invalid regex '{regex_el.attrib.get('id')}' in {XML_PATH.name}: {exc}")

    found_sits: set[str] = set()
    for name_el in root.findall(".//mce:LocalizedStrings/mce:Resource/mce:Name", MCE_NS):
        if name_el.text:
            found_sits.add(name_el.text.strip())

    for sit in sorted(EXPECTED_SITS):
        if sit not in found_sits:
            errors.append(f"Expected custom SIT '{sit}' not defined in {XML_PATH.name}")

    return found_sits


def validate_json(errors: list[str], defined_sits: set[str]) -> None:
    if not JSON_PATH.is_file():
        errors.append(f"Missing label schema JSON: {JSON_PATH}")
        return

    try:
        data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"JSON parse error in {JSON_PATH.name}: {exc}")
        return

    if data.get("deploymentStatus") != "not-deployed":
        errors.append(f"{JSON_PATH.name} must keep deploymentStatus='not-deployed'")

    labels = data.get("labels", [])
    actual_names = [lbl.get("name") for lbl in labels]
    if actual_names != EXPECTED_LABELS:
        errors.append(f"{JSON_PATH.name} label order mismatch: got {actual_names}, expected {EXPECTED_LABELS}")

    referenced_sits: set[str] = set()
    for lbl in labels:
        sits = lbl.get("autoLabeling", {}).get("sensitiveInformationTypes", [])
        referenced_sits.update(sits)

    for sit in sorted(defined_sits):
        if sit not in referenced_sits:
            errors.append(f"Custom SIT '{sit}' from XML is not referenced in {JSON_PATH.name}")


def validate_yaml_and_ps1(errors: list[str]) -> None:
    if not YAML_PATH.is_file():
        errors.append(f"Missing DLP YAML file: {YAML_PATH}")
    else:
        yaml_text = YAML_PATH.read_text(encoding="utf-8")
        if "design-only-not-deployed" not in yaml_text:
            errors.append(f"{YAML_PATH.name} missing 'design-only-not-deployed' status boundary")
        if "3PL-Driver-CDL-Profile" not in yaml_text:
            errors.append(f"{YAML_PATH.name} missing custom SIT '3PL-Driver-CDL-Profile'")

    if not PS1_PATH.is_file():
        errors.append(f"Missing PowerShell deployment script: {PS1_PATH}")
    else:
        ps1_text = PS1_PATH.read_text(encoding="utf-8")
        if "TestWithNotifications" not in ps1_text:
            errors.append(f"{PS1_PATH.name} must default to 'TestWithNotifications' simulation mode")
        if "3PL-Driver-CDL-Profile" not in ps1_text:
            errors.append(f"{PS1_PATH.name} missing custom SIT '3PL-Driver-CDL-Profile'")


def main() -> int:
    errors: list[str] = []
    defined_sits = validate_xml(errors)
    validate_json(errors, defined_sits)
    validate_yaml_and_ps1(errors)

    if errors:
        print("Purview DLP module validation FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("Purview DLP module validation passed (XML, JSON, YAML, and PowerShell aligned).")
    return 0


if __name__ == "__main__":
    sys.exit(main())