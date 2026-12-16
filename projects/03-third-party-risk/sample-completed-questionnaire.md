# Completed Supplier Questionnaire — Atlas Cloud Systems (Simulated)

**Template:** [supplier-questionnaire.md](supplier-questionnaire.md)
**Supplier:** Atlas Cloud Systems (fictional)
**Completed by:** Atlas Cloud Systems security team
**Reviewed by:** Lone Star Logistics IT Security, 16 December 2026

All responses are simulated. Evidence status uses three values: **Provided** (a document or report supports the answer), **Self-attested** (the supplier states it, with nothing to verify), and **Not provided**.

## Vendor Profile

| Field | Response |
|---|---|
| Legal name | Atlas Cloud Systems (fictional) |
| Service description | Hosted Logistics Core Platform |
| Criticality tier | Tier 1 — Critical |
| Data types processed | Shipment records, limited customer identifiers, operational logs |
| Data locations | United States regions only |
| Subprocessors | List supplied; change-notification terms not stated |
| Contract owner | Procurement |

## Governance

| # | Question | Response | Evidence | Reviewer note |
|---|---|---|---|---|
| 1 | Policy approved by executive management? | Yes | Provided | Policy summary and approval record received |
| 2 | Reviewed at least annually? | Yes, annual cycle | Provided | Matches the SOC 2 report period |
| 3 | Incident, risk, continuity, and vulnerability processes? | Yes | Provided | Business continuity summary received |
| 4 | Independent assurance report? | SOC 2 Type II | Provided | Confirm the report scope covers the hosted platform |

## Identity and Access

| # | Question | Response | Evidence | Reviewer note |
|---|---|---|---|---|
| 1 | MFA enforced for all privileged accounts? | Yes | Self-attested | No configuration export supplied; this is the main evidence gap |
| 2 | Administrators uniquely identifiable? | Yes | Self-attested | Request account listing |
| 3 | Privileged access reviewed quarterly? | Yes, per policy | Self-attested | Request the most recent review record |
| 4 | Role-based, least-privilege customer access? | Yes | Provided | Role model documented |
| 5 | Leaver and contractor access revocation? | Documented process, one business day | Self-attested | Request offboarding sample |

## Data Protection

| # | Question | Response | Evidence | Reviewer note |
|---|---|---|---|---|
| 1 | Encrypted in transit and at rest? | Yes | Provided | Covered by the SOC 2 report |
| 2 | Encryption standards and key management? | AES-256 at rest, TLS 1.2 or higher in transit; keys in a managed key service | Provided | Key ownership documented |
| 3 | Tenant data logically separated? | Yes | Provided | Architecture description received |
| 4 | Backups protected against deletion or ransomware? | Encrypted, stored in a separate region; immutability not stated | Provided | Immutability unconfirmed; ties to risk LSL-R-001 treatment |
| 5 | Retention and deletion process? | Deletion within 30 days of termination, evidence on request | Self-attested | Make this a contract term |

## Resilience

| # | Question | Response | Evidence | Reviewer note |
|---|---|---|---|---|
| 1 | RTO and RPO in the contract? | Platform-level targets only; none specific to Lone Star Logistics | Provided | Gap: add customer-specific RTO and RPO |
| 2 | Most recent recovery test? | Annual platform-level test within the last 12 months | Provided | Results do not cover Lone Star failover |
| 3 | Failover to a separate region? | Supported by the architecture | Self-attested | Lone Star tenant not tested |
| 4 | Test results shared with customers? | Summary on request | Self-attested | Request the summary and negotiate a joint test |

## Incident Response

| # | Question | Response | Evidence | Reviewer note |
|---|---|---|---|---|
| 1 | How quickly is Lone Star notified of a confirmed incident? | Within 48 hours | Provided | Does not meet the 24-hour contract requirement |
| 2 | What details come first? | Nature of the incident, systems affected, containment status | Self-attested | Acceptable for an initial notice |
| 3 | How are findings and root causes communicated? | Post-incident report on request | Self-attested | Make delivery automatic in the contract |
| 4 | Named incident contact and escalation process? | Yes, 24-hour security desk | Provided | Add a direct critical-incident channel |

## Vulnerability Management

| # | Question | Response | Evidence | Reviewer note |
|---|---|---|---|---|
| 1 | Scan and penetration-test frequency? | Monthly scans, annual penetration test | Provided | Covered by the SOC 2 report |
| 2 | Remediation timelines by severity? | Critical 15 days, High 30 days, Medium 90 days | Provided | Acceptable; add exception approval to the contract |
| 3 | Patches tested before deployment? | Yes, staged rollout | Self-attested | None |
| 4 | Penetration-test results shared under NDA? | Summary under NDA | Self-attested | Request the latest summary |

## Template gap found during review

The questionnaire template has no section on **subprocessors**, yet the supplier assessment scores that domain. The score had to be drawn from the vendor profile alone. Adding a subprocessor section to the template (list, locations, change-notification period, flow-down of security terms) would close that gap.
