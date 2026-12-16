# Supplier Scoring Thresholds and Decision Rules

These rules apply to Tier 1 (Critical) suppliers assessed under the Vendor Risk Management Policy. They turn the seven domain scores in a supplier assessment into a composite rating and a decision, so the outcome follows the evidence instead of being argued case by case.

## Domain scores

Each of the seven domains is scored 1 to 5, for a maximum composite of 35.

| Score | Meaning |
|---|---|
| 5 | Control is documented, operating, and independently evidenced |
| 4 | Control is documented and evidenced, with minor gaps |
| 3 | Control is documented, but evidence is self-attested or incomplete |
| 2 | Control is partly in place, with a material gap |
| 1 | Control is absent or evidence contradicts the claim |

## Composite bands

| Composite | Rating |
|---|---|
| 30-35 | Low risk |
| 24-29 | Moderate risk |
| 17-23 | High risk |
| 7-16 | Critical risk |

## Decision rules

Apply in order; the first rule that matches decides.

| # | Condition | Decision |
|---|---|---|
| 1 | Any domain scores 1, or the composite is Critical | **Do not approve** until the gaps are remediated and the supplier is reassessed |
| 2 | Any domain scores 2 or lower, or the composite is High | **Conditional approval**: existing production use may continue, but no additional data, access, or renewal until the listed conditions are met |
| 3 | Composite is Moderate | **Approve with monitoring**, with annual reassessment |
| 4 | Composite is Low | **Approve**, with annual reassessment |

## Worked example

Atlas Cloud Systems scored 4, 3, 4, 2, 3, 4, 3, for a composite of 23, which is High. The Resilience and recovery domain scored 2. Rule 1 does not apply (no domain scored 1 and the composite is not Critical). Rule 2 applies on both counts, so the decision is **Conditional approval**, which matches the supplier assessment.

A single weak domain forces a conditional decision even when the composite looks acceptable. That is deliberate: an average can hide a failure in the one area, such as recovery, that matters most for a platform dispatch depends on.

## Maintenance

The decision recorded in each supplier assessment is checked against these rules by `validate_decision.py` in this folder, so a score change that would alter the outcome fails the build until the decision is updated.
