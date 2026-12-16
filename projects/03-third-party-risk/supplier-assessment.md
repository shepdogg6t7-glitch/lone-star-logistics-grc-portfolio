# Simulated Supplier Security Assessment

**Supplier:** Atlas Cloud Systems (fictional)
**Service:** Hosted Logistics Core Platform
**Data:** Shipment records, limited customer identifiers, operational logs
**Assessment date:** 16 December 2026
**Assessor:** Lone Star Logistics IT Security

## 1. Tiering

| Factor | Rating | Result |
|---|---|---|
| System access | Direct production hosting | Tier 1 |
| Data sensitivity | Client and operational data | Tier 1 |
| Business criticality | Dispatch availability | Tier 1 |
| Replaceability | Limited | Tier 1 |

**Final tier:** Tier 1 — Critical

## 2. Evidence Reviewed

The vendor provided a SOC 2 Type II report, BCP summary, and questionnaire response. Evidence was self-attested for MFA because no configuration export or independent validation was supplied.

| Domain | Score (1-5) | Finding |
|---|---:|---|
| Governance | 4 | Policies and responsibilities are documented |
| Identity and access | 3 | MFA is available, but privileged MFA evidence is incomplete |
| Data protection | 4 | Encryption and key ownership are documented |
| Resilience and recovery | 2 | Test results do not cover Lone Star Logistics-specific failover |
| Incident management | 3 | Notification is 48 hours; policy requires a faster critical incident channel |
| Vulnerability management | 4 | Regular scanning and remediation SLAs are documented |
| Subprocessor management | 3 | List exists but change-notification terms require clarification |

**Composite score:** 23/35 (sum of seven domain scores; maximum 35)

This score is a due-diligence indicator, not a probability or a substitute for reviewing critical findings individually. The conditional-approval decision is driven in particular by incomplete privileged MFA evidence and unvalidated recovery capability.

## 3. Risk Decision

**Decision:** Conditional approval.

Approval is limited to existing production use and renewal planning. The following are required before the supplier receives additional data or a contract renewal:

1. Joint recovery test demonstrating Lone Star Logistics RTO and RPO.
2. Privileged account MFA evidence.
3. Contract term requiring initial notification within 24 hours for critical incidents.
4. Subprocessor change notice of at least 30 days.
5. Annual reassessment and right-to-audit clause.

## 4. Residual Risk

Residual risk is rated **Medium** after the supplier and Lone Star Logistics complete the remediation plan. The risk remains open until evidence is attached and accepted.
