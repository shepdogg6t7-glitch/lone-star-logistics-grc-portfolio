# Certification Path Analysis — Lone Star Logistics and Atlas Cloud Systems

- **Target:** TX-RAMP Level 2 for LCP as a hosted service
- **Basis:** TX-RAMP Program Manual 4.0, sections 9-17

## 1. The three paths

| Path | How it works | Fit for Lone Star today |
|---|---|---|
| TX-RAMP assessment | Vendor submits the Acknowledgment and Inventory (A&I) questionnaire, then the Level 2 assessment questionnaire with a Security Plan Workbook, plus a Plan of Action and Milestones (POA&M) for each deficient control | Available. The only path that does not depend on an outside report. |
| Certification via another RAMP | FedRAMP or GovRAMP authorization at a matching level is recognized on request. GovRAMP Core, Ready, Provisional, and Authorized all map to Level 2; FedRAMP In Process or Ready maps to Provisional only. Low-impact SaaS status is not accepted. | Not available. No external status exists. |
| Fast Track | A qualifying third-party report from the last 24 months (for example SOC 2 Type 2 or ISO 27001) can reduce the documentation required, though certification is not guaranteed | Not available to Lone Star. Its ISO 27001 work is a mock readiness exercise, not a third-party audit. |

## 2. What the Atlas hosting relationship does and does not provide

Project 03 treats Atlas Cloud Systems as the Tier 1 supplier hosting LCP and records a SOC 2 Type II report. Under TX-RAMP, how that helps depends on who the cloud service provider actually is.

| If Atlas is... | Then... |
|---|---|
| Infrastructure under a Lone Star-built service | LCP needs its own certification. It can inherit applicable controls from the underlying infrastructure but not the certification itself (§16.2). Atlas's SOC 2 cannot be used for Lone Star's Fast Track because artifacts for the underlying infrastructure do not qualify (§15.3). |
| The SaaS provider itself, with Lone Star reselling | Atlas is the vendor to certify, and Lone Star must identify the cloud services it resells and collect evidence of Atlas's certification (§16.3). |

**Open decision:** which of these two is true for LCP. It determines whose evidence is submitted, so it should be settled before any request form is filed.

## 3. Recommended sequence

1. Resolve the Atlas question above.
2. Complete the A&I questionnaire to obtain Provisional certification, which lets an agency contract while full certification is pending. It lasts 12 months, with extensions only at TX-RAMP's discretion (§10, §12), and it does not indicate baseline compliance (§10.1).
3. Convert the Project 02 gaps into the Security Plan Workbook and a POA&M, starting with backup and recovery, logging and monitoring, and cryptography standards.
4. Submit the Level 2 assessment before the provisional period ends. A lapse leaves the service noncompliant for the agency's contract (§10.2).

## 4. Obligations after certification

| Obligation | Requirement | Portfolio link |
|---|---|---|
| Validity | Three years, then recertification | Contract renewal calendar |
| Vulnerability reporting | Quarterly through SPECTRIM at Level 2 (annual at Level 1) | Needs a scanning cadence; vulnerability management was outside the Project 02 sample |
| Breach notification | Notify TX-RAMP within 48 hours of becoming aware | Project 03's 24-hour supplier notification clause leaves room to meet this |
| Significant change reporting | Within 30 days of the change | Change control gap in Project 01 (R-004) and Project 02 (A.8.9) |
| Loss of other RAMP status | Revocation of reciprocal certification | Not applicable until a reciprocal path is used |
