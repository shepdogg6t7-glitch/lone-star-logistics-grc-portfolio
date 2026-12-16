# TX-RAMP Level Determination — Agency Scoping Worksheet

- **Service:** Logistics Core Platform (LCP) hosted for a hypothetical Texas state agency
- **Basis:** TX-RAMP Program Manual 4.0, sections 5-8
- **Determination owner:** The contracting state agency (Manual section 4.1)

The agency, not the vendor, decides whether TX-RAMP applies and which level is required. The assumptions below are for this practice scenario; a real agency would substitute its own data classification.

## Scoping questions

| # | Question | Answer for this scenario | Manual reference |
|---|---|---|---|
| 1 | Is the service a cloud computing service under NIST SP 800-145? | Yes. Assumed delivered as SaaS: on-demand, network-accessed, pooled, elastic, and metered. | §5.1 |
| 2 | Was it designed, developed, and commissioned specifically for the agency? | No. It is a commercial platform configured for the agency, which does not qualify for the custom-application exclusion. | §6.2 |
| 3 | Does it process confidential state-controlled data beyond login needs? | Yes (assumed). Shipment records and limited customer identifiers could identify agency operations or individuals. | §6.1 |
| 4 | What is the impact if confidentiality, integrity, or availability is lost? | Moderate. Loss of dispatch availability would significantly degrade the agency's ability to perform a primary function, though not eliminate it. | §7.2 |

## Determination

**TX-RAMP Level 2** (moderate or high impact baseline).

## What would change the answer

| If the agency decided... | Result |
|---|---|
| The data is nonconfidential and the system is low impact | Level 1 |
| The service only stores login data and negligible confidential data | Possibly not subject to certification, but the agency must document that determination and still apply its other security requirements (§6.1) |
| Loss of the service would cause severe or catastrophic harm | Still Level 2, but the agency should add contract controls beyond the TX-RAMP minimums |

## Record to keep

The agency retains the scoping answers, the data classification relied on, and the resulting level as part of the contract file. Level 2 also triggers quarterly vulnerability reporting by the vendor (see the certification path analysis).
