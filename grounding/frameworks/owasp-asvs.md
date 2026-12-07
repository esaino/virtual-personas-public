# OWASP Application Security Verification Standard (ASVS)

Shared knowledge file for the "Security Engineer" persona. Researched 2026-09-29 from the OWASP project page and the OWASP/ASVS GitHub repository first. Paraphrased throughout.

Tags: **[Unverified]** means the point could not be confirmed on a primary source during this research pass.

| Field | Value |
|---|---|
| Full name | OWASP Application Security Verification Standard (ASVS) |
| Publisher | OWASP Foundation (OWASP ASVS project) |
| Edition / version | 5.0.0 (latest stable as of September 2026). A "Bleeding Edge" build from master is republished automatically (last seen 2026-09-03) and is not for production use. Previous line: 4.0.3 (October 2021). |
| Publication date | 30 May 2025 (released on stage at OWASP Global AppSec EU, Barcelona) |
| URL | https://owasp.org/www-project-application-security-verification-standard/ and https://github.com/OWASP/ASVS |
| Licence / usage terms | Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). Free to use, adapt and redistribute with attribution; derivatives must use the same licence. |
| Date retrieved | 2026-09-29 |

## Purpose

A catalogue of testable security requirements for web applications and web services, used both to specify what "secure" means for a build and to verify it. Version 5.0 focuses on security outcomes the application itself must achieve rather than on development process.

## Structure

- **About 350 requirements in 17 chapters.** Chapters contain numbered sections; sections contain numbered requirements.
- **Requirement ID format**: `v<version>-<chapter>.<section>.<requirement>`, for example `v5.0.0-1.2.5`. OWASP recommends always including the version prefix, because numbering changed substantially between 4.0.3 and 5.0.0 (OWASP publishes a mapping between the two). Without a prefix, the ID is assumed to be the latest version.
- **Levels (reworked in 5.0)**: levels are now assigned by priority, meaning risk reduction weighed against implementation effort, not by application type.
  - **Level 1** (about 20% of requirements): first-layer defences against common attacks; the minimum starting point.
  - **Level 2** (about 50%): defences against less common or more sophisticated attacks and stronger defence in depth; OWASP positions it as the target for most applications.
  - **Level 3** (about 30%): the most demanding, defence-in-depth measures for applications where compromise has severe impact.
  - Levels are cumulative. The organisation chooses its level from its risk profile. Level 1 in 5.0 is no longer defined as "fully testable by black-box penetration testing" as it was in 4.x.
- **Scope exclusions**: 5.0 deliberately leaves out things outside the application itself, such as DNS management, backups and CI/CD pipeline hygiene. Those belong to other standards (CIS Controls, SLSA, SAMM).
- **Documentation requirements**: many chapters now open with requirements to document security decisions (for example which validation rules or crypto inventory apply), so the verifier can check implementation against a stated design.

| Chapter | Title (as published) | What it covers, in brief |
|---|---|---|
| V1 | Encoding and Sanitization | Output encoding, injection prevention, safe deserialisation and sanitisation of untrusted content. |
| V2 | Validation and Business Logic | Input validation against documented rules, business-logic abuse, anti-automation. |
| V3 | Web Frontend Security | Browser-side protections: cookies, security headers, CSP, origin separation, external resource integrity. |
| V4 | API and Web Service | REST, GraphQL and WebSocket specific controls, HTTP message handling. |
| V5 | File Handling | Upload validation, storage, download and path traversal risks. |
| V6 | Authentication | Passwords, MFA, credential recovery, authenticator lifecycle; aligned to NIST SP 800-63B concepts. |
| V7 | Session Management | Session creation, timeout, termination, federated re-authentication. |
| V8 | Authorization | Documented access rules, function and data level access control, multi-tenant isolation. |
| V9 | Self-contained Tokens | JWT and similar tokens: signature validation, algorithm allow-lists, claims. |
| V10 | OAuth and OIDC | Client, resource server, authorisation server and OpenID Provider requirements (new chapter in 5.0). |
| V11 | Cryptography | Crypto inventory, approved algorithms, key management, randomness, post-quantum readiness notes. |
| V12 | Secure Communication | TLS configuration for external and internal service communication. |
| V13 | Configuration | Secrets management, unintended information leakage, backend communication configuration. |
| V14 | Data Protection | Data classification, client-side data, sensitive data in transit and at rest in the app. |
| V15 | Secure Coding and Architecture | Dependency management, safe architecture patterns, concurrency, dangerous functionality. |
| V16 | Security Logging and Error Handling | What to log, log protection, safe error handling. |
| V17 | WebRTC | TURN servers, media and signalling security (new in 5.0). |

Appendices: A Glossary, B References, C Cryptography, D Recommendations (good practices not made requirements), E Contributors.

## How a practitioner applies it

1. **Pick the version and level.** Pin `v5.0.0`. Choose the level per application from its risk (data sensitivity, exposure, regulatory impact), not its type. Most business apps target Level 2.
2. **Tailor.** Remove chapters that do not apply (for example V17 if no WebRTC, V10 if no OAuth). OWASP explicitly encourages organisation-specific forks; record what you removed and why.
3. **Use it at design time.** Turn applicable requirements into security user stories and acceptance criteria; use the documentation requirements to force explicit design decisions (auth model, validation rules, crypto inventory).
4. **Map to verification methods.** For each requirement decide how it will be checked: unit or integration test, SAST rule, DAST check, configuration test, manual code review, or design review. Some requirements are not black-box testable.
5. **Review.** In a security code or design review, walk the relevant chapters and record pass, fail or not applicable with evidence, citing full IDs (`v5.0.0-8.2.1` style).
6. **Verify that the control works as built.** Do not accept "we use framework X" as proof. Write a negative test that tries the attack the requirement prevents (for example cross-tenant object access for V8, an `alg=none` or wrong-key token for V9, a stale session after logout for V7) and keep it in CI as a regression test. Pair with DAST and targeted penetration testing for runtime behaviour.
7. **Track and report** coverage by chapter and level; feed failures into the backlog with severity.
8. **Re-baseline** when ASVS ships a new version, using the OWASP mapping file.

## Limits and critiques

- **Not a certification.** OWASP does not certify tools or vendors against ASVS, and "ASVS compliant" claims are self-declared.
- **Scope is the application.** It deliberately excludes infrastructure, CI/CD and organisational process; it is not a full AppSec programme (see OWASP SAMM for that).
- **Web-centric.** Mobile has its own standard (OWASP MASVS); IoT, desktop and AI/LLM-specific risks are thin **[practitioner opinion; check for newer OWASP AI verification projects]**.
- **Size and effort.** About 350 requirements is heavy for small teams; without tailoring it becomes a box-ticking checklist, which OWASP itself warns against.
- **Level reshuffle.** The 5.0 level model and renumbering mean 4.0.3 based contracts, tools and reports need remapping.
- **Testability varies.** Several requirements need source access or design documents; black-box pen tests alone cannot verify full Level 2 or Level 3.

## Relationships

- **NIST CSF 2.0**: ASVS supports CSF Protect outcomes, mainly PR.PS (Platform Security, including secure software development practices) and PR.AA (identity, authentication and access control), and PR.DS (data security). There is no official OWASP to CSF 2.0 mapping **[Unverified: none found]**; NIST SP 800-218 (SSDF) is the closer NIST companion for process.
- **CIS Controls v8.1**: implements Control 16 (Application Software Security) at the requirement level; CIS Control 16 asks for secure development practice, ASVS says what the software must do.
- **CIS Benchmarks**: complementary. Benchmarks harden the platform the app runs on; ASVS V13 (Configuration) covers the app's own configuration.
- **MITRE ATT&CK**: different altitude. ATT&CK describes adversary behaviour after or during intrusion; ASVS prevents application weaknesses that enable techniques such as Exploit Public-Facing Application (T1190) or credential abuse. CWE and CAPEC are the more natural bridges from ASVS to attacks.

## Sources

| URL | Title | Date |
|---|---|---|
| https://owasp.org/www-project-application-security-verification-standard/ | OWASP Application Security Verification Standard (project page) | Accessed 2026-09-29 |
| https://github.com/OWASP/ASVS/releases | OWASP/ASVS releases (5.0.0 dated 2025-05-30; Bleeding Edge 2026-09-03) | Accessed 2026-09-29 |
| https://github.com/OWASP/ASVS/tree/master/5.0/en | ASVS 5.0 English source files (chapter list) | Accessed 2026-09-29 |
| https://raw.githubusercontent.com/OWASP/ASVS/master/5.0/en/0x03-What-is-the-ASVS.md | What is the ASVS? (5.0 levels, ID format, scope) | Accessed 2026-09-29 |
| https://owasp2025globalappseceu.sched.com/event/1whCc/introducing-the-50-release-of-the-asvs | Introducing the 5.0 release of the ASVS, Global AppSec EU 2025 | 2025-05-30 |
| https://owasp.github.io/blog/2025/04/09/asvs-rc1-review | ASVS 5.0 RC1 is ready for your review | 2025-04-09 |
| https://www.nist.gov/cyberframework | NIST Cybersecurity Framework 2.0 | Published 2024-02-26 |
