# Lone Star Logistics — Data Classification & Privacy Policy (GDPR & CCPA/CPRA)

**Document ID:** LSL-POL-004  
**Version:** 0.1 — design draft  
**Status:** Not active / not deployed  
**Owner:** GRC Program (simulated)  
**Framework mapping:** NIST CSF v2.0 (GV.OC-03, PR.DS-01)  
**Regulations:** GDPR; CCPA/CPRA (design alignment)  
**Organization:** Lone Star Logistics is a fictional/simulated 3PL used for this portfolio.

> This is a simulated design artifact. It is not an active company policy, not deployed in Microsoft 365, and not legal advice or a compliance certification. No labels or DLP rules were activated and no data was scanned.

## 1. Purpose

Establish a proposed uniform data classification standard and privacy handling framework to protect customer, driver, and employee PII in a simulated 3PL environment under GDPR and CCPA/CPRA concepts.

## 2. Four-Tier Data Classification Matrix

| Tier | Purview sensitivity label (proposed) | Data examples | Regulatory scope | Proposed mandatory controls |
|---|---|---|---|---|
| Tier 1: Public | Public | Approved marketing brochures, public freight rate sheets | None | No encryption required; unrestricted external sharing (per policy) |
| Tier 2: Internal | Internal | SOPs, internal org charts, dispatch schedules | Corporate governance | Restricted to authenticated `@lonestarlogistics.example` accounts |
| Tier 3: Confidential | Confidential - PII | Customer names, emails, California consumer records, vendor contracts | CCPA/CPRA; GDPR (where applicable) | Proposed watermark header, audit logging, external-sharing warning prompt |
| Tier 4: Restricted | Restricted - Regulated | Driver SSNs, driver’s license numbers, EU resident national IDs, payroll/banking data | GDPR Arts. 5, 6, 32 (and Art. 9 only where special-category data is present); CCPA/CPRA | Proposed RMS/Purview Information Protection encryption, block external email/USB transfer, DLP incident alert |

## 3. Privacy Governance & Policy Integration

- **GDPR:** Personal data of EU-based freight partners or employees is processed under documented Art. 6 lawful bases and designed for encryption at rest/in transit under Art. 32. DSAR and erasure workflows are designed for a one-month response, extendable by two months; a 30-day internal service target may be used where feasible. Art. 9 applies only where special-category data is processed.
- **CCPA/CPRA:** California resident data is inventoried to support consumer rights to know, delete, and opt out of data sharing. The design supports a 45-day statutory response window, extendable by 45 days with notice.
- **Technical policy integration:** Each Tier 3/4 requirement maps to a proposed sensitivity label and a proposed DLP rule design. These are illustrative configurations, not active policies, production enforcement, or evidence of hands-on administration.

## 4. Scope, Limitations, and Review

- **Simulated organization:** Lone Star Logistics and Atlas Cloud Systems are fictional/simulated entities used for this portfolio.
- **No deployment:** No Microsoft 365 tenant, Purview tenant, label, DLP policy/rule, or data source was configured or tested.
- **Not legal advice:** Regulatory references are conceptual design mappings, not legal advice or a compliance certification.
- **Review:** This is a design draft for portfolio review. It has no effective date or approval.