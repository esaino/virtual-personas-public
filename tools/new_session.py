#!/usr/bin/env python3
"""Create a session folder and its session.json (SPEC 8.2, release 1).

Usage: new_session.py <principal> <topic-slug> --mode feedback|advise --form solo|panel
       (--personas id[,id...] | --panel <panel-id>)
       [--rigour quick|checked|full] [--persona-models M[,M...]] [--checker-model M]
       [--verifier-model M] [--judge-model M] [--facts] [--fact-steward-model M]
       [--attach persona_id:archetype_id ...] [--inputs path,...]
       [--input-text FILE ...] [--parts N] [--edit] [--no-auto-skeptic]
       [--allow-shared-checker] [--home DIR]

Models are concrete names only: opus, sonnet, haiku, fable (SPEC 5.0c).
Rigour (SPEC 5.0d): quick = personas and scripts only (no model checker; output is
"not model-checked"); checked (default) = one combined Checker (05-checker.md), default
sonnet; full = separate Verifier (sonnet) and Judge (fable).
Persona models: --persona-models is cycled across the personas. Default: opus,fable for
checked panels (model diversity), opus otherwise. A persona's own yaml
`model:` wins. The Fact Steward defaults to the first persona model: its quotes are
checked by script and its facts by the checker, which must use a different model
(Haiku failed about 40% of quotes in testing).

v0.14 additions:
- --input-text FILE (repeatable): copies the file into the session folder as input.md
  (then input-2.md ...) and adds it to inputs and approved_sources.
- --parts N (default 1): deliverables in the task. Word cap outside full rigour =
  min(400 + 150 * (N - 1), 1200); recorded as parts and word_cap.
- --edit: run the Editor pass (protocols/07-editor-pass.md) after the checker. The
  editor persona (id `editor`) runs on its yaml model (default opus), which must not be
  a checker model, because the checker re-checks the edit. Recorded as edit: true,
  models.editor and models.edit_checker.
- Auto skeptic: solo Advise sessions whose persona has no challenge-family archetype
  (primary, modifiers or --attach) get `skeptic` attached for the session (same replace
  rule as --attach); recorded as auto_attached. --no-auto-skeptic disables it.
- approved_sources always includes principals/<name>/panels.md (errata are cited from it).
- Input packs: rows of the panels.md "## Input packs" table (| Persona | Rigour | Sources |)
  matching a session persona (and the editor with --edit) at this rigour, or `all`, add
  their sources to inputs and approved_sources; recorded as packs_applied.

Refuses (exit code 1, nothing created):
- unknown principal or persona; solo with other than one persona; panel with fewer than two
- a checker model (Checker, or Verifier and Judge) equal to any persona model, unless
  --allow-shared-checker (then independence_met is false and confidence is capped at medium)
- a panel with no challenge-family archetype among primaries, modifiers and session
  archetypes (SPEC 4.3, D5)
- an input under another principal's folder (SPEC 4.9)
- a principal with no approved sources in panels.md when no inputs are given
- --input-text naming a missing file or a file under another principal's folder
- --edit at quick rigour (no checker to re-check the edit), with no `editor` persona, or
  with an editor model equal to a checker model
Prints the session folder path relative to HOME.
"""
import argparse, datetime, json, os, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import resolve_persona as rp

ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
ap.add_argument("principal"); ap.add_argument("topic")
ap.add_argument("--mode", required=True, choices=["feedback", "advise"])
ap.add_argument("--form", required=True, choices=["solo", "panel", "fast-panel"])
grp = ap.add_mutually_exclusive_group(required=True)
grp.add_argument("--personas")
grp.add_argument("--panel", help="panel id from the principal's panels.md Panels table")
ap.add_argument("--rigour", choices=["quick", "checked", "full"], default="checked")
ap.add_argument("--claim-scope", choices=["load-bearing", "all"],
                help="default: all at full rigour, load-bearing (max 10 per persona) otherwise (SPEC 5.0d)")
ap.add_argument("--persona-model", choices=rp.MODELS, help="one model for every persona")
ap.add_argument("--persona-models", help="comma-separated models, cycled across personas")
ap.add_argument("--checker-model", choices=rp.MODELS, default="sonnet")
ap.add_argument("--verifier-model", choices=rp.MODELS, default="sonnet")
ap.add_argument("--judge-model", choices=rp.MODELS, default="fable")
ap.add_argument("--attach", action="append", default=[],
                help="persona_id:archetype_id (repeatable or comma separated)")
ap.add_argument("--inputs", default="")
ap.add_argument("--input-text", action="append", default=[], metavar="FILE",
                help="copy FILE into the session as input.md (input-2.md ...); repeatable")
ap.add_argument("--parts", type=int, default=1,
                help="number of deliverables; word cap = min(400 + 150 * (N - 1), 1200)")
ap.add_argument("--edit", action="store_true",
                help="run the Editor pass after the checker (protocols/07-editor-pass.md)")
ap.add_argument("--no-auto-skeptic", action="store_true",
                help="do not auto-attach skeptic to a solo Advise persona without a challenge archetype")
ANSWER_TYPES = {  # SPEC 5.2; UNKNOWN-style values are always part of the set
    "free": None,
    "applicability": ["AFFECTED", "NOT_AFFECTED", "UNKNOWN"],
    "go-no-go": ["GO", "NO_GO", "NEEDS_INFO"],
    "send-readiness": ["SEND", "REVISE", "HOLD"],
    "edit": ["KEEP", "TIGHTEN", "CUT"],
    "fit": ["STRONG_FIT", "PARTIAL_FIT", "NO_FIT", "UNKNOWN"],
    "risk-rating": ["HIGH", "MEDIUM", "LOW", "UNKNOWN"],
    "build-with-changes": ["BUILD", "BUILD_WITH_CHANGES", "DO_NOT_BUILD_YET"],
}
ap.add_argument("--answer-type", choices=list(ANSWER_TYPES), default="free",
                help="structured answer set for the Position line (SPEC 5.2)")
ap.add_argument("--facts", action="store_true",
                help="run the Fact Steward before the personas (SPEC 5.3)")
ap.add_argument("--fact-steward-model", choices=rp.MODELS)
ap.add_argument("--allow-shared-checker", action="store_true")
ap.add_argument("--home", default=str(rp.HOME), help="repository root (default: this repo)")
a = ap.parse_args()
HOME = pathlib.Path(os.path.abspath(a.home))
EDITOR_ID, EDITOR_DEFAULT_MODEL = "editor", "opus"


def refuse(msg):
    sys.exit("REFUSED: " + msg)


if a.parts < 1:
    refuse("--parts must be 1 or more")

# ---------------------------------------------------------------- principal
pdir = HOME / "principals" / a.principal
if not (pdir / "panels.md").exists():
    refuse(f"unknown principal '{a.principal}': no principals/{a.principal}/panels.md")
pinfo = rp.principal_info(a.principal, HOME)

# ---------------------------------------------------------------- personas
if a.panel:
    panel = pinfo["panels"].get(rp.norm_id(a.panel))
    if not panel:
        known = ", ".join(pinfo["panels"]) or "none defined"
        refuse(f"unknown panel '{a.panel}' for {a.principal} (known: {known})")
    ids = panel["personas"]
else:
    ids = [rp.norm_id(p) for p in a.personas.split(",") if p.strip()]
if len(set(ids)) != len(ids):
    refuse("a persona is listed twice")
if a.form == "solo" and len(ids) != 1:
    refuse("solo form takes exactly one persona")
if a.form in ("panel", "fast-panel") and len(ids) < 2:
    refuse("panel form needs at least two personas")

index = rp._scan(HOME)
personas = []
for pid in ids:
    try:
        p = rp.find(pid, HOME, index)
    except ValueError as e:
        refuse(str(e))
    if p is None:
        refuse(f"unknown persona '{pid}' (no personas/**/*.md with that yaml id)")
    personas.append(p)

# ---------------------------------------------------------------- models and independence
if a.persona_models:
    cycle = [m.strip() for m in a.persona_models.split(",") if m.strip()]
elif a.persona_model:
    cycle = [a.persona_model]
elif a.rigour == "checked" and a.form == "panel":  # fast-panel is one call, so one model
    cycle = ["opus", "fable"]
else:
    cycle = ["opus"]
for m in cycle:
    if m not in rp.MODELS:
        refuse(f"unknown model '{m}'; use one of {', '.join(rp.MODELS)}")
for i, p in enumerate(personas):
    if p["model"] and p["model"] not in rp.MODELS:
        refuse(f"persona '{p['id']}' sets model '{p['model']}'; use one of {', '.join(rp.MODELS)}")
    p["session_model"] = p["model"] or cycle[i % len(cycle)]
persona_models = sorted({p["session_model"] for p in personas})
checkers = {"quick": set(), "checked": {a.checker_model},
            "full": {a.verifier_model, a.judge_model}}[a.rigour]
if a.rigour == "full" and a.verifier_model == a.judge_model:
    refuse("full rigour needs two different checker models (Verifier and Judge)")
shared = sorted(set(persona_models) & checkers)
independence_met = not shared
if shared and not a.allow_shared_checker:
    refuse(f"checker independence (SPEC 5.0c): model(s) {', '.join(shared)} used by a persona "
           f"and by a checker. Pick other checker models, or pass "
           f"--allow-shared-checker (confidence is then capped at medium)")

# ---------------------------------------------------------------- editor pass (v0.14)
editor = editor_model = edit_checker = None
if a.edit:
    if a.rigour == "quick":
        refuse("--edit needs a checker to re-check the edit (edit-check.md); use checked or full rigour")
    try:
        editor = rp.find(EDITOR_ID, HOME, index)
    except ValueError as e:
        refuse(str(e))
    if editor is None:
        refuse(f"--edit: no '{EDITOR_ID}' persona (personas/**/*.md with yaml id: {EDITOR_ID})")
    editor_model = editor["model"] or EDITOR_DEFAULT_MODEL
    if editor_model not in rp.MODELS:
        refuse(f"editor persona sets model '{editor_model}'; use one of {', '.join(rp.MODELS)}")
    if editor_model in checkers:
        refuse(f"--edit: editor model '{editor_model}' is also a checker model "
               f"({', '.join(sorted(checkers))}); the checker re-checks the edit, so pick "
               f"another checker model (or change the editor persona's model)")
    edit_checker = a.checker_model if a.rigour == "checked" else a.judge_model

# ---------------------------------------------------------------- session-attached archetypes (D6)
attached = {p["id"]: [] for p in personas}
for spec in [s for arg in a.attach for s in arg.split(",") if s.strip()]:
    if ":" not in spec:
        refuse(f"--attach '{spec}' must be persona_id:archetype_id")
    pid, aid = (rp.norm_id(x) for x in spec.split(":", 1))
    if pid not in attached:
        refuse(f"--attach names persona '{pid}', which is not in this session")
    if not (HOME / "archetypes" / (aid + ".md")).exists():
        refuse(f"--attach names unknown archetype '{aid}' (no archetypes/{aid}.md)")
    attached[pid].append(aid)
# ---------------------------------------------------------------- auto skeptic (v0.14)
auto_attached = []
if a.form == "solo" and a.mode == "advise" and not a.no_auto_skeptic:
    p = personas[0]
    own = [p["archetypes"]["primary"]] + p["archetypes"]["modifiers"] + attached[p["id"]]
    if not any(rp.archetype_family(x, HOME) == "challenge" for x in own if x):
        if not (HOME / "archetypes" / "skeptic.md").exists():
            refuse("auto skeptic: archetypes/skeptic.md is missing (or pass --no-auto-skeptic)")
        attached[p["id"]].append("skeptic")
        auto_attached.append("skeptic")
for p in personas:
    mods, sess, replaced = list(p["archetypes"]["modifiers"]), attached[p["id"]], []
    if len(sess) > 2:
        refuse(f"persona '{p['id']}': at most two session archetypes")
    while mods and len(mods) + len(sess) > 2:  # "replaces the last modifier for that session"
        replaced.insert(0, mods.pop())
    p["effective_modifiers"], p["replaced_modifiers"] = mods, replaced

# ---------------------------------------------------------------- challenge-family rule (D5)
if a.form in ("panel", "fast-panel"):
    families = {}
    for p in personas:
        for aid in [p["archetypes"]["primary"]] + p["effective_modifiers"] + attached[p["id"]]:
            if aid:
                fam = rp.archetype_family(aid, HOME)
                if fam is None:
                    print(f"warning: no family found for archetype '{aid}'", file=sys.stderr)
                families[aid] = fam
    if "challenge" not in families.values():
        refuse("challenge-family rule (SPEC 4.3): no challenge-family archetype among the "
               "panel's primaries, modifiers and session archetypes "
               f"({', '.join(sorted(families))}). Attach one, for example "
               f"--attach {personas[0]['id']}:skeptic")

# ---------------------------------------------------------------- inputs and approved sources
def rel(path):
    q = pathlib.Path(path).expanduser()
    q = pathlib.Path(os.path.normpath(q if q.is_absolute() else HOME / q))  # symlinks kept
    try:
        return q, q.relative_to(HOME)
    except ValueError:
        return q, None


def other_principal(relpath):
    parts = relpath.parts if relpath is not None else ()
    return parts[1] if len(parts) > 1 and parts[0] == "principals" and parts[1] != a.principal else None


inputs = [i.strip() for i in a.inputs.split(",") if i.strip()]
for i in inputs:
    absq, r = rel(i)
    other = other_principal(r)
    if other:
        refuse(f"input '{i}' belongs to principal '{other}' (isolation, SPEC 4.9)")
    if not absq.exists():
        print(f"warning: input '{i}' does not exist yet", file=sys.stderr)
input_texts = []
for t in a.input_text:
    absq, r = rel(t)
    other = other_principal(r)
    if other:
        refuse(f"--input-text '{t}' belongs to principal '{other}' (isolation, SPEC 4.9)")
    if not absq.is_file():
        refuse(f"--input-text '{t}' is not a file")
    input_texts.append(absq)

pack_ids = [p["id"] for p in personas] + ([EDITOR_ID] if editor else [])
packs_applied, pack_sources = [], []
for row in rp.packs_for(pinfo.get("input_packs", []), pack_ids, a.rigour):
    used = []
    for s in row["sources"]:
        absq, r = rel(s)
        other = other_principal(r)
        if other:
            print(f"warning: skipping input pack source '{s}' (principal '{other}')", file=sys.stderr)
            continue
        if not absq.exists():
            print(f"warning: input pack source '{s}' does not exist", file=sys.stderr)
        used.append(s)
        if s not in pack_sources and s not in inputs:
            pack_sources.append(s)
    packs_applied.append({"persona": row["persona"], "rigour": row["rigour"], "sources": used})
inputs += pack_sources

if not pinfo["approved_sources"] and not inputs and not input_texts:
    refuse(f"principal '{a.principal}' has no approved sources in panels.md and no --inputs "
           "were given: approve a source or pass the material to review")

approved = []
for p in personas + ([editor] if editor else []):
    for g in p["approved_grounding"]:
        if other_principal(rel(g)[1]):
            print(f"warning: skipping {p['id']} grounding '{g}' (another principal)", file=sys.stderr)
        elif g not in approved:
            approved.append(g)
panels_md = f"principals/{a.principal}/panels.md"
for s in [panels_md] + pinfo["approved_sources"] + inputs:
    if s not in approved:
        approved.append(s)

# ---------------------------------------------------------------- create
steward_model = a.fact_steward_model or personas[0]["session_model"]
if a.facts and steward_model in checkers:
    refuse(f"Fact Steward model '{steward_model}' must differ from the checker model(s) "
           f"{', '.join(sorted(checkers))}, which check its facts (SPEC 5.3, 5.0c)")
prefixes = rp.unique_prefixes([p["id"] for p in personas], HOME)
slug = re.sub(r"[^a-z0-9-]+", "-", a.topic.lower()).strip("-")
day = datetime.date.today().isoformat()
sdir = pdir / "sessions" / f"{day}-{slug}"
n = 2
while sdir.exists():
    sdir = pdir / "sessions" / f"{day}-{slug}-{n}"; n += 1
sdir.mkdir(parents=True)
import shutil
for k, src in enumerate(input_texts, 1):
    dest = sdir / ("input.md" if k == 1 else f"input-{k}.md")
    shutil.copyfile(src, dest)
    r = str(dest.relative_to(HOME))
    inputs.append(r)
    approved.append(r)
meta = {
    "session": sdir.name, "date": day, "spec_version": rp.spec_version(HOME),
    "principal": a.principal, "mode": a.mode, "form": a.form,
    "panel": rp.norm_id(a.panel) if a.panel else None,
    "domain_expert": pinfo["domain_expert"],
    "personas": [{
        "id": p["id"], "file": p["file"], "base": p["base"], "version": p["version"],
        "archetypes": {"primary": p["archetypes"]["primary"], "modifiers": p["effective_modifiers"]},
        "session_archetypes": attached[p["id"]],
        **({"replaced_modifiers": p["replaced_modifiers"]} if p["replaced_modifiers"] else {}),
        "prefix": prefixes[p["id"]], "model": p["session_model"],
    } for p in personas],
    "rigour": a.rigour,
    "claim_scope": a.claim_scope or ("all" if a.rigour == "full" else "load-bearing"),
    "claim_budget": None if (a.claim_scope or ("all" if a.rigour == "full" else "load-bearing")) == "all" else 10,
    "parts": a.parts,
    "word_cap": None if a.rigour == "full" else min(400 + 150 * (a.parts - 1), 1200),
    "models": {"personas": persona_models,
               **({"checker": a.checker_model} if a.rigour == "checked" else {}),
               **({"verifier": a.verifier_model, "judge": a.judge_model} if a.rigour == "full" else {}),
               **({"fact_steward": steward_model} if a.facts else {}),
               **({"editor": editor_model, "edit_checker": edit_checker} if a.edit else {})},
    "answer_type": a.answer_type,
    "answer_values": ANSWER_TYPES[a.answer_type],
    "fact_steward": a.facts,
    "independence_met": independence_met,
    "protocol_versions": rp.protocol_versions(HOME),
    "edit": a.edit,
    **({"editor": {"id": editor["id"], "file": editor["file"], "version": editor["version"],
                   "prefix": editor["claim_prefix"], "model": editor_model}} if editor else {}),
    "auto_skeptic": not a.no_auto_skeptic,
    "auto_attached": auto_attached,
    "inputs": inputs,
    "packs_applied": packs_applied,
    "approved_sources": approved,
}
(sdir / "session.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")
(sdir / "cost.json").write_text("[]\n")
if not independence_met:
    print("warning: checker independence NOT met; confidence capped at medium", file=sys.stderr)
print(sdir.relative_to(HOME))
