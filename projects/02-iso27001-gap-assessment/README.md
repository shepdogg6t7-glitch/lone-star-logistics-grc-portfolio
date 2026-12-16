# Project 02 — Mock ISO/IEC 27001:2022 Gap Assessment

**Organization:** Lone Star Logistics (fictional)
**Assessment type:** Internal readiness / gap assessment
**Reference:** ISO/IEC 27001:2022 — 93 Annex A controls

## Objective

Provide a credible mock ISMS readiness assessment that distinguishes documented controls from controls that are implemented and evidenced. This project is not a certification audit or a statement of compliance.

## Method

Each selected control is rated:

- **Implemented** — documented, operating, and evidenced
- **Partially implemented** — some evidence exists but coverage or enforcement is incomplete
- **Not implemented** — no operating control or sufficient evidence
- **Not applicable** — scope or system rationale is documented

## Deliverables

- [Gap assessment](gap-assessment.csv) — scoped control review and remediation plan
- [Statement of Applicability](statement-of-applicability.md) — justification and implementation status

## Summary

The mock assessment focuses on areas supported by the existing Lone Star Logistics policy and technical artifacts:

- Governance and information-security policy
- Human resources and third-party responsibilities
- Access control and privileged access
- Configuration, logging, vulnerability, backup, and incident management

The existing policies and incident response plan provide a useful documentation baseline, but this sample does not assess the Annex A incident-management controls, so it does not claim incident response as a tested strength. None of the sampled controls has complete operating evidence; the controls are either partially implemented or not implemented. The largest gaps are operating evidence, supplier due diligence, and backup/recovery testing.

**Priority interpretation:** The `Priority` column is a remediation triage label, not the risk register's likelihood-impact rating. A.8.13 is marked **Critical** because no backup restoration evidence is provided for the operationally critical LCP. This can coexist with LSL-R-001's **High** inherent score; the labels describe different measures. Maintain the Critical remediation priority until backup and restoration testing is evidenced.
