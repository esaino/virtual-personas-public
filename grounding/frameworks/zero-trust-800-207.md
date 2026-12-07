# Zero Trust Architecture: NIST SP 800-207 and SP 1800-35

Shared knowledge file for the "Security Architect" persona. Researched 2026-09-29. Paraphrased from public NIST sources; short quotes only for definitions.

| Field | Value |
|---|---|
| Full name | NIST Special Publication 800-207, Zero Trust Architecture |
| Publisher | National Institute of Standards and Technology (NIST) |
| Edition / version | Final, original edition. No Revision 1 published or in public draft as of 2026-09-29 (CSRC page and zero trust news feed checked) |
| Publication date | August 2020 (CSRC lists 11 August 2020) |
| URL | https://csrc.nist.gov/pubs/sp/800/207/final ; https://doi.org/10.6028/NIST.SP.800-207 |
| Companion practice guide | NIST SP 1800-35, Implementing a Zero Trust Architecture (NCCoE), final, June 2025 (announced 10 to 11 June 2025). https://csrc.nist.gov/pubs/sp/1800/35/final ; full web version https://pages.nist.gov/zero-trust-architecture/ |
| Supplement | NIST SP 800-207A, A Zero Trust Architecture Model for Access Control in Cloud-Native Applications in Multi-Location Environments, September 2023 |
| Licence / usage | U.S. federal government works, not subject to copyright in the United States; free to use with attribution. SP 1800-35 names commercial products only to describe lab builds, not as endorsements |
| Date retrieved | 2026-09-29 |

---

## Purpose

SP 800-207 gives a vendor-neutral, abstract definition of zero trust (ZT) and zero trust architecture (ZTA): what the principles are, what logical components make the access decision, and how they can be deployed. NIST's definition treats ZT as a set of paradigms that shift defence away from "static, network-based perimeters" towards users, assets and resources. SP 1800-35 shows how to build it with commercial products in a lab, across 19 example implementations.

## Structure

### Seven tenets (SP 800-207 section 2.1)
| ID | Tenet (paraphrased) |
|---|---|
| T1 | Every data source and computing service counts as a resource, including personal devices that touch enterprise resources. |
| T2 | All communication is secured whatever its network location; being "inside" confers no trust. |
| T3 | Access to each resource is granted per session, with least privilege, and trust is evaluated before access. |
| T4 | Access is decided by dynamic policy using observable state: client identity, application or service, requesting asset, and behavioural and environmental attributes. |
| T5 | The enterprise monitors and measures the integrity and security posture of all owned and associated assets; no asset is inherently trusted. |
| T6 | Authentication and authorisation are dynamic and strictly enforced before access, in a continuous cycle of obtaining access, scanning, assessing threats and re-evaluating. |
| T7 | The enterprise collects as much information as it can about assets, network and communications and uses it to improve its security posture. |

(IDs T1 to T7 are local labels for this file; NIST numbers them 1 to 7 without a prefix.)

Section 2.2 adds six network assumptions (a "zero trust view of a network"): the private network is not an implicit trust zone; devices may not be enterprise owned; no resource is inherently trusted; not all resources are on enterprise infrastructure; remote subjects cannot trust their local network; and asset and workflow moves between enterprise and non-enterprise infrastructure need consistent policy.

### Logical components (section 3)
Control plane and data plane are separated.
| Component | Role |
|---|---|
| PE, Policy Engine | Makes and logs the grant, deny or revoke decision by feeding enterprise policy and external signals into a trust algorithm. |
| PA, Policy Administrator | Executes the PE decision: opens or shuts the communication path and issues session-specific credentials or tokens, by instructing PEPs over the control plane. |
| PEP, Policy Enforcement Point | Enables, monitors and terminates the connection between subject and resource; may be split into client-side agent and resource-side gateway, or be a single portal. |
| PDP | PE plus PA together form the Policy Decision Point. |

Policy inputs (data sources) feeding the PE: continuous diagnostics and mitigation (CDM) system, industry compliance system, threat intelligence feeds, network and system activity logs, data access policies, enterprise PKI, ID management system, and SIEM.

### Trust algorithm (section 3.3)
Inputs: access request, subject database and history, asset database and posture, resource requirements, threat intelligence. Two design choices:
- **Criteria-based vs score-based**: all fixed criteria must be met, or a weighted confidence score must exceed a per-resource threshold.
- **Singular vs contextual**: each request judged alone, or in the light of the subject's recent behaviour.
NIST calls contextual the ideal, since it can catch misuse of compromised credentials that stays within a role, but warns it needs state on all subjects and must be balanced against usability (excess re-authentication prompts).

### Architecture approaches (section 3.1)
| Approach | Gist |
|---|---|
| Enhanced Identity Governance (EIG) | Identity and its attributes are the primary policy driver. |
| Micro-segmentation | Resources or groups placed in segments guarded by gateways (NGFWs, host agents). |
| Network infrastructure and software defined perimeters (SDP) | Overlay network where the PA acts as network controller and reconfigures paths per decision. |

### Deployment variations (section 3.2)
| Model | Gist |
|---|---|
| Device agent / gateway | Agent on the endpoint talks to a gateway in front of each resource. |
| Enclave-based | Gateway fronts a group (enclave) of resources rather than each one, useful for legacy systems. |
| Resource portal | A single portal gateway, no endpoint agent; easier for BYOD but less device insight. |
| Device application sandboxing | Trusted, vetted apps run compartmentalised on the endpoint and alone may reach resources. |

### Other content
- **Use cases (section 4)**: satellite facilities, multi-cloud, contractors and non-employee access, cross-enterprise collaboration, public or customer-facing services.
- **Threats to ZTA (section 5)**: subversion of the PE/PA, denial of service against the PEP or PA, stolen credentials and insiders, limited visibility into encrypted traffic, theft of the stored policy and network data, proprietary lock-in, and non-person entities (AI and software agents) administering ZTA. The last one is directly relevant to agentic AI.
- **Migration (section 7)**: pure ZTA is rare; most enterprises run hybrid ZTA and perimeter. Steps: identify actors, identify assets, identify key processes and evaluate their risk, formulate policies, identify candidate solutions, deploy and monitor (often in observe-only mode first), then expand.

### SP 1800-35 (NCCoE practice guide, June 2025)
- 24 collaborators, 19 example builds across four lab "enterprises" (labelled E1 to E4 with build numbers such as E1B1).
- Phased approaches: **EIG crawl** (identity and posture basics), **EIG run** (richer conditional access), then **SDP, microsegmentation and SASE** builds. ICAM underpins all of them.
- Five volumes: A executive summary; B architecture, builds and findings; C implementation and hardening; D functional demonstrations of use cases; E mappings to CSF 2.0, SP 800-53 and other standards.
- Practical value: shows real integration issues (identity federation, device posture signals, policy consistency across vendors) and that no single product delivers ZTA.

### SP 800-207A (September 2023)
Extends ZTA to cloud-native, multi-cloud apps: identity-based, application-level policies enforced by API gateways, sidecar proxies and service mesh, with workload identity (for example SPIFFE). Distinguishes identity-tier policy from network-tier policy.

### Other related references (not re-verified on 2026-09-29)
- NIST CSWP 20, Planning for a Zero Trust Architecture (listed as related on the 800-207 page; date believed May 2022, unverified).
- CISA Zero Trust Maturity Model v2.0 (believed April 2023, unverified): five pillars (Identity, Devices, Networks, Applications and Workloads, Data) and maturity stages Traditional, Initial, Advanced, Optimal. Not NIST, but commonly paired with 800-207.

## How a practitioner applies it in a design review

1. **List resources and subjects** (T1): every service, data store, API, workload identity, human and non-person entity (including AI agents) the design touches.
2. **Locate implicit trust.** Find any place where access is granted because of network location, VPN membership, shared secrets or a flat VPC. Each is a finding against T2 and T3.
3. **Draw the decision path.** For each access flow, name the PEP, the PDP (PE plus PA) and the policy inputs. Unclear or missing PEPs are the most common gap.
4. **Check signal quality.** Which posture, identity and threat signals reach the PE? Are they fresh? Is device posture actually enforced, or just logged?
5. **Choose the trust algorithm style** per resource (criteria or score; singular or contextual) proportional to sensitivity.
6. **Session scope and revocation.** Confirm per-session, least-privilege tokens with short lifetimes and a tested revocation path (T3, T6).
7. **Threats to the ZTA itself** (section 5): harden and make the PDP highly available, protect policy stores, plan for PEP denial of service, and govern any non-person entity that can change policy.
8. **East-west and workload traffic.** Apply 800-207A patterns (mTLS, workload identity, service mesh authorisation) not just user-to-app controls.
9. **Telemetry loop** (T7): logs from PEPs and PDP flow to SIEM and back into policy.
10. **Migration plan.** Hybrid is normal: sequence by risk, start in monitor mode, use SP 1800-35 builds as reference patterns, and map outcomes to CSF 2.0 using Volume E.

## Limits and critiques

- **Abstract by design.** 800-207 defines concepts, not products or configurations; "zero trust" is heavily marketed and many products claim ZTA while delivering one component (often only a PEP).
- **Dated in places.** Written in 2020 with a U.S. federal lens (TIC 3.0, EINSTEIN, CDM). Little on SaaS-heavy estates, workload identity at scale or AI agents beyond the brief NPE note. No revision has been published as of 2026-09-29.
- **The PDP becomes a crown jewel** and a single point of failure; availability and integrity of the decision path are critical and often underdesigned.
- **Signal dependency.** Dynamic policy is only as good as asset inventory, device posture and identity hygiene; weak CMDB and IAM make ZTA theatre.
- **Cost and complexity.** SP 1800-35 itself shows lengthy integration effort across vendors; legacy and OT systems often need enclave compromises.
- **Visibility tension.** Pervasive encryption reduces network inspection, pushing detection to endpoints and logs.
- **Not a risk method.** ZTA says how to mediate access, not which resources matter most; that needs a threat model and business context.

## Relationships

- **NIST CSF 2.0.** ZTA realises many PR.AA, PR.DS, PR.IR and DE.CM outcomes; SP 1800-35 Volume E maps builds to CSF 2.0. CSF supplies the governance and prioritisation ZTA lacks.
- **Threat modelling.** STRIDE's Spoofing and Elevation of Privilege categories map directly to what the PEP and PDP must stop; a threat model tells you where PEPs belong and how strict the trust algorithm must be. 800-207 section 5 is effectively a mini threat model of ZTA itself.
- **SABSA.** ZTA is a logical and physical layer pattern in SABSA terms; SABSA business attributes (for example "access-controlled", "available") justify which resources get which policy strictness, and SABSA traceability links each PEP back to a business driver.
- **MAESTRO.** Agentic AI systems are non-person entities making requests on behalf of users; MAESTRO layers (agent frameworks, deployment and infrastructure, agent ecosystem) highlight threats such as agent impersonation and privilege escalation that ZTA controls (workload identity, per-session scoped tokens, contextual trust algorithms) mitigate. 800-207 section 5.7 already flags NPE risk.
- **TOGAF and Zachman.** ZTA is a reference architecture that fits TOGAF's Technology and Security Architecture views (Phases B to D, with the TOGAF Security Architecture guidance); in Zachman terms it spans the Where (network) and Who (people and identities) columns at the Designer and Builder rows.

## Sources

| # | URL | Title | Date |
|---|---|---|---|
| 1 | https://nvlpubs.nist.gov/nistpubs/specialpublications/NIST.SP.800-207.pdf | NIST SP 800-207, Zero Trust Architecture (full text read for tenets, components, approaches, deployment models) | 2020-08 |
| 2 | https://csrc.nist.gov/pubs/sp/800/207/final | CSRC publication page for SP 800-207 | retrieved 2026-09-29 |
| 3 | https://csrc.nist.gov/pubs/sp/800/207/a/final | NIST SP 800-207A, ZTA model for access control in cloud-native applications | 2023-09 |
| 4 | https://csrc.nist.gov/pubs/sp/1800/35/final | NIST SP 1800-35, Implementing a Zero Trust Architecture: High-Level Document | 2025-06 |
| 5 | https://pages.nist.gov/zero-trust-architecture/ | NIST SP 1800-35 Full Document (web) | 2025-06 |
| 6 | https://www.nccoe.nist.gov/news-insights/nist-publishes-final-special-publication-1800-35-implementing-zero-trust-architecture | NCCoE news: NIST publishes final SP 1800-35 | 2025-06 |
| 7 | https://csrc.nist.gov/news?topics-lg=28469%7Czero+trust | CSRC zero trust news feed (checked for revisions; none to 800-207 found) | retrieved 2026-09-29 |

Note: the NCCoE project page returned HTTP 403 during research, so any post-June 2025 additions to the SP 1800-35 project (new builds or supplements) could not be checked directly.
