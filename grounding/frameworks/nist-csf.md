# NIST Cybersecurity Framework (CSF) 2.0

Shared knowledge file for the "Security Architect" persona. Researched 2026-09-29. Paraphrased from public NIST sources; short quotes only for definitions.

| Field | Value |
|---|---|
| Full name | The NIST Cybersecurity Framework (CSF) 2.0 |
| Publisher | National Institute of Standards and Technology (NIST), U.S. Department of Commerce |
| Edition / version | 2.0 (NIST CSWP 29). No 2.1 or revision announced as of 2026-09-29 (checked on NIST updates archive) |
| Publication date | 26 February 2024 (CSF 1.0 was 2014, CSF 1.1 was April 2018) |
| URL | https://www.nist.gov/cyberframework ; PDF https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf |
| Licence / usage | U.S. federal government work, not subject to copyright in the United States; free to use and reproduce with attribution. Voluntary framework, not a regulation |
| Date retrieved | 2026-09-29 |

---

## Purpose

A voluntary, outcome-based taxonomy that helps any organisation understand, assess, prioritise and communicate its cybersecurity risk management. It says *what* outcomes to achieve, not *how*; the "how" comes from informative references (SP 800-53, ISO/IEC 27001, CIS Controls and others). Version 2.0 widened scope from critical infrastructure to all organisations and added a Govern function.

## Structure

CSF 2.0 has three components: the **Core**, **Organizational Profiles** and **Tiers**. Supporting online resources (Implementation Examples, Informative References, Quick-Start Guides, Community Profiles) are maintained separately and updated more often than the Core.

### Core: 6 Functions, 22 Categories, 106 Subcategories

Subcategory IDs follow the pattern `FUNCTION.CATEGORY-NN`, for example `GV.OC-01`. Numbering has gaps because 2.0 withdrew or moved some 1.1 items; 1.1 IDs (such as ID.BE, PR.AC, DE.DP) do not map one to one.

#### GV: Govern (new in 2.0; informs how the other five are carried out)
| ID | Category | Explanation |
|---|---|---|
| GV.OC | Organizational Context | Mission, stakeholders, legal and contractual obligations and dependencies that shape cyber risk decisions. |
| GV.RM | Risk Management Strategy | Risk appetite and tolerance, priorities and assumptions, and how cyber risk ties into enterprise risk management. |
| GV.RR | Roles, Responsibilities, and Authorities | Leadership accountability, assigned roles, resourcing, and cybersecurity in HR practices. |
| GV.PO | Policy | Policy established from context and strategy, communicated, enforced and reviewed. |
| GV.OV | Oversight | Results of the risk strategy are reviewed and used to adjust it. |
| GV.SC | Cybersecurity Supply Chain Risk Management | C-SCRM programme: supplier criticality, requirements in contracts, due diligence, monitoring and offboarding. |

#### ID: Identify
| ID | Category | Explanation |
|---|---|---|
| ID.AM | Asset Management | Inventories of hardware, software, services, data and data flows, prioritised by criticality. |
| ID.RA | Risk Assessment | Vulnerabilities, threat intelligence, likelihood and impact are understood and risk responses chosen. |
| ID.IM | Improvement | Lessons from assessments, exercises and operations feed improvements across all Functions (new in 2.0). |

#### PR: Protect
| ID | Category | Explanation |
|---|---|---|
| PR.AA | Identity Management, Authentication, and Access Control | Identities and credentials managed; access authorised on least privilege and separation of duties. |
| PR.AT | Awareness and Training | Staff given the knowledge and skills for their security-relevant roles. |
| PR.DS | Data Security | Confidentiality, integrity and availability of data at rest, in transit and in use. |
| PR.PS | Platform Security | Secure configuration, maintenance and integrity of hardware, software and services, including secure software development. |
| PR.IR | Technology Infrastructure Resilience | Architecture and capacity so networks and environments withstand and recover from disruption. |

#### DE: Detect
| ID | Category | Explanation |
|---|---|---|
| DE.CM | Continuous Monitoring | Assets, networks, personnel activity and external providers monitored for anomalies and indicators of compromise. |
| DE.AE | Adverse Event Analysis | Anomalies and events analysed, correlated and escalated to incident declaration. |

#### RS: Respond
| ID | Category | Explanation |
|---|---|---|
| RS.MA | Incident Management | Response plans executed; incidents triaged, categorised, prioritised and escalated. |
| RS.AN | Incident Analysis | Investigation to establish root cause, scope and integrity of evidence. |
| RS.CO | Incident Response Reporting and Communication | Internal and external stakeholders (including regulators) notified as required. |
| RS.MI | Incident Mitigation | Incidents contained and eradicated. |

#### RC: Recover
| ID | Category | Explanation |
|---|---|---|
| RC.RP | Incident Recovery Plan Execution | Restoration activities performed, integrity of restored assets verified, end of recovery declared. |
| RC.CO | Incident Recovery Communication | Recovery status and public messaging coordinated. |

### Organizational Profiles

A Profile describes an organisation's current and/or desired posture in terms of Core outcomes.
- **Current Profile**: outcomes currently achieved (or attempted) and to what degree.
- **Target Profile**: outcomes prioritised for the future, reflecting anticipated threats, obligations and technology change.
- **Community Profile**: a baseline built for a sector, use case or technology, which organisations can adopt as a starting Target Profile. Published examples include ransomware (IR 8374 Rev 1), transit (IR 8576), EV fast charging (IR 8473) and a semiconductor manufacturing draft (IR 8546).
- Gap analysis between Current and Target drives an action plan (NIST suggests a POA&M style plan).

### Tiers (rigour of governance and management practices, not maturity levels)
| Tier | Name | Gist |
|---|---|---|
| 1 | Partial | Ad hoc, reactive, limited awareness of cyber risk. |
| 2 | Risk Informed | Management approves practices, but not organisation-wide policy. |
| 3 | Repeatable | Formally approved, organisation-wide, regularly updated practices. |
| 4 | Adaptive | Practices adapt from lessons learned and predictive indicators; cyber risk part of culture. |

NIST positions Tiers as context for the Profile, and says moving up is warranted only when it cost-effectively reduces risk.

### Related NIST resources current as of 2026-09-29
- **Cyber AI Profile** (NIST IR 8596), preliminary draft released 16 December 2025, organised by three focus areas (Secure AI systems, Defend with AI, Thwart AI-enabled attacks) across the six Functions. Comments closed 30 January 2026; workshop January 2026; still in development, no final date announced.
- **Quick-Start Guides**: SP 1308 (CSF with ERM and workforce), SP 1347 (Informative References) final; SP 1353 "Using Artificial Intelligence" in draft, comments open to 15 October 2026 (per NIST updates archive; unverified beyond that page).
- **Online Informative References** keep being added, for example a mapping of an LLM Top 10 list to CSF 2.0 (2026).
- Related: SP 800-221A (ICT risk and ERM), SP 800-53 Rev 5 control catalogue as the main federal control reference.

## How a practitioner applies it in a design review

1. **Scope and context (GV.OC, GV.RM).** Confirm the business mission of the system, obligations (regulatory, contractual) and the risk appetite that applies. Record assumptions.
2. **Pick the Target Profile.** Start from a Community Profile if one fits (for example ransomware, or the Cyber AI Profile draft for an AI feature), then tailor the subcategories relevant to this system.
3. **Map the design to the Core.** For each relevant subcategory, note which design element delivers it (for example PR.AA-05 access permissions via the IdP and policy engine; PR.DS-02 data in transit via mTLS; DE.CM-09 runtime monitoring via EDR and cloud logs).
4. **Build the Current Profile for the design**, marking each subcategory as met, partial or gap, with evidence (diagram, config, control ID from SP 800-53 or ISO 27001 via informative references).
5. **Check the less visible Functions.** Design reviews tend to over-weight Protect. Explicitly test GV.SC (third parties and SaaS dependencies), DE (can we see misuse?), RS and RC (can we contain and restore this system, with what RTO and RPO?).
6. **Prioritise gaps by risk**, using the threat model output (see threat-modelling.md) for likelihood and impact.
7. **Record an action plan** with owners and dates, and feed lessons into ID.IM.
8. **Communicate upward** in CSF language: Functions and categories are the vocabulary boards and regulators increasingly recognise.

## Limits and critiques

- **Outcomes, not controls.** It tells you what to achieve, not how. Without an informative reference (SP 800-53, ISO 27001, CIS) teams can declare outcomes "met" loosely.
- **Not an architecture method.** It does not describe components, trust boundaries or data flows; it must be paired with a design method (SABSA, zero trust reference architectures) and a threat modelling method.
- **Not a maturity model.** Tiers are often misused as maturity scores; NIST explicitly says they are not. Many "CSF maturity" assessments are vendor or consultancy constructs.
- **Self-assessment bias.** Profiles are only as honest as the evidence behind them; no certification scheme exists.
- **Breadth versus depth.** 106 subcategories are high level; some areas (cloud-native, AI, OT) need Community Profiles or other standards for usable depth. The Cyber AI Profile is still draft.
- **U.S. federal origin.** Widely used internationally, but EU organisations often need to map to NIS2, DORA or ISO 27001 as the compliance anchor.
- **1.1 to 2.0 renumbering** breaks older mappings and tooling; check that any mapping you inherit is to 2.0.

## Relationships

- **Zero trust (SP 800-207, SP 1800-35).** ZTA is one way to realise many PR.AA, PR.DS, PR.IR and DE.CM outcomes. SP 1800-35 Volume E maps its builds to CSF and SP 800-53.
- **Threat modelling (STRIDE, PASTA, LINDDUN, four questions).** Supplies the ID.RA input (what can go wrong, how likely, how bad) that justifies Target Profile priorities. A threat model is itself evidence for ID.RA and PR.PS (secure development).
- **SABSA.** SABSA's contextual layer and business attributes answer GV.OC and GV.RM questions in more depth; CSF subcategories can be used as a control-objective catalogue at SABSA's logical layer. SABSA gives traceability that CSF lacks.
- **MAESTRO (CSA, 2025, agentic AI threat modelling).** MAESTRO identifies agentic AI threats layer by layer; the resulting risks and mitigations can be expressed as CSF outcomes, and aligned with the Cyber AI Profile draft focus area "Secure".
- **TOGAF and Zachman.** CSF is not an enterprise architecture framework. In TOGAF it fits as a requirements and compliance input (Preliminary phase, Requirements Management, Phase G governance). Zachman has no security row or column; CSF outcomes can populate the "Why" (motivation) column.

## Sources

| # | URL | Title | Date |
|---|---|---|---|
| 1 | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf | The NIST Cybersecurity Framework (CSF) 2.0, NIST CSWP 29 | 2024-02-26 |
| 2 | https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20 | NIST publication page for CSF 2.0 | 2024 |
| 3 | https://www.nist.gov/cyberframework/updates-archive | CSF Updates Archive (Quick-Start Guides, Community Profiles, Cyber AI Profile events) | retrieved 2026-09-29 |
| 4 | https://csrc.nist.gov/pubs/ir/8596/iprd | NIST IR 8596 (Initial Preliminary Draft), Cybersecurity Framework Profile for Artificial Intelligence | 2025-12-16 |
| 5 | https://www.nist.gov/news-events/news/2025/12/draft-nist-guidelines-rethink-cybersecurity-ai-era | Draft NIST Guidelines Rethink Cybersecurity for the AI Era | 2025-12 |
| 6 | https://www.nist.gov/cyberframework | NIST Cybersecurity Framework home | retrieved 2026-09-29 |

Note: the 22 category IDs, the four Tier names and the 26 February 2024 date were checked against the text of CSWP 29 on 2026-09-29. The count of 106 subcategories is widely reported and consistent with the published Core but was not recounted. The SP 1353 comment deadline comes from a summarised fetch of the updates archive and was not cross-checked on the SP 1353 page.
