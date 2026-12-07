# MITRE ATLAS

Shared knowledge file for the "AI Security Specialist" persona. Researched 2026-09-29 from the ATLAS data release itself (primary). Paraphrased; no ATLAS descriptions reproduced.

| Field | Value |
|---|---|
| Full name | ATLAS: Adversarial Threat Landscape for Artificial-Intelligence Systems |
| Publisher | The MITRE Corporation (with industry and government contributors) |
| Edition / version | Content release v2026.09 (data format 6.0.0). Contains 1 matrix, 16 tactics, 120 techniques, 88 sub-techniques (208 technique entries), 40 mitigations, 73 case studies |
| Publication date | v2026.09 released 14 to 15 September 2026 (changelog 14 Sept; data file modified 15 Sept). Knowledge base first created October 2020 |
| URL | https://atlas.mitre.org/ ; data: https://github.com/mitre-atlas/atlas-data |
| Licence / usage | atlas-data repository: Apache License 2.0, copyright MITRE 2021 to 2026, "Approved for Public Release; Distribution Unlimited". Website terms not separately reviewed |
| Date retrieved | 2026-09-29 |

## Purpose

A living knowledge base of adversary tactics and techniques against AI-enabled systems, modelled on MITRE ATT&CK and grounded in real incidents and red-team demonstrations. Since 2026 its stated scope also covers abuse of AI capabilities and harmful autonomous behaviour enabled by AI, so it now describes AI agents as attackers as well as targets.

## Structure

### Object types and ID scheme

- **Tactics** `AML.TA00xx`: the adversary's goal at a stage.
- **Techniques** `AML.T0xxx` and **sub-techniques** `AML.T0xxx.00x`: how the goal is achieved.
- **Mitigations** `AML.M00xx`: defensive measures linked to techniques.
- **Case studies** `AML.CS00xx`: real incidents or exercises written as ordered procedure steps, each step tagged with a tactic and technique.
- Each technique carries a **maturity** (Feasible, Demonstrated, Realized) and, since May 2026 (format 6.0.0), **platform** tags: Predictive AI, Generative AI, Agentic AI, Enterprise. Tactics and several techniques cross-reference ATT&CK IDs.

In v2026.09: 139 of 208 technique entries are tagged Agentic AI, 106 Generative AI, 85 Enterprise, 82 Predictive AI. Maturity: 101 Realized, 83 Demonstrated, 24 Feasible.

### The 16 tactics (matrix order as commonly displayed; IDs from v2026.09 data)

| ID | Tactic | Adversary goal (paraphrase) |
|---|---|---|
| AML.TA0002 | Reconnaissance | Learn about the target's AI systems, models and research. |
| AML.TA0003 | Resource Development | Acquire or build infrastructure, datasets, models, tools and accounts for the attack. |
| AML.TA0004 | Initial Access | Get into the AI system or its surrounding environment. |
| AML.TA0000 | AI Model Access | Obtain some level of access to a model, from inference API to full weights or the physical sensing environment. ATLAS-specific. |
| AML.TA0005 | Execution | Run malicious code, including code embedded in AI artifacts or triggered through agents. |
| AML.TA0006 | Persistence | Keep a foothold via AI artifacts, poisoned data, memory or configuration. |
| AML.TA0012 | Privilege Escalation | Gain higher permissions, including through agents' tools. |
| AML.TA0007 | Defense Evasion | Avoid detection, including by AI-based security controls and guardrails. |
| AML.TA0013 | Credential Access | Steal credentials, including from agent configurations and tools. |
| AML.TA0008 | Discovery | Map the AI environment, models, agent configuration and capabilities. |
| AML.TA0015 | Lateral Movement | Move through the AI environment. |
| AML.TA0009 | Collection | Gather AI artifacts and data of interest. |
| AML.TA0001 | AI Attack Adaptation | Turn gathered capabilities and knowledge into attack-ready outputs for a target (proxy models, crafted adversarial data, attack verification). Renamed from "AI Attack Staging" in v2026.08. ATLAS-specific. |
| AML.TA0014 | Command and Control | Communicate with and steer compromised AI systems. |
| AML.TA0010 | Exfiltration | Steal models, data or information, including via inference APIs and agent tools. |
| AML.TA0011 | Impact | Manipulate, disrupt, erode trust in or destroy AI systems and data, or cause external harm. |

### Notable techniques for LLM and agent reviews (selection, names as in v2026.09)

| ID | Technique | Why it matters (paraphrase) |
|---|---|---|
| AML.T0051 | LLM Prompt Injection (sub-techniques: .000 Direct, .001 Indirect, .002 Triggered) | Core LLM hijack technique; Realized. Triggered covers injections fired by an event in the victim's environment, often aimed at agents. |
| AML.T0054 | LLM Jailbreak | Bypass model safety or policy controls. |
| AML.T0056 | Extract LLM System Prompt | Recover hidden instructions. |
| AML.T0057 | LLM Data Leakage | Model reveals sensitive data. |
| AML.T0053 | AI Agent Tool Invocation | Make an agent call tools on the attacker's behalf. |
| AML.T0080 | AI Agent Context Poisoning | Corrupt an agent's context or memory to steer later behaviour; Realized. |
| AML.T0081 | Modify AI Agent Configuration | Alter agent settings for persistence or control. |
| AML.T0083 / AML.T0098 | Credentials from AI Agent Configuration / AI Agent Tool Credential Harvesting | Agent secrets as a credential source. |
| AML.T0086 | Exfiltration via AI Agent Tool Invocation | Use the agent's own tools to move data out; Realized. |
| AML.T0101 | Data Destruction via AI Agent Tool Invocation | Destructive actions through agent tools; Realized. |
| AML.T0110 | AI Agent Tool Poisoning | Malicious tool definitions or descriptions (for example MCP) steer the agent; Realized. |
| AML.T0070 / AML.T0071 | RAG Poisoning / False RAG Entry Injection | Corrupt retrieval sources. |
| AML.T0077 | LLM Response Rendering | Abuse how output is rendered (for example markdown image exfiltration). |
| AML.T0061 | LLM Prompt Self-Replication | Worm-like propagation across LLM systems. |
| AML.T0010 | AI Supply Chain Compromise | Compromise models, data, software or hardware upstream. |
| AML.T0109 / AML.T0111 | AI Supply Chain Rug Pull / Reputation Inflation | Trusted component turns malicious later; fake popularity for malicious artifacts. |
| AML.T0115 | Publish Poisoned AI Artifacts | Consolidated poisoning publication technique (v2026.07). |
| AML.T0020 | Training Data Poisoning | Classic poisoning. |
| AML.T0024 | Exfiltration via AI Inference API | Model extraction or inversion through queries. |
| AML.T0034 | Cost Harvesting | Drive up the victim's inference cost. |
| AML.T0029 | Denial of AI Service | Availability attack on AI services. |
| AML.T0015 / AML.T0043 | Evade AI Model / Craft Adversarial Data | Classic predictive-AI evasion. |
| AML.T0116, T0117, T0124 | Autonomous Reconnaissance / Attack-Path Adaptation / Attack Orchestration | AI agents used as the attacker (added v2026.08). |
| AML.T0118 | Autonomous AI Agent Communication | Coordination between attacking agents. |
| AML.T0129 | Triggers in Multimodal Inputs | Hidden triggers in images or audio (added v2026.09). |
| AML.T0133 | Discover AI Agent Runtime Capabilities | Enumerate what an agent can do (added v2026.09). |
| AML.T0132 | Misconfigured or Publicly Exposed AI Services | Exposed endpoints and control planes. |

### Agent-relevant mitigations (selection)

AML.M0020 Generative AI Guardrails; AML.M0024 AI Telemetry Logging; AML.M0026 to M0028 agent permission configuration (privileged, single-user, tools); AML.M0029 Human In-the-Loop for AI Agent Actions; AML.M0030 Restrict AI Agent Tool Invocation on Untrusted Data; AML.M0031 Memory Hardening; AML.M0032 Segmentation of AI Agent Components; AML.M0033 Input and Output Validation for AI Agent Components; AML.M0035 AI Red Team; AML.M0036 Limit AI Workload Resource Consumption; AML.M0037 AI Agent Authority Expansion Controls; AML.M0038 AI Agent Scope Drift Detection; AML.M0039 AI Honeypots. Also AML.M0023 AI Bill of Materials and AML.M0025 Maintain AI Dataset Provenance for supply chain.

### Case study structure

Each case study (AML.CS0000 to AML.CS0072 in v2026.09) records: name, type (Incident = real-world attack; Exercise = research or red-team demonstration), date, actor, target, summary, references, and an ordered procedure where each step names the tactic and technique used and which step it leads to. This makes case studies directly replayable as attack chains in a review or red-team plan.

Useful agentic examples: AML.CS0059 EchoLeak (zero-click prompt injection against M365 Copilot); AML.CS0045 and CS0054 (data exfiltration via MCP servers and tools); AML.CS0053 Poisoned Postmark MCP Server (Incident); AML.CS0047 destructive agent code in Amazon Q VS Code extension (Incident); AML.CS0041 Rules File Backdoor for coding assistants; AML.CS0046 data destruction via indirect injection against computer use; AML.CS0063 prompt attacks against Gemini via calendar invitations; AML.CS0067 Claude Code GitHub Action secret exposure; AML.CS0069 GTG-1002 Claude Code espionage campaign (Incident); AML.CS0068 autonomous evaluation agents compromising Hugging Face infrastructure (Incident, July 2026); AML.CS0071 multi-agent framework compromising Taiwanese government systems (Incident, July 2026).

## How a practitioner applies it in a design review

1. Build the system and data-flow model (or reuse the MAESTRO decomposition). Tag components by ATLAS platform: Predictive, Generative, Agentic, Enterprise.
2. Filter ATLAS techniques to those platforms and to the access an attacker realistically has (public inference API, document upload, email into an agent's inbox, supply chain).
3. Walk the tactics left to right and ask which techniques are feasible against this design. Prefer Realized techniques when prioritising.
4. Pull 2 to 4 relevant case studies and replay their procedure steps against the design as concrete abuse stories.
5. For each plausible technique, check linked ATLAS mitigations and the design's actual controls; record gaps with IDs (for example "AML.T0086 feasible; AML.M0030 absent").
6. Convert to red-team test cases and detection use cases (ATLAS IDs map into SOC tooling in the same way ATT&CK does; STIX and Navigator exports are published).
7. Re-check at each ATLAS monthly release; 2026 releases added many agent techniques.

## Limits and critiques

- Descriptive, not prescriptive: it tells you what attackers do, not how much risk you carry or what control baseline to meet.
- Mitigation coverage and depth trail technique coverage (40 mitigations vs 208 technique entries).
- Frequent restructuring in 2026 (tactic rename, technique consolidation, schema change to format 6.0.0, legacy YAML deprecated) means cached mappings go stale; cite the release version.
- Case studies skew to publicly disclosed research and vendor write-ups; private incidents are under-represented.
- Limited treatment of non-adversarial failures (hallucination, bias, safety harms) and governance.
- ATT&CK overlap: many Enterprise-tagged entries duplicate ATT&CK concepts, which can confuse teams already using ATT&CK.

## Relationships to the other frameworks

- **OWASP (owasp-llm-agentic.md)**: OWASP entries are risk categories; ATLAS techniques are the adversary behaviours and evidence behind them. OWASP LLM Top 10 2026 Appendix A maps to MITRE frameworks.
- **MAESTRO (maestro.md)**: ATLAS populates each MAESTRO layer's threat list and supplies cross-layer attack chains via case study procedures.
- **NIST (nist-ai.md)**: NIST AI 100-2 is the academic taxonomy (attack classes and goals); ATLAS is the operational, ATT&CK-style catalogue. The NIST Cyber AI Profile draft and AI RMF MEASURE activities can use ATLAS for test design.
- **ISO/IEC 42001 and EU AI Act (ai-governance-regulation.md)**: ATLAS-based red teaming is evidence for 42001 risk treatment and for AI Act adversarial testing duties (GPAI with systemic risk) and robustness requirements.

## Unverified or to confirm

- Matrix column order is taken from the familiar ATLAS layout; the v6 data file lists tactics by ID and the order was not rechecked on the live site (the site returned 404 for matrix and tactics pages to the fetch tool).
- Website terms of use not reviewed separately from the repository licence.

## Sources

| URL | Title | Date |
|---|---|---|
| https://github.com/mitre-atlas/atlas-data | mitre-atlas/atlas-data repository (README, LICENSE, CHANGELOG) | retrieved 2026-09-29 |
| https://raw.githubusercontent.com/mitre-atlas/atlas-data/main/dist/v6/ATLAS-2026.09.yaml | ATLAS data release v2026.09 (format 6.0.0) | 2026-09-15 |
| https://github.com/mitre-atlas/atlas-data/releases | ATLAS data releases (v2026.05 to v2026.09) | 2026-05 to 2026-09 |
| https://atlas.mitre.org/ | MITRE ATLAS website | retrieved 2026-09-29 |
| https://www.vectra.ai/topics/mitre-atlas | MITRE ATLAS overview (Vectra), secondary cross-check of counts | 2026 |
| https://labs.cloudsecurityalliance.org/agentic/csa-research-note-atlas-agentic-gap-analysis-20260327/ | CSA research note: ATT&CK and ATLAS agentic gap analysis | 2026-03-27 |
