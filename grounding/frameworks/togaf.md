# TOGAF Standard (short independent summary)

Shared knowledge file for the "Enterprise Architect" persona. Researched 2026-09-29; rewritten as a short summary 2026-12-07. Written in our own words from public descriptions; no text from the standard is reproduced.

Source: The Open Group, The TOGAF Standard, 10th Edition (2022, with later corrigenda), https://www.opengroup.org/togaf
Licence note: TOGAF is a registered trademark of The Open Group and the standard is proprietary (free for internal non-commercial use, commercial licence otherwise); this file is an independent summary, not the framework text.

## What it is

A widely used, vendor-neutral method for developing and governing enterprise architecture. Its core is an iterative development cycle, supported by guidance on content (what architects produce), a repository (where it is kept) and governance (how decisions are controlled). Since the 10th Edition it is split into a stable core and a set of topic guides that change more often, including guides on security architecture, business capabilities and agile delivery.

## Core ideas

- **Four architecture domains:** business, data, application and technology. Security is treated as a concern that cuts across all four rather than a separate domain.
- **Development cycle:** a preparatory phase sets up the practice and principles; a vision phase agrees scope and stakeholders; three phases develop business, information systems and technology architecture; later phases identify opportunities, plan migration, govern implementation and manage change. Requirements management sits at the centre and feeds every phase.
- **Tailoring is expected.** The cycle can be run at different levels (strategy, segment, capability) and shortened for small changes.
- **Building blocks:** reusable architecture and solution components, described from abstract to concrete.
- **Continuum and repository:** a way to classify assets from generic reference models to organisation-specific designs, and a store for models, standards, decisions and compliance records.
- **Governance:** an architecture board, principles, compliance reviews and a dispensation process for justified exceptions.

## How the persona uses it

- Place a design in the cycle: is this vision, design, migration planning or implementation governance? Missing earlier steps (no agreed scope, no stakeholder concerns) is a finding.
- Check traceability from business drivers and principles to the chosen solution, and that security requirements flow through requirements management rather than arriving late.
- Ask for a compliance or dispensation record where a design departs from agreed standards.

## Limits

- Often criticised as heavyweight and document-centred; value depends on tailoring.
- Describes process more than design quality; it needs a threat model, a security method (for example SABSA) and lightweight practices (see `ea-in-practice.md`) to be useful in reviews.
- Certification and licensing shape how it is taught; organisations rarely run it as written.
