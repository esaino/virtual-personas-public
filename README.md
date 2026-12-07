# virtual-personas

Role-based AI personas (a Virtual CISO, a Security Architect, an Editor and others) that
review documents and questions alone or as a panel, with every factual claim labelled
and checked. It runs as a Claude Code skill plus a set of small Python scripts.

This is a framework release: personas, archetypes, protocols, tools and one invented
example. It contains no real principal's data.

## The pipeline

1. **Personas give perspective.** Each persona is a role (what it knows, from approved
   grounding) plus one to three generic archetypes (how it behaves: Skeptic, Risk Owner,
   Red Teamer...). Personas run in fresh contexts, independently of each other, and tag
   the claims their answer depends on: `[SE-C3, SOURCED]`, `INFERRED`, `OPINION` or
   `UNVERIFIED`.
2. **Scripts check quotes and counts.** Deterministic checks, no model: every `SOURCED`
   quote must exist in an approved source (`check_quotes.py`); claim counts and tagging
   are computed from files, never self-reported (`claims_summary.py`); session setup
   refuses unsafe configurations (`new_session.py`).
3. **An independent checker on a different model verifies.** A checker that no persona
   used verifies each claim first (supported, contradicted, not enough evidence,
   mislabelled), then judges the answer and writes a Verdict with a mandatory minority
   report and a calibrated confidence. `validate_verdict.py` checks its schema.
4. **People decide.** A Verdict is advice, never approval. Personas and checkers write
   only drafts into the session folder.

Rigour is chosen per session: `quick` (scripts only), `checked` (one combined checker,
the default) or `full` (separate Fact Verifier and Judge on two more models). Details
are in [SPEC.md](SPEC.md) and [protocols/README.md](protocols/README.md).

## What is here

| Path | What |
|---|---|
| [SPEC.md](SPEC.md) | How the system works and why |
| [personas/](personas/) | 12 personas, including one variant |
| [archetypes/](archetypes/README.md) | 14 generic behaviours in six families |
| [protocols/](protocols/README.md) | Prompt templates and the pipeline order |
| [tools/](tools/) | Deterministic scripts (Python 3 standard library only) |
| [grounding/frameworks/](grounding/frameworks/README.md) | Framework summaries in our own words, with sources and licence notes |
| [skill/virtual-personas/SKILL.md](skill/virtual-personas/SKILL.md) | The Claude Code skill that runs a session |
| [principals/example/](principals/example/panels.md) | An invented principal with one sample session |

## How to run

Requirements: Python 3.9 or later and, for full sessions, Claude Code with access to at
least two models (personas and checker must differ).

```bash
git clone https://github.com/esaino/virtual-personas-public.git
cd virtual-personas-public
python3 tools/resolve_persona.py --all
```

Create a session folder for the example principal (this only writes `session.json`; no
model is called):

```bash
python3 tools/new_session.py example my-review --mode feedback --form solo \
  --personas security-engineer --input-text examples/locker-api-design.md --answer-type risk-rating
```

To run the whole pipeline, install the skill (copy `skill/virtual-personas/` into your
Claude Code skills folder and set HOME in it to this folder), then ask Claude Code for
a review, for example "ask the security engineer to review examples/locker-api-design.md".

The deterministic tools can be run on the sample session:

```bash
S=principals/example/sessions/2026-12-07-locker-api-review
python3 tools/check_quotes.py $S/claims.json --out -
python3 tools/claims_summary.py $S --out -
```

To add yourself as a principal, copy `principals/example/` to `principals/<name>/`,
edit `panels.md` and `profile.md`, and keep that folder out of git (`.gitignore` already
ignores every principal except the example).

The sample session in `principals/example/sessions/` was **written by hand** to show
every file format; it is not output from a model run, and its cost entries are zero.

## Limits

- Checks catch fabricated quotes, unapproved sources, miscounts and schema errors. They
  do not make a persona right: the checker is itself a model and can be wrong.
- Several hard rules (no external actions, write only to the session folder) are
  instructed, not enforced, in this release. SPEC section 7 lists which rule is enforced
  where.
- Prompt injection through reviewed content can still skew advice; the design stops it
  becoming an action, not influencing the answer. Treat inputs as untrusted.
- Model names (`opus`, `sonnet`, `fable`, `haiku`) are Claude Code aliases; independence
  is checked by model name, not by model family.
- `pii_check.py` is a regular-expression heuristic, not a guarantee.
- Framework summaries are for orientation and may be out of date; follow the source
  links before relying on a detail.
- Sessions cost tokens: a checked solo session is a few hundred thousand, a full panel
  can reach about a million.

## How it was built

Designed by esaino, built with AI coding agents (Claude Code) and reviewed by esaino.
Issues and suggestions are welcome; see [SECURITY.md](SECURITY.md) for security reports.

## Licence

MIT, see [LICENSE](LICENSE). Framework names are trademarks of their owners; the
summaries in `grounding/frameworks/` are independent and not endorsed by the publishers.
