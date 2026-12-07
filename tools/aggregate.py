#!/usr/bin/env python3
"""Count round 1 positions for a panel advise session (SPEC 5.0a). No model involved.

Usage: aggregate.py <session_dir>
Reads the first `Position: <answer> | Confidence: <low|medium|high>` line of each
r1-<id>.md (markdown bold around the keys is allowed) and writes aggregate.json:
  votes: {persona_id: {position, confidence, letter}}
  counts: {position: n}
  confidence_weighted: {position: sum of weights} (low 1, medium 2, high 3)
  result: the position with most votes (ties broken by weighted score, else "tie: ...")
  anonymised: {letter: {position, confidence}} in session.json persona order, for round 2
Positions are compared lower-cased with punctuation trimmed. Exit code 1 if a file has
no Position line (aggregate.json is still written, listing them under missing).
"""
import json, pathlib, re, string, sys

WEIGHT = {"low": 1, "medium": 2, "high": 3}
LINE = re.compile(r"^\W*position\W*:\s*(.+?)\s*\|\s*\W*confidence\W*:\s*\**\s*(low|medium|high)\b",
                  re.I | re.M)

if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
    sys.exit(__doc__)
d = pathlib.Path(sys.argv[1])
if (d / "session.json").exists():
    meta = json.loads((d / "session.json").read_text())
    ids = [p["id"] if isinstance(p, dict) else p for p in meta["personas"]]
    question = meta.get("question")
else:
    ids = sorted(f.stem[3:] for f in d.glob("r1-*.md") if f.stem != "r1-anonymised")
    question = None

votes, missing = {}, []
for i, pid in enumerate(ids):
    f = d / f"r1-{pid}.md"
    m = LINE.search(f.read_text(errors="ignore")) if f.exists() else None
    if not m:
        missing.append(pid); continue
    # strip markdown emphasis but keep underscores inside answers such as NEEDS_INFO
    pos = re.sub(r"\*\*|\*|`|(?<!\w)_|_(?!\w)", "", m.group(1)).strip().strip(".;:,").strip().lower()
    pos = re.sub(r"[\s-]+", "_", pos) if (d / "session.json").exists() and meta.get("answer_values") else pos
    votes[pid] = {"position": pos, "confidence": m.group(2).lower(), "letter": string.ascii_uppercase[i]}

allowed = [x.lower() for x in (meta.get("answer_values") or [])] if (d / "session.json").exists() else []
invalid = {pid: v["position"] for pid, v in votes.items() if allowed and v["position"] not in allowed}

counts, weighted = {}, {}
for v in votes.values():
    counts[v["position"]] = counts.get(v["position"], 0) + 1
    weighted[v["position"]] = weighted.get(v["position"], 0) + WEIGHT[v["confidence"]]
ranked = sorted(counts, key=lambda p: (-counts[p], -weighted[p]))
if not ranked:
    result = None
else:
    top = [p for p in ranked if (counts[p], weighted[p]) == (counts[ranked[0]], weighted[ranked[0]])]
    total_w = sum(weighted.values())
    result = (f"{top[0]} ({counts[top[0]]}/{len(votes)} votes; weighted {weighted[top[0]]}/{total_w})"
              if len(top) == 1 else "tie: " + " | ".join(top))
out = {"invalid_answers": invalid, "votes": votes, "counts": counts, "confidence_weighted": weighted, "result": result,
       "anonymised": {v["letter"]: {"position": v["position"], "confidence": v["confidence"]}
                      for v in votes.values()},
       "missing": missing}
if question:
    out = {"question": question, **out}
(d / "aggregate.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(json.dumps(out, indent=1, ensure_ascii=False))
if missing:
    sys.exit(f"no Position line in: {', '.join('r1-' + m + '.md' for m in missing)}")
