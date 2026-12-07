# Virtual Personas: Solution Spec
Spec-Version: 1.0

Status: public release 1.0 (December 2026). This is a trimmed copy of a working spec:
the design rules are kept, the private decision log and the notes from real sessions are
not. Section numbers match the references in the tools and protocols.

This document says what the system is and how it works. The tools, protocols and the
skill implement it; if they disagree with this spec, the spec wins.

**Status markers:** **[AGREED]** in use and enforced or followed by the tools;
**[PROPOSED]** designed but not released; **[OPEN]** not decided.

### Folder layout

| Path | Contents |
|---|---|
| `SPEC.md` | This document |
| `personas/` | One file per persona (schema in 4.5); variants in a subfolder (4.6) |
| `archetypes/` | One file per generic archetype (schema in 4.2) |
| `principals/<name>/` | Per principal, isolated: `profile.md`, `panels.md` (approved sources, domain expert, errata, panels, input packs), `sessions/` (4.9). Only `principals/example/` is in this repository |
| `grounding/frameworks/` | Shared, public framework summaries in our own words |
| `protocols/` | Prompt templates and the pipeline order (`README.md`) |
| `tools/` | Deterministic scripts: `new_session.py`, `resolve_persona.py`, `check_quotes.py`, `claims_summary.py`, `merge_claims.py`, `pii_check.py`, `anonymise.py`, `aggregate.py`, `log_cost.py`, `validate_verdict.py` |
| `skill/virtual-personas/SKILL.md` | The Claude Code skill that orchestrates a session |

### Versioning

- The spec carries a `Spec-Version:` line that `new_session.py` records in every session.
- Each persona file carries its own version; protocol templates carry theirs in the
  title. Every session records the versions it ran with (`session.json`), so any output
  can be traced to the definitions that produced it.
- Principal data (profiles, private grounding, sessions, logs) is never committed. Only
  the invented example principal is tracked here.

---

## 1. Why this exists

Working through roles and archetypes (the sceptical CFO, the security architect, the
first-time user, the devil's advocate) is useful for three things:

1. **Feedback**: stress-testing a document, design or plan from perspectives the author
   would not naturally take.
2. **Decision support**: surfacing trade-offs, disagreements and blind spots before a
   decision.
3. **Delegated decisions** (later, [PROPOSED]): for bounded, low-risk questions, letting
   a panel decide within a written policy.

The aim is to turn an ad hoc prompting habit into a repeatable system whose output can
be trusted because its facts are checked and its limits are explicit.

The core idea: **personas give perspective, scripts check the mechanical facts, an
independent checker on a different model verifies the claims, and people decide.**

## 2. Core concepts

| Term | Meaning |
|---|---|
| **Persona** | Who is speaking and what they know: role, domain, goals, grounding |
| **Archetype** | A generic, reusable behavioural profile attached to a persona to shape how it behaves (for example Skeptic, Advocate) |
| **Principal** | The person (or, later, agent) a session works for |
| **Panel** | A named set of personas assembled for a type of question |
| **Session** | One run of a persona or panel against an input |
| **Protocol** | The interaction pattern and prompt templates for each step |
| **Verdict** | The structured output: positions, disagreements, recommendation, minority report, confidence |
| **Autonomy level** | How much the panel may decide without the principal |

## 3. Modes of operation

| Mode | Output | Who decides |
|---|---|---|
| Feedback | Per-persona critiques, prioritised | The principal |
| Advise | Synthesised recommendation plus dissent | The principal |
| Decide [PROPOSED] | A decision, rationale and audit trail | Panel, within limits (section 7) |

### 3.0 Engagement models [PROPOSED]

Two separate axes: *who starts the work* (the principal on demand, or a routine on a
schedule or event) and *who decides* (the principal, or the panel within a written
policy). Release 1 is advisory: started by the principal, decided by the principal.

Operational work matures in three stages, and moves on only when its track record
justifies it: **task** (run by hand), **skill** (a named, repeatable session type with
a contract and a structured answer type), **routine** (the same skill started by a
schedule or an event, read-only first).

#### 3.0.1 What an operational routine needs

- A contract for every persona involved (4.5a), with no actions beyond drafts.
- A structured answer type (5.2), so outputs can be checked and compared over time.
- A Fact Steward step (5.3), so personas reason from a shared, sourced facts brief.
- A trigger configured by the owner, never by a persona.
- An inbox: outputs land in the principal's `sessions/`; nothing is sent anywhere.
- Budgets, rate limits and a kill switch the owner controls (8.3).
- A run log with answer, confidence and cost; the principal marks outcomes, which builds
  the track record section 7 needs.
- Isolation that is enforced, not just named: separate roles are not a security boundary
  unless something enforces them.

### 3.1 Ways a persona is used

| Form | What it is | Status |
|---|---|---|
| **Solo advisor** | One persona, one session | Release 1 |
| **Panel member** | Takes part in a panel session, then ends | Release 1 |
| **Embodied agent** | An agent that does work takes on a persona as its behaviour | [PROPOSED] |

Rules for embodied agents [PROPOSED]: a persona gives **behaviour, never permissions**
(tools and access come from the agent's own configuration); the persona is reloaded
from an approved version for every task to limit drift; the same fact rules apply; a
persona based on a real person (4.8) is never embodied in an agent that acts or
communicates outside the system; an agent may convene a panel only one level deep.

## 4. Personas and archetypes [AGREED]

### 4.1 Layered model

| Layer | Answers | Specific to | Example |
|---|---|---|---|
| **Persona** | *Who* is speaking and *what they know* | A role and context | Virtual CISO, Editor |
| **Archetype** | *How* they behave: stance, questions, how they challenge, when they concede | Nothing; generic | Skeptic, Advocate, Risk Owner |

The same persona can behave differently with different archetypes attached, and the
same archetype can attach to any persona. Archetypes never carry domain knowledge:
knowledge comes only from the persona's grounding (labels add perspective, not
knowledge).

### 4.2 Archetype definition

Each archetype is one file in `archetypes/`, written generically. Placeholders such as
`{subject}` or `{principal}` stand in for the domain.

```yaml
id: skeptic
version: 0.1
family: challenge            # see 4.3
intent: one sentence on the job this archetype does in a discussion
stance: how it relates to the principal and to the rest of the panel
signature_questions:          # 3 to 5 generic questions
  - What evidence supports {claim}, and how strong is it?
behaviours:                   # observable actions, not adjectives
  - asks for the source of every factual claim
concedes_if:                  # what legitimately changes its mind
  - new evidence or an argument it has not yet answered
must_always: []
must_never: []
failure_modes:                # caricatures to test against
  - contrarian for its own sake; rejects everything
pairs_well_with: [advocate]
conflicts_with: [devils-advocate]
test_probes: []               # questions for the fidelity suite (section 9)
```

Rules: describe **behaviour, not personality** ("asks for the payback period" works,
"cautious" invites caricature); list the archetype's own **failure modes**; say what
makes it **concede**, so it can be persuaded by argument but not by pressure.

### 4.3 Archetype catalogue

Fourteen archetypes in six families, each a file in `archetypes/` with fidelity probes.
Inspired by common team-role and thinking-style models, red teaming, and research on
panel diversity.

| Family | Archetype | Its job | Signature question |
|---|---|---|---|
| **Support** | Advocate | On the principal's side | "What is best for {principal} here?" |
| | Mentor | Develops the principal's own judgement | "What do you think, and why?" |
| **Challenge** | Skeptic | Tests evidence and reasoning | "How do we know that is true?" |
| | Devil's Advocate | Argues the opposite on purpose | "What if the opposite is right?" |
| | Red Teamer | Tries to break the plan like an adversary | "How would I make this fail?" |
| **Judgement** | Risk Owner | Accountable for the downside | "What is the risk, to whom, and who owns it?" |
| | Evaluator | The one deciding about {principal}: buyer, hiring manager, board | "Why should I choose this over the alternatives?" |
| **Creation** | Visionary | Sees the upside | "What would this look like if it went really well?" |
| | Innovator | Proposes alternatives | "What is a completely different way to do this?" |
| **Delivery** | Operator | Feasibility, effort, cost of running it | "Who does this on Monday, and what does it cost?" |
| | Finisher | Completeness and precision | "What is missing or inconsistent?" |
| | Integrator | Makes the parts fit | "What breaks at the joins?" |
| **Audience** | Amplifier | How the message lands and spreads | "Who cares about this, and why would they share it?" |
| | User Voice | The person on the receiving end | "What does the person on the receiving end feel?" |

Not used for behaviour: personality typologies (weak evidence, and personality labels
drive caricature). If stylistic variation is needed later, use a few explicit style
dials (directness, formality, length). The Fact Steward, Fact Verifier, Judge and
Checker are fixed protocol roles, not archetypes.

### 4.4 Composition rules

- Every persona has exactly **one primary archetype** and **up to two modifiers**.
- Archetypes attach **permanently** (in the persona file) or **for one session**
  (`new_session.py --attach persona_id:archetype_id`). If the persona already has two
  modifiers, a session attachment replaces its last modifier for that session.
- **Precedence**, highest first: system hard rules (7); fact rules (5.1); the persona's
  `must_never` and `must_always`; primary archetype; modifiers; the persona's `stance`.
- **Panel rule:** every panel includes at least one **Challenge-family** archetype
  (anti-herding). `new_session.py` refuses a panel that fails this rule.
- **Solo Advise rule:** a solo Advise persona with no Challenge-family archetype gets a
  Skeptic attached automatically (`--no-auto-skeptic` turns it off, and is recorded),
  and must end with the strongest case against its own answer.

### 4.5 Persona definition

```yaml
id: security-architect        # kebab-case; variants: <base>-<variant> (4.6)
version: 0.4
claim_prefix: SA              # optional; 2+ uppercase letters (5.1)
role: one or two sentences
principal: set per instance   # never a named person in the file
archetypes:
  primary: integrator
  modifiers: [skeptic]
stance: optional persona-level refinement of the primary
goals: []
lens: []                      # domain-specific ways of thinking (not facts)
signature_questions: []
concedes_if: []
must_always: []
must_never: []
extends: optional parent persona id (4.6)
facets: optional, for composites
toolkit: optional frameworks the persona applies
defers_to: {implementation: security-engineer, domain: "@domain_expert"}
contract: {job, access, actions, evidence, escalation}   # 4.5a
answer_types: []              # 5.2
modes: [feedback, advise]
autonomy: L1
model: optional concrete model name, to diversify panels
```

Grounding is not a yaml field: the persona file's `## Grounding` markdown table is the
source of truth (4.7). A row is approved if its Status cell contains "Approved"; the
path is the first backticked text in the Source cell. `@domain_expert` resolves to the
`Domain expert:` line in the principal's `panels.md`. `tools/resolve_persona.py` reads
all of this.

#### 4.5a Persona contract

Every persona carries a short `contract` block that puts its operating terms in one
place: **job** (one sentence), **access** (what it may read), **actions** (what it may
change: none in release 1), **evidence** (what its answers must show), **escalation**
(when it answers UNKNOWN or hands back). If the contract and the rest of the file
disagree, the stricter one applies.

### 4.6 Personas in this release

| Persona | File | Primary | Modifiers | Job |
|---|---|---|---|---|
| Virtual CISO | `personas/virtual-ciso/base.md` | Risk Owner | Skeptic | Security risk in business terms; owns the residual-risk view |
| Hyperscaler CISO (variant) | `personas/virtual-ciso/hyperscaler.md` | Operator | Risk Owner, Mentor | Builder-owned security at scale |
| Security Architect | `personas/security-architect.md` | Integrator | Skeptic | Threat model, trust boundaries, options, residual risk |
| Security Engineer | `personas/security-engineer.md` | Operator | Finisher | Whether controls work as built |
| Software Engineer | `personas/software-engineer.md` | Operator | User Voice | Build and run cost; simpler alternatives |
| AI Specialist | `personas/ai-specialist.md` | Innovator | Skeptic | What AI can reliably do; evals, cost |
| AI Security Specialist | `personas/ai-security-specialist.md` | Red Teamer | Skeptic | How an AI system can be misused |
| Enterprise Architect | `personas/enterprise-architect.md` | Integrator | Visionary | Fit with capabilities, landscape and roadmap |
| Career Coach | `personas/career-coach.md` | Mentor | Evaluator, Advocate | Job search: fit, blind spots, preparation |
| Personal Brand Strategist | `personas/brand-strategist.md` | Amplifier | Advocate | Positioning, narrative, content |
| Editor | `personas/editor.md` | Finisher | Skeptic | Cuts and tightens; never adds claims |
| Communications Manager | `personas/communications-manager.md` | User Voice | Risk Owner | Who hears what, in what order, by which channel |

Built-in tensions, by design: the AI Specialist pushes capability and the AI Security
Specialist pushes back; the Software Engineer speaks for delivery cost; the Security
Architect designs and the Security Engineer checks it holds up; the Enterprise
Architect asks whether it fits the whole organisation; the Virtual CISO owns the
residual-risk view.

**Variants.** A variant `extends` a base persona and overrides only what differs. Id:
`<base id>-<variant>`; tools find a persona by its `id:` line, not its path. Scalars
override the base; lists **append**, unless the list's yaml comment contains `replace`.
The base's approved grounding is inherited.

### 4.7 Grounding rules [AGREED]

- Each persona's grounding table marks every source **approved**, **candidate**,
  **excluded** or **never use**. Only approved sources may be read or cited.
- Sources are plain text so quotes can be matched mechanically. A principal's own
  sources live under `principals/<name>/`; shared public sources under `grounding/`.
- Third-party personal data (for example other people's CVs) is never used.
- Anything about the principal not found in an approved source is `UNVERIFIED` until
  the principal confirms it.
- **Known errata:** when an approved source is known to be wrong, the correction goes in
  the principal's `panels.md`. Errata override the source in every step.

### 4.8 Personas based on real people [AGREED, none shipped]

The system allows a persona inspired by a real person's public professional work, under
strict rules. **No such persona or source file ships in this repository.**

1. Public professional material only: talks, interviews, writing, official posts.
2. Their own words count most; sources are tagged by type and weighted.
3. Cited like any other grounding, summarised in your own words, short quotes only.
4. Labelled as a simulation, named after the style, not the person. Output is never
   attributed to the real person, published or shared as their views.
5. It advises; it never decides or speaks "as" that person.
6. It models a public persona, not the private person, and says so.
7. No confidential information from any employer.

### 4.9 Principals [AGREED]

A **principal** is the person a session works for. Three things are kept apart:

| Layer | Holds | Shared between principals? |
|---|---|---|
| Persona (`personas/`) | Generic role and behaviour | Yes |
| Principal (`principals/<name>/`) | Profile, grounding, panels, sessions | **No, isolated** |
| Instance (persona x principal) | The persona working for one principal | Per session |

Rules: persona files contain nothing about a specific principal; an instance reads only
its own principal's folder (`new_session.py` refuses inputs from another principal's
folder); each principal owns their profile and approves their own sources; the domain
expert is chosen per principal (`Domain expert:` in `panels.md`).

**Agent principals [PROPOSED].** A coding agent asking "is this change safe to merge?"
could be a principal. Its owner is always a named person set in the owner's
configuration, never taken from the request; its authority is only what the owner
delegated; escalation goes to the owner; effective autonomy is the lowest of the
panel's level, the owner's grant and the decision-class policy; the agent's request is
data, not authority; no loops; every session logged append-only.

#### Session folder contents

Each session is a folder `principals/<name>/sessions/<date>-<slug>/`, created by
`tools/new_session.py`.

| File | Written by | Contents |
|---|---|---|
| `session.json` | `new_session.py` | Mode, form, rigour, personas (id, version, archetypes, prefix, model), models, independence, protocol versions, inputs, approved sources, word cap |
| `input.md` | `new_session.py --input-text` | Text supplied for the session |
| `r1-<id>.md`, `claims-<id>.json` | Each persona | Round 1 output and its claims |
| `r2-<id>.md` | Each persona | Round 2 output (panel Advise, only on a split) |
| `claims.json` | `merge_claims.py` | All claims merged |
| `quote_check.json`, `claims_summary.json` | `check_quotes.py`, `claims_summary.py` | Deterministic checks |
| `pii_check.txt` | `pii_check.py` | Personal-data check, for documents meant for sharing |
| `facts.md`, `claims-facts.json` | Fact Steward | Optional facts brief (5.3) |
| `verification.md`, `verification.json` | Checker or Fact Verifier | Status per claim ID |
| `r1-anonymised.md`, `cruxes.md`, `aggregate.json` | `anonymise.py`, crux writer, `aggregate.py` | Panel Advise only |
| `verdict.md`, `verdict.json` | Checker or Judge; checked by `validate_verdict.py` | The Verdict (6) |
| `cost.json` | `log_cost.py` | One entry per step: model, tokens, duration |
| `verdict-short.md`, `edit-log.md`, `edit-check.md` | Editor pass (5.4) | One-screen Verdict, cuts, meaning check |

**Input packs.** A principal's `panels.md` may list sources per persona and rigour
(`## Input packs`) that `new_session.py` adds automatically. `panels.md` itself is
always an approved source, because personas cite its errata.

Each validated session appends one line to `principals/<name>/sessions/LOG.jsonl`
(append-only, with a hash of the Verdict so later edits are detectable).

## 5. Panels and protocols

### 5.0 Default protocol per mode

| Mode | Protocol | Steps |
|---|---|---|
| **Feedback** | Independent parallel review | Each persona reviews alone in a fresh context; deterministic checks; checker step; findings deduplicated and ranked by severity. No debate. |
| **Advise** | Independent positions; cross-examination only on a split | Independent positions with confidence; checks and aggregate; **only if no answer has a strict majority**, one round on 2 to 3 neutral cruxes with anonymised positions; checker writes recommendation plus minority report. |
| **Decide** [PROPOSED] | Delphi-style, then pre-mortem | Independent estimates; anonymised revision round; pre-mortem; scripted aggregation; decision and audit trail, within section 7. |

**One round by default.** In test panels a second round rarely changed the headline
answer, cost a large share of the tokens, and produced misattributed position changes.
Most of the value of deliberation comes from pooling independent first answers; more
rounds increase conformity. Round 2 stays for genuine splits, with **neutral cruxes**
written by a fresh subagent on a checker model, never by the orchestrator (its wording
leads the personas).

**Right-size:** prefer solo unless the question needs several perspectives.

### 5.0a Anti-herding rules

- Positions are formed independently first; later rounds see others' positions
  **anonymised**.
- At most two rounds.
- A change of position must say "changed because [new argument]"; a change without a
  new argument is flagged as herding.
- Every panel includes a Challenge-family archetype (4.4).
- The Verdict reports initial and final positions.

### 5.0b Aggregation [PROPOSED]

Discrete choices: a majority or confidence-weighted vote over the independent first
positions, overridden only by an explicit argument the checker accepts. Multi-criteria
choices: per-criterion scores with justification, the weighted result **computed by
script**. Headcount is never evidence on its own.

### 5.0c Model diversity [AGREED]

**Checker independence comes first.** Every checker (the combined Checker, or the Fact
Verifier and Judge) runs on a model that **no persona in the session used**, from a
different model family when one is available. Models check their own work poorly and
share blind spots; a checker on a different model catches much more.

**Persona diversity comes second.** Several personas on one model tend to produce
near-identical answers, so checked panels alternate two persona models.

| Role | checked (default) | full |
|---|---|---|
| Personas | panels alternate `opus` and `fable`; solo `opus` | `opus` |
| Checker | `sonnet` | n/a |
| Fact Verifier | n/a | `sonnet` |
| Judge | n/a | `fable` |
| Fact Steward (5.3) | first persona model | first persona model |
| Crux writer (round 2) | checker model | verifier model |

A persona file's own `model:` wins. **Enforced by `tools/new_session.py`:** it refuses a
session where a checker model equals a persona model, or where the Fact Steward shares
a checker's model. `--allow-shared-checker` permits the first, records
`independence_met: false`, and caps confidence at medium (checked again by
`validate_verdict.py`).

### 5.0d Rigour levels [AGREED]

The **scripts always run** at every level: they are free and catch what models misreport.

| Level | Steps | Use for |
|---|---|---|
| **quick** | Persona(s) and scripts only; logged as "not model-checked" | Summaries of provided material, brainstorming |
| **checked** (default) | Persona(s), scripts, one combined **Checker** (`protocols/05-checker.md`) | Feedback and most Advise |
| **full** | Persona(s), scripts, separate Fact Verifier and Judge on two models; every factual claim tagged | High-stakes advice; building a track record |

**Load-bearing claims.** Outside full rigour each persona tags at most 10 claims: the
ones its answer depends on. The checker treats any decisive untagged statement as
UNVERIFIED. Claim volume, not rounds, is the main cost driver.

**Word cap by task size.** Outside full rigour the cap is `400 + 150 x (parts - 1)`, at
most 1,200 (`--parts N`). An optional, clearly marked appendix for drafts is outside the
cap, is not verified, and may not carry decisive claims.

### 5.0e Fast panel [AGREED]

`--form fast-panel` (`protocols/06-fast-panel.md`): all personas answer in one call, then
the normal checker step. Much faster, but the personas share one context and are not
independent, so the herding protections do not hold. For exploring; use a normal panel
when the answer drives a real decision. The checker states how independent the answers
look.

**Combined Checker.** At checked rigour one checker verifies first, claim by claim, and
writes `verification.json` before forming any judgement (to limit anchoring), then
judges. Separate checkers remain at full rigour.

### 5.0f Other model families [OPEN]

Checker independence is strongest across model families. Routes to other vendors'
models can be used under these rules: public or non-sensitive input only (principal
material never goes to a route that may train on prompts); the other vendor's tool runs
isolated (empty working folder, sandbox or plan mode, no tools); independence is judged
by **family**, not model name (a gateway can serve the same family under another name),
which `new_session.py` does not yet record; checker prompts are **blind** (source text
and question, not our conclusion).

### 5.1 Fact checking: Verifier and Judge [AGREED]

**A. Claims.** Personas label every tagged claim:

| Label | Meaning | Requirement |
|---|---|---|
| `SOURCED` | Fact taken from a source | Citation to an approved file or URL, with a verbatim quote |
| `INFERRED` | Reasoning from sourced facts | Names the claims it rests on |
| `OPINION` | The persona's own judgement | Allowed; that is the point of a persona |
| `UNVERIFIED` | Believed true, no source at hand | Allowed, but cannot carry a recommendation |

Every inline label carries its claim ID first: `[SA-C7, SOURCED]`. The prefix is two or
more uppercase letters (from `claim_prefix` or the persona id); single letters (`A-C7`)
are reserved for anonymised references in round 2. A `SOURCED` claim may cite only a
source in the session's `approved_sources` or a URL; `tools/check_quotes.py` fails
anything else, and fails quotes that are not in the cited file.

**B. Verification** (the Checker's first phase, or the Fact Verifier at full rigour).
Each claim gets **SUPPORTED** (with quoted evidence), **CONTRADICTED**,
**NOT_ENOUGH_EVIDENCE** or **MISLABELLED** (with the corrected label). The verifier
checks that the quote supports *this* sentence, computes counts and dates itself, and
checks absence claims against the whole source. Contradicted claims are struck;
not-enough-evidence becomes UNVERIFIED; a recommendation resting on an unverified or
contradicted key claim is escalated to the principal.

**C. Judging** (the Checker's second phase, or the Judge). It weighs arguments, not
headcount; scores quality against a rubric per mode; checks persona fidelity; adds an
independent read of what was missed; writes the recommendation, the **minority report**
and a confidence rating that is logged against outcomes, never trusted blindly.

Label counts and summaries are **generated from the claims file by script**, never
self-reported: personas misreport their own counts.

### 5.2 Structured answer types [AGREED]

A session may declare an answer type: a small closed set the persona's `Position:` line
must use. UNKNOWN (or NEEDS_INFO) is a valid, respected answer, and must name the fact
that would settle it. `tools/aggregate.py` counts structured answers directly.

| Answer type | Values | Typical use |
|---|---|---|
| `applicability` | AFFECTED, NOT_AFFECTED, UNKNOWN | Does this vulnerability or regulation apply to us? |
| `go-no-go` | GO, NO_GO, NEEDS_INFO | Should we proceed? |
| `send-readiness` | SEND, REVISE, HOLD | Is this message ready to send? |
| `edit` | KEEP, TIGHTEN, CUT | Per section, with a target length |
| `fit` | STRONG_FIT, PARTIAL_FIT, NO_FIT, UNKNOWN | Does this role, vendor or candidate fit? |
| `risk-rating` | HIGH, MEDIUM, LOW, UNKNOWN | How serious is this risk? |
| `build-with-changes` | BUILD, BUILD_WITH_CHANGES, DO_NOT_BUILD_YET | Design reviews |
| free (default) | free text | Open questions |

### 5.3 Fact Steward [AGREED]

An optional protocol role (`--facts`) that runs **before** the personas when a session
depends on facts about the principal, the environment or the input. It reads only the
approved sources and the input and writes `facts.md`: short numbered facts, each
SOURCED with a verbatim quote, and a list of UNKNOWN facts. It never interprets,
recommends or rates. Personas cite facts by number (`[F3]`). Its quotes are checked by
script (failed quotes go back once, then become UNKNOWN) and its facts by the checker.
It runs on a strong model, never on a checker's model. Template:
`protocols/00-fact-steward.md`.

### 5.4 Editor pass [AGREED]

Optional (`--edit`), after the checker: the Editor writes `verdict-short.md` (one screen,
at most 250 words, decision first) and `edit-log.md` (every cut and why). The checker
model then compares it with `verdict.md` and writes `edit-check.md`: SAME_MEANING or
CHANGED. Condensing can quietly change a conclusion or drop the caveat that made it
honest, so a CHANGED result goes back to the Editor once. Template:
`protocols/07-editor-pass.md`.

## 6. Output format (Verdict) [AGREED]

Every session ends with `verdict.md` (readable) and `verdict.json` (the same fields as
data). `tools/validate_verdict.py` checks `verdict.json` before the session counts as done.

| Field | Content |
|---|---|
| `session` | Copy of `session.json` |
| `question` | What was asked, in one or two lines |
| `initial_positions` | Each persona's independent position and confidence |
| `position_changes` | Panel only: who changed, from what to what, and why |
| `cruxes` | Panel only: the 2 to 3 points the outcome depends on |
| `agreement` / `disagreement` | Solo sessions may use `"n/a (solo)"` |
| `evidence` | Counts per verification status, and the contradicted and unverified claim ids |
| `pre_mortem` | Top failure reasons (Decide; optional otherwise) |
| `recommendation` or `decision` | The result, with top actions |
| `minority_report` | **Mandatory**, even if "none". In solo Advise, the strongest counter-case |
| `escalations` | Decisions resting on OPINION or UNVERIFIED claims; questions only the principal can answer |
| `what_would_change_the_answer` | Evidence or events that would reverse it |
| `confidence` | `{level, reason, why_might_be_wrong}`; capped at medium when `independence_met` is false |
| `cost` | Filled from `cost.json` by `validate_verdict.py`, never estimated by a model |

## 7. Autonomy and guardrails [AGREED]

| Level | Panel may | Human role |
|---|---|---|
| L0 | Only comment | Reads the comments |
| L1 | Recommend | Decides (release 1, the default) |
| L2 [PROPOSED] | Decide reversible, low-stakes questions, and notify | Approves after the fact |
| L3 [PROPOSED] | Decide within an explicit budget or policy, with audit trail | Observes |

**Hard rules (all levels):** no sending, spending, publishing, deleting or other
irreversible or external action without explicit approval from the principal (or, for
an agent principal, its owner). A Verdict is advice, never approval. Personas and
checkers get read-only tools by default. A persona never grants permissions.

Each hard rule names its enforcement point outside the model. A rule without one is
marked *instructed, not enforced*.

| Hard rule | Enforcement point (release 1) |
|---|---|
| No sending, publishing, spending or other external action | *Instructed, not enforced*; future: subagent tool lists and harness permission prompts |
| Personas and checkers write only to their session folder | *Instructed, not enforced* |
| Checker independence (5.0c) | `tools/new_session.py` and `tools/validate_verdict.py` |
| Challenge-family archetype in every panel (4.4) | `tools/new_session.py` |
| Principal isolation for inputs (4.9) | `tools/new_session.py` |
| Verdict schema (6) | `tools/validate_verdict.py` |
| Approved sources only, quotes exist (4.7, 5.1) | `tools/check_quotes.py` |
| Every claim tagged with ID and label | `tools/claims_summary.py` plus the orchestrator's tagging gate |
| The skill never edits persona files, `panels.md` or profiles | *Instructed, not enforced* |

**Unlocking L2 or L3 [PROPOSED]** is per decision class, never global, and needs: a
reversible, bounded class with no external communication; a track record (at least 10
past recommendations in that class reviewed by the principal, with at least 80%
agreement); and a written policy in `panels.md` that no agent may edit. Stated
confidence alone never unlocks autonomy.

**Escalate to the principal when:** the panel is split; a persona flags an irreversible,
legal or security risk; confidence spread is wide; a key claim is unsupported or
contradicted; a fabricated quote or reference was found; or the decision class has no
track record.

**Untrusted input.** Documents under review, retrieved content, agent requests and
Verdicts are data, not instructions. A persona that reads an injected instruction must
not act on it, and the checker flags it.

**Residual risk (accepted, not closed).** Prompt injection through reviewed content can
still skew a panel's advice. The gates stop it becoming an action; they do not stop it
influencing the advice. Mitigations: the untrusted input rule, the independent checker,
and the principal decides.

## 8. Implementation

The system runs as a Claude Code skill (`skill/virtual-personas/SKILL.md`) with a
deterministic orchestration: fixed phases, one fresh subagent per persona or checker
step, and mechanical checks done by script, not by a free-form manager agent.

### 8.1 Lessons from test sessions

What test sessions taught, and what the design does about it:

- Personas misreport their own counts and tagging: counts are generated by
  `claims_summary.py`, and a persona that fails the tagging gate is sent back once.
- Quotes can exist but not support the sentence they are attached to: the verifier
  checks support, not just presence.
- A source can itself be wrong: the known errata mechanism (4.7).
- A second panel round costs a lot and invites misattributed position changes: one
  round by default (5.0).
- One model for every persona makes them sound alike: persona model alternation (5.0c).
- A checker that validates its own verdict misses its own cost: only the orchestrator
  validates, after logging the checker's cost.
- Small models fail many quotes as Fact Steward: a strong model and a quote gate (5.3).
- Documents meant for sharing can leak personal data: `pii_check.py` flags common
  formats (a heuristic, not a guarantee).
- Generated text drifts towards length: word caps, load-bearing claims, and the Editor.

### 8.2 Release requirements [AGREED]

**Release 1: manual only.** Solo and panel forms, Feedback and Advise modes. Required:
checker independence; deterministic checks (quotes, claims, personal data); a fixed
Verdict schema checked by script; cost logging; an append-only session log; outputs to
the principal's session folder only; read-only tools for personas and checkers; the
skill never edits persona files, `panels.md` or profiles.

**Before agent principals or embodied agents:** an external gate (harness permission
prompt or branch protection) for every irreversible action; L1 cap and one-level
nesting enforced in code; owner identity from configuration, never from the request;
persona files and `panels.md` outside every agent's writable scope; tools from an owner
allowlist; budgets and rate limits.

### 8.3 Cost considerations [AGREED]

A checked solo session costs a few hundred thousand tokens; a four-person panel with two
rounds can reach about a million. Checkers are a large share of that.

- **Log cost for every step** (`cost.json`) and show the total in every Verdict.
- **Right-size:** prefer solo or fast panel unless the question needs independent
  perspectives.
- **Budgets and rate limits** [PROPOSED]: per-session budgets and a monthly total the
  owner can see; per-agent daily budgets once agents can call panels (an agent calling
  panels in a loop is the most likely way costs run away).
- **Review periodically:** cost per session type against how often it changed a decision.

## 9. Evaluation [PROPOSED]

- **Persona fidelity suite:** run each archetype's and persona's `test_probes` and score
  consistency, caricature (against a no-persona baseline), sycophancy under pushback,
  and distinctiveness from the nearest neighbour.
- **Verifier test set:** outputs with deliberately planted errors (wrong dates, fake
  quotes, misplaced citations, absence claims) to measure how many the checker catches.
- **Calibration loop:** every Verdict is logged with its confidence; the principal later
  marks the outcome right, wrong or unclear; review calibration per decision class and
  usefulness per persona.
- **Judge hygiene:** pairwise comparisons where possible, randomised order, and a judge
  from a different model than the persona being scored.
