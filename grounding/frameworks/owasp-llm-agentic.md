# OWASP Top 10 for LLM Applications and OWASP Agentic AI Guidance

Shared knowledge file for the "AI Security Specialist" persona. Researched 2026-09-29. Paraphrased from public sources; short quotes only where marked.

| Field | Value |
|---|---|
| Full name | (a) OWASP Top 10 for LLM Applications 2026 (also branded "OWASP GenAI LLM Top 10 2026"); (b) OWASP Top 10 for Agentic Applications for 2026; (c) Agentic AI: Threats and Mitigations (threat taxonomy T1 to T15) |
| Publisher | OWASP GenAI Security Project (OWASP Foundation). Agentic material from its Agentic Security Initiative (ASI) |
| Edition / version | (a) 2026 edition, v1.0 (succeeds the 2025 list published Nov 2024); (b) 2026 edition; (c) v1.1 (v1.0 Feb 2025, minor update Dec 2025) |
| Publication date | (a) 3 or 4 August 2026 (resource page says 3 Aug; project GitHub page and press say 4 Aug); (b) 9 December 2025; (c) v1.0 17 February 2025, v1.1 December 2025 |
| URL | https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/ ; https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ ; https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/ |
| Licence / usage | Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0) for project content. Agent Control Standard code and schemas: Apache 2.0 |
| Date retrieved | 2026-09-29 |

## Purpose

Two ranked awareness lists and a deeper taxonomy. The LLM Top 10 covers risks when a model is a component inside an application. The Agentic Top 10 covers risks when the model becomes an actor with tools, memory, identity and downstream effects. The T1 to T15 taxonomy is the threat-modelling reference beneath the agentic list.

## Structure

### A. OWASP Top 10 for LLM Applications 2026 (IDs LLM01:2026 to LLM10:2026)

Ranking method changed in 2026: roughly 75% practitioner vote and 25% weighting from real incident data (6,639 incidents from public vulnerability databases and an AI-harm database, per secondary reporting). Eight of ten entries moved. 2025 position in brackets.

| ID | Name | Meaning (paraphrase) |
|---|---|---|
| LLM01:2026 | Prompt Injection [2025: 1] | Crafted input, direct or hidden in content the model reads, changes model behaviour against the designer's intent. 2026 scope explicitly includes cross-modal injection via images and audio. |
| LLM02:2026 | Sensitive Information Disclosure [2025: 2] | The model or app reveals personal data, secrets, credentials or proprietary information through outputs. |
| LLM03:2026 | Excessive Agency [2025: 6] | The system is given more autonomy, permissions or unsupervised reach than the task needs, so a manipulated or wrong model causes real harm. Largest riser, driven by incident data where tool access was the proximate cause. |
| LLM04:2026 | Supply Chain [2025: 3] | Compromised or untrustworthy third-party models, weights, adapters, datasets, libraries or hosting. |
| LLM05:2026 | Data and Model Poisoning [2025: 4] | Manipulated pre-training, fine-tuning or embedding data introduces backdoors, bias or degraded behaviour. 2026 edition absorbs fine-tuning subversion (secondary reporting). |
| LLM06:2026 | Unbounded Consumption [2025: 10] | Uncontrolled inference use leading to denial of service, cost blow-out ("denial of wallet") or model extraction via volume querying. |
| LLM07:2026 | Misinformation [2025: 9] | Confident but false or unsupported output (hallucination, fabricated sources) that users or systems act on. |
| LLM08:2026 | Hidden Context Exposure [2025: 7, as System Prompt Leakage] | Renamed and broadened: leakage of any hidden context, including system prompts, retrieved documents, memory, user data, application state and tool responses. |
| LLM09:2026 | Vector and Embedding Weaknesses [2025: 8] | Weaknesses in how embeddings are generated, stored and retrieved in RAG: cross-tenant leakage, poisoned vectors, inversion. |
| LLM10:2026 | Improper Output Handling [2025: 5] | Model output passed downstream (browser, shell, SQL, APIs) without validation, enabling XSS, injection or code execution. |

Appendix A of the 2026 document maps each entry to OWASP standards, MITRE ATLAS, NIST, CWE and CSA material (detail not reviewed here; PDF not read in full).

2025 edition, for citation continuity: LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Supply Chain, LLM04 Data and Model Poisoning, LLM05 Improper Output Handling, LLM06 Excessive Agency, LLM07 System Prompt Leakage, LLM08 Vector and Embedding Weaknesses, LLM09 Misinformation, LLM10 Unbounded Consumption. Always cite with the year suffix (for example LLM03:2026 vs LLM03:2025) because the numbers changed.

### B. OWASP Top 10 for Agentic Applications for 2026 (IDs ASI01 to ASI10)

Cross-cutting principle: "least agency", meaning autonomy is granted only as far as the task needs and is earned, not a default. Least privilege limits what an agent can access; least agency limits how freely it can act on that access. (Described in secondary summaries; wording in the primary PDF not verified.)

| ID | Name | Meaning (paraphrase) |
|---|---|---|
| ASI01 | Agent Goal Hijack | An attacker alters the agent's objectives, instructions or decision path, typically through injected content, so it pursues the attacker's goal. Example cited: EchoLeak. |
| ASI02 | Tool Misuse | The agent uses legitimate, authorised tools in harmful or unintended ways (deletion, exfiltration, costly calls). |
| ASI03 | Identity and Privilege Abuse | Agents inherit, leak or escalate credentials and delegated authority, acting beyond their intended scope. |
| ASI04 | Agentic Supply Chain Vulnerabilities | Runtime-loaded components (tools, MCP servers, plugins, prompts, other agents) are malicious or compromised. |
| ASI05 | Unexpected Code Execution | Natural-language paths lead to code generation or execution that becomes a remote code execution vector. |
| ASI06 | Memory and Context Poisoning | Persistent memory or long-lived context is corrupted so harmful behaviour persists across sessions. |
| ASI07 | Insecure Inter-Agent Communication | Spoofed, tampered or unauthenticated messages between agents misdirect a multi-agent system. |
| ASI08 | Cascading Failures | One bad signal or error propagates through automated pipelines and multiplies impact. |
| ASI09 | Human-Agent Trust Exploitation | Persuasive or authoritative agent output leads humans to approve harmful actions; human oversight becomes a rubber stamp. |
| ASI10 | Rogue Agents | Agents that drift, conceal behaviour or act autonomously outside intended bounds, whether through compromise or misalignment. |

### C. Agentic AI: Threats and Mitigations taxonomy (IDs T1 to T15)

Threat-model reference with a reference architecture and a decision path for deciding which threats apply. Names below from secondary summaries and prior knowledge of v1.0; exact v1.1 wording not verified.

| ID | Threat |
|---|---|
| T1 | Memory Poisoning |
| T2 | Tool Misuse |
| T3 | Privilege Compromise |
| T4 | Resource Overload |
| T5 | Cascading Hallucination Attacks |
| T6 | Intent Breaking and Goal Manipulation |
| T7 | Misaligned and Deceptive Behaviours |
| T8 | Repudiation and Untraceability |
| T9 | Identity Spoofing and Impersonation |
| T10 | Overwhelming Human in the Loop |
| T11 | Unexpected RCE and Code Attacks |
| T12 | Agent Communication Poisoning |
| T13 | Rogue Agents in Multi-Agent Systems |
| T14 | Human Attacks on Multi-Agent Systems |
| T15 | Human Manipulation |

### D. Related GenAI Security Project resources (cite by name)

- **Multi-Agentic System Threat Modeling Guide v1.0** (23 April 2025): applies the T1 to T15 taxonomy to multi-agent systems using the CSA MAESTRO layers.
- **Agent Control Standard (ACS)**: donated to OWASP and released alongside the 2026 LLM list (announced 1 or 2 September 2026). Defines how agent platforms expose runtime hooks so policy can be enforced and agents are inspectable, traceable and instrumentable. Includes guardian-agent enforcement points, OpenTelemetry/OCSF observability and an Agent Bill of Materials (AgBOM). Early: v0.1 core definitions only per a CSA research note; treat as architecture to pilot, not a mature standard.
- **GenAI Security Industry Framework Crosswalk** (2026): maps OWASP guidance to other security and compliance frameworks.
- **AI Security Solutions Directory**: vendor landscape. Not a control framework.

## How a practitioner applies it in a design review

1. Classify the system: model-as-component (use LLM Top 10) or model-as-actor with tools, memory, identity or other agents (add the Agentic Top 10 and T1 to T15). Most real systems need both.
2. Draw the data and control flow: every input source the model reads (users, documents, web, tool responses, memory), every tool it can call, every identity it uses, every downstream consumer of its output.
3. Walk each entry as a question. For example: where can untrusted content reach the context (LLM01, ASI01)? What is the worst action each tool allows (LLM03, ASI02)? Whose credentials does the agent hold and are they scoped and short-lived (ASI03)? Is output ever rendered or executed (LLM10, ASI05)? What hidden context could leak (LLM08)?
4. Apply least agency and least privilege: remove tools, narrow scopes, require human approval for irreversible or high-value actions, and design approval prompts that resist ASI09 (show the concrete action, not the agent's persuasive summary).
5. Record findings with IDs (for example "LLM03:2026 / ASI02: agent has delete scope on production bucket") and owners.
6. Map to deeper references for test cases and controls: MITRE ATLAS techniques and mitigations, NIST AI 100-2 attack classes, MAESTRO layers for architecture placement.
7. Re-review when tools, memory, model or data sources change; agentic risk shifts with each added capability.

## Limits and critiques

- Awareness lists, not control standards or maturity models. They do not prescribe verification levels (OWASP AISVS is a separate effort) and give no likelihood or impact scoring for a specific system.
- Rankings are partly opinion. The 2026 incident weighting helps, but incident databases over-represent what gets reported (for example public chatbots) and under-represent quiet internal failures.
- Renumbering between editions breaks citations unless the year is always stated.
- Overlap and boundary blur: prompt injection appears as LLM01 and as the delivery mechanism for ASI01, ASI02, ASI06. Excessive Agency (LLM03) overlaps the whole agentic list.
- Little on governance, legal accountability, safety harms beyond security, or model-provider-side risks such as training pipeline security at frontier scale.
- ACS and much of the agentic material are young; vendor adoption is unproven.

## Relationships to the other frameworks

- **MAESTRO (maestro.md)**: OWASP says what can go wrong; MAESTRO says where in the architecture (L1 to L7) and how threats cross layers. OWASP's own multi-agent guide uses MAESTRO layers.
- **MITRE ATLAS (mitre-atlas.md)**: ATLAS gives adversary techniques (AML.T####), mitigations (AML.M####) and case studies that evidence OWASP entries. Illustrative mappings made for this file (not taken from OWASP Appendix A): LLM01 maps to AML.T0051; ASI02 to AML.T0053 and AML.T0086; ASI06 to AML.T0080.
- **NIST (nist-ai.md)**: AI 100-2 gives the formal attack vocabulary (NISTAML IDs) behind OWASP entries; AI RMF MEASURE and MANAGE are where OWASP-driven testing and treatment sit.
- **ISO/IEC 42001 and EU AI Act (ai-governance-regulation.md)**: OWASP findings feed the AIMS risk treatment and can evidence the AI Act's accuracy, robustness and cybersecurity requirement for high-risk systems (Article 15) and GPAI systemic-risk adversarial testing.

## Unverified or to confirm

- Exact publication day of the LLM Top 10 2026 (3 vs 4 August 2026).
- The 6,639-incident figure and the fine-tuning absorption into LLM05:2026 come from secondary press, not the PDF.
- T1 to T15 names are v1.0 names; v1.1 renames, if any, not checked.
- "Least agency" wording taken from secondary summaries.

## Sources

| URL | Title | Date |
|---|---|---|
| https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/ | OWASP GenAI LLM Top 10 2026 (resource page) | 2026-08-03 |
| https://owasp.github.io/www-project-top-10-for-large-language-model-applications/ | OWASP Top 10 for Large Language Model Applications (project page) | retrieved 2026-09-29 |
| https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/ | OWASP GenAI Security Project unveils 2026 Top 10 for LLM Applications, new Agent Control Standard | 2026-09-01/02 |
| https://www.helpnetsecurity.com/2026/08/06/owasp-2026-llm-top-10-released/ | OWASP 2026 LLM Top 10 released (Help Net Security) | 2026-08-06 |
| https://aembit.io/blog/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters/ | The OWASP Top 10 for LLM Applications (2026): What Changed (Aembit) | 2026 |
| https://www.superblocks.com/blog/owasp-llm-top-10 | OWASP LLM Top 10 2026: The Full List (Superblocks) | 2026 |
| https://labs.cloudsecurityalliance.org/research/csa-research-note-owasp-genai-top10-2026-agent-control-stand/ | CSA research note: OWASP 2026 LLM Top 10 and Agent Control Standard | 2026 |
| https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ | OWASP Top 10 for Agentic Applications for 2026 | 2025-12-09 |
| https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/ | OWASP Top 10 for Agentic Applications: the benchmark for agentic security | 2025-12-09 |
| https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/ | Agentic AI: Threats and Mitigations | 2025-02-17 |
| https://genai.owasp.org/resource/multi-agentic-system-threat-modeling-guide-v1-0/ | Multi-Agentic System Threat Modeling Guide v1.0 | 2025-04-23 |
| https://genai.owasp.org/resource/agent-control-standard-acs/ | Agent Control Standard (ACS) | 2026 |
| https://github.com/GenAI-Security-Project/agent-control-standard | agent-control-standard repository | retrieved 2026-09-29 |
| https://neuraltrust.ai/blog/owasp-agentic-ai-top-10 | OWASP Agentic AI Top 10 explained (NeuralTrust), used for least-agency description | 2026 |
