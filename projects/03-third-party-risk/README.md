# Project 03 — Third-Party Risk Assessment

**Organization:** Lone Star Logistics (fictional)
**Scenario:** Assessment of a simulated Logistics Core Platform cloud supplier
**Framework mapping:** NIST CSF GV.SC, CIS Control 15, ISO/IEC 27001:2022 A.5.19-A.5.23

## Objective

Demonstrate supplier due diligence using a documented tiering decision, questionnaire, evidence review, risk score, and contractual remediation plan.

## Method

The assessment follows the Lone Star Logistics Vendor Risk Management Policy:

1. **Tier** the supplier based on system access and data sensitivity.
2. **Collect** security evidence and complete a questionnaire.
3. **Score** each domain and aggregate the result.
4. **Require remediation** for high-risk gaps before access or renewal.
5. **Document acceptance** and ongoing monitoring obligations.

## Deliverables

- [Supplier assessment](supplier-assessment.md) — simulated provider profile and final risk decision
- [Security questionnaire](supplier-questionnaire.md) — reusable due-diligence template
- [Scoring thresholds](scoring-thresholds.md) — domain definitions, composite bands, and ordered decision rules
- [Completed sample questionnaire](sample-completed-questionnaire.md) — simulated supplier responses with evidence status and reviewer notes
- [Contract requirements](contract-security-requirements.md) — minimum clauses for critical suppliers
- `validate_decision.py` and `test_validate_decision.py` — verify the assessment decision against the recorded domain scores in CI

## Assessment Decision

The simulated supplier is a **Tier 1 Critical** vendor because it hosts the Logistics Core Platform and supports dispatch operations. The assessment recommends **conditional approval** only after recovery testing, MFA evidence, and incident-notification terms are addressed.
