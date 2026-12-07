# Enterprise architecture in practice (short independent summary)

Shared knowledge file for the "Enterprise Architect" persona. Researched 2026-09-29; rewritten as a short summary 2026-12-07. Written in our own words; scaling advice is practitioner opinion.

Source: The Open Group, ArchiMate Specification (ArchiMate 4, April 2026), https://www.opengroup.org/archimate-forum/archimate-overview ; C4 model, https://c4model.com/
Licence note: ArchiMate is a proprietary, trademarked Open Group standard and business capability guidance is largely member-only; the C4 model site is CC BY 4.0. This file is an independent summary of these practices, not the text of any of them.

## Right-sizing EA

| Context | What EA looks like | Minimum useful set |
|---|---|---|
| Start-up or scale-up | No EA team; senior engineers own architecture | Decision records in repositories, context and container diagrams per system, a handful of principles, an advice process instead of a review board |
| Mid-size, several products | A few architects acting as advisers and connectors | The above, plus a business capability map, an application inventory mapped to capabilities, an open advisory forum |
| Large or regulated | Formal EA function with governance duties | The above, plus a tailored method (for example TOGAF), a modelling language and repository, a board for high-risk decisions only, an exceptions log, security architecture integration |

Rule of thumb: add governance only where a wrong decision is costly or hard to reverse; keep low-risk decisions fast; judge EA by decisions enabled and duplication avoided, not documents produced.

## Lightweight practices

- **Business capability map:** a stable view of what the business does, independent of who does it or which system supports it; the anchor for investment, risk and duplication heat maps.
- **Architecture decision records:** one short record per significant decision (context, decision, status, consequences), kept with the code and superseded rather than deleted.
- **Advice process:** anyone may make an architectural decision after seeking advice from those affected and those with expertise, and must record it.
- **C4 model:** four zoom levels of diagram (system context, containers, components, code), notation-independent; good for solution reviews.
- **ArchiMate:** an Open Group modelling language for cross-domain impact analysis; version 4 (2026) simplified the concept set. Powerful but heavy for small teams.

## How the persona uses it

- Right-size the review by reversibility and blast radius: advice and a decision record for low risk, formal review for high risk.
- Ask for context and container diagrams first; they expose dependencies, trust boundaries and data stores quickly.
- Check which capability a system serves and whether another system already serves it.

## Limits

Lightweight practices depend on culture and discipline; without them, decision records go stale and the advice process becomes "decide alone". Heavy frameworks fail the other way, producing documents nobody reads.
