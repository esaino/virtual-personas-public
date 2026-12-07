#!/usr/bin/env python3
"""Build r1-anonymised.md for panel round 2 (SPEC 5.0a).

Usage: anonymise.py <session_dir> [--home DIR]
       anonymise.py <session_dir> persona_id:PREFIX ...   (legacy: only without session.json)

Reads persona ids and claim prefixes from session.json (in its persona order: the first
persona becomes Position A). For each r1-<id>.md it:
- drops everything before the first "## " heading (title and persona header lines),
  keeping only the `Position: ... | Confidence: ...` line, and drops persona-identifying
  header lines (Persona:, Archetypes:, Files read:, Model:) anywhere;
- rewrites claim ids SA-C7 to A-C7 in tags of either order ([SA-C7, SOURCED] or
  [SOURCED, SA-C7]) and in brackets holding several ids, and bare mentions;
- replaces persona names with "Panel member A": the title, the id, the id words, the
  base persona's id words for a variant, and upper-case short names of 3+ letters in the
  title (for example "Virtual CISO", "virtual-ciso", "CISO"). Aliases shared by two
  panel members are not used;
- marks claims the Verifier did not support, from verification.json
  ({"SA-C7": "CONTRADICTED", ...}).
"""
import argparse, json, pathlib, re, string, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import resolve_persona as rp

ap = argparse.ArgumentParser()
ap.add_argument("session_dir"); ap.add_argument("pairs", nargs="*")
ap.add_argument("--home")
a = ap.parse_args()
d = pathlib.Path(a.session_dir).absolute()
home = pathlib.Path(a.home) if a.home else (
    d.parents[3] if len(d.parents) > 3 and d.parents[2].name == "principals" else rp.HOME)

if (d / "session.json").exists():
    meta = json.loads((d / "session.json").read_text())
    members = [(p["id"], p["prefix"]) for p in meta["personas"]]
    if a.pairs:
        print("warning: session.json present; id:PREFIX arguments ignored", file=sys.stderr)
elif a.pairs:
    members = [tuple(x.split(":", 1)) for x in a.pairs]
else:
    sys.exit("no session.json in the session folder (and no legacy id:PREFIX arguments)")
ver = json.loads((d / "verification.json").read_text()) if (d / "verification.json").exists() else {}
letter = {pid: string.ascii_uppercase[i] for i, (pid, _) in enumerate(members)}
pre_letter = {pre: letter[pid] for pid, pre in members}

# ---------------------------------------------------------------- name aliases
def aliases(pid):
    p = None
    try:
        p = rp.find(pid, home)
    except ValueError:
        pass
    out = {pid, pid.replace("-", " ")}
    if p:
        if p["title"]:
            out.add(p["title"])
            out.update(w for w in re.findall(r"\b[A-Z]{3,}\b", p["title"]))
        if p["extends"]:
            out.update({p["extends"], p["extends"].replace("-", " ")})
    return {x for x in out if len(x) >= 3}

owners = {}
for pid, _ in members:
    for al in aliases(pid):
        owners.setdefault(al.lower(), set()).add(pid)
alias_re = [(re.compile(r"(?<![\w-])" + re.escape(al) + r"(?!\w)(?!-C\d)", re.I), f"Panel member {letter[next(iter(o))]}")
            for al, o in sorted(owners.items(), key=lambda kv: -len(kv[0])) if len(o) == 1]

# ---------------------------------------------------------------- claim ids
PRE = "|".join(sorted(map(re.escape, pre_letter), key=len, reverse=True))
CID = re.compile(r"(?<![\w-])(" + PRE + r")-(C\d+)\b")
POSITION = re.compile(r"^\W*position\W*:.*\|\s*\W*confidence\W*:.*$", re.I | re.M)
HEADER = re.compile(r"^\s*(?:[-*]\s*)?\**(?:persona|archetypes?|files read|model)\**\s*:.*\n?", re.I | re.M)


def new_id(mo):
    return f"{pre_letter[mo.group(1)]}-{mo.group(2)}"


def fix_group(mo):
    g = mo.group(0)
    ids = CID.findall(g)
    if not ids:
        return g
    bad = [(f"{pre_letter[p]}-{c}", ver.get(f"{p}-{c}")) for p, c in ids]
    bad = [(i, s) for i, s in bad if s and s != "SUPPORTED"]
    g = CID.sub(new_id, g)
    if bad:
        mark = bad[0][1] if len(ids) == 1 else ", ".join(f"{i} {s}" for i, s in bad)
        g = g[:-1] + f", VERIFIER: {mark}]"
    return g


out = ["# Round 1 positions, anonymised\n\nPersona names removed; claim IDs re-prefixed by letter. "
       "Claims the Verifier did not support are marked. References such as A-C7 point to this file.\n"]
for pid, pre in members:
    f = d / f"r1-{pid}.md"
    if not f.exists():
        sys.exit(f"missing {f.name}")
    t = f.read_text()
    m = re.search(r"^## ", t, re.M)
    head, body = (t[:m.start()], t[m.start():]) if m else (t, "")
    pos = POSITION.search(head)
    if not m:  # no "## " heading: keep the text, minus its title and Position line
        body = POSITION.sub("", re.sub(r"\A# .*\n?", "", t))
    t = (pos.group(0).strip() + "\n\n" if pos else "") + HEADER.sub("", body)
    t = re.sub(r"\[[^\]\n]*\]", fix_group, t)
    t = CID.sub(new_id, t)
    for rx, repl in alias_re:
        t = rx.sub(repl, t)
    out.append(f"\n---\n\n# Position {letter[pid]}\n\n{t.strip()}\n")
(d / "r1-anonymised.md").write_text("".join(out))
print(d / "r1-anonymised.md")
