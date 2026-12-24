# Microsoft Purview Data Classification, DLP & Privacy Module

A governance and technical enforcement module for **Lone Star Logistics** (simulated 3PL freight logistics enterprise), demonstrating end-to-end data protection across Microsoft 365 workloads and endpoints. Mapped to **NIST CSF v2.0 (Govern & Protect)**, **GDPR**, and **CCPA/CPRA**.

---

## System Architecture & Data Flow

In a 3PL logistics environment, sensitive data flows across EDI manifests, driver onboarding portals, and carrier settlement sheets. This architecture enforces classification at creation and blocks unauthorized egress across Microsoft 365 and managed endpoints:

    [Data Ingestion & Creation] (Exchange, SharePoint, Teams, Endpoint)
           |
           v
    [Purview Classification Engine] --> Evaluates Built-in & Custom SITs (CDL, SSN, BOL, EIN)
           |
           v
    [Auto-Labeling Policy] ---------> Applies 4-Tier Sensitivity Label + Visual Watermark + Encryption
           |
           v
    [Purview DLP Enforcement] -------> Evaluates Policy Tips, Overrides, & Hard Blocks on Egress
           |
           +--> Blocked: External Email / Unapproved Cloud Upload / USB Copy
           +--> Audited: Purview Activity Explorer & SIEM Alerting

---

## Module Contents

| File | Purpose |
|---|---|
| `policies/data-classification-privacy-policy.md` | Formal corporate data classification standard, handling matrix, and GDPR/CCPA DSAR procedures. |
| `configs/sensitivity-labels.json` | Machine-readable 4-tier sensitivity label taxonomy (`Public`, `Internal`, `Confidential`, `Restricted`) with encryption and visual marking rules. |
| `custom-3pl-sits.xml` | Custom Microsoft Purview XML rule package defining regex and keyword dictionaries for `3PL-Driver-CDL-Profile` and `3PL-Customs-Manifest-Sensitive`. |
| `configs/dlp-policy-rules.yaml` | Declarative DLP rule specifications mapping GDPR and CCPA articles to workloads, thresholds, and enforcement actions. |
| `New-3PLDLPPolicies.ps1` | Security & Compliance PowerShell script to import the custom SIT package and provision DLP policies in simulation or enforcement mode. |

---

## Four-Tier Sensitivity Label Taxonomy

| Tier | Label Name | Encryption & Access Control | 3PL Operational Examples |
|---|---|---|---|
| **Tier 1** | **Public** | None; unrestricted external sharing. | Public rate cards, marketing brochures, press releases. |
| **Tier 2** | **Internal** | Organization-wide access; external forwarding audited. | Warehouse shift schedules, SOPs, internal safety memos. |
| **Tier 3** | **Confidential** | Encrypted (`Do Not Forward` / partner RBAC). | Carrier contracts, negotiated freight rates, customs/BOL manifests. |
| **Tier 4** | **Restricted (PII/PCI)** | Strict RBAC encryption (HR/Compliance/Finance only); external sharing blocked. | Driver CDL/SSN records, DOT medical/drug tests, ACH banking forms. |

---

## Deployment Workflow (Security & Compliance PowerShell)

1. **Validate the Custom SIT XML Package:**
   Ensure `custom-3pl-sits.xml` is located in your working directory before running the deployment script.
2. **Deploy in Simulation Mode (`TestWithNotifications`):**
   `cd purview-dlp-privacy && .\New-3PLDLPPolicies.ps1 -PolicyMode TestWithNotifications`
3. **Review Activity Explorer & Tune False Positives:**
   Monitor policy matches for 14 days in Purview Activity Explorer before switching `-PolicyMode` to `Enable`.
