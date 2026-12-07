#!/usr/bin/env python3
"""Record one step's cost in cost.json (SPEC 8.3).

cost.json is a JSON list, so the file is rewritten on each call: this appends a step;
earlier entries are preserved (read, then written back unchanged with the new step last).

Usage: log_cost.py <session_dir> <step> <model> <tokens> <duration_ms>
       log_cost.py <session_dir> --total      (prints the totals)
"""
import json, pathlib, sys

USAGE = __doc__.strip().split("Usage: ")[1]


def fail(msg):
    sys.exit(f"{msg}\nUsage: {USAGE}")


if len(sys.argv) < 3 or sys.argv[1] in ("-h", "--help"):
    fail("missing arguments")
d = pathlib.Path(sys.argv[1]); f = d / "cost.json"
if not d.is_dir():
    fail(f"not a session folder: {d}")
try:
    log = json.loads(f.read_text()) if f.exists() else []
except ValueError as e:
    fail(f"cost.json is not valid JSON ({e}); fix it by hand, it is not overwritten")
if not isinstance(log, list):
    fail("cost.json is not a JSON list; fix it by hand, it is not overwritten")

if sys.argv[2] == "--total":
    if len(sys.argv) != 3:
        fail("--total takes no further arguments")
    tok = sum(e["tokens"] for e in log); ms = sum(e["duration_ms"] for e in log)
    by = {}
    for e in log: by[e["model"]] = by.get(e["model"], 0) + e["tokens"]
    print(json.dumps({"steps": len(log), "tokens": tok, "minutes": round(ms / 60000, 1), "tokens_by_model": by}))
else:
    if len(sys.argv) != 6:
        fail("expected exactly: <session_dir> <step> <model> <tokens> <duration_ms>")
    step, model = sys.argv[2].strip(), sys.argv[3].strip()
    if not step or not model:
        fail("step and model must not be empty")
    try:
        tokens, ms = int(sys.argv[4]), int(sys.argv[5])
    except ValueError:
        fail("tokens and duration_ms must be whole numbers")
    if tokens < 0 or ms < 0:
        fail("tokens and duration_ms must not be negative")
    log.append({"step": step, "model": model, "tokens": tokens, "duration_ms": ms})
    f.write_text(json.dumps(log, indent=1))
