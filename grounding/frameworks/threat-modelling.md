# Threat Modelling: Four Questions, STRIDE, PASTA, LINDDUN, Attack Trees and the Threat Modeling Manifesto

Shared knowledge file for the "Security Architect" persona. Researched 2026-09-29. Paraphrased from public sources; short quotes only for definitions.

| Field | Value |
|---|---|
| Full name | Threat modelling methods: the four-question frame; STRIDE (Microsoft); PASTA (Process for Attack Simulation and Threat Analysis); LINDDUN (privacy threat modelling); attack trees; Threat Modeling Manifesto |
| Publisher | Four questions: an independent threat modelling practitioner and consultancy, now widely adopted (including by the Threat Modeling Manifesto). STRIDE: Microsoft. PASTA: VerSprite. LINDDUN: DistriNet research unit, KU Leuven. Attack trees: popularised in the security literature in the late 1990s. Manifesto: a group of 15 practitioners |
| Edition / version | No versioned standard. Manifesto has a single edition with a later companion "Capabilities" page. LINDDUN current family: GO, PRO and MAESTRO (MAESTRO details marked forthcoming on linddun.org as of 2026-09-29) |
| Publication date | STRIDE: 1 April 1999 (internal Microsoft paper "The Threats to Our Products", made public 2009). Four questions: *Threat Modeling: Designing for Security* (Wiley, 2014); whitepaper "Understanding the Four Question Framework" (Nov 2024). PASTA: book *Risk Centric Threat Modeling* (Wiley, 2015). Attack trees: Dr. Dobb's Journal, December 1999 (from recall, unverified on 2026-09-29). Manifesto: 17 November 2020 |
| URL | https://www.threatmodelingmanifesto.org/ ; https://linddun.org/ ; https://versprite.com/blog/what-is-pasta-threat-modeling/ |
| Licence / usage | Manifesto: Creative Commons Attribution 4.0 International. Four-question frame: freely usable (its originator encourages reuse; exact licence not verified). STRIDE and attack trees: openly described concepts. PASTA: methodology described in a copyrighted book; VerSprite sells services. LINDDUN: freely available from KU Leuven; explicit licence not stated on pages fetched (unverified) |
| Date retrieved | 2026-09-29 |

---

## Purpose

Threat modelling, as the Manifesto defines it, means analysing models of a system to surface security and privacy concerns. It is done early and repeatedly so design decisions account for how the system can be attacked or misused. The four questions give the frame; STRIDE, PASTA, LINDDUN and attack trees are ways of answering the second question ("what can go wrong?") with different emphases.

## Structure

### The four-question frame
| ID | Question | What it produces |
|---|---|---|
| Q1 | What are we working on? | A model of the system: usually a data flow diagram with trust boundaries, or a sequence or swimlane diagram. |
| Q2 | What can go wrong? | Threats, elicited with a structure such as STRIDE, LINDDUN, attack trees or kill chains. |
| Q3 | What are we going to do about it? | A response per threat: mitigate, eliminate, transfer or accept, tracked as work items. |
| Q4 | Did we do a good job? | Retrospective check of the model, threats and mitigations, and of the process itself. |

The originator stresses that the exact wording is deliberate and warns against rephrasing. The Manifesto authors deliberately use "Did we do a good **enough** job?" for Q4 to focus on sufficiency rather than an undefined ideal. These are a frame, not a methodology: any method can sit inside them.

### STRIDE (Microsoft, 1999)
| ID | Threat | Property violated | Typical mitigation family |
|---|---|---|---|
| S | Spoofing | Authentication | Strong authentication, mutual TLS, signed tokens |
| T | Tampering | Integrity | Signing, hashing, access control on writes, input validation |
| R | Repudiation | Non-repudiation | Tamper-evident audit logs, signatures |
| I | Information disclosure | Confidentiality | Encryption, access control, data minimisation |
| D | Denial of service | Availability | Rate limiting, quotas, redundancy, autoscaling |
| E | Elevation of privilege | Authorisation | Least privilege, sandboxing, authorisation checks |

Common variants: **STRIDE-per-element** (which categories apply to each DFD element type: external entity, process, data store, data flow) and **STRIDE-per-interaction** (threats per flow across a trust boundary). Microsoft adopted it into its SDL; the Microsoft Threat Modeling Tool and OWASP Threat Dragon both use it.

### PASTA (VerSprite; book 2015)
Risk-centric and attacker-centric, seven stages:
| Stage | Name | Gist |
|---|---|---|
| P1 | Define business objectives | Business impact, compliance, risk appetite. |
| P2 | Define technical scope | Components, dependencies, infrastructure. |
| P3 | Decompose the application | DFDs, trust boundaries, entry points, actors. |
| P4 | Threat analysis | Threat intelligence and likely attack scenarios. |
| P5 | Vulnerability and weakness analysis | Map known weaknesses (CWE, CVE, test findings) to the threats. |
| P6 | Attack modelling | Attack trees and simulated attack paths. |
| P7 | Risk and impact analysis | Residual risk, business impact, prioritised countermeasures. |
Heavier than STRIDE; suits high-value systems where business impact justification matters.

### LINDDUN (KU Leuven DistriNet; privacy)
| ID | Threat category | Gist |
|---|---|---|
| L | Linking | Associating data or actions to learn more about a person or group. |
| I | Identifying | Learning someone's identity through leaks, deduction or inference. |
| N | Non-repudiation | Being able to attribute a claim to a person when they should be deniable. |
| D | Detecting | Inferring someone's involvement just by observation. |
| D | Data disclosure | Excessive collection, storage, processing or sharing of personal data. |
| U | Unawareness and unintervenability | Not informing, involving or empowering individuals. |
| N | Non-compliance | Deviation from data protection law, standards and good practice. |
Process: model the system (DFD), elicit threats, manage threats (prioritise, apply privacy-enhancing technologies). Variants: **LINDDUN GO** (card deck for lightweight team sessions), **LINDDUN PRO** (systematic, per DFD interaction), **LINDDUN MAESTRO** (model-driven, richer system description; not to be confused with CSA MAESTRO). Note the tension with STRIDE: non-repudiation is a security goal in STRIDE and a privacy threat in LINDDUN.

### Attack trees
A goal-oriented decomposition: the attacker's goal is the root, child nodes are ways to achieve it, combined with AND or OR. Leaves can carry cost, skill, detectability or probability to find the cheapest or most likely paths. Good for high-value assets, for communicating with non-specialists and for testing mitigation coverage; can grow unwieldy and depend on the author's imagination. Related: kill chains and MITRE ATT&CK for operational threat realism.

### Threat Modeling Manifesto (17 November 2020, CC BY 4.0)
Written by a working group of 15 threat modelling practitioners.
- **Values** (X over Y, paraphrased): a culture of finding and fixing design issues over checkbox compliance; people and collaboration over processes and tools; a journey of understanding over a security or privacy snapshot; doing threat modelling over talking about it; continuous refinement over a single delivery.
- **Principles** (paraphrased): the best use is to improve security and privacy through early and frequent analysis; align with the organisation's development practices and follow design changes in iterations scoped to manageable parts; outcomes are meaningful when they are of value to stakeholders; dialogue is key to shared understanding, while documentation records it and enables measurement.
- **Patterns**: systematic approach; informed creativity; varied viewpoints; useful toolkit; theory into practice.
- **Anti-patterns**: hero threat modeller; admiration for the problem (analysing without acting); tendency to overfocus (on one aspect or threat); the perfect representation (chasing a single perfect diagram).
- A companion **Capabilities** page lists organisational capabilities for a threat modelling programme (date not verified).

## How a practitioner applies it in a design review

1. **Q1, model.** Get or draw a DFD at the right level: actors, processes, data stores, flows, and trust boundaries (network, identity, tenant, privilege, third party, model or agent boundary). Note data classification on each store and flow.
2. **Choose the lens for Q2.** STRIDE-per-element as a default; add LINDDUN GO where personal data is processed; add attack trees for the top one or two crown-jewel goals; use PASTA when the business needs a risk-quantified justification; use MAESTRO layers for agentic AI components.
3. **Elicit threats** per element or flow crossing a boundary, with varied viewpoints (developer, operator, product, privacy, red team). Record each as "actor, action, asset, impact".
4. **Q3, respond.** For each threat pick mitigate, eliminate (remove the feature or data), transfer, or accept with a named owner. Tie mitigations to concrete controls (and CSF 2.0 outcomes or zero trust components) and file them as backlog items.
5. **Prioritise** by likelihood and impact (simple High/Medium/Low, or CVSS-like, or PASTA stage 7 for business impact).
6. **Q4, check.** Did every trust boundary get examined? Are mitigations tested (unit tests, abuse cases, pen test scope)? Is the model current with the design? Hold a brief retrospective on the process.
7. **Iterate** on each significant design change rather than one big upfront model, per the Manifesto.

## Limits and critiques

- **STRIDE** is a mnemonic, not a completeness guarantee; it is weak on business logic abuse, supply chain, privacy and AI-specific threats (prompt injection, model extraction, data poisoning, goal misalignment), and can produce long unprioritised lists.
- **PASTA** is heavyweight and depends on skilled facilitators and threat intelligence; hard to run per sprint.
- **LINDDUN** targets privacy only; its category list was revised over time, so older materials may use different names.
- **Attack trees** reflect the imagination and bias of their authors; they scale poorly without tooling.
- **Four questions** are deliberately method-agnostic, so quality depends on the method chosen for Q2 and on facilitation.
- **General**: models drift out of date; outputs often lack a link to business risk (which SABSA or CSF can supply); "threat modelling theatre" when done for compliance; tools that auto-generate threats can flood teams with generic findings.
- The Manifesto is a values statement, not a method; it does not tell you how to model.

## Relationships

- **NIST CSF 2.0.** Threat model output is evidence for ID.RA (risk assessment) and feeds Target Profile priorities; secure development practices sit under PR.PS. Mitigations map to CSF outcomes.
- **Zero trust (SP 800-207).** Trust boundaries in the DFD are where PEPs belong; STRIDE Spoofing and Elevation of Privilege threats map to identity and authorisation controls in the PDP and PEP. 800-207 section 5 is itself a threat list for ZTA components.
- **SABSA.** SABSA's risk and opportunity management sits at the conceptual and logical layers; a threat model supplies the threat and vulnerability analysis there, while SABSA business attributes give the "so what" that STRIDE lacks. PASTA stage 1 is conceptually close to SABSA's contextual layer.
- **MAESTRO (CSA, February 2025).** "Multi-Agent Environment, Security, Threat, Risk, and Outcome": a seven-layer reference for agentic AI (Foundation Models; Data Operations; Agent Frameworks; Deployment and Infrastructure; Evaluation and Observability; Security and Compliance, a vertical layer; Agent Ecosystem). It explicitly builds on STRIDE, PASTA and LINDDUN, arguing they lack AI-specific and autonomy-related categories, and adds layer-specific plus cross-layer threat analysis (supply chain, lateral movement, privilege escalation, goal misalignment cascades). In practice: use the four questions as the frame, MAESTRO layers to decompose the agentic system in Q1, and STRIDE plus MAESTRO's AI threat catalogue in Q2.
- **TOGAF and Zachman.** Threat modelling is a design-time activity that fits TOGAF Phases B to D (and risk assessment in the Security Architecture guidance) and Phase G governance checks; in Zachman terms it examines the How (process) and Where (network) columns at the Designer row, informed by the Why column.

## Sources

| # | URL | Title | Date |
|---|---|---|---|
| 1 | https://www.threatmodelingmanifesto.org/ | Threat Modeling Manifesto | 2020-11-17 |
| 2 | https://www.wiley.com/en-us/Threat+Modeling%3A+Designing+for+Security-p-9781118809990 | Threat Modeling: Designing for Security (Wiley) | 2014 |
| 3 | https://www.microsoft.com/security/blog/2009/08/27/the-threats-to-our-products/ | "The Threats to Our Products", Microsoft Security Blog (republication of 1999 paper) | 2009-08-27 |
| 4 | https://versprite.com/blog/what-is-pasta-threat-modeling/ | Benefits of PASTA Threat Modeling: Why the 7 Steps Work, VerSprite | n.d. |
| 5 | https://www.wiley.com/en-us/Risk+Centric+Threat+Modeling:+Process+for+Attack+Simulation+and+Threat+Analysis-p-9780470500965 | Risk Centric Threat Modeling: Process for Attack Simulation and Threat Analysis (Wiley) | 2015 |
| 6 | https://linddun.org/threat-types/ | LINDDUN threat types, KU Leuven DistriNet | retrieved 2026-09-29 |
| 7 | https://linddun.org/ | LINDDUN privacy threat modeling (GO, PRO, MAESTRO) | retrieved 2026-09-29 |
| 8 | https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro | Agentic AI Threat Modeling Framework: MAESTRO, Cloud Security Alliance | 2025-02-06 |
| 9 | https://github.com/CloudSecurityAlliance/MAESTRO | CloudSecurityAlliance/MAESTRO repository | retrieved 2026-09-29 |
| 10 | https://owasp.org/www-community/Threat_Modeling | OWASP Threat Modeling | n.d. |

Unverified items: attack trees publication date (December 1999, from recall); exact licence of the four-question materials and of LINDDUN; date of the Manifesto Capabilities page.
