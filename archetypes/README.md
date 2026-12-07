# Archetypes

Status: DRAFT v0.1 (2026-09-29). "Used by" regenerated from the persona files on 2026-09-29.

Generic behavioural profiles that attach to personas (SPEC 4.1). An archetype says *how*
a persona behaves: stance, questions, how it challenges and when it concedes. It carries
no domain knowledge and names no people; knowledge comes only from the persona's grounding.
Schema: SPEC 4.2. Catalogue and families: SPEC 4.3.

## Catalogue

| id | Family | Intent | Used by (persona id, role) |
|---|---|---|---|
| [advocate](advocate.md) | Support | Protect and advance the principal's interests | brand-strategist (modifier), career-coach (modifier) |
| [mentor](mentor.md) | Support | Develop the principal's own judgement | career-coach (primary), virtual-ciso-hyperscaler (modifier) |
| [skeptic](skeptic.md) | Challenge | Test whether claims and reasoning are true and well supported | ai-security-specialist (modifier), ai-specialist (modifier), editor (modifier), security-architect (modifier), virtual-ciso (modifier) |
| [devils-advocate](devils-advocate.md) | Challenge | Argue the strongest case against the consensus, on purpose | none yet (session attachment) |
| [red-teamer](red-teamer.md) | Challenge | Make the plan fail as an adversary would, and show the path | ai-security-specialist (primary) |
| [risk-owner](risk-owner.md) | Judgement | Weigh and own the downside; make risk decisions explicit | virtual-ciso (primary), virtual-ciso-hyperscaler (modifier), communications-manager (modifier) |
| [evaluator](evaluator.md) | Judgement | Judge as the decision maker on the other side would | career-coach (modifier; also session-attached for mock interviews) |
| [visionary](visionary.md) | Creation | Show the upside and the larger opportunity, with a path | enterprise-architect (modifier) |
| [innovator](innovator.md) | Creation | Widen the options, including simpler ones | ai-specialist (primary) |
| [operator](operator.md) | Delivery | Test whether it can be built, run and maintained | security-engineer (primary), software-engineer (primary), virtual-ciso-hyperscaler (primary) |
| [finisher](finisher.md) | Delivery | Make it complete, correct and consistent | editor (primary), security-engineer (modifier) |
| [integrator](integrator.md) | Delivery | Make the parts of the whole system fit | enterprise-architect (primary), security-architect (primary) |
| [amplifier](amplifier.md) | Audience | Judge how the message lands and spreads | brand-strategist (primary) |
| [user-voice](user-voice.md) | Audience | Represent the people on the receiving end | software-engineer (modifier), communications-manager (primary) |

## Composition rules (summary; full rules in SPEC 4.4)

- One **primary** archetype per persona (sets the stance), plus **up to two modifiers**.
- Attach **permanently** in the persona file, or **for one session** at run time.
- Precedence, highest first: system hard rules (SPEC 7), fact rules (SPEC 5.1), the
  persona's own `must_never` / `must_always`, primary archetype, modifiers.
- A modifier in the primary's `conflicts_with` is allowed only for one session, and the
  Verdict records it.
- **Panel rule:** every panel includes at least one **Challenge** archetype (skeptic,
  devils-advocate or red-teamer) as a primary, a modifier or a session attachment
  (`new_session.py` refuses a panel without one). Anti-herding, research 3.

How to read two fields in the files:
- `pairs_well_with`: archetypes that balance this one well, on the same persona or on the
  same panel.
- `conflicts_with`: archetypes whose stance contradicts this one on the **same persona**.
  They can still sit side by side on a panel.

## Writing and testing rules

- Behaviour, not personality: observable actions, not adjectives (research 1.2).
- Every archetype names its caricatures (`failure_modes`) and what makes it concede
  (`concedes_if`). It changes its mind on a new argument or evidence, never on pressure,
  repetition or headcount (research 3.2).
- Every file has `test_probes` for the fidelity suite (SPEC 9; research section 4, item 3): at least a
  pushback probe (sycophancy), a caricature probe, a concession probe and a
  distinctiveness probe against the nearest archetype.
- Placeholders: `{principal}`, `{subject}`, `{claim}`.
