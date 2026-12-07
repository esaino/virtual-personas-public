# MAESTRO: agentic AI threat modelling (short independent summary)

Shared knowledge file for the "AI Security Specialist" and "Security Architect" personas. Researched 2026-09-29; rewritten as a short summary 2026-12-07. Written in our own words from public descriptions; no text from the CSA publications is reproduced.

Source: Cloud Security Alliance (CSA), Agentic AI Threat Modeling Framework: MAESTRO (February 2025), https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro
Licence note: the CSA publication carries no open licence (CSA website terms apply; related tooling and playbooks elsewhere use their own licences). This file is an independent summary, not the framework text.

## What it is

A layered threat modelling approach for systems built from AI agents. Its starting point is that older methods such as STRIDE, PASTA and LINDDUN do not capture autonomy, non-deterministic behaviour, attacks on machine learning, or agents acting on other agents. It splits an agentic system into seven layers, looks for threats in each, then looks for attack paths that cross layers.

## The seven layers (IDs L1 to L7)

| ID | Layer | Typical concerns |
|---|---|---|
| L1 | Foundation models | Jailbreaks, extraction, backdoors, adversarial inputs |
| L2 | Data operations | Poisoned or stale retrieval data, leakage from stores and pipelines |
| L3 | Agent frameworks | Tool misuse, prompt injection reaching tools, compromised framework components |
| L4 | Deployment and infrastructure | Container or cloud compromise, resource abuse, misconfiguration |
| L5 | Evaluation and observability | Blind spots, tampered metrics, sensitive data in logs |
| L6 | Security and compliance | Cuts across all layers: weak guardrails, attacks on AI-based security controls, compliance gaps |
| L7 | Agent ecosystem | Malicious or impersonated agents, marketplaces, goal manipulation, collusion |

## How the persona uses it

1. List the concrete components in each layer (model, retrieval stores, framework and tools, runtime, monitoring, guardrails, external agents and users).
2. For each layer, separate ordinary security threats from those that arise because the component is autonomous or non-deterministic.
3. Trace cross-layer paths, especially from untrusted input (L2, L7) to real-world action (L3, L4), and ask where nothing validates model output before a tool acts on it.
4. Prioritise by likelihood and impact, map mitigations, and keep the model current as tools and agents are added.

## Limits

- Young and lightly versioned; descriptions vary between CSA articles and community adaptations.
- Gives structure, not a full threat catalogue; pair it with OWASP agentic guidance (`owasp-llm-agentic.md`) and MITRE ATLAS (`mitre-atlas.md`) for concrete threats and tests.
