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
- [Portfolio validator](validate_portfolio.py) — checks risk scoring, gap-assessment controls and counts, supplier scoring, and documented rating bands
- [Unit tests](test_validate_portfolio.py) — 13 regression tests run in CI

## DevSecOps Pipeline Check

GitHub Actions runs the portfolio validator and its regression tests when any of the three GRC projects changes in a pull request or push. It verifies CSV structure, Annex A control IDs, Statement of Applicability counts, supplier score math, inherent and residual risk math, and consistency between the rating bands in this README and the validator. For example, a score of 20 must be rated **High**, not **Critical**. While adding the CI quality gate, I corrected LSL-R-001's rating from Critical to High. The validator now checks the score-to-rating mapping so that inconsistency can't return.

**Interview story:** I added a lightweight CI quality gate to GRC deliverables, turning assessment rules into executable controls. It now prevents incorrect risk math, invalid control IDs, stale status counts, and supplier score discrepancies from being merged.

## Executive Results

The assessment identified three priority areas:

1. **Ransomware and recovery exposure** — strengthen immutable backups and recovery testing.
2. **Identity and access control gaps** — enforce MFA and document quarterly access reviews.
3. **Supplier risk** — complete tiering and evidence review before critical vendors receive system or data access.

This is a simulated assessment for a fictional organization. It demonstrates GRC reasoning and control mapping rather than a verified audit of an operating environment.
