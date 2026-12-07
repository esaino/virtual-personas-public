#!/usr/bin/env python3
"""Validate verdict.json against SPEC 6 and the checker-independence cap (SPEC 5.0c).
On success, appends one line to the principal's append-only sessions/LOG.jsonl.

Usage: validate_verdict.py <session_dir>
Exit code 1 with a list of problems if invalid.

Solo sessions may set agreement and disagreement to "n/a (solo)". The confidence cap
uses session.json independence_met (false: confidence may not be high).
Editor pass (session.json edit: true, protocols/07-editor-pass.md): requires
verdict-short.md (warns above 250 words), edit-check.md whose first line is
"Result: SAME_MEANING" (CHANGED is invalid; after a CHANGED first check the orchestrator
renames it edit-check-1.md and the re-check is edit-check.md), and cost.json steps
'editor' and 'edit-check'.
LOG.jsonl is never rewritten: if this session is already logged with the same content,
nothing is added; if the content changed, a new line with "revalidated": true is appended.
"""
import datetime, json, pathlib, sys

if len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help"):
    print(__doc__); sys.exit(0)
if len(sys.argv) != 2:
    sys.exit(__doc__)
d = pathlib.Path(sys.argv[1])
problems = []
try:
    meta = json.loads((d / "session.json").read_text())
except Exception as e:
    sys.exit(f"session.json missing or not valid JSON: {e}")
if meta.get("rigour") == "quick":
    # Quick sessions have no model checker and no verdict: log them as not model-checked
    cost_q = json.loads((d / "cost.json").read_text()) if (d / "cost.json").exists() else []
    line = {"logged": datetime.datetime.now().isoformat(timespec="seconds"), "session": meta["session"],
            "rigour": "quick", "model_checked": False, "spec_version": meta.get("spec_version"),
            "mode": meta.get("mode"), "form": meta.get("form"),
            "personas": [{"id": p["id"], "version": p.get("version")} for p in meta.get("personas", [])],
            "tokens": sum(int(e.get("tokens", 0)) for e in cost_q), "outcome": None}
    with open(d.parent / "LOG.jsonl", "a") as f:
        f.write(json.dumps(line, ensure_ascii=False) + "\n")
    print("QUICK session logged as not model-checked:", d.parent / "LOG.jsonl"); sys.exit(0)
try:
    v = json.loads((d / "verdict.json").read_text())
except Exception as e:
    sys.exit(f"verdict.json missing or not valid JSON: {e}")
# Session identity: the folder must be principals/<name>/sessions/<session>
if meta.get("session") != d.resolve().name or d.resolve().parent.name != "sessions":
    sys.exit(f"session.json session '{meta.get('session')}' does not match folder {d.resolve()}")
if isinstance(v.get("session"), dict) and v["session"].get("session") not in (None, meta["session"]):
    sys.exit("verdict.json session does not match session.json")
cost_log = json.loads((d / "cost.json").read_text()) if (d / "cost.json").exists() else []
# The measured cost always wins over anything a model wrote (smoke test M2)
measured = {"steps": len(cost_log), "tokens": sum(int(e.get("tokens", 0)) for e in cost_log),
            "minutes": round(sum(int(e.get("duration_ms", 0)) for e in cost_log) / 60000, 1)}
if cost_log:
    v["cost"] = measured

solo = meta.get("form") == "solo"
REQUIRED = ["session", "question", "initial_positions", "agreement", "disagreement",
            "evidence", "minority_report", "escalations", "what_would_change_the_answer",
            "confidence", "cost"]
for k in REQUIRED:
    if k not in v or v[k] in (None, "", [], {}):
        hint = ' (solo: use "n/a (solo)")' if solo and k in ("agreement", "disagreement") else ""
        problems.append(f"missing or empty field: {k}{hint}")
if not solo:
    for k in ("agreement", "disagreement"):
        if isinstance(v.get(k), str) and v[k].strip().lower().startswith("n/a"):
            problems.append(f"{k} may be \"n/a\" only in a solo session")
if "recommendation" not in v and "decision" not in v:
    problems.append("missing field: recommendation")
if meta.get("form") == "panel":
    for k in ("position_changes", "cruxes"):
        if k not in v:
            problems.append(f"panel session missing field: {k}")
conf = v.get("confidence")
level = str(conf.get("level") if isinstance(conf, dict) else conf).lower()
if level not in ("low", "medium", "high"):
    problems.append("confidence.level must be low, medium or high")
if isinstance(conf, dict) and not conf.get("why_might_be_wrong"):
    problems.append("confidence.why_might_be_wrong is required")

m = meta.get("models", {})
# Cost completeness (in testing, the Judge validated before its own cost was logged, so the
# log line missed 173k tokens). The final checker step must be in cost.json first.
final_step = "checker" if meta.get("rigour") == "checked" else "judge"
if meta.get("rigour") != "quick" and not any(final_step in str(e.get("step", "")).lower() for e in cost_log):
    problems.append(f"cost.json has no '{final_step}' step: log the {final_step}'s cost with "
                    "tools/log_cost.py before validating (the orchestrator validates, never a checker)")

# ---------------------------------------------------------------- Editor pass (v0.14)
import re
warnings = []
edit = meta.get("edit") is True
if edit:
    for step in ("editor", "edit-check"):
        if not any(step in str(e.get("step", "")).lower() for e in cost_log):
            problems.append(f"cost.json has no '{step}' step: log it with tools/log_cost.py "
                            "before validating (edit: true in session.json)")
    short = d / "verdict-short.md"
    if not short.exists():
        problems.append("verdict-short.md is missing (edit: true; protocols/07-editor-pass.md)")
    else:
        words = len(re.findall(r"\S+", short.read_text()))
        if words > 250:
            warnings.append(f"verdict-short.md has {words} words (Editor limit: 250)")

    check = d / "edit-check.md"  # after a CHANGED first check the orchestrator renames it
    if not check.exists():          # to edit-check-1.md and the re-check is edit-check.md
        problems.append("edit-check.md is missing (edit: true; the checker model re-reads "
                        "verdict.md and verdict-short.md)")
    else:
        lines = [l.strip() for l in check.read_text().splitlines() if l.strip()]
        rm_ = re.match(r"^\**Result:?\**:?\s*\**\s*(SAME_MEANING|CHANGED)\b", lines[0] if lines else "", re.I)
        result = rm_.group(1).upper() if rm_ else None
        if result is None:
            problems.append('edit-check.md first line must be "Result: SAME_MEANING" or "Result: CHANGED"')
        elif result != "SAME_MEANING":
            problems.append("edit-check.md says CHANGED: verdict-short.md does not keep the meaning "
                            "of verdict.md" + (" (already re-checked once: see edit-check-1.md)"
                                               if (d / "edit-check-1.md").exists() else
                                               " (the Editor fixes once, then the checker re-checks)"))
if "independence_met" in meta:
    # strict boolean: the string "false" must not count as True (smoke test H1)
    independent = meta["independence_met"] is True
    if not isinstance(meta["independence_met"], bool):
        problems.append("session.json independence_met must be a JSON boolean")
else:  # older session.json: derive it from the models
    pm = m.get("personas")
    pm = set(pm if isinstance(pm, list) else [pm])
    independent = not (pm & {m.get("verifier"), m.get("judge"), m.get("checker")} - {None})
if not independent and level == "high":
    problems.append("confidence must be capped at medium: checker independence not met (session.json)")

if not (d / "verdict.md").exists():
    problems.append("verdict.md is missing")
text = json.dumps(v, ensure_ascii=False)
if (d / "verdict.md").exists():
    text += (d / "verdict.md").read_text()
if edit and (d / "verdict-short.md").exists():
    text += (d / "verdict-short.md").read_text()
if "\u2014" in text:  # em dash
    problems.append("em dash found in verdict (style rule)")
style = [f.name for f in sorted(d.glob("*.md")) if "\u2014" in f.read_text()]
if style:
    print("WARNING: em dash in other session files:", ", ".join(style))

for w in warnings:
    print("WARNING:", w)
if problems:
    print("INVALID verdict:\n- " + "\n- ".join(problems)); sys.exit(1)
if cost_log:  # write only after validation passes
    (d / "verdict.json").write_text(json.dumps(v, indent=2, ensure_ascii=False))
import hashlib
digest = hashlib.sha256((d / "verdict.json").read_bytes() + (d / "verdict.md").read_bytes()).hexdigest()

personas = [{"id": p["id"], "version": p.get("version")} if isinstance(p, dict) else {"id": p, "version": None}
            for p in meta.get("personas", [])]
line = {"logged": datetime.datetime.now().isoformat(timespec="seconds"), "session": meta["session"],
        "question": v.get("question"), "spec_version": meta.get("spec_version"),
        "mode": meta.get("mode"), "form": meta.get("form"), "rigour": meta.get("rigour"),
        "claim_scope": meta.get("claim_scope"), "personas": personas, "models": m,
        "independence_met": independent, "confidence": level,
        "tokens": measured["tokens"], "verdict_sha256": digest,  # any edit to the verdict changes this (H2)
        **({"edit": True, "verdict_short_sha256": hashlib.sha256((d / "verdict-short.md").read_bytes()).hexdigest()}
           if edit else {}),
        "outcome": None}  # principal marks right / wrong / unclear later (SPEC 9)

log = d.parent / "LOG.jsonl"
IGNORE = ("logged", "revalidated", "outcome")
content = {k: val for k, val in line.items() if k not in IGNORE}
previous = []
if log.exists():
    for raw in log.read_text().splitlines():
        try:
            e = json.loads(raw)
        except ValueError:
            print("WARNING: unreadable line in LOG.jsonl (possible tampering or damage)")
            continue
        if e.get("session") == meta["session"]:
            previous.append(e)
if previous:
    last = {k: val for k, val in previous[-1].items() if k not in IGNORE}
    if last == content:
        print("VALID; already logged with the same content, LOG.jsonl unchanged:", log)
        sys.exit(0)
    line["revalidated"] = True
with open(log, "a") as f:
    f.write(json.dumps(line, ensure_ascii=False) + "\n")
print("VALID; logged to" if not previous else "VALID; content changed, revalidated line appended to", log)
