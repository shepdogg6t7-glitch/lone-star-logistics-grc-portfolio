# Project 04 — TX-RAMP Practice Mapping (Fictional Level 2 Scenario)

- **Organization:** Lone Star Logistics (fictional)
- **Scenario:** Lone Star Logistics pursues a contract to provide the Logistics Core Platform (LCP) as a hosted service to a Texas state agency (hypothetical)
- **Reference:** TX-RAMP Program Manual 4.0, effective 12 February 2026
- **Status date:** 16 December 2026

This is an educational exercise. It is not a TX-RAMP authorization, certification, or compliance claim.

## Why this project exists

Texas state agencies may enter or renew contracts for cloud computing services only if the service meets TX-RAMP requirements (Texas Government Code §2063.408). TX-RAMP certifies *vendors' cloud services*; it does not apply to a private company's internal systems. This project works the problem from both sides of a hypothetical contract:

- **Agency side:** decide whether the service is in scope and which certification level it needs.
- **Vendor side:** choose a certification path and measure readiness against the baseline using the evidence from Projects 01-03.

## Deliverables

- [Level determination](level-determination.md) — agency scoping worksheet and the resulting level
- [Certification path analysis](certification-path-analysis.md) — which route fits Lone Star, and what the Atlas hosting relationship does and does not provide
- [Control family crosswalk](control-family-crosswalk.csv) — the 17 TX-RAMP control families, with control counts from Appendix A of Manual 4.0 (117 at Level 1, 223 at Level 2), mapped to this portfolio's evidence and a readiness status
- [Control mapping](control-mapping.csv) — control-level practice mappings (RA-5, SI-2, CM-8, SI-7, SA-4/SA-9, SA-12) listing the evidence an assessor would request
- [Family crosswalk validator](validate_crosswalk.py) and [tests](test_validate_crosswalk.py) — validate family names, counts, totals, readiness status, and README figures
- [Control mapping validator](validate_tx_ramp.py) and [tests](test_validate_tx_ramp.py) — check individual control-ID format, proposed family names, status, and required fields

## Result

- **Required level:** Level 2 under the stated assumptions (moderate impact, confidential state-controlled data).
- **Readiness:** no control family is fully evidenced. 3 are gaps, 9 are partial, and 5 were not assessed in this portfolio.
- **Largest gaps:** audit logging and monitoring, awareness training, and contingency planning with tested backups. These match the highest-priority findings in Projects 01 and 02.

## Two levels of detail, and what each can claim

| File | Level | What it can claim |
|---|---|---|
| `control-family-crosswalk.csv` | Family | Counts are published in Appendix A and checked automatically against the manual. Readiness is an evidence-based portfolio judgment, not a TX-RAMP assessment. |
| `control-mapping.csv` | Individual control | Appendix A publishes family counts only. Which control IDs sit in each baseline is in DIR's separate baseline workbook, so each mapping stays a proposal until checked against that workbook. The file lists evidence to request; it does not claim the evidence exists. |

**Open item — SA-12:** that mapping is marked inferred. NIST SP 800-53 Rev. 5 treatment of SA-12 and supply-chain controls must be confirmed against the official baseline workbook before treating this family assignment as valid. If it cannot be confirmed, remove the row or mark it "not mapped" rather than presenting it as part of the baseline.

## Verified against Manual 4.0

- **Level counts:** Appendix A lists 117 assessed controls and enhancements for Level 1 and 223 for Level 2, across 17 families.
- **Vulnerability reporting:** Level 2 vendors report quarterly and Level 1 vendors annually, through SPECTRIM (§17.2).
- **Breach notice:** 48 hours after becoming aware (§17.3). **Significant changes:** within 30 days (§17.4). **Certification term:** three years (§20).

## Method notes

- The crosswalk to ISO/IEC 27001:2022 Annex A is indicative, not an official mapping.
- Readiness statuses are judgments drawn from the simulated Project 02 findings, not an assessment of a real system.
- `validate_crosswalk.py` checks that each family's counts match Appendix A and that the totals tie. Its seven tests cover baseline totals, wrong counts, missing and duplicate families, unknown statuses, and unknown family names.
- `validate_tx_ramp.py` separately checks the control-level proposal's structure and formatting. Its three tests reject malformed NIST IDs, unknown statuses, and empty evidence fields; it does not claim to verify the individual controls against the unavailable workbook.

## Sources and caveats

- TX-RAMP Program Manual 4.0 (effective 12 February 2026), including Appendix A.
- Program administration is moving from the Department of Information Resources to Texas Cyber Command under HB 150; both publish TX-RAMP pages. Confirm the current manual and contact points before relying on this project for a real decision.
- Manual 4.0 is not fully consistent with itself. Its recertification section cites 38 (Level 1) and 48 (Level 2) control requirements, while Appendix A lists 117 and 223. Its provisional-certification text cites both 12 and 18 months. This project follows Appendix A and the 12-month period in sections 3 and 10.
