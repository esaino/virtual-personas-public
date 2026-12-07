# MITRE ATT&CK (with a note on D3FEND)

Shared knowledge file for the "Security Engineer" persona. Researched 2026-09-29 from attack.mitre.org and d3fend.mitre.org first. Paraphrased; tactic "goal" lines are in our own words.

Tags: **[Unverified]** means the point could not be confirmed on a primary source during this research pass.

| Field | Value |
|---|---|
| Full name | MITRE ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge) |
| Publisher | The MITRE Corporation |
| Edition / version | ATT&CK content v19.2 (website v5.1.0). v19 was the April 2026 major release; v19.2 was ATT&CK's first "Agile" release (targeted Groups, Software and Campaigns updates between the two scheduled releases per year). Next scheduled release expected around October 2026 **[Unverified: no v20 date announced]**. |
| Publication date | v19: 28 April 2026. v19.2: 6 August 2026. |
| URL | https://attack.mitre.org/ |
| Licence / usage terms | Non-exclusive, royalty-free licence to use ATT&CK for research, development and commercial purposes, provided MITRE's copyright and permission notice is reproduced with any copy. Provided as is; MITRE states ATT&CK does not cover every possible technique. |
| Date retrieved | 2026-09-29 |

## Purpose

A curated, publicly available knowledge base of real-world adversary behaviour, organised by goal (tactic) and method (technique), built from threat intelligence and incident reporting. It gives defenders, red teams and CTI analysts a shared vocabulary to describe, detect, emulate and measure coverage against attacks.

## Structure

### Domains and matrices

- **Enterprise**: platforms PRE (pre-compromise), Windows, macOS, Linux, Office Suite, Identity Provider, SaaS, IaaS, Network Devices, Containers, ESXi. v19 counts: 15 tactics, 222 techniques, 475 sub-techniques.
- **Mobile**: Android and iOS. 12 tactics, 77 techniques, 47 sub-techniques.
- **ICS**: industrial control systems. 12 tactics, 79 techniques, and (new in v19) 18 sub-techniques.
- Mobile and ICS still use a single Defense Evasion tactic; the split below is Enterprise-only.

### Enterprise tactics (v19), in matrix order

| ID | Tactic | Adversary goal, paraphrased |
|---|---|---|
| TA0043 | Reconnaissance | Gather information to plan the operation. |
| TA0042 | Resource Development | Acquire or build infrastructure, accounts, tools and capabilities. |
| TA0001 | Initial Access | Get a first foothold in the target environment. |
| TA0002 | Execution | Run attacker-controlled code. |
| TA0003 | Persistence | Keep access across restarts, credential changes and cleanup. |
| TA0004 | Privilege Escalation | Obtain higher permissions. |
| TA0005 | Stealth | Avoid being noticed, often by blending with legitimate activity (renamed and narrowed from Defense Evasion in v19). |
| TA0112 | Defense Impairment | Actively disable, tamper with or blind security controls (new in v19, split out of Defense Evasion). |
| TA0006 | Credential Access | Steal account names, passwords, tokens and keys. |
| TA0007 | Discovery | Learn about the environment once inside. |
| TA0008 | Lateral Movement | Move between systems. |
| TA0009 | Collection | Gather the data of interest. |
| TA0011 | Command and Control | Communicate with and steer compromised systems. |
| TA0010 | Exfiltration | Get data out. |
| TA0040 | Impact | Disrupt, manipulate or destroy systems and data (for example ransomware encryption). |

Note: TA0005 kept its ID but changed name and meaning. Detection content, dashboards or reports keyed on "Defense Evasion" or TA0005 need remapping to either Stealth or Defense Impairment.

### Object model and IDs

- **Tactic** `TA####`: the why.
- **Technique** `T####`: the how, for example T1190 Exploit Public-Facing Application, T1078 Valid Accounts. A technique can sit under more than one tactic.
- **Sub-technique** `T####.###`: a more specific variant, for example T1059.001 (PowerShell under Command and Scripting Interpreter).
- **Procedure**: a specific observed use of a technique by a group or software, described on the technique page with citations.
- **Group** `G####`, **Software** `S####` (malware and tools), **Campaign** `C####`: attributed threat activity, each linked to the techniques used.
- **Mitigation** `M####`: preventive control categories mapped to techniques (Enterprise has 44).
- **Detection model (since v18, October 2025)**: the old per-technique "Detection" text and Data Sources were replaced by:
  - **Detection Strategies** (tool-agnostic, behaviour-level approaches to detect a technique; Enterprise 697 in v19),
  - **Analytics** (platform-specific detection logic implementing a strategy; Enterprise 1,758),
  - **Data Components** (the telemetry an analytic needs; Enterprise 106).
  **[Unverified: exact ID prefixes for Detection Strategies and Analytics; check the STIX data or the site before citing them.]**
- **Data formats**: STIX 2.1 JSON (attack-stix-data on GitHub), ATT&CK Workbench, ATT&CK Navigator layers (JSON) for heat maps.

## How a practitioner applies it (detection engineering and coverage mapping)

1. **Pin the version.** Record the ATT&CK version (v19.x) on every mapping, rule and report. Version changes such as the v19 tactic split silently break coverage metrics.
2. **Build a threat profile.** From CTI, pick the Groups, Campaigns and Software relevant to your sector and region, and export their techniques to a Navigator layer. Weight by prevalence and your attack surface (for example Identity Provider and SaaS techniques for a cloud-first firm).
3. **Inventory telemetry.** Map what you actually collect to ATT&CK Data Components. Gaps in telemetry are gaps in any detection built on it.
4. **Map existing detections.** Tag every SIEM or EDR rule with technique and sub-technique IDs, and link it to the relevant Detection Strategy or Analytic where one exists.
5. **Visualise coverage.** Overlay "threat profile", "telemetry available" and "detections deployed" layers in Navigator. The gaps where high-priority techniques have neither telemetry nor detections become the backlog.
6. **Engineer detections** from Detection Strategies and Analytics, adapted to your environment; write them as code (for example Sigma), with tests.
7. **Verify that the control works as built.** A mapped rule is a claim, not coverage. Run adversary emulation or atomic tests (for example Atomic Red Team, MITRE Caldera, CTID Adversary Emulation Library) for each claimed technique and confirm, in order: telemetry arrived, the analytic fired, the alert reached the right queue with enough context, and response playbooks worked. Score each technique on a graded scale (none, telemetry only, detected, prevented) rather than binary, and re-run on a schedule and after changes.
8. **Map mitigations too.** Use ATT&CK Mitigations and D3FEND to check preventive controls against the same threat profile.
9. **Report** coverage per prioritised technique, with test date and result, not a percentage of the whole matrix.

## Limits and critiques

- **Not a checklist or maturity score.** "Percent of ATT&CK covered" is misleading; techniques vary hugely in prevalence, breadth and detectability, and one rule rarely covers a whole technique.
- **Reporting bias.** Content reflects what is publicly reported, which over-represents Windows, well-studied actors and English-language CTI.
- **Granularity mismatch.** Some techniques are very broad (for example Valid Accounts), others narrow, so equal-weight counting distorts coverage.
- **Mapping subjectivity.** Different analysts map the same behaviour to different techniques; tooling vendors map generously.
- **Churn.** Twice-yearly releases plus Agile updates rename, deprecate and split objects (v19 Defense Evasion split, v18 detection model rewrite), which needs ongoing maintenance.
- **Post-compromise emphasis.** Vulnerability-level and application-logic detail is out of scope; use CVE, CWE and CAPEC for that.

## Relationships

- **NIST CSF 2.0**: ATT&CK informs the Identify function (ID.RA risk assessment and threat intelligence) and drives Detect (DE.CM, DE.AE) and Respond outcomes. MITRE's Center for Threat-Informed Defense Mappings Explorer maps ATT&CK to NIST SP 800-53 controls, which in turn map to CSF **[Unverified: no direct official ATT&CK to CSF 2.0 mapping found]**.
- **CIS Controls v8.1**: the CIS Community Defense Model uses ATT&CK to show which techniques each Safeguard and IG mitigates, justifying the IG1 priority set. ATT&CK is the test plan for proving Controls 8, 10 and 13 work.
- **CIS Benchmarks**: many Benchmark settings are concrete implementations of ATT&CK Mitigations (audit policy, credential protection, disabling legacy protocols); emulation of the matching techniques verifies them.
- **OWASP ASVS**: different altitude; ASVS closes application weaknesses that lead to techniques such as T1190, T1078 and T1550. Bridge through CWE and CAPEC.

## D3FEND (brief)

| Field | Value |
|---|---|
| Full name | MITRE D3FEND, a knowledge graph of cybersecurity countermeasures |
| Publisher | MITRE (National Security Engineering Center), funded by the NSA Cybersecurity Directorate |
| Version / date | Ontology 1.6.0, released 31 August 2026 (1.0 was released in 2025) |
| URL | https://d3fend.mitre.org/ |
| Licence | MITRE terms of use; approved for public release |

- **Purpose**: a vocabulary and ontology for defensive techniques, linked to the offensive techniques they counter via "digital artefacts" (the files, processes, network traffic and so on that both attacker and defender touch).
- **Seven tactics**: Model, Harden, Detect, Isolate, Deceive, Evict, Restore. Techniques carry IDs in the form `D3-XXX` (letter codes, for example D3-MFA) **[Unverified: confirm individual IDs on site]**.
- **Use**: map a planned or existing control to D3FEND techniques, then follow the artefact links to see which ATT&CK techniques it plausibly addresses; useful for vendor capability comparison and architecture reviews.
- **Limits**: ontology-heavy and abstract; mappings are inferential (shared artefacts), not proof of effectiveness; still maturing.

## Sources

| URL | Title | Date |
|---|---|---|
| https://attack.mitre.org/resources/versions/ | ATT&CK Versions | Accessed 2026-09-29 |
| https://attack.mitre.org/tactics/enterprise/ | Enterprise Tactics (content v19.2) | Accessed 2026-09-29 |
| https://attack.mitre.org/matrices/enterprise/ | Enterprise Matrix (platforms) | Accessed 2026-09-29 |
| https://attack.mitre.org/resources/updates/updates-april-2026/ | Updates, April 2026 (v19 release notes and counts) | 2026-04-28 |
| https://attack.mitre.org/resources/updates/updates-august-2026/ | Updates, August 2026 (v19.2 Agile release) | 2026-08-06 |
| https://attack.mitre.org/resources/updates/updates-october-2025/ | Updates, October 2025 (v18 detection model) | 2025-10-28 |
| https://attack.mitre.org/resources/legal-and-branding/terms-of-use/ | ATT&CK Terms of Use | Accessed 2026-09-29 |
| https://medium.com/mitre-attack/att-ck-v19-the-defense-evasion-split-ics-sub-techniques-new-ai-social-engineering-coverage-ff329cb65d66 | ATT&CK v19: The Defense Evasion Split... (MITRE ATT&CK blog; seen in search only, fetch blocked) | 2026-04 |
| https://d3fend.mitre.org/ | MITRE D3FEND | Accessed 2026-09-29 |
| https://d3fend.mitre.org/version/ | D3FEND version (1.6.0) | 2026-08-31 |
| https://www.nist.gov/cyberframework | NIST Cybersecurity Framework 2.0 | Published 2024-02-26 |
