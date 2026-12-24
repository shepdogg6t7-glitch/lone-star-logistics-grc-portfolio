# My GRC Projects — Study & Interview Book

## 0. Executive Summary and Scope

This study guide describes a fictional enterprise GRC portfolio for **Lone Star Logistics** and a simulated cloud supplier, **Atlas Cloud Systems**. The portfolio demonstrates executable GRC practices: Python validators and GitHub Actions checks keep assessment data, scoring methods, and documented results consistent.

All organizations, suppliers, findings, and evidence scenarios are fictional. The artifacts demonstrate assessment methods; they do not represent a real audit, certification, authorization, or operating control environment.

## 1. Project 01 — Cyber Risk Assessment

**Directory:** `projects/01-risk-assessment/`

The risk register scores likelihood and impact from 1 to 5. The inherent and residual scores are their respective likelihood-impact products.

| Score | Rating |
|---:|---|
| 1–6 | Low |
| 7–14 | Medium |
| 15–20 | High |
| 21–25 | Critical |

The portfolio validator checks CSV structure, required values, score calculations, rating labels, duplicate risk IDs, and consistency between the README's documented bands and the validator. Thirteen regression tests exercise key valid and invalid cases.

**Key finding:** LSL-R-001, ransomware affecting the Logistics Core Platform, scores 20/25 — High. Its residual score of 12/25 — Medium is conditional on the proposed treatments; the risk remains open until implementation is evidenced.

**Interview talking point:** While adding the CI quality gate, I corrected LSL-R-001's rating from Critical to High. The validator now checks the score-to-rating mapping so that inconsistency can't return.

## 2. Project 02 — ISO/IEC 27001:2022 Gap Assessment

**Directory:** `projects/02-iso27001-gap-assessment/`

The assessment references the 93 Annex A controls across organizational (A.5), people (A.6), physical (A.7), and technological (A.8) groups. It assesses a **sample of 15 controls**, not the complete Annex A catalogue.

| Status | Sample count |
|---|---:|
| Implemented | 0 |
| Partially implemented | 10 |
| Not implemented | 5 |
| Not applicable | 0 |

The CI validator checks that each control ID is in the Annex A ID range and that the Statement of Applicability (SoA) counts match `gap-assessment.csv`. The assessment distinguishes written policy from evidence that a control operates. It does not claim certification or full conformity.

**Interview talking point:** I treated evidence as part of the rating decision. A policy or architecture diagram can show design intent, but without operational evidence I did not rate the control fully implemented.

## 3. Project 03 — Third-Party Risk Management

**Directory:** `projects/03-third-party-risk/`

The simulated supplier, **Atlas Cloud Systems**, hosts the Logistics Core Platform. Seven security domains are scored from 1 to 5, for a maximum of 35. The assessment records a composite score of **23/35** and a **conditional approval** decision.

Priority evidence gaps include privileged-account MFA and a recovery test that demonstrates Lone Star Logistics-specific recovery objectives. Contract and ongoing-monitoring conditions also address incident notification, subprocessor changes, and annual reassessment.

The score is a due-diligence indicator, not a probability or a substitute for reviewing individual findings. Evidence is requested, not represented as collected.

**Interview talking point:** I tied supplier tiering and a questionnaire result to an actionable decision, with conditions that must be closed before expanded access or renewal.

## 4. Project 04 — TX-RAMP Practice Mapping

**Directory:** `projects/04-tx-ramp-mapping/`

This is a fictional Level 2 practice exercise for a hypothetical public-sector contract flow-down. Lone Star Logistics is not represented as a Texas state agency or as TX-RAMP authorized. The agency is the assumed decision-maker for scope and impact level; proposed family associations and evidence requests are not official control determinations.

The project has two distinct crosswalks. The family-level [control-family-crosswalk.csv](projects/04-tx-ramp-mapping/control-family-crosswalk.csv) contains all 17 families and Appendix A counts; readiness is 3 Gap, 9 Partial, and 5 Not assessed, with none marked fully evidenced. The control-level [control-mapping.csv](projects/04-tx-ramp-mapping/control-mapping.csv) contains six proposals:

| NIST SP 800-53 Rev. 5 control(s) | Proposed TX-RAMP family | Status |
|---|---|---|
| RA-5 | Risk Assessment | Proposed |
| SI-2 | System and Information Integrity | Proposed |
| CM-8 | Configuration Management | Proposed |
| SI-7 | System and Information Integrity | Proposed |
| SA-4 / SA-9 | System and Services Acquisition | Proposed |
| SA-12 | System and Services Acquisition | Inferred — pending workbook |

The SA-12 family association is explicitly an inference and must be checked against the official TX-RAMP Baseline Controls 2.0 workbook. NIST Rev. 5 treatment of SA-12 and the appropriate TX-RAMP family remain unresolved; remove or mark the row not mapped if the workbook does not support it. The individual mapping lists evidence to request; it does not claim that evidence exists. Separate SR-3/SR-4 rows are not included pending workbook confirmation.

`validate_crosswalk.py` checks all 17 family names, per-family baseline counts, totals (117 Level 1 and 223 Level 2), readiness statuses, and the figures in the README. Its seven tests cover valid totals and invalid counts, families, and statuses. The permissive `validate_tx_ramp.py` separately checks the individual mapping's CSV structure, NIST control-ID format (including slash-separated IDs), allowed mapping statuses, non-empty fields, and recognized family names. Its three tests check malformed IDs, unknown statuses, and empty evidence.

**TX-RAMP source caveats:** the crosswalk takes the 117 Level 1 and 223 Level 2 family counts from Appendix A of TX-RAMP Program Manual 4.0. The manual's recertification section cites different counts (38 and 48), and its provisional-certification text cites both 12 and 18 months. The project follows Appendix A and the 12-month period in sections 3 and 10; verify the current manual, workbook, reporting cadence, and program contact before relying on them for a real decision.

**Interview talking point:** I kept the crosswalk permissive because the official baseline workbook was not available. I labeled the one inferred family association instead of encoding an unverified mapping as fact.

## 5. Cross-Cutting — DevSecOps and CI

**Workflow:** `.github/workflows/portfolio-validation.yml`

GitHub Actions runs on relevant pushes and pull requests touching the four project directories and `purview-dlp-privacy/`. The workflow runs 33 tests: 13 portfolio tests, 7 supplier-decision tests, 3 control-mapping tests, 7 family-crosswalk tests, and 3 Purview validator tests. Five validators check the portfolio, supplier decision, TX-RAMP control mapping, TX-RAMP family crosswalk, and Purview XML/JSON/YAML/PowerShell alignment.

Workflow hardening includes:

1. Job-scoped `GITHUB_TOKEN` permission: `contents: read`.
2. `actions/checkout@v5`.
3. `persist-credentials: false`, so checkout removes the temporary fetch credential before the Python validation steps.

The workflow runs both Project 04 validation layers: seven family-crosswalk tests plus its validator, and three control-mapping tests plus its validator. The family-level rules are checked against Manual 4.0 Appendix A; individual control mappings remain pending workbook confirmation.

**Interview talking point:** I applied the same engineering principle to the governance artifacts themselves: validate them automatically, keep token permissions narrow, and avoid persisting checkout credentials into later steps.

## 6. Study and Interview Prompts

Keep answers grounded in the fictional portfolio and distinguish simulations from real work.

### What I Would Do Differently

Write these in your own words; focus on the decision, the trade-off, and what you would change with more time or evidence.

1. **Project 01 — Risk assessment:** Which likelihood, impact, or residual-risk assumption would you revisit first? What evidence would change your score? **[FILL: personal reflection]**
2. **Project 02 — ISO gap assessment:** What evidence would you collect earlier or sample differently to make the control ratings more defensible? **[FILL: personal reflection]**
3. **Project 03 — Third-party risk:** Which supplier evidence request or contract condition would you prioritize differently, and why? **[FILL: personal reflection]**
4. **Project 04 — TX-RAMP mapping:** What would you defer or redesign until the official baseline workbook was available? **[FILL: personal reflection]**
5. **CI / DevSecOps:** Which validation or workflow safeguard would you add next without making the pipeline unnecessarily complex? **[FILL: personal reflection]**

### Interview Question Bank

- Why did LSL-R-001 score High rather than Critical, and how does the residual score depend on treatment evidence?
- How does the risk validator detect an incorrect score or rating band?
- Why distinguish a written policy from evidence that a control operates?
- What does the SoA count reconciliation catch?
- What does the Atlas Cloud Systems score of 23/35 tell you, and what does it not tell you?
- What findings must be resolved before the simulated supplier's conditional approval can be expanded or renewed?
- Why is the TX-RAMP validator permissive, and what would change after obtaining the official workbook?
- How does the workflow limit `GITHUB_TOKEN` permissions and prevent checkout credentials persisting into later steps?
- Which negative test best demonstrates that the CI check fails safely on bad input?

### Open Questions Before External Use

- Obtain the official TX-RAMP Baseline Controls 2.0 workbook and confirm the SA-12 family mapping.
- Verify the working TX-RAMP baseline counts and SPECTRIM reporting cadence against current official materials.
- Confirm the hypothetical state-agency contract scope and impact categorization before describing Level 2 as the scenario target.
- Keep evidence requests distinct from collected evidence; replace simulation language only when real evidence exists.
- Revisit residual-risk estimates after each treatment is implemented and independently validated.

---

## 7. Purview DLP & Privacy Design Lab (`purview-dlp-privacy/`)

**Status boundary:** Design lab and configuration artifact set only. None of the policies, labels, or PowerShell scripts are deployed in a live Microsoft 365 tenant.

### Purpose & Scope

Demonstrates how a 3PL logistics organization translates **GDPR** (Art. 5, 32, 44–49 in scope) and **CCPA/CPRA** (§ 1798.100, § 1798.105, § 1798.150) obligations into technical classification and Data Loss Prevention (DLP) controls across Exchange, SharePoint, OneDrive, Teams, and endpoint DLP. The current PowerShell script scopes endpoint DLP to the CCPA policy; the GDPR policy is mailbox/cloud-workload scoped.

### Architecture & Artifacts

- **Policy Standard (`policies/data-classification-privacy-policy.md`):** Establishes the 4-tier classification baseline, handling requirements, and DSAR response workflow.
- **4-Tier Label Taxonomy (`configs/sensitivity-labels.json`):** Maps `Public`, `Internal`, `Confidential-PII`, and `Restricted-Regulated` to encryption, visual markings, and auto-labeling triggers.
- **Custom 3PL SIT XML (`custom-3pl-sits.xml`):** Defines regex patterns and proximity keyword dictionaries (within 300 characters) for `3PL-Driver-CDL-Profile` (CDL/FMCSA/DOT records) and `3PL-Customs-Manifest-Sensitive` (Bill of Lading and EIN identifiers).
- **DLP Policy Design (`configs/dlp-policy-rules.yaml`) & Deployment Script (`New-3PLDLPPolicies.ps1`):** Designed to enforce hard blocks on external sharing, with endpoint DLP in the CCPA policy for removable-media controls. The YAML design includes business-justified overrides for Confidential-PII; the PowerShell script’s GDPR rule supports override-with-justification, while the CCPA rule is configured as a hard block with alerting. The script defaults to `TestWithNotifications` (test mode with user Policy Tips) so compliance teams can tune false positives in Activity Explorer for 14 days before enabling hard blocks.

### Interview Talking Points

- **Interview talking point (Phased Rollout):** Deploying strict DLP blocks immediately in production breaks legitimate 3PL dispatch and customs workflows. The PowerShell script defaults to `TestWithNotifications` (test mode with user Policy Tips) so compliance teams can tune false positives in Activity Explorer for 14 days before enabling hard blocks.
- **Interview talking point (Custom SITs vs. Built-In SITs):** Built-in SITs catch universal identifiers like SSNs and IBANs, but 3PL operations rely on domain-specific records like driver profiles (`3PL-DRV-#####`) and Bills of Lading (`BOL-########`). Pairing regex patterns with FMCSA/customs keyword proximity reduces false positives on generic alphanumeric strings.
- **Interview talking point (Honest Scope):** Present this module as a configuration and policy design lab—never claim live M365 tenant administration or production DLP enforcement experience unless gained in a real environment.
