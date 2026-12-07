# AI Governance and Regulation: ISO/IEC 42001 and the EU AI Act

Shared knowledge file for the "AI Security Specialist" persona. Researched 2026-09-29. ISO/IEC 42001 is a paid standard: this file uses public summaries only and does not reproduce standard text. EU AI Act content is paraphrased from the public legal text and Commission pages. Not legal advice.

| Field | ISO/IEC 42001 | EU AI Act |
|---|---|---|
| Full name | ISO/IEC 42001:2023 Information technology: Artificial intelligence: Management system | Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), as amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI) |
| Publisher | ISO and IEC (JTC 1/SC 42) | European Parliament and Council of the EU; implementation by the European Commission (AI Office) |
| Edition / version | Edition 1 (2023). No amendment published. European adoption EN ISO/IEC 42001:2026 (identical content; secondary sources) | Consolidated: 2024/1689 as amended by 2026/1744 |
| Publication date | 18 December 2023 | 2024/1689: Official Journal 12 July 2024, in force 1 August 2024. 2026/1744: adopted 8 July 2026, OJ 24 July 2026, in force 27 July 2026 |
| URL | https://www.iso.org/standard/42001 | https://eur-lex.europa.eu/eli/reg/2024/1689/oj ; https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng |
| Licence / usage | Copyrighted, paid. Public summaries only here | EU legislation: free reuse of EUR-Lex texts under the Commission reuse policy (Decision 2011/833/EU) |
| Date retrieved | 2026-09-29 | 2026-09-29 |

## Purpose

ISO/IEC 42001 is a certifiable management-system standard: it tells an organisation how to run an AI Management System (AIMS) for responsible development, provision or use of AI, in the same style as ISO/IEC 27001. The EU AI Act is binding product-safety style law that classifies AI by risk and places obligations on providers, deployers, importers and distributors, plus separate duties for general-purpose AI (GPAI) model providers.

## Structure

### A. ISO/IEC 42001 (public summaries)

Uses the ISO harmonised structure, so it integrates with 27001, 27701 and 9001.

| ID | Clause | Summary (paraphrase) |
|---|---|---|
| 42001-4 | Context of the organisation | Scope of the AIMS, interested parties, the organisation's AI roles (developer, provider, user). |
| 42001-5 | Leadership | Top management commitment, AI policy, roles and responsibilities. |
| 42001-6 | Planning | AI risk assessment, AI risk treatment (with a Statement of Applicability against Annex A), AI system impact assessment, objectives. |
| 42001-7 | Support | Resources, competence, awareness, communication, documented information. |
| 42001-8 | Operation | Operational planning and control; performing risk assessment, treatment and impact assessments. |
| 42001-9 | Performance evaluation | Monitoring, internal audit, management review. |
| 42001-10 | Improvement | Nonconformity, corrective action, continual improvement. |

Annex A reference controls (normative), grouped by objective. Public summaries commonly count 38 controls across 9 areas (count not verified against the standard):

| ID | Control area |
|---|---|
| A.2 | Policies related to AI |
| A.3 | Internal organisation (roles, reporting of concerns) |
| A.4 | Resources for AI systems (data, tooling, compute, people) |
| A.5 | Assessing impacts of AI systems (on individuals, groups, society) |
| A.6 | AI system life cycle (objectives, design, verification, deployment, operation, logging) |
| A.7 | Data for AI systems (quality, provenance, preparation) |
| A.8 | Information for interested parties (documentation, transparency, incident communication) |
| A.9 | Use of AI systems (responsible use, intended use) |
| A.10 | Third-party and customer relationships (suppliers, allocation of responsibilities) |

Annex B gives implementation guidance for Annex A; Annex C lists possible AI-related organisational objectives and risk sources; Annex D covers use across domains and sectors. Companion standards: ISO/IEC 23894 (AI risk management guidance), ISO/IEC 42005 (AI system impact assessment, 2025) and ISO/IEC 42006 (requirements for bodies certifying AIMS, 2025) (dates for 42005 and 42006 from memory, not rechecked).

### B. EU AI Act: risk tiers (IDs are article references)

| ID | Tier | Summary (paraphrase) |
|---|---|---|
| Art. 5 | Prohibited (unacceptable risk) | Banned practices: harmful manipulation and deception, exploiting vulnerabilities, social scoring, individual predictive policing based only on profiling, untargeted scraping for facial recognition databases, emotion recognition at work and in education, biometric categorisation inferring sensitive traits, real-time remote biometric identification in public for law enforcement (narrow exceptions). The Digital Omnibus adds a ninth: systems that generate non-consensual intimate imagery or child sexual abuse material. |
| Art. 6, Annex I and III | High-risk | (i) AI that is a safety component of, or is, a product under EU harmonisation law in Annex I (machinery, medical devices, toys and so on); (ii) stand-alone uses in Annex III: biometrics, critical infrastructure, education, employment, access to essential services (including credit scoring and some insurance), law enforcement, migration and border, administration of justice and democratic processes. Art. 6(3) lets some Annex III systems be excluded if they pose no significant risk (documented self-assessment). |
| Art. 50 | Transparency risk | Tell people they are interacting with AI; mark synthetic content in machine-readable form; disclose deepfakes and certain AI-generated text; inform people subject to emotion recognition or biometric categorisation. |
| n/a | Minimal risk | Everything else; no specific obligations beyond AI literacy (Art. 4); voluntary codes encouraged. |

High-risk provider duties (Arts. 8 to 17, 43, 49, 72, 73): risk management system (Art. 9), data governance (Art. 10), technical documentation (Art. 11), record-keeping and logging (Art. 12), transparency to deployers (Art. 13), human oversight (Art. 14), accuracy, robustness and cybersecurity (Art. 15, which names data poisoning, model poisoning, adversarial examples and confidentiality attacks), quality management system (Art. 17), conformity assessment and CE marking, EU database registration, post-market monitoring and serious incident reporting. Deployers have duties under Art. 26 and some must do a fundamental rights impact assessment (Art. 27).

### C. EU AI Act: general-purpose AI models (Chapter V)

| ID | Obligation | Summary (paraphrase) |
|---|---|---|
| Art. 53 | All GPAI model providers | Technical documentation for the AI Office and authorities; information for downstream providers; a copyright compliance policy (including text and data mining opt-outs); a public summary of training content using the Commission template. Lighter duties for open-source models without systemic risk. |
| Art. 51 | Systemic-risk classification | High-impact capabilities, presumed when training compute exceeds 10^25 FLOP, or designation by the Commission. |
| Art. 55 | GPAI with systemic risk | Model evaluation including adversarial testing, assessment and mitigation of systemic risks, serious incident tracking and reporting, adequate cybersecurity for the model and its infrastructure. |
| Art. 56 | Codes of practice | The General-Purpose AI Code of Practice (published July 2025; chapters on transparency, copyright, safety and security) is a voluntary route to demonstrate compliance. |

### D. Key application dates (as amended by the Digital Omnibus, verify before quoting in advice)

| Date | What applies |
|---|---|
| 1 Aug 2024 | Entry into force. |
| 2 Feb 2025 | Prohibitions (Art. 5) and AI literacy (Art. 4). |
| 2 Aug 2025 | GPAI obligations; governance (AI Office, Board); penalties framework; notified bodies. |
| 2 Aug 2026 | General application date, including Art. 50 transparency and Commission enforcement powers (including fines) over GPAI providers. |
| 2 Dec 2026 | End of grace for Art. 50(2) machine-readable marking for systems already on the market; new Art. 5 ban on non-consensual intimate imagery and CSAM generators applies (Omnibus). |
| 2 Aug 2027 | GPAI models placed on the market before 2 Aug 2025 must comply; deadline for national regulatory sandboxes (moved by the Omnibus). |
| 2 Dec 2027 | High-risk obligations for Annex III stand-alone systems (moved from 2 Aug 2026 by the Omnibus). |
| 2 Aug 2028 | High-risk obligations for Annex I product-embedded systems (moved from 2 Aug 2027 by the Omnibus). |

Other Omnibus changes (secondary sources): AI literacy softened to an obligation to support literacy rather than ensure it; SME simplifications extended to small mid-caps; Commission can reduce duplication where sectoral law already covers AI; machinery-regulated AI largely carved out; narrower "safety component" definition; broader legal basis for processing special-category data for bias detection.

Penalties (Art. 99, 101): up to EUR 35m or 7% of worldwide turnover for prohibited practices; up to EUR 15m or 3% for most other breaches (including GPAI providers under Art. 101); up to EUR 7.5m or 1% for supplying incorrect information.

## How a practitioner applies it in a design review

1. **Classify under the AI Act**: is it an AI system (Art. 3 definition)? Is the organisation provider, deployer, importer or distributor? Screen against Art. 5; check Annex I and III; check Art. 50 triggers; check whether it builds on or is itself a GPAI model (and whether the organisation becomes a provider by substantial modification).
2. **Set the timeline**: which dates bind this system (Annex III vs Annex I, existing vs new GPAI).
3. **Map requirements to design**: for high-risk, turn Arts. 9 to 15 into design requirements; Art. 15 cybersecurity is where AI-specific security (poisoning, adversarial inputs, prompt injection) becomes a legal requirement; logging (Art. 12) and human oversight (Art. 14) shape agent architecture.
4. **Anchor in the AIMS**: record the system in the 42001 inventory, run the clause 6 risk assessment and the AI system impact assessment, select Annex A controls in the Statement of Applicability, and assign owners.
5. **Evidence**: link threat models (MAESTRO), test results (OWASP- and ATLAS-based red teaming), and NIST AI RMF measurements to the technical documentation the Act requires.
6. **Watch harmonised standards**: presumption of conformity under the Act comes from CEN-CENELEC JTC 21 harmonised standards once cited in the OJ, not from 42001 certification alone.

## Limits and critiques

- **ISO/IEC 42001**: certifies that a management system exists and runs, not that any AI system is safe or secure. Annex A is high-level; security depth must come from 27001/27002 and AI-specific practice. Paid access limits scrutiny. Not a harmonised standard under the AI Act (as of this research), so certification does not by itself give presumption of conformity.
- **EU AI Act**: complex, still moving (Omnibus shifted dates; harmonised standards delayed; guidelines and delegated acts pending). Classification relies on use case, not capability, so agentic general-purpose deployments can be hard to place. Art. 15 names security goals but not methods. Enforcement is split between the AI Office (GPAI) and national authorities, and national readiness varies. Critics argue the Omnibus weakens protection and creates uncertainty for early compliers; others argue it is still too burdensome.
- Neither addresses agent-specific threats in any detail.

## Relationships to the other frameworks

- **OWASP (owasp-llm-agentic.md)**: OWASP findings are the technical content behind Art. 15 cybersecurity claims and 42001 risk treatment.
- **MAESTRO (maestro.md)**: a threat model format usable as Art. 9 risk management and 42001 clause 6 evidence.
- **MITRE ATLAS (mitre-atlas.md)**: supports the adversarial testing expected of GPAI with systemic risk (Art. 55) and robustness testing for high-risk systems.
- **NIST (nist-ai.md)**: AI RMF and 42001 overlap heavily (NIST crosswalks exist); organisations often run the RMF as method and 42001 as the certifiable system. NIST AI 100-2 vocabulary aligns with Art. 15's attack list.

## Unverified or to confirm

- EN ISO/IEC 42001:2026 CEN approval (13 March 2026) and national adoption deadline (Sept 2026): secondary sources only.
- Annex A control count (38) and 42005 and 42006 publication dates: from public summaries and memory.
- Omnibus detail beyond the headline dates comes from law-firm and specialist summaries; the EUR-Lex text was located but could not be parsed by the fetch tool.
- Whether any 42001 amendment is in ballot: ANSI store shows none published; ISO page blocked the fetch tool.

## Sources

| URL | Title | Date |
|---|---|---|
| https://www.iso.org/standard/42001 | ISO/IEC 42001:2023 AI management systems (catalogue page) | 2023-12-18 |
| https://webstore.ansi.org/standards/iso/isoiec420012023 | ISO/IEC 42001:2023 (ANSI webstore listing) | retrieved 2026-09-29 |
| https://www.isms.online/iso-42001/ | Understanding ISO 42001 and AIMS (ISMS.online), public structure summary | retrieved 2026-09-29 |
| https://standards.iteh.ai/catalog/standards/cen/adc675e8-4669-4965-b4c1-c8f724832217/en-iso-iec-42001-2026 | EN ISO/IEC 42001:2026 listing (iTeh) | 2026 |
| https://eur-lex.europa.eu/eli/reg/2024/1689/oj | Regulation (EU) 2024/1689 (Artificial Intelligence Act) | 2024-07-12 |
| https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng | Regulation (EU) 2026/1744 (Digital Omnibus on AI) | 2026-07-24 |
| https://op.europa.eu/en/publication-detail/-/publication/b459c07f-86fb-11f1-bf5e-01aa75ed71a1/language-en | Publications Office record for Regulation (EU) 2026/1744 | 2026-07-24 |
| https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai | AI Act (European Commission policy page, timeline after Omnibus) | retrieved 2026-09-29 |
| https://lawandtechnology.eu/en/digital-omnibus-on-ai-official-journal-regulation-2026-1744/ | Digital Omnibus on AI in the Official Journal (lawandtechnology.eu) | 2026-07 |
| https://secureprivacy.ai/blog/eu-ai-act-digital-omnibus-the-new-high-risk-ai-deadlines-after-council-approval | EU AI Act Digital Omnibus: new high-risk deadlines (Secure Privacy) | 2026 |

