# Data Classification, Privacy & Microsoft Purview DLP Integration

**Design & configuration lab — not deployed.** Lone Star Logistics is a fictional/simulated 3PL. This module is a portfolio design exercise: it maps written GDPR/CCPA-CPRA privacy governance to a proposed Microsoft Purview sensitivity-label and DLP rule design. No Microsoft 365 tenant was used, no labels or DLP policies were activated, no data was scanned, and this is not legal advice or a compliance certification.

## What this demonstrates

- Translating a written four-tier data classification standard into a proposed sensitivity-label taxonomy.
- Designing SIT-based auto-labeling rules for Confidential-PII and Restricted-Regulated data.
- Designing DLP rules that map Tier 3/4 requirements to proposed controls (blocking, encryption, warnings, incident alerts).
- Documenting policy-to-control traceability for GDPR and CCPA/CPRA concepts.
- Separating design/portfolio work from production administration and active enforcement.

## Architecture & policy-to-control mapping

| Governance layer | Artifact | Scope / regulatory alignment |
|---|---|---|
| Written policy | `policies/data-classification-privacy-policy.md` | Four-tier classification, retention/DSAR concepts, GDPR/CCPA-CPRA alignment (design draft) |
| Labeling schema | `configs/sensitivity-labels.json` | Proposed Public/Internal/Confidential-PII/Restricted-Regulated label taxonomy and auto-labeling design |
| Technical enforcement design | `configs/dlp-policy-rules.yaml` | Proposed DLP rules for Restricted PII and Confidential-PII external sharing; illustrative/pseudo-schema |

## Files

- `policies/data-classification-privacy-policy.md` — simulated data classification and privacy policy (design draft, not active).
- `configs/sensitivity-labels.json` — illustrative label/auto-labeling schema. Confirm exact Microsoft Purview predefined SIT display names or create custom SITs before any real implementation.
- `configs/dlp-policy-rules.yaml` — illustrative DLP rule design/pseudo-schema. This is not a native Microsoft Purview export or a supported DLP-as-Code format, and it is not executable as-is.

## Validation and limitations

- **Status:** design/portfolio only. No deployment, no tenant, no activated policies, no data scanning.
- The JSON/YAML are illustrative schemas, not runnable Microsoft 365/Purview automation.
- Real implementation would require an appropriate M365 tenant/licensing, administrator roles, exact SIT definitions or custom SITs, label policies, DLP policy/rule creation, and non-production testing.
- Regulatory references are conceptual. GDPR DSAR/erasure response is one month, extendable by two months; CCPA/CPRA is 45 days, extendable by 45 with notice. A 30-day internal service target may be used only within the GDPR limit. GDPR Art. 9 applies only to special-category data; Tier 4 uses Arts. 5, 6, and 32 unless special-category data is present.
- This is not legal advice or a compliance certification.

## Resume use

If referenced in a resume, use a design framing such as: “Designed a Microsoft Purview data classification/DLP architecture for a simulated 3PL GRC program—4-tier label taxonomy, SIT-based auto-labeling design, and GDPR/CCPA-to-DLP control mapping. Configuration lab only; not deployed.” Do not describe it as implemented, active, production, or hands-on administration without actual tenant work.