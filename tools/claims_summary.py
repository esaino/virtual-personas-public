#!/usr/bin/env python3
"""Generate claim counts and consistency checks from files (SPEC 8.1): never self-reported.

Usage: claims_summary.py <session_dir> [output_file ...] [--claims FILE] [--round 1|2]
                         [--out FILE|-]
Writes <session_dir>/claims_summary.json by default (claims_summary-r2.json with
--round 2). A --claims run (the per-persona tagging gate) prints only and writes no file
unless --out is given. --out - prints the JSON to stdout (the pre-v0.14 behaviour). A
short summary always goes to stdout (to stderr with --out -).
--claims: the claims file to check (default claims.json in the session folder; a relative
name is looked up in the session folder first), for example claims-security-architect.json
with r1-security-architect.md, or the merged claims.json with the round's outputs.
Checks: label counts; every [Cn] tag in the output files has a claims entry and every
entry is used; inline labels (SOURCED/INFERRED/OPINION/UNVERIFIED) carry a claim ID.
"""
import argparse, json, re, sys, pathlib, collections

ap = argparse.ArgumentParser()
ap.add_argument("session_dir"); ap.add_argument("outputs", nargs="*")
ap.add_argument("--claims", default=None, help="default: claims.json in the session folder")
ap.add_argument("--round", type=int, choices=[1, 2], default=1)
ap.add_argument("--out", help="output file, or - for stdout")
a = ap.parse_intermixed_args()  # allows --claims between positionals, as 04-panel.md writes it
d = pathlib.Path(a.session_dir)
gate_run = a.claims is not None
a.claims = a.claims or "claims.json"
NOT_PERSONA_OUTPUT = ("verification", "verdict", "input", "cruxes", "r1-anonymised", "orchestrator",
                      "edit-log", "edit-check")
outputs = [pathlib.Path(p) for p in a.outputs] or [p for p in d.glob("*.md") if not p.name.startswith(NOT_PERSONA_OUTPUT)]
cfile = d / a.claims if (d / a.claims).exists() else pathlib.Path(a.claims)
claims = json.load(open(cfile))
ids = {c["id"] for c in claims}
counts = collections.Counter(c.get("label") for c in claims)
text = "\n".join(p.read_text() for p in outputs)
ID = r"(?:[A-Z]+-)?C\d+"  # C7, or prefixed panel IDs such as SA-C7
tags = set(re.findall(r"(?<![\w-])(" + ID + r")\b", " ".join(re.findall(r"\[[^\]]*\]", text))))
# A label counts as tagged if a claim ID sits in the same [...] group, in either order
# ("[C1, SOURCED]" or "[SOURCED, C1]"), or within a few characters of it.
bare = []
for m in re.finditer(r"\b(SOURCED|INFERRED|OPINION|UNVERIFIED)\b", text):
    open_b, close_b = text.rfind("[", 0, m.start()), text.find("]", m.end())
    in_group = open_b != -1 and close_b != -1 and "]" not in text[open_b:m.start()] and "\n" not in text[open_b:close_b]
    group = text[open_b:close_b + 1] if in_group else ""
    line_start = text.rfind("\n", 0, m.start()) + 1
    nxt = text[text.find("\n", m.end()) + 1:][:6] if "\n" in text[m.end():] else ""
    if text[line_start:line_start + 1] == "#" or (text[line_start] == "|" and nxt.replace(" ", "").startswith("|--")):
        continue  # headings and table header rows label a whole section, not a claim
    line_end = text.find("\n", m.end()); line_end = len(text) if line_end == -1 else line_end
    near = text[max(line_start, m.start() - 15):min(line_end, m.end() + 15)]
    if not re.search(r"(?<![\w-])" + ID + r"\b", group or near):
        bare.append(m.group(0))
# Single-letter prefixes (A-C7) are references to anonymised round 1 claims, not new claims
refs = sorted(t for t in tags if re.fullmatch(r"[A-Z]-C\d+", t))
tags -= set(refs)
budget = None
if (d / "session.json").exists():
    budget = json.loads((d / "session.json").read_text()).get("claim_budget")
by_prefix = collections.Counter(c["id"].rsplit("-C", 1)[0] for c in claims if re.fullmatch(r"[A-Z]+-C\d+", c["id"]))
over_budget = {k: n for k, n in by_prefix.items() if budget and n > budget}
report = {
    "claims_file": cfile.name,
    "claims": len(claims),
    "label_counts": dict(counts),
    "tags_without_entry": sorted(tags - ids),
    "entries_never_used": sorted(i for i in ids - tags if not re.fullmatch(r"F\d+", i)),  # facts brief entries may go unused
    "inline_labels_without_id": len(bare),
    "claims_per_persona": dict(by_prefix),
    "over_claim_budget": over_budget,   # load-bearing scope: max claim_budget per persona
    "anonymised_references": len(refs),
}
body = json.dumps(report, indent=2) + "\n"
summary = sys.stdout
if a.out == "-":
    sys.stdout.write(body)
    summary = sys.stderr
elif a.out or not gate_run:
    out = pathlib.Path(a.out) if a.out else d / ("claims_summary-r2.json" if a.round == 2 else "claims_summary.json")
    out.write_text(body)
    print(f"wrote {out}", file=summary)
labels = ", ".join(f"{k} {n}" for k, n in sorted(counts.items(), key=lambda x: str(x[0])))
print(f"{report['claims']} claims in {report['claims_file']} ({labels}); "
      f"{len(outputs)} output file(s) checked", file=summary)
for k in ("tags_without_entry", "entries_never_used"):
    print(f"  {k}: {len(report[k])}" + (" " + ", ".join(report[k]) if report[k] else ""), file=summary)
print(f"  inline_labels_without_id: {len(bare)}", file=summary)
if over_budget:
    print(f"  over_claim_budget (max {budget}): " + ", ".join(f"{k} {n}" for k, n in over_budget.items()), file=summary)
gate_ok = not (report["tags_without_entry"] or report["entries_never_used"] or bare)
print("TAGGING GATE: " + ("PASS" if gate_ok else "FAIL (fix tags and re-run)"), file=summary)
