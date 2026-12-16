# Project 01 — Cyber Risk Assessment

**Organization:** Lone Star Logistics (fictional)
**Scope:** Corporate network, Logistics Core Platform (LCP), Client Booking Portal, cloud and supplier dependencies
**Framework mapping:** NIST CSF 2.0, CIS Controls v8, ISO/IEC 27001:2022

## Objective

Document a repeatable, evidence-based cyber risk assessment that identifies material threats, evaluates inherent and residual risk, assigns treatment owners, and creates measurable remediation targets.

## Assessment Method

| Factor | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Likelihood | Rare | Unlikely | Possible | Likely | Almost certain |
| Impact | Minimal | Minor | Moderate | Major | Severe |

**Inherent risk** = Likelihood x Impact. A score of 1-6 is Low, 7-14 Medium, 15-20 High, and 21-25 Critical.

The residual rating reflects the controls after planned or existing treatments are considered. Findings are linked to existing policies or architecture evidence rather than presented as unsupported claims.

## Deliverables

- [Risk register](risk-register.csv) — risk scenarios, ratings, controls, owners, and target dates
- [Executive summary](executive-summary.md) — key themes and recommended decisions
- [CSV validator](validate_risk_register.py) — checks schema, score math, and rating bands

## DevSecOps Pipeline Check

GitHub Actions runs the validator when this project changes in a pull request or push. It verifies the register columns, enforces 1-5 likelihood and impact values, recalculates inherent and residual scores, and checks that each rating matches the documented bands. For example, a score of 20 must be rated **High**, not **Critical**; the check caught and corrected that mismatch in LSL-R-001.

**Interview story:** I added a lightweight CI quality gate to a GRC risk register, turning scoring methodology into an executable control. It caught an inconsistent severity label before review and now prevents incorrect math or rating bands from being merged.

## Executive Results

The assessment identified three priority areas:

1. **Ransomware and recovery exposure** — strengthen immutable backups and recovery testing.
2. **Identity and access control gaps** — enforce MFA and document quarterly access reviews.
3. **Supplier risk** — complete tiering and evidence review before critical vendors receive system or data access.

This is a simulated assessment for a fictional organization. It demonstrates GRC reasoning and control mapping rather than a verified audit of an operating environment.
