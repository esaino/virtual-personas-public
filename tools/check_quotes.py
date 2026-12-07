#!/usr/bin/env python3
"""Deterministic pre-check for the Fact Verifier (SPEC 5.1). No model involved.

For every claim labelled SOURCED, confirm its verbatim quote exists in the cited file
(whitespace, quote style, dashes and markdown emphasis normalised).

Usage: check_quotes.py <claims.json> [base_dir] [--round 1|2] [--out FILE|-]
Writes <session>/quote_check.json (the folder holding claims.json) by default, or
quote_check-r2.json with --round 2; --out FILE writes there instead, and --out - prints
the JSON to stdout (the pre-v0.14 behaviour). A short summary always goes to stdout
(to stderr with --out -).
base_dir: where relative source paths resolve. Default: the repository root when
claims.json sits in principals/<name>/sessions/<session>/, else the current directory.
claims.json: [{"id": "SA-C1", "label": "SOURCED", "source": "path", "quote": "..."}, ...]

Statuses: QUOTE_FOUND, QUOTE_NOT_FOUND, SOURCE_MISSING, NO_QUOTE, URL (web source, not
checkable here; the Verifier checks it), SOURCE_NOT_APPROVED (session.json sits next to
claims.json and the source is neither in its approved_sources nor inside the session
folder; the principal's own panels.md, which every persona reads, is always allowed).
Non-SOURCED claims get "n/a".
"""
import argparse, json, re, sys, pathlib


def norm(t):
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = t.replace("\u2013", "-").replace("\u2014", "-")  # en dash, em dash
    t = re.sub(r"\*\*|__|`", "", t)  # markdown emphasis and code marks
    return re.sub(r"\s+", " ", t).strip().lower()


ap = argparse.ArgumentParser(description=__doc__.split("\n")[0],
                             formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
ap.add_argument("claims"); ap.add_argument("base_dir", nargs="?")
ap.add_argument("--round", type=int, choices=[1, 2], default=1)
ap.add_argument("--out", help="output file, or - for stdout (default: quote_check[-r2].json "
                "next to the claims file)")
a = ap.parse_args()
cfile = pathlib.Path(a.claims).resolve()
sdir = cfile.parent
claims = json.loads(cfile.read_text())
meta = json.loads((sdir / "session.json").read_text()) if (sdir / "session.json").exists() else None
if a.base_dir:
    base = pathlib.Path(a.base_dir).resolve()
elif len(sdir.parents) > 3 and sdir.parent.name == "sessions" and sdir.parents[2].name == "principals":
    base = sdir.parents[3]
else:
    base = pathlib.Path(".").resolve()


def resolve(p):
    q = pathlib.Path(p).expanduser()
    return (q if q.is_absolute() else base / q).resolve()


approved = [resolve(s) for s in (meta or {}).get("approved_sources", [])]
if meta and meta.get("principal"):
    approved.append(resolve(f"principals/{meta['principal']}/panels.md"))


def is_approved(path):
    if path.is_relative_to(sdir):
        return True
    return any(path == ap or path.is_relative_to(ap) for ap in approved)


cache, results = {}, []
for c in claims:
    if c.get("label") != "SOURCED":
        results.append({"id": c["id"], "check": "n/a", "label": c.get("label")})
        continue
    src, quote = c.get("source"), c.get("quote") or ""
    path = resolve(src) if src else None
    if src and re.match(r"https?://", src):
        status = "URL"
    elif not path or not path.is_file():
        status = "SOURCE_MISSING"
    elif meta is not None and not is_approved(path):
        status = "SOURCE_NOT_APPROVED"
    elif not quote:
        status = "NO_QUOTE"
    else:
        if path not in cache:
            cache[path] = norm(path.read_text(errors="ignore"))
        status = "QUOTE_FOUND" if norm(quote) in cache[path] else "QUOTE_NOT_FOUND"
    results.append({"id": c["id"], "check": status, "source": src})
bad = [r for r in results if r["check"] not in ("QUOTE_FOUND", "n/a", "URL")]
urls = sum(r["check"] == "URL" for r in results)
body = json.dumps(results, indent=2, ensure_ascii=False) + "\n"
summary = sys.stdout
if a.out == "-":
    sys.stdout.write(body)
    summary = sys.stderr
else:
    out = pathlib.Path(a.out) if a.out else sdir / ("quote_check-r2.json" if a.round == 2 else "quote_check.json")
    out.write_text(body)
    print(f"wrote {out}", file=summary)
print(f"{len(results)} claims, {len(bad)} failed deterministic check, {urls} URL sources left "
      f"to the Verifier", file=summary)
for r in bad:
    print(f"  {r['id']}: {r['check']} ({r.get('source')})", file=summary)
