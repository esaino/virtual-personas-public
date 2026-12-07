#!/usr/bin/env python3
"""Merge each persona's claims-<id>.json into the session's claims.json (SPEC 5.1).

Usage: merge_claims.py <session_dir>
Order: the persona order in session.json when present, else file name order. Refuses
(exit code 1, claims.json untouched) if two entries share an id, or a file is not a JSON list.
"""
import json, pathlib, sys

if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
    sys.exit(__doc__)
d = pathlib.Path(sys.argv[1])
files = sorted(d.glob("claims-*.json"))
if (d / "session.json").exists():
    order = [p["id"] if isinstance(p, dict) else p for p in json.loads((d / "session.json").read_text())["personas"]]
    rank = {f"claims-{pid}.json": i for i, pid in enumerate(order)}
    files.sort(key=lambda f: (rank.get(f.name, len(rank)), f.name))
if not files:
    sys.exit(f"no claims-*.json in {d}")

merged, seen, problems = [], {}, []
for f in files:
    try:
        entries = json.loads(f.read_text())
    except ValueError as e:
        problems.append(f"{f.name}: not valid JSON ({e})"); continue
    if not isinstance(entries, list):
        problems.append(f"{f.name}: not a JSON list"); continue
    for c in entries:
        cid = c.get("id") if isinstance(c, dict) else None
        if not cid:
            problems.append(f"{f.name}: entry without an id"); continue
        if cid in seen:
            problems.append(f"duplicate claim id {cid} in {seen[cid]} and {f.name}"); continue
        seen[cid] = f.name
        merged.append(c)
if problems:
    sys.exit("NOT MERGED:\n- " + "\n- ".join(problems))
(d / "claims.json").write_text(json.dumps(merged, indent=1, ensure_ascii=False) + "\n")
print(f"{len(merged)} claims from {len(files)} files -> {d / 'claims.json'}")
