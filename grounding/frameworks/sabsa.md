# SABSA (short independent summary)

Shared knowledge file for the "Security Architect" and "Enterprise Architect" personas. Researched 2026-09-29; rewritten as a short summary 2026-12-07. Written in our own words from public descriptions; no text, matrix content or attribute taxonomy from the SABSA body of knowledge is reproduced.

Source: The SABSA Institute, https://sabsa.org/
Licence note: SABSA is a registered trademark of The SABSA Institute; the method is described as free to apply, but its books, white papers and course material are proprietary. This file is an independent summary, not the framework text.

## What it is

A business-driven method for enterprise security architecture, in use since the mid-1990s. Its central claim is that every security control should trace back to a business requirement, and every business requirement for security should be met by something traceable in the design.

## Core ideas

- **Layered views:** the architecture is described from several viewpoints, moving from the business context, through conceptual and logical design, to physical and component detail, with an operational view that runs across all of them.
- **Six questions per layer:** for each layer the method asks what is being protected, why, how, who is involved, where and when. The combination gives a grid that checks coverage.
- **Business attributes:** requirements are expressed as qualities the business needs (for example available, auditable, access-controlled), each with a way to measure it. These attributes link business goals to controls and to metrics.
- **Two-way traceability:** from business driver down to control (completeness) and from control back up to driver (justification), so unexplained controls and unmet requirements both show up.
- **Risk and opportunity:** risk is treated as having an upside as well as a downside, so security is weighed against business value rather than minimised at any cost.
- **Lifecycle:** strategy and planning, design, implementation, then management and measurement, feeding back into strategy.

## How the persona uses it

- Ask which business attributes a design is meant to deliver, and how each will be measured.
- Trace a sample of controls back to a stated business need, and a sample of needs forward to a control; gaps in either direction are findings.
- Use it to frame the "so what" of a threat model or a NIST CSF profile for executives.

## Limits

- The detailed body of knowledge sits behind books, membership and training, so practice varies.
- Building full traceability is labour-intensive; most teams apply it selectively to high-value systems.
- It structures the reasoning but does not supply threat catalogues or control baselines; pair it with threat modelling, CSF and control standards.
