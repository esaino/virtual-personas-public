# NIST AI Risk Management Framework, Generative AI Profile, and Adversarial ML Taxonomy

Shared knowledge file for the "AI Security Specialist" persona. Researched 2026-09-29. Paraphrased from NIST publications; short quotes only where marked.

| Field | Value |
|---|---|
| Full name | (a) Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1; (b) AI RMF: Generative Artificial Intelligence Profile, NIST AI 600-1; (c) Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations, NIST AI 100-2 E2025 |
| Publisher | National Institute of Standards and Technology (NIST), US Department of Commerce |
| Edition / version | (a) 1.0, under revision (no revised text published as of 2026-09-29); (b) initial version; (c) E2025 (supersedes E2023; NIST stated it plans annual updates, but no E2026 edition or draft found) |
| Publication date | (a) 26 January 2023; (b) 26 July 2024; (c) March 2025 (published 24 March 2025) |
| URL | https://www.nist.gov/itl/ai-risk-management-framework ; https://doi.org/10.6028/NIST.AI.600-1 ; https://csrc.nist.gov/pubs/ai/100/2/e2025/final |
| Licence / usage | US federal government works: not subject to copyright in the United States; free to use with attribution. Voluntary guidance, not regulation |
| Date retrieved | 2026-09-29 |

## Purpose

The AI RMF is a voluntary, sector-agnostic framework for managing AI risks to people, organisations and society across the lifecycle. The Generative AI Profile applies it to GenAI-specific risks with suggested actions. AI 100-2 gives a shared vocabulary and taxonomy for attacks on AI systems and their mitigations, used to anchor security discussions.

## Structure

### A. AI RMF 1.0: trustworthiness characteristics (Part 1)

Valid and reliable (the base); safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; fair with harmful bias managed. Security sits inside "secure and resilient", which the RMF distinguishes from safety and privacy.

### B. AI RMF 1.0: Core functions (Part 2), IDs as NIST uses them

| ID | Function | Meaning (paraphrase) | Categories |
|---|---|---|---|
| GOVERN (GV) | Govern | Cross-cutting culture, policies, accountability, roles, workforce, third-party and supply-chain policy. Applies to all other functions. | GOVERN 1 to 6 |
| MAP (MP) | Map | Establish context: intended purpose, users, impacts, AI categorisation, risks and benefits of components including third-party ones. | MAP 1 to 5 |
| MEASURE (MS) | Measure | Analyse, assess, benchmark and monitor risk and trustworthiness with metrics and testing (including security and resilience, MEASURE 2.7). | MEASURE 1 to 4 |
| MANAGE (MG) | Manage | Prioritise and treat risks, manage third-party risk, respond and recover, communicate and monitor after deployment. | MANAGE 1 to 4 |

Subcategories are cited as, for example, "GOVERN 6.1" or "MEASURE 2.7". The companion AI RMF Playbook (AI Resource Center) gives suggested actions per subcategory. Profiles tailor the core to a use case or sector.

### C. Generative AI Profile (NIST AI 600-1): 12 GenAI risks

Suggested actions are numbered per core subcategory, for example "GV-1.1-001" or "MS-2.7-001".

| # | Risk | Meaning (paraphrase) |
|---|---|---|
| 1 | CBRN Information or Capabilities | Easier access to chemical, biological, radiological or nuclear weapon knowledge. |
| 2 | Confabulation | Confident, false output (hallucination). |
| 3 | Dangerous, Violent, or Hateful Content | Generation of violent, inciting or hateful material. |
| 4 | Data Privacy | Leakage, re-identification or unauthorised use of personal data. |
| 5 | Environmental Impacts | Energy and resource cost of training and inference. |
| 6 | Harmful Bias and Homogenization | Amplified bias; loss of diversity from over-reliance on few models. |
| 7 | Human-AI Configuration | Over-reliance, anthropomorphism, automation bias, poor human-AI arrangements. |
| 8 | Information Integrity | Lower cost of producing mis- and disinformation at scale. |
| 9 | Information Security | GenAI lowering barriers to offensive cyber, and GenAI systems themselves being attacked (prompt injection, poisoning, exfiltration). |
| 10 | Intellectual Property | Infringement or exposure of protected content. |
| 11 | Obscene, Degrading, and/or Abusive Content | Including CSAM and non-consensual intimate imagery. |
| 12 | Value Chain and Component Integration | Opaque third-party components, data and models across the supply chain. |

### D. NIST AI 100-2 E2025: taxonomy (IDs NISTAML.xx as the report assigns them)

Organised by AI type (Predictive AI vs Generative AI), learning stage (training vs deployment), attacker goals, attacker capabilities and attacker knowledge (white, grey, black box). The report includes an index and glossary.

Attacker objectives (top-level IDs):

| ID | Objective | Meaning (paraphrase) |
|---|---|---|
| NISTAML.01 | Availability breakdown | Degrade or deny the system's service or performance. |
| NISTAML.02 | Integrity violation | Make the system produce attacker-chosen or wrong outputs. |
| NISTAML.03 | Privacy compromise | Extract sensitive information about data, model or users. |
| NISTAML.04 | Misuse enablement | GenAI only: get the system to produce outputs or actions its provider intended to restrict. |
| NISTAML.05 | Supply chain attacks | Compromise via third-party models or components. |

Selected attack classes (sub-IDs):

| ID | Attack | Applies to |
|---|---|---|
| NISTAML.011 / .026 | Model poisoning | PredAI |
| NISTAML.012 | Clean-label poisoning | PredAI |
| NISTAML.013 | Data poisoning | PredAI, GenAI |
| NISTAML.014 | Energy-latency attacks | PredAI |
| NISTAML.015 | Indirect prompt injection | GenAI |
| NISTAML.017 | Time-consuming background tasks (via indirect injection) | GenAI |
| NISTAML.018 | Prompt injection (direct prompting) | GenAI |
| NISTAML.021 | Clean-label backdoor | PredAI |
| NISTAML.022 / .025 | Evasion / Black-box evasion | PredAI |
| NISTAML.023 | Backdoor poisoning | PredAI, GenAI |
| NISTAML.024 | Targeted poisoning | PredAI, GenAI |
| NISTAML.027 | Misaligned outputs | GenAI |
| NISTAML.031 | Model extraction | PredAI |
| NISTAML.032 | Reconstruction | PredAI |
| NISTAML.033 | Membership inference | PredAI, GenAI |
| NISTAML.034 | Property inference | PredAI |
| NISTAML.035 | Prompt extraction | GenAI |
| NISTAML.036 | Leaking information from user interactions | GenAI |
| NISTAML.037 | Training data attacks | GenAI |
| NISTAML.038 | Data extraction | GenAI |
| NISTAML.039 | Compromising connected resources | GenAI |
| NISTAML.051 | Supply chain model poisoning | PredAI, GenAI |

Section 3.5 covers security of agents briefly, noting that agents inherit prompt-injection weaknesses and that tool access raises impact to code execution and data exfiltration; it calls agent security research early-stage and points to benchmarks such as AgentDojo. Section 4 covers open problems, including theoretical limits on adversarial robustness and trade-offs between robustness, accuracy and other attributes.

### E. Related NIST work in progress (cite with status)

- **AI RMF revision**: NIST states AI RMF 1.0 is being revised under the White House AI Action Plan (July 2025). No draft text reviewed.
- **Cyber AI Profile, NIST IR 8596**: CSF 2.0 community profile for AI (securing AI systems, AI-enabled defence, thwarting AI-enabled attacks). Preliminary draft 16 December 2025; an initial public draft is reported on the NCCoE site (date not verified; page blocked the fetch tool). Not final.
- **AI RMF Profile on Trustworthy AI in Critical Infrastructure**: concept note 7 April 2026.
- **SP 800-53 control overlays for AI** (COSAIS): in development (status not verified).

## How a practitioner applies it in a design review

1. **GOVERN**: confirm an accountable owner, risk tolerance, policies for third-party models and data, and incident response for AI. Missing governance is itself a finding.
2. **MAP**: document intended use, users, context, autonomy level, data sources, third-party components and foreseeable misuse. Use AI 600-1's 12 risks as a checklist of GenAI concerns.
3. **Threat model** within MAP: use AI 100-2 attacker goals and capabilities to characterise adversaries; use OWASP, ATLAS and MAESTRO for concrete threats.
4. **MEASURE**: define tests and metrics per risk (red teaming, prompt-injection suites, privacy leakage tests, robustness benchmarks), cite subcategories such as MEASURE 2.7 for security and resilience.
5. **MANAGE**: decide treat, transfer, avoid or accept; set monitoring, rollback and decommission criteria; manage third-party model risk.
6. Record findings against RMF subcategories and AI 600-1 action IDs so the review aligns to a recognised framework for auditors and US customers.

## Limits and critiques

- Voluntary and high-level; describes outcomes, not specific controls or pass/fail criteria. Needs profiles, the Playbook, or other frameworks to become actionable.
- AI RMF 1.0 predates the agentic wave; agent-specific guidance is thin across all three documents. AI 100-2's agent section is short.
- AI 600-1 mixes security, safety, societal and environmental risks; security teams must extract what they own. Its content was drafted under a prior US administration; the ongoing revision may change emphasis (the AI Action Plan asked NIST to remove references to misinformation, DEI and climate; how this affects AI 600-1 is not yet public).
- AI 100-2 is a taxonomy, not a threat model or control set; mitigation guidance is candid that many defences are partial.
- US-centric; no legal force outside procurement or contractual adoption.

## Relationships to the other frameworks

- **OWASP (owasp-llm-agentic.md)**: OWASP entries are practical risk categories that populate MAP and MEASURE; OWASP LLM Top 10 2026 maps to NIST in its appendix.
- **MAESTRO (maestro.md)**: a MAP-phase threat modelling method for agentic systems.
- **MITRE ATLAS (mitre-atlas.md)**: operational technique catalogue complementing AI 100-2's academic taxonomy; useful for MEASURE (red-team design).
- **ISO/IEC 42001 and EU AI Act (ai-governance-regulation.md)**: AI RMF and 42001 are often crosswalked (NIST publishes crosswalks on the AI Resource Center); 42001 is certifiable, the RMF is not. RMF artefacts support AI Act risk management (Article 9) evidence but do not create presumption of conformity.

## Unverified or to confirm

- Exact date of the Cyber AI Profile initial public draft.
- Whether an AI 100-2 E2026 draft exists in a channel not indexed by search.
- Scope and timing of the AI RMF revision.

## Sources

| URL | Title | Date |
|---|---|---|
| https://www.nist.gov/itl/ai-risk-management-framework | AI Risk Management Framework (NIST landing page) | retrieved 2026-09-29 |
| https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10 | Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1 | 2023-01-26 |
| https://airc.nist.gov/airmf-resources/airmf/ | AI RMF on the NIST AI Resource Center (Playbook, crosswalks) | retrieved 2026-09-29 |
| https://doi.org/10.6028/NIST.AI.600-1 | AI RMF: Generative AI Profile, NIST AI 600-1 | 2024-07-26 |
| https://csrc.nist.gov/pubs/ai/100/2/e2025/final | NIST AI 100-2 E2025, Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations | 2025-03 |
| https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf | NIST AI 100-2 E2025 full text (read for index and IDs) | 2025-03 |
| https://www.nist.gov/news-events/news/2025/03/nist-trustworthy-and-responsible-ai-report-adversarial-machine-learning | NIST news: AI 100-2 E2025 release, annual update plan | 2025-03 |
| https://www.nccoe.nist.gov/projects/cyber-ai-profile | Cyber AI Profile project (NCCoE) | retrieved 2026-09-29 |
| https://csrc.nist.gov/pubs/ir/8596/iprd | NIST IR 8596 preliminary draft, Cyber AI Profile | 2025-12-16 |
