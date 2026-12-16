# Lone Star Logistics — GRC Portfolio Case Study

An applied governance, risk, and compliance portfolio covering cyber risk assessment, ISO/IEC 27001 readiness, supplier due diligence, and a TX-RAMP practice mapping. NIST CSF v2.0 informs the portfolio alongside framework-specific assessments.

> **Scenario boundary:** Lone Star Logistics and Atlas Cloud Systems are fictional. Assessment results, supplier evidence, and the TX-RAMP mapping are simulated and are not claims of certification, authorization, or operating effectiveness. The Cisco Packet Tracer network lab and its troubleshooting exercise are real portfolio work.

## Start Here

- [Study and interview guide](MY_GRC_PROJECTS_STUDY_INTERVIEW_BOOK.md)
- [Cyber risk assessment](projects/01-risk-assessment/)
- [ISO 27001 gap assessment](projects/02-iso27001-gap-assessment/)
- [Third-party risk assessment](projects/03-third-party-risk/)
- [TX-RAMP practice mapping](projects/04-tx-ramp-mapping/)

## About This Project

This repository simulates a full GRC program lifecycle for **Lone Star Logistics**, a fictitious 3PL/freight logistics company (~450 employees, 1 HQ + 3 regional distribution hubs). Rather than treating policy, risk, and technical validation as separate exercises, this portfolio demonstrates a closed loop between them:

1. **Policy establishes the standard.**
2. **Risk analysis identifies where reality falls short of that standard.**
3. **Technical auditing and incident response verify and enforce it.**

The underlying network architecture referenced throughout (`NETWORK_ARCHITECTURE.md`) is based on a real Cisco Packet Tracer lab build — the routing, DHCP relay behavior, and the diagnosed connectivity incident are genuine, not hypothetical.

Projects 01–03 were inspired by the “GRC Simplified, Episode 08” post by Pruthviraj Dharmraj Patil on building GRC portfolio projects without work experience. The scope, content, and validation tooling beyond that template are my own.

Built with AI assistance (GitHub Copilot and Claude) for drafting and code. I set the scope and reviewed the output.

## Repository Structure

| File | Contents |
|---|---|
| `NETWORK_ARCHITECTURE.md` | Technical network topology, IP addressing, routing design (NIST CSF PR.IR) |
| `INCIDENT_RESPONSE_REGISTER.md` | Real troubleshooting incident, documented in formal GRC incident-register format (NIST CSF RS/DE) |
| `policies/` | Access Control, Incident Response, and Vendor Risk Management policies (NIST CSF PR/GV) |
| `risk-register.md` | Structured risk matrix — likelihood, impact, priority, control mapping (NIST CSF ID/GV) |
| `hardening-audit/` | CIS Benchmark–based audit checklist and validation script (NIST CSF PR/DE) |
| `projects/01-risk-assessment/` | Enterprise cyber risk assessment plus a GitHub Actions validator covering risk, ISO gap, and supplier assessment data |
| `projects/02-iso27001-gap-assessment/` | Mock ISO/IEC 27001:2022 gap assessment and remediation roadmap |
| `projects/03-third-party-risk/` | Simulated supplier security questionnaire and risk assessment |
| `projects/04-tx-ramp-mapping/` | Fictional TX-RAMP Level 2 practice: 17-family readiness crosswalk plus proposed control-level mappings, including an SA-12 inference pending workbook confirmation |

## Portfolio Projects

**Study guide:** [My GRC Projects — Study & Interview Book](MY_GRC_PROJECTS_STUDY_INTERVIEW_BOOK.md)

| Project | Demonstrated Skill | Key Artifact |
|---|---|---|
| [01 — Cyber Risk Assessment](projects/01-risk-assessment/) | Risk identification, scoring, treatment planning, and CI validation of portfolio artifacts | [Risk register](projects/01-risk-assessment/risk-register.csv) |
| [02 — ISO 27001 Gap Assessment](projects/02-iso27001-gap-assessment/) | ISMS gap analysis, control testing, and remediation planning | [Gap assessment](projects/02-iso27001-gap-assessment/gap-assessment.csv) |
| [03 — Third-Party Risk](projects/03-third-party-risk/) | Supplier tiering, questionnaire review, evidence validation, and due diligence | [Supplier assessment](projects/03-third-party-risk/supplier-assessment.md) |
| [04 — TX-RAMP Mapping](projects/04-tx-ramp-mapping/) | Family readiness crosswalk and permissive control-level practice mapping for a fictional Level 2 scenario | [Family crosswalk](projects/04-tx-ramp-mapping/control-family-crosswalk.csv) · [Control mapping](projects/04-tx-ramp-mapping/control-mapping.csv) |

## Framework Mapping

The portfolio uses **NIST CSF v2.0** as a primary organizing reference, with project-specific mappings to ISO/IEC 27001:2022 Annex A, NIST SP 800-53 Rev. 5, CIS Controls v8, and TX-RAMP. Framework references are scoped to each deliverable; this is not a formal assessment or certification.

## About Me

I'm building toward a career in GRC and cybersecurity, with a focus on bridging policy with technical reality — this portfolio reflects that approach. I'm drawn to the field because compliance frameworks like NIST CSF only matter if they're actually enforced and verified on the ground, which is why every deliverable here pairs a policy or risk document with a technical artifact that proves or tests it. I built the underlying network in Cisco Packet Tracer, then diagnosed and resolved a real inter-site routing failure within it — and worked backward from that incident to show how it would be handled in a formal GRC context.

**Contact:** [LinkedIn](https://www.linkedin.com/in/kelvin-shepherd-423a7a15/) · [KelvinShepherd@gmail.com](mailto:KelvinShepherd@gmail.com) 


