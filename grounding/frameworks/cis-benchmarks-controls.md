# CIS Benchmarks and CIS Critical Security Controls

Shared knowledge file for the "Security Engineer" persona. Researched 2026-09-29 from primary sources (cisecurity.org) first, secondary sources only where CIS pages did not state a fact. All descriptions are paraphrased. No CIS Benchmark recommendation text is reproduced here, by design.

Tags: **[Unverified]** means the point could not be confirmed on a primary source during this research pass.

---

## Part A: CIS Critical Security Controls

| Field | Value |
|---|---|
| Full name | CIS Critical Security Controls (CIS Controls) |
| Publisher | Center for Internet Security, Inc. (CIS), East Greenbush, NY, USA |
| Edition / version | Version 8.1 (current as of September 2026; no v9 found) |
| Publication date | June 2024 (later guide reprints are dated August 2024 and March 2025; treat these as editorial refreshes of v8.1 **[Unverified: exact changes in the reprints]**) |
| URL | https://www.cisecurity.org/controls/v8-1 |
| Licence / usage terms | Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International. Free to copy and share for non-commercial use with credit to CIS; modified versions may not be distributed. Commercial use needs a CIS licence. |
| Date retrieved | 2026-09-29 |

### Purpose

A prioritised, prescriptive set of defensive actions that tells an organisation what to do first to stop the most common attacks. It is deliberately smaller and more operational than a management framework such as NIST CSF or ISO/IEC 27001, and each Safeguard is meant to be measurable.

### Structure

- **18 Controls**, numbered 1 to 18, each a thematic group of actions.
- **153 Safeguards** (formerly "sub-controls"), numbered `<control>.<n>`, for example 1.1, 4.7, 16.12. Each Safeguard is tagged with an **asset class** (Devices, Software, Data, Users, Network, Documentation in v8.1) and a **security function** (Govern, Identify, Protect, Detect, Respond, Recover; Govern was added in v8.1 to match NIST CSF 2.0).
- **Implementation Groups (IGs)**, cumulative:
  - **IG1** (56 Safeguards): CIS calls it essential cyber hygiene. The floor for every organisation, sized for small teams with limited security expertise.
  - **IG2** (IG1 plus 74, so 130 in total): for organisations with several departments, regulatory obligations and some dedicated security staff.
  - **IG3** (all 153): for organisations with specialist security teams and sensitive data or services where a breach causes significant harm.
  - IG counts confirmed on secondary sources and consistent with the CIS IG pages (153 total confirmed on cisecurity.org).

| ID | Control (title as published) | What it covers, in brief |
|---|---|---|
| 1 | Inventory and Control of Enterprise Assets | Know every device that connects, including cloud and remote assets, so you can protect and remove the unknown ones. |
| 2 | Inventory and Control of Software Assets | Know what software runs; allow only authorised software; remove unsupported software. |
| 3 | Data Protection | Classify, inventory, retain, dispose of and encrypt data according to sensitivity. |
| 4 | Secure Configuration of Enterprise Assets and Software | Define and maintain hardened baselines (this is where CIS Benchmarks plug in). |
| 5 | Account Management | Lifecycle of user, admin and service accounts; remove dormant accounts. |
| 6 | Access Control Management | Grant and revoke access; least privilege; MFA for external, remote and admin access. |
| 7 | Continuous Vulnerability Management | Scan, prioritise and remediate vulnerabilities on a defined cadence. |
| 8 | Audit Log Management | Collect, retain, centralise and review logs that support detection and investigation. |
| 9 | Email and Web Browser Protections | Harden the two most common user attack paths (filtering, DMARC, supported browsers). |
| 10 | Malware Defenses | Anti-malware, anti-exploitation features, blocking autorun of removable media. |
| 11 | Data Recovery | Backups that are protected, isolated and tested for restore. |
| 12 | Network Infrastructure Management | Keep network devices current, securely configured and documented. |
| 13 | Network Monitoring and Defense | Network detection, filtering, segmentation and alert tuning (mostly IG2/IG3). |
| 14 | Security Awareness and Skills Training | Role-appropriate training for the workforce. |
| 15 | Service Provider Management | Inventory, classify, contract with and monitor third parties. |
| 16 | Application Software Security | Secure development lifecycle for in-house and acquired software (OWASP ASVS fits here). |
| 17 | Incident Response Management | Plans, roles, contacts, exercises and post-incident review. |
| 18 | Penetration Testing | Periodic external and internal tests and remediation of findings (IG2/IG3). |

Related CIS artefacts: the **Controls Assessment Specification** (measures per Safeguard), **CIS Risk Assessment Method (RAM)**, **CIS Community Defense Model (CDM)** (which maps Safeguards to ATT&CK techniques to show which attacks each IG defends against), and the free **CIS Controls Self Assessment Tool (CSAT)**.

---

## Part B: CIS Benchmarks

| Field | Value |
|---|---|
| Full name | CIS Benchmarks |
| Publisher | Center for Internet Security, Inc. (CIS), developed with a volunteer consensus community on CIS WorkBench |
| Edition / version | Continuously versioned per product (each Benchmark has its own version number and date, for example per OS release). No single edition. More than 100 Benchmarks across 25+ vendor product families. |
| Publication date | Rolling. CIS states Windows Benchmarks will cover a new Windows build within 90 days of its release. |
| URL | https://www.cisecurity.org/cis-benchmarks |
| Licence / usage terms | PDFs are free to download after registration, for non-commercial internal use. CIS non-member terms reference CC BY-NC-SA 4.0 but also prohibit selling, sublicensing and creating derivative works based directly on the content, and restrict redistribution. Other formats (Word, Excel, XCCDF/XML), CIS-CAT Pro, Build Kits and tailoring need a CIS SecureSuite membership. Hardened Images are sold through cloud marketplaces. **Rule for this persona: describe Benchmarks, never reproduce recommendation text; point users to the official PDF.** |
| Date retrieved | 2026-09-29 |

### Purpose

Prescriptive, product-specific secure configuration baselines (operating systems, cloud accounts, containers and Kubernetes, databases, network devices, browsers, office and DevSecOps tools). They are the practical "how" behind CIS Control 4.

### Structure (described, not reproduced)

- **Product and version scoped.** Each Benchmark targets a specific product release (for example a given Linux distribution version or cloud provider foundations) and carries its own version number.
- **Numbered recommendations** grouped in hierarchical sections (for example 1.1, 1.1.1). The numbering is local to each Benchmark and changes between Benchmark versions, so always cite Benchmark name plus version plus recommendation number.
- **Profiles.** Every recommendation belongs to at least one profile:
  - **Level 1**: baseline hardening that should be deployable fairly quickly with little impact on usability or performance.
  - **Level 2**: defence in depth for high-security environments; can break functionality if applied without testing.
  - **STIG profile**: replaces the old "Level 3"; holds recommendations specific to aligning with DISA STIGs, overlapping L1/L2 where relevant.
  - Some Benchmarks add role-based profiles (for example server vs workstation, domain controller vs member server) or feature add-ons such as BitLocker or Next Generation Windows Security. **[Unverified: exact profile names vary by Benchmark; check the specific one.]**
- **Per-recommendation fields** typically include applicable profiles, description, rationale, impact, audit procedure, remediation procedure, default value, references and a mapping to CIS Controls Safeguards and IGs.
- **Assessment status**: recommendations are marked Automated (a tool such as CIS-CAT can check them) or Manual (needs human review). Older Benchmarks used "Scored / Not Scored".
- **Delivery formats**: PDF (free), CIS-CAT Lite (free, limited Benchmarks) and CIS-CAT Pro Assessor (members), Build Kits (GPOs and scripts, members), CIS Hardened Images (paid, marketplaces).

---

## How a practitioner applies them

1. **Scope and baseline the IG.** Decide the target IG (most mid-size firms start with IG1 then IG2) and document why.
2. **Inventory first (Controls 1 and 2).** Nothing else is measurable without an asset and software inventory; tie it to a CMDB or cloud asset inventory.
3. **Gap assess.** Use CSAT or a spreadsheet to score each Safeguard (policy defined, implemented, automated, reported). Record evidence, not opinions.
4. **Select Benchmarks for Control 4.** For each platform in the inventory pick the matching Benchmark and version, choose Level 1 or Level 2 per system role, and record every deviation with a risk-accepted rationale.
5. **Build hardening as code.** Implement baselines through images, GPOs, configuration management or policy-as-code, not by hand. Pin the Benchmark version in the repo.
6. **Test before rollout.** Apply to a pilot group; Level 2 items in particular can break applications.
7. **Verify that the control works as built.** Three layers:
   - *Configuration check*: scan with CIS-CAT or an equivalent CSPM or compliance scanner and compare actual state against the declared baseline, including drift over time.
   - *Effectiveness check*: test that the setting blocks the behaviour it targets (for example try the disabled protocol, attempt a blocked login, run an ATT&CK-mapped atomic test and confirm prevention or an alert).
   - *Operational check*: confirm evidence is produced continuously (logs arrive, alerts route, exceptions expire) and use the Controls Assessment Specification measures as the metric set.
8. **Report by Safeguard and IG**, trend over time, and feed gaps into the risk register.
9. **Re-baseline** when a new Benchmark version or product release ships.

## Limits and critiques

- **Compliance is not security.** A 100% Benchmark score says a system matches a checklist, not that it resists a capable attacker. CIS itself disclaims claiming compliance "levels" from the Benchmarks.
- **Operational breakage.** Level 2 and some Level 1 items can break legacy applications; blind application causes outages and then wholesale exception lists.
- **Version churn.** Recommendation numbers and content shift between Benchmark versions, which breaks audit trails if the version is not pinned.
- **Licensing friction.** Automation formats and tooling sit behind membership, and redistribution limits complicate sharing tailored baselines with vendors or customers.
- **Controls are prioritised, not risk-based per organisation.** IGs are generic profiles; the Controls do not replace a threat model or risk assessment (CIS RAM partly fills this).
- **Thin on some modern areas.** Identity-provider security, SaaS posture, AI systems and software supply chain are covered only at a high level in v8.1 **[practitioner opinion]**.
- **Self-assessment bias.** CSAT scores are self-reported unless independently tested.

## Relationships

- **NIST CSF 2.0** (NIST CSWP 29, 26 February 2024): CSF is the outcome-level "what" (Functions GV, ID, PR, DE, RS, RC; Categories and Subcategories). CIS Controls v8.1 are a concrete "how" and CIS publishes an official mapping from Safeguards to CSF 2.0. Each Safeguard's security function tag mirrors the CSF Functions.
- **OWASP ASVS**: sits under CIS Control 16 (Application Software Security). CIS says to use secure coding and verification practices; ASVS gives the verifiable application-level requirements.
- **MITRE ATT&CK**: the CIS Community Defense Model maps Safeguards to ATT&CK techniques to justify IG prioritisation. Benchmarks settings map to ATT&CK mitigations (for example audit policy, credential protection) **[Unverified: no official Benchmark to ATT&CK mapping found]**. ATT&CK is the right tool for testing whether the hardening actually blocks or detects the behaviour.

## Sources

| URL | Title | Date |
|---|---|---|
| https://www.cisecurity.org/controls/v8-1 | CIS Critical Security Controls Version 8.1 | Page accessed 2026-09-29; v8.1 released June 2024 |
| https://www.cisecurity.org/controls/cis-controls-list | The 18 CIS Critical Security Controls | Accessed 2026-09-29 |
| https://www.cisecurity.org/controls/implementation-groups | CIS Critical Security Controls Implementation Groups | Accessed 2026-09-29 |
| https://cas.docs.cisecurity.org/en/latest/source/terms-of-use/ | Terms of Use, CIS Controls Assessment Specification for v8.1 | Accessed 2026-09-29 |
| https://www.cisecurity.org/cis-benchmarks | CIS Benchmarks | Accessed 2026-09-29 |
| https://www.cisecurity.org/cis-benchmarks/cis-benchmarks-faq | CIS Benchmarks FAQ | Accessed 2026-09-29 |
| https://cisecurity.atlassian.net/wiki/spaces/CSKB/pages/3679158384 | What are the Level 1, Level 2, and STIG Profiles within a CIS Benchmark? (CIS support knowledge base) | Accessed 2026-09-29 |
| https://www.cisecurity.org/terms-of-use-for-non-member-cis-products | Terms of Use for Non-Member CIS Products | Accessed 2026-09-29 |
| https://www.nist.gov/cyberframework | NIST Cybersecurity Framework 2.0 | Published 2024-02-26 |
| https://calcomsoftware.com/cis-controls-everything-you-need-to-know/ | CIS Controls v8.1: Everything You Need to Know (secondary, used for IG counts) | Accessed 2026-09-29 |
