# Lone Star Logistics — GRC Portfolio Case Study

An applied governance, risk, and compliance portfolio covering cyber risk assessment, ISO/IEC 27001 readiness, supplier due diligence, and a TX-RAMP practice mapping. NIST CSF v2.0 informs the portfolio alongside framework-specific assessments.

> **Scenario boundary:** Lone Star Logistics and Atlas Cloud Systems are fictional. Assessment results, supplier evidence, and the TX-RAMP mapping are simulated and are not claims of certification, authorization, or operating effectiveness. The Cisco Packet Tracer network lab and its troubleshooting exercise are real portfolio work.

## Start Here

- [Study and interview guide](MY_GRC_PROJECTS_STUDY_INTERVIEW_BOOK.md)
- [Cyber risk assessment](projects/01-risk-assessment/)
- [ISO 27001 gap assessment](projects/02-iso27001-gap-assessment/)
- [Third-party risk assessment](projects/03-third-party-risk/)
- [TX-RAMP practice mapping](projects/04-tx-ramp-mapping/)
- [Purview DLP & privacy lab](purview-dlp-privacy/)

## About This Project

This repository simulates a full GRC program lifecycle for **Lone Star Logistics**, a fictitious 3PL/freight logistics company (~450 employees) with an Austin headquarters, a Round Rock sales office, and a San Marcos warehouse. Rather than treating policy, risk, and technical validation as separate exercises, this portfolio demonstrates a closed loop between them:

1. **Policy establishes the standard.**
2. **Risk analysis identifies where reality falls short of that standard.**
3. **Technical auditing and incident response verify and enforce it.**

The underlying network architecture referenced throughout (`NETWORK_ARCHITECTURE.md`) is based on a real Cisco Packet Tracer lab build — the routing, DHCP relay behavior, and the diagnosed connectivity incident are genuine, not hypothetical.

Projects 01–03 were inspired by the “GRC Simplified, Episode 08” post by Pruthviraj Dharmraj Patil on building GRC portfolio projects without work experience. The scope, content, and validation tooling beyond that template are my own.

Built with AI assistance (GitHub Copilot and Claude) for drafting and code. I set the scope and reviewed the output.

## GRC Portfolio Architecture

The diagram maps the portfolio's GRC program, assessments, technical assurance, framework mapping, and artifact validation. Click a node to open its corresponding repository artifact.

```mermaid
flowchart TD

subgraph group_program["GRC Program"]
  node_policies["Program policies"]
  node_access_policy["Access policy"]
  node_incident_plan["Incident plan"]
  node_vendor_policy["Vendor policy"]
  node_incident_register["Troubleshooting incident"]
end

subgraph group_assess["Assessments"]
  node_risk_register["Enterprise risk register<br/>[risk-register.md]"]
  node_risk_project["Cyber risk assessment"]
  node_iso_project["ISO gap assessment"]
  node_supplier_project["Supplier due diligence"]
  node_supplier_rules["Supplier scoring rules"]
end

subgraph group_technical["Technical Assurance"]
  node_network["Network architecture"]
  node_hardening["Host hardening audit"]
  node_audit_results["Audit checklist and results"]
end

subgraph group_mapping["Framework Mapping"]
  node_tx_project["TX-RAMP practice"]
  node_tx_crosswalk["Family readiness crosswalk"]
  node_tx_controlmap["Control-level mappings"]
  node_purview["Purview DLP & privacy lab"]
end

subgraph group_validation["Artifact Validation"]
  node_portfolio_validator["Portfolio validator"]
  node_supplier_validator["Decision validator"]
  node_crosswalk_validator["Crosswalk validator"]
  node_tx_validator["Control map validator"]
  node_purview_validator["Purview validator"]
end

node_engineer(("Portfolio reader"))

node_engineer -->|"explores"| node_risk_project
node_engineer -->|"explores"| node_iso_project
node_engineer -->|"explores"| node_supplier_project
node_engineer -->|"explores"| node_tx_project
node_engineer -->|"explores"| node_purview
node_policies -->|"includes"| node_access_policy
node_policies -->|"includes"| node_incident_plan
node_policies -->|"includes"| node_vendor_policy
node_risk_project -->|"records risks"| node_risk_register
node_network -->|"incident context"| node_incident_register
node_incident_plan -->|"formalizes response"| node_incident_register
node_access_policy -->|"guides checks"| node_hardening
node_hardening -.->|"produces audit"| node_audit_results
node_supplier_rules -->|"sets decision rules"| node_supplier_project
node_portfolio_validator -->|"validates artifacts"| node_risk_project
node_portfolio_validator -->|"validates artifacts"| node_iso_project
node_portfolio_validator -->|"validates artifacts"| node_supplier_project
node_supplier_validator -->|"checks decision"| node_supplier_project
node_crosswalk_validator -->|"checks crosswalk"| node_tx_crosswalk
node_tx_validator -->|"checks mappings"| node_tx_controlmap
node_purview_validator -->|"checks lab"| node_purview
node_tx_project -->|"includes"| node_tx_crosswalk
node_tx_project -->|"includes"| node_tx_controlmap

click node_policies "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/tree/main/policies"
click node_access_policy "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/policies/access-control-policy.md"
click node_incident_plan "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/policies/incident-response-plan.md"
click node_vendor_policy "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/policies/vendor-risk-management-policy.md"
click node_risk_register "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/risk-register.md"
click node_risk_project "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/tree/main/projects/01-risk-assessment"
click node_iso_project "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/tree/main/projects/02-iso27001-gap-assessment"
click node_supplier_project "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/tree/main/projects/03-third-party-risk"
click node_supplier_rules "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/projects/03-third-party-risk/scoring-thresholds.md"
click node_tx_project "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/tree/main/projects/04-tx-ramp-mapping"
click node_tx_crosswalk "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/projects/04-tx-ramp-mapping/control-family-crosswalk.csv"
click node_tx_controlmap "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/projects/04-tx-ramp-mapping/control-mapping.csv"
click node_network "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/NETWORK_ARCHITECTURE.md"
click node_hardening "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/hardening-audit/hardening_auditor.py"
click node_audit_results "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/tree/main/hardening-audit"
click node_incident_register "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/INCIDENT_RESPONSE_REGISTER.md"
click node_portfolio_validator "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/projects/01-risk-assessment/validate_portfolio.py"
click node_supplier_validator "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/projects/03-third-party-risk/validate_decision.py"
click node_crosswalk_validator "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/projects/04-tx-ramp-mapping/validate_crosswalk.py"
click node_purview "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/tree/main/purview-dlp-privacy"
click node_purview_validator "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/purview-dlp-privacy/validate_purview.py"
click node_tx_validator "https://github.com/shepdogg6t7-glitch/lone-star-logistics-grc-portfolio/blob/main/projects/04-tx-ramp-mapping/validate_tx_ramp.py"

classDef toneNeutral fill:#f8fafc,stroke:#334155,stroke-width:1.5px,color:#0f172a
classDef toneBlue fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#172554
classDef toneAmber fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#78350f
classDef toneMint fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#14532d
classDef toneRose fill:#ffe4e6,stroke:#e11d48,stroke-width:1.5px,color:#881337
classDef toneIndigo fill:#e0e7ff,stroke:#4f46e5,stroke-width:1.5px,color:#312e81
classDef toneTeal fill:#ccfbf1,stroke:#0f766e,stroke-width:1.5px,color:#134e4a

class node_policies,node_access_policy,node_incident_plan,node_vendor_policy,node_incident_register toneBlue
class node_risk_register,node_risk_project,node_iso_project,node_supplier_project,node_supplier_rules toneAmber
class node_network,node_hardening,node_audit_results toneMint
class node_tx_project,node_tx_crosswalk,node_tx_controlmap toneRose
class node_purview toneTeal
class node_portfolio_validator,node_supplier_validator,node_crosswalk_validator,node_tx_validator,node_purview_validator,node_engineer toneIndigo
```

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
| `purview-dlp-privacy/` | Simulated data classification/privacy policy, custom 3PL SIT XML package, PowerShell deployment script, and Purview label/DLP design lab (not deployed; GDPR/CCPA mapping) |

## Portfolio Projects

**Study guide:** [My GRC Projects — Study & Interview Book](MY_GRC_PROJECTS_STUDY_INTERVIEW_BOOK.md)

| Project | Demonstrated Skill | Key Artifact |
|---|---|---|
| [01 — Cyber Risk Assessment](projects/01-risk-assessment/) | Risk identification, scoring, treatment planning, and CI validation of portfolio artifacts | [Risk register](projects/01-risk-assessment/risk-register.csv) |
| [02 — ISO 27001 Gap Assessment](projects/02-iso27001-gap-assessment/) | ISMS gap analysis, control testing, and remediation planning | [Gap assessment](projects/02-iso27001-gap-assessment/gap-assessment.csv) |
| [03 — Third-Party Risk](projects/03-third-party-risk/) | Supplier tiering, questionnaire review, evidence validation, and due diligence | [Supplier assessment](projects/03-third-party-risk/supplier-assessment.md) |
| [04 — TX-RAMP Mapping](projects/04-tx-ramp-mapping/) | Family readiness crosswalk and permissive control-level practice mapping for a fictional Level 2 scenario | [Family crosswalk](projects/04-tx-ramp-mapping/control-family-crosswalk.csv) · [Control mapping](projects/04-tx-ramp-mapping/control-mapping.csv) |
| [Purview DLP/Privacy Design Lab](purview-dlp-privacy/) | Proposed data classification, 4-tier sensitivity labeling, custom 3PL SITs, and DLP rule design for GDPR/CCPA; configuration lab only | [Policy](purview-dlp-privacy/policies/data-classification-privacy-policy.md) · [Label schema](purview-dlp-privacy/configs/sensitivity-labels.json) · [Custom SITs](purview-dlp-privacy/custom-3pl-sits.xml) · [DLP rules](purview-dlp-privacy/configs/dlp-policy-rules.yaml) · [PowerShell script](purview-dlp-privacy/New-3PLDLPPolicies.ps1) |

## Framework Mapping

The portfolio uses **NIST CSF v2.0** as a primary organizing reference, with project-specific mappings to ISO/IEC 27001:2022 Annex A, NIST SP 800-53 Rev. 5, CIS Controls v8, and TX-RAMP. Framework references are scoped to each deliverable; this is not a formal assessment or certification.

## About Me

I'm building toward a career in GRC and cybersecurity, with a focus on bridging policy with technical reality — this portfolio reflects that approach. I'm drawn to the field because compliance frameworks like NIST CSF only matter if they're actually enforced and verified on the ground, which is why every deliverable here pairs a policy or risk document with a technical artifact that proves or tests it. I built the underlying network in Cisco Packet Tracer, then diagnosed and resolved a real inter-site routing failure within it — and worked backward from that incident to show how it would be handled in a formal GRC context.

**Contact:** [LinkedIn](https://www.linkedin.com/in/kelvin-shepherd-423a7a15/) · [KelvinShepherd@gmail.com](mailto:KelvinShepherd@gmail.com) 


