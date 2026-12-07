#!/usr/bin/env python3
"""Resolve a persona id to its file and machine-readable fields (SPEC 4.6).

Library and CLI. Scans personas/**/*.md for the `id:` line in the yaml block. Standard
library only: the yaml is read line by line with regular expressions, not a yaml parser.

Usage: resolve_persona.py <persona-id> [--home DIR]     (prints one persona as JSON)
       resolve_persona.py --all [--home DIR]            (prints every persona as JSON)

Returned fields: id, title, file, base (file of the `extends` persona, or null), extends,
version, archetypes {primary, modifiers}, model (null if not set), approved_grounding,
claim_prefix. Variant merge rule (SPEC 4.6): scalars override the base; list fields
append to the base unless the yaml comment on the field says `replace` (or `override`).
Grounding comes from the "## Grounding" table: a row is approved if its Status cell
contains "Approved"; the path is the first backticked text in the Source cell. A variant
inherits its base's approved grounding.

Also holds helpers shared by the other tools (spec and protocol versions, markdown
tables, approved sources, input packs, claim prefixes, archetype families).
"""
import json, pathlib, re, sys

HOME = pathlib.Path(__file__).resolve().parent.parent
MODELS = ("opus", "sonnet", "haiku", "fable")


def norm_id(s):
    """Kebab-case id: lower case, spaces, underscores and slashes become hyphens."""
    return re.sub(r"[\s_/]+", "-", str(s).strip().strip("'\"").lower()).strip("-")


# ---------------------------------------------------------------- yaml block

def _yaml_block(text):
    m = re.search(r"^```ya?ml\s*\n(.*?)^```", text, re.S | re.M)
    return m.group(1) if m else ""


def _split_comment(line):
    """Return (value, comment). A # starts a comment only after whitespace."""
    m = re.search(r"(^|\s)#(.*)$", line)
    if not m:
        return line.rstrip(), ""
    return line[:m.start()].rstrip(), m.group(2).strip()


def parse_yaml(text):
    """Minimal reader for the persona yaml: top-level scalars, top-level lists, and the
    archetypes mapping. Returns (fields, comments) where comments[key] is the yaml comment
    on that key's line (used for the `replace` rule)."""
    fields, comments = {}, {}
    key = sub = None
    for raw in _yaml_block(text).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        line, comment = _split_comment(raw)
        indent = len(raw) - len(raw.lstrip())
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if indent == 0 and m:
            key, val = m.group(1), m.group(2).strip()
            sub = None
            comments[key] = comment
            if val in ("", ">", "|", ">-", "|-"):
                fields[key] = None  # block follows
            elif val.startswith("["):
                fields[key] = [v.strip().strip("'\"") for v in val.strip("[]").split(",") if v.strip()]
            else:
                fields[key] = val.strip("'\"")
            continue
        if key is None:
            continue
        if key == "archetypes":
            arch = fields.get("archetypes") or {}
            fields["archetypes"] = arch
            m2 = re.match(r"^\s+([A-Za-z_][\w-]*):\s*(.*)$", line)
            if m2:
                sub, val = m2.group(1), m2.group(2).strip()
                comments["archetypes." + sub] = comment
                if val.startswith("["):
                    arch[sub] = [v.strip().strip("'\"") for v in val.strip("[]").split(",") if v.strip()]
                elif val:
                    arch[sub] = val.strip("'\"")
                else:
                    arch[sub] = []
                continue
            m3 = re.match(r"^\s*-\s*(.+)$", line)
            if m3 and sub:
                if not isinstance(arch.get(sub), list):
                    arch[sub] = []
                arch[sub].append(m3.group(1).strip().strip("'\""))
            continue
        m3 = re.match(r"^\s*-\s*(.*)$", line)
        if m3 and (fields.get(key) is None or isinstance(fields.get(key), list)):
            if fields.get(key) is None:
                fields[key] = []
            fields[key].append(m3.group(1).strip().strip("'\""))
        elif fields.get(key) is None or isinstance(fields.get(key), str):
            fields[key] = ((fields.get(key) or "") + " " + line.strip()).strip()  # folded scalar
    return fields, comments


# ---------------------------------------------------------------- markdown tables

def section(text, heading):
    """Body of the '## <heading>' section (up to the next '## ' heading), or ''."""
    m = re.search(r"^##\s+" + re.escape(heading) + r"\s*$(.*?)(?=^##\s|\Z)", text, re.S | re.M | re.I)
    return m.group(1) if m else ""


def table_rows(body):
    """All markdown table rows in body as lists of dicts keyed by lower-case header."""
    rows, header = [], None
    for line in body.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if header is None:
            header = [c.lower() for c in cells]
            continue
        rows.append({header[i] if i < len(header) else str(i): c for i, c in enumerate(cells)})
    return rows


def is_approved(status):
    """Status cell says approved ("**Approved**", "Main source (approved ...)"), not
    "not yet approved" or "unapproved"."""
    return bool(re.search(r"(?<!not yet )(?<!not )(?<!un)approved", status, re.I))


def first_path(cell):
    m = re.search(r"`([^`]+)`", cell)
    return m.group(1).strip() if m else None


def approved_paths(body):
    out = []
    for r in table_rows(body):
        src = r.get("source", list(r.values())[0] if r else "")
        status = r.get("status", "")
        p = first_path(src)
        if p and is_approved(status) and p not in out:
            out.append(p)
    return out


# ---------------------------------------------------------------- persona files

def _title(text):
    for line in text.splitlines():
        if line.startswith("# "):
            return re.sub(r"\s*\(.*?\)\s*$", "", line[2:]).strip()
    return None


def _scan(home):
    """{normalised id: (path, text)} for every persona file with a yaml id."""
    found = {}
    for f in sorted((pathlib.Path(home) / "personas").rglob("*.md")):
        text = f.read_text(errors="ignore")
        y, _ = parse_yaml(text)
        if y.get("id"):
            found[norm_id(y["id"])] = (f, text)
    return found


def claim_prefix(pid, taken=()):
    """Initials of the id words (2+ letters); on collision, append the next letters of
    the last word until unique. Single letters are reserved for anonymised references."""
    words = [w for w in re.split(r"[-/\s]+", norm_id(pid)) if w]
    pre = "".join(w[0] for w in words).upper()
    last, i = words[-1], 1
    while len(pre) < 2 or pre in taken:
        if i >= len(last):
            pre += str(len(pre))  # exhausted letters; still unique and 2+ characters
        else:
            pre += last[i].upper()
        i += 1
    return pre


def unique_prefixes(ids, home=HOME):
    """{id: prefix} for a set of personas, in order, with collisions resolved."""
    out = {}
    for pid in ids:
        try:
            declared = find(pid, home)["claim_prefix"]  # a persona may declare its own prefix
        except Exception:
            declared = None
        taken = set(out.values())
        out[pid] = declared if declared and declared not in taken else claim_prefix(pid, taken)
    return out


def _arch(y):
    a = y.get("archetypes") or {}
    prim = norm_id(a["primary"]) if isinstance(a.get("primary"), str) and a.get("primary") else None
    mods = a.get("modifiers") or []
    if isinstance(mods, str):
        mods = [mods]
    return prim, [norm_id(m) for m in mods if m]


def _replaces(comments, *keys):
    return any(re.search(r"replace|override", comments.get(k, ""), re.I) for k in keys)


def find(pid, home=HOME, _index=None):
    """Resolve a persona id. Returns a dict (see module docstring) or None."""
    home = pathlib.Path(home)
    index = _index or _scan(home)
    key = norm_id(pid)
    if key not in index:
        return None
    f, text = index[key]
    y, comments = parse_yaml(text)
    base = None
    prim, mods = _arch(y)
    model = y.get("model")
    grounding = approved_paths(section(text, "Grounding"))
    if not section(text, "Grounding") and isinstance(y.get("grounding"), list):
        grounding = [g.split()[0] for g in y["grounding"] if g]  # legacy yaml grounding
    ext = y.get("extends")
    if ext:
        b = find(ext, home, index)
        if b is None:
            raise ValueError(f"persona '{key}' extends unknown persona '{ext}'")
        base = b["file"]
        if prim is None:
            prim = b["archetypes"]["primary"]
        if not _replaces(comments, "archetypes", "archetypes.modifiers"):
            mods = b["archetypes"]["modifiers"] + [m for m in mods if m not in b["archetypes"]["modifiers"]]
        model = model or b["model"]
        grounding = b["approved_grounding"] + [g for g in grounding if g not in b["approved_grounding"]]
    mods = [m for m in dict.fromkeys(mods) if m != prim]
    if model:
        model = str(model).strip().lower()
    return {
        "id": key,
        "title": _title(text),
        "file": str(f.relative_to(home)),
        "base": base,
        "extends": norm_id(ext) if ext else None,
        "version": str(y.get("version")) if y.get("version") is not None else None,
        "archetypes": {"primary": prim, "modifiers": mods},
        "model": model or None,
        "approved_grounding": grounding,
        "claim_prefix": str(y["claim_prefix"]).upper() if y.get("claim_prefix") else claim_prefix(key),
    }


def all_personas(home=HOME):
    index = _scan(home)
    return [find(k, home, index) for k in index]


# ---------------------------------------------------------------- other shared lookups

def archetype_family(aid, home=HOME):
    f = pathlib.Path(home) / "archetypes" / (norm_id(aid) + ".md")
    if not f.exists():
        return None
    m = re.search(r"^family:\s*([\w-]+)", f.read_text(errors="ignore"), re.M)
    return m.group(1).lower() if m else None


def spec_version(home=HOME):
    f = pathlib.Path(home) / "SPEC.md"
    if not f.exists():
        return "unknown"
    t = f.read_text(errors="ignore")
    m = re.search(r"^Spec-Version:\s*v?([\d.]+)", t, re.M) or re.search(r"DRAFT v([\d.]+)", t)
    return m.group(1) if m else "unknown"


def protocol_versions(home=HOME):
    out = {}
    for f in sorted((pathlib.Path(home) / "protocols").glob("0*.md")):
        h1 = next((l for l in f.read_text(errors="ignore").splitlines() if l.startswith("# ")), "")
        m = re.search(r"\(v([\d.]+)\)", h1)
        out[f.name[:2]] = m.group(1) if m else "unknown"
    return out


def principal_info(principal, home=HOME):
    """Machine-readable parts of principals/<name>/panels.md."""
    f = pathlib.Path(home) / "principals" / principal / "panels.md"
    t = f.read_text(errors="ignore")
    m = re.search(r"^\W*Domain expert:\s*`?([\w/-]+)`?", t, re.M | re.I)
    de = norm_id(m.group(1)) if m else None
    panels = {}
    for r in table_rows(section(t, "Panels")):
        if r.get("id"):
            members = r.get("personas") or r.get("personas (ids, comma separated)") or ""
            members = [norm_id(p) for p in re.sub(r"[`*]", "", members).split(",") if p.strip()]
            panels[norm_id(r["id"])] = {"name": r.get("name"), "personas": members, "use": r.get("use")}
    return {"domain_expert": None if de in (None, "none") else de,
            "approved_sources": approved_paths(section(t, "Approved sources")),
            "panels": panels,
            "input_packs": input_packs(section(t, "Input packs"))}


PACK_RIGOURS = ("quick", "checked", "full", "all")


def input_packs(body):
    """Rows of the panels.md "## Input packs" table (| Persona | Rigour | Sources |):
    [{"persona": id, "rigour": "checked"|"full"|"all"|..., "sources": [path, ...]}].
    Sources are every backticked path in the cell; rows with no persona, an unknown
    rigour or no paths are skipped with a warning on stderr."""
    out = []
    for r in table_rows(body):
        pid = norm_id(re.sub(r"[`*]", "", r.get("persona", "")))
        rig = re.sub(r"[`*]", "", r.get("rigour", r.get("rigor", ""))).strip().lower()
        srcs = []
        for s in re.findall(r"`([^`]+)`", r.get("sources", r.get("source", ""))):
            if s.strip() and s.strip() not in srcs:
                srcs.append(s.strip())
        if not pid or rig not in PACK_RIGOURS or not srcs:
            print(f"warning: skipping Input packs row {r} (needs persona, rigour "
                  f"{'/'.join(PACK_RIGOURS)} and backticked sources)", file=sys.stderr)
            continue
        out.append({"persona": pid, "rigour": rig, "sources": srcs})
    return out


def packs_for(packs, persona_ids, rigour):
    """Input pack rows matching any of persona_ids at this rigour (or `all`)."""
    return [p for p in packs if p["persona"] in persona_ids and p["rigour"] in (rigour, "all")]


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Resolve persona ids to files and fields.")
    ap.add_argument("id", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--home", default=str(HOME))
    a = ap.parse_args()
    if a.all:
        print(json.dumps(all_personas(a.home), indent=2, ensure_ascii=False))
    elif a.id:
        r = find(a.id, a.home)
        if r is None:
            sys.exit(f"Unknown persona '{a.id}'")
        print(json.dumps(r, indent=2, ensure_ascii=False))
    else:
        ap.error("give a persona id or --all")
