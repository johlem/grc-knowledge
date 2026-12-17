#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Johnny Lemarquis (JOHLEM) — see NOTICE
"""grc-knowledge command-line tool. No dependencies: Python 3.9+ standard library only.

  python3 scripts/grc.py build              regenerate VERIFICATION.md and data/dist/grc-knowledge.json
  python3 scripts/grc.py build --check      fail if the generated files are out of date (no writing)
  python3 scripts/grc.py check              validate data/ (schema, ids, evidence paths, links, staleness)
  python3 scripts/grc.py check --libraries  also check each imported library word for word against its
                                            official text and write data/checks/library-checks.csv
  python3 scripts/grc.py report [--max-age N]  status of every note and of the claims register

Run from anywhere inside the repository. Exit code 1 when errors are found.
The data format is described in data/SCHEMA.md.
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
P = {
    "claims": os.path.join(DATA, "claims", "claims.csv"),
    "sections": os.path.join(DATA, "claims", "sections.csv"),
    "corrections": os.path.join(DATA, "claims", "corrections.csv"),
    "open_items": os.path.join(DATA, "claims", "open-items.csv"),
    "intro": os.path.join(DATA, "verification", "intro.md"),
    "recheck": os.path.join(DATA, "verification", "recheck.md"),
    "catalogues": os.path.join(DATA, "catalogues.csv"),
    "links": os.path.join(DATA, "links", "links.csv"),
    "library_checks": os.path.join(DATA, "checks", "library-checks.csv"),
    "export": os.path.join(DATA, "dist", "grc-knowledge.json"),
    "verification_md": os.path.join(ROOT, "VERIFICATION.md"),
}

STATUS = {
    "verified": "✅",
    "verified-draft": "✅ (draft)",
    "verified-bill": "✅ (bill)",
    "verified-partly": "✅ 🟡",
    "official": "🟡",
    "secondary": "🟠",
}
VERIFIED = {"verified", "verified-draft", "verified-bill"}
COLUMNS = {
    "claims": ["id", "section_id", "claim", "status", "corrected", "evidence", "checked", "by", "used_in"],
    "sections": ["section_id", "title", "order"],
    "corrections": ["date", "claim_id", "research_said", "official_text_says", "error_source"],
    "open_items": ["priority", "action", "unlocks"],
    "catalogues": ["id", "name", "official_text", "imported_library", "scope_note"],
    "links": ["id", "from", "to", "relation", "claims", "note"],
}
RELATIONS = {"implements", "parallel", "depends-on", "limits", "see-also"}
RE_CLAIM = re.compile(r"^[A-Z0-9]+-\d+[a-z]?$")
RE_SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")
RE_REF = re.compile(r"^([a-z0-9][a-z0-9-]*):(\d+[a-z]?)((?:\.[0-9a-z]+)*)$")
RE_LINK = re.compile(r"^L-\d{3,}$")
GENERATED_NOTE = "<!-- Generated from data/ by scripts/grc.py build. Do not edit by hand: edit data/claims/*.csv. -->"


# ---------------------------------------------------------------- loading

class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def error(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def print(self):
        for w in self.warnings:
            print(f"WARN  {w}")
        for e in self.errors:
            print(f"ERROR {e}")
        print(f"\n{len(self.errors)} error(s), {len(self.warnings)} warning(s)")


def read_csv(key, rep=None):
    path = P[key]
    with open(path, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in COLUMNS[key] if c not in (reader.fieldnames or [])]
        if missing:
            msg = f"{os.path.relpath(path, ROOT)}: missing column(s) {', '.join(missing)}"
            if rep:
                rep.error(msg)
                return []
            sys.exit(msg)
        return [{k: (v or "").strip() for k, v in row.items()} for row in reader]


def read_text(key):
    with open(P[key], encoding="utf-8") as fh:
        return fh.read().rstrip() + "\n"


def load_all(rep=None):
    return {k: read_csv(k, rep) for k in COLUMNS}


def rel(path):
    return os.path.relpath(path, ROOT)


# ---------------------------------------------------------------- build

def status_label(claim):
    label = STATUS.get(claim["status"], claim["status"])
    return label + " ❌" if claim["corrected"] == "yes" else label


def md_row(cells):
    return "| " + " | ".join(c.replace("\n", " ") for c in cells) + " |"


def render_verification(d):
    out = [read_text("intro").replace("# Verification\n", "# Verification\n\n" + GENERATED_NOTE + "\n", 1).rstrip(), "", "## Claims register", ""]
    sections = sorted(d["sections"], key=lambda s: int(s["order"]))
    for s in sections:
        rows = [c for c in d["claims"] if c["section_id"] == s["section_id"]]
        out += [f"### {s['title']}", "", "| ID | Claim | Status | Evidence | Checked | By | Notes using it |", "|---|---|---|---|---|---|---|"]
        out += [md_row([c["id"], c["claim"], status_label(c), c["evidence"], c["checked"] or "—", c["by"] or "—", c["used_in"]]) for c in rows]
        out.append("")
    out += ["---", "", "## Open items (priority)", "", "| Priority | Action | Unlocks |", "|---|---|---|"]
    out += [md_row([o["priority"], o["action"], o["unlocks"]]) for o in d["open_items"]]
    out += ["", read_text("recheck").rstrip(), "", "## Corrections log", "",
            "| Date | Claim | What the research said | What the official text says | Source of the error |", "|---|---|---|---|---|"]
    out += [md_row([c["date"], c["claim_id"], c["research_said"], c["official_text_says"], c["error_source"]]) for c in d["corrections"]]
    return "\n".join(out) + "\n"


def library_summary():
    if not os.path.exists(P["library_checks"]):
        return []
    with open(P["library_checks"], encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def render_export(d):
    counts = {}
    for c in d["claims"]:
        counts[c["status"]] = counts.get(c["status"], 0) + 1
    payload = {
        "name": "grc-knowledge",
        "source": "https://github.com/johlem/grc-knowledge",
        "licence": "CC BY-SA 4.0 — credit: grc-knowledge by Johnny Lemarquis (JOHLEM)",
        "schema": "data/SCHEMA.md",
        "statuses": STATUS,
        "summary": {"claims": len(d["claims"]), "by_status": counts,
                    "corrected": sum(1 for c in d["claims"] if c["corrected"] == "yes"),
                    "links": len(d["links"])},
        "sections": d["sections"],
        "claims": [dict(c, status_label=status_label(c)) for c in d["claims"]],
        "corrections": d["corrections"],
        "open_items": d["open_items"],
        "catalogues": d["catalogues"],
        "links": [dict(l, claims=[x for x in l["claims"].split(";") if x]) for l in d["links"]],
        "library_checks": library_summary(),
    }
    return json.dumps(payload, ensure_ascii=False, indent=1) + "\n"


def cmd_build(args):
    d = load_all()
    targets = {P["verification_md"]: render_verification(d), P["export"]: render_export(d)}
    stale = []
    for path, content in targets.items():
        current = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if current != content:
            stale.append(rel(path))
            if not args.check:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(content)
    if args.check:
        if stale:
            print("Out of date (run: python3 scripts/grc.py build): " + ", ".join(stale))
            return 1
        print("Generated files are up to date.")
        return 0
    print("Written: " + (", ".join(stale) if stale else "nothing (already up to date)"))
    return 0


# ---------------------------------------------------------------- check

def parse_date(s):
    try:
        return dt.date.fromisoformat(s)
    except ValueError:
        return None


def check_data(d, rep, max_age):
    section_ids = {s["section_id"] for s in d["sections"]}
    for s in d["sections"]:
        if not RE_SLUG.match(s["section_id"]):
            rep.error(f"sections: bad id '{s['section_id']}'")
        if not s["order"].isdigit():
            rep.error(f"sections: {s['section_id']} order must be a number")

    seen, claim_ids = set(), set()
    today = dt.date.today()
    for c in d["claims"]:
        cid = c["id"]
        where = f"claims {cid or '(no id)'}"
        if not RE_CLAIM.match(cid):
            rep.error(f"{where}: bad id format")
        if cid in seen:
            rep.error(f"{where}: duplicate id")
        seen.add(cid)
        claim_ids.add(cid)
        if c["section_id"] not in section_ids:
            rep.error(f"{where}: unknown section '{c['section_id']}'")
        if c["status"] not in STATUS:
            rep.error(f"{where}: unknown status '{c['status']}' (allowed: {', '.join(STATUS)})")
        if c["corrected"] not in ("yes", "no"):
            rep.error(f"{where}: corrected must be yes or no")
        if not c["claim"] or not c["evidence"]:
            rep.error(f"{where}: claim and evidence are required")
        if c["checked"] and c["checked"] != "—":
            day = parse_date(c["checked"])
            if not day:
                rep.error(f"{where}: checked '{c['checked']}' is not an ISO date")
            elif (today - day).days > max_age:
                rep.warn(f"{where}: last checked {c['checked']}, more than {max_age} days ago")
        elif c["status"] in VERIFIED | {"verified-partly"}:
            rep.error(f"{where}: verified claims need a checked date")
        # verified claims must point to a stored text that exists
        for m in re.finditer(r"`(texts/[^`]+)`", c["evidence"]):
            if not os.path.exists(os.path.join(ROOT, m.group(1))):
                rep.error(f"{where}: evidence path {m.group(1)} does not exist")
    for c in d["corrections"]:
        if c["claim_id"] not in claim_ids:
            rep.error(f"corrections: unknown claim {c['claim_id']}")
        if not parse_date(c["date"]):
            rep.error(f"corrections: bad date '{c['date']}' for {c['claim_id']}")
    corrected_logged = {c["claim_id"] for c in d["corrections"]}
    for c in d["claims"]:
        if c["corrected"] == "yes" and c["id"] not in corrected_logged:
            rep.warn(f"claims {c['id']}: marked corrected but not in corrections.csv")
    for o in d["open_items"]:
        if not o["priority"].isdigit():
            rep.error(f"open-items: priority must be a number ('{o['action'][:40]}…')")
    return claim_ids


def load_library(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as fh:
        return json.load(fh)


def check_catalogues(d, rep):
    cats = {}
    for c in d["catalogues"]:
        if not RE_SLUG.match(c["id"]):
            rep.error(f"catalogues: bad id '{c['id']}'")
        if c["id"] in cats:
            rep.error(f"catalogues: duplicate id {c['id']}")
        if not os.path.isdir(os.path.join(ROOT, c["official_text"])):
            rep.error(f"catalogues {c['id']}: official_text folder {c['official_text']} not found")
        if c["imported_library"] and not os.path.exists(os.path.join(ROOT, c["imported_library"])):
            rep.error(f"catalogues {c['id']}: imported_library {c['imported_library']} not found")
        cats[c["id"]] = c
    return cats


def check_links(d, rep, claim_ids, cats):
    claims = {c["id"]: c for c in d["claims"]}
    lib_refs = {}
    seen = set()
    for l in d["links"]:
        where = f"links {l['id'] or '(no id)'}"
        if not RE_LINK.match(l["id"]):
            rep.error(f"{where}: bad id format")
        if l["id"] in seen:
            rep.error(f"{where}: duplicate id")
        seen.add(l["id"])
        if l["relation"] not in RELATIONS:
            rep.error(f"{where}: unknown relation '{l['relation']}'")
        for end in ("from", "to"):
            m = RE_REF.match(l[end])
            if not m:
                rep.error(f"{where}: bad reference '{l[end]}' (expected catalogue:article.paragraph.point)")
                continue
            cat = cats.get(m.group(1))
            if not cat:
                rep.error(f"{where}: unknown catalogue '{m.group(1)}'")
                continue
            if cat["imported_library"]:
                if cat["id"] not in lib_refs:
                    lib = load_library(cat["imported_library"])
                    lib_refs[cat["id"]] = {(n.get("ref_id") or "") for n in lib["requirement_nodes"]}
                ref = (m.group(2) + m.group(3))
                refs = lib_refs[cat["id"]]
                if ref not in refs and not any(r.startswith(ref + ".") for r in refs):
                    # outside the library's scope: fall back to the article headings of the official text
                    found = article_in_official_text(cat, m.group(2))
                    if found is None or not found:
                        rep.warn(f"{where}: {l[end]} not found in the imported {cat['id']} library"
                                 + (f" ({cat['scope_note']})" if cat["scope_note"] else "")
                                 + ("" if found is None else f"; Article {m.group(2)} not found in {cat['official_text']} either"))
        ids = [x for x in l["claims"].split(";") if x]
        if not ids:
            rep.error(f"{where}: at least one supporting claim is required")
        for cid in ids:
            if cid not in claim_ids:
                rep.error(f"{where}: unknown claim {cid}")
            elif claims[cid]["status"] not in VERIFIED:
                rep.warn(f"{where}: relies on {cid}, which is '{claims[cid]['status']}', not verified")


# ------------------------------------------------- library vs official text

_ARTICLES = {}


def official_articles(cat):
    """Article numbers found as headings ("Article 23") in the official text of a catalogue, or None if unreadable."""
    if cat["id"] not in _ARTICLES:
        try:
            text = official_text(cat["official_text"])
            _ARTICLES[cat["id"]] = set(re.findall(r"(?m)^\s*(?:Article|Art\.)\s+(\d+[a-z]?)\s*$", text))
        except (FileNotFoundError, subprocess.CalledProcessError, OSError):
            _ARTICLES[cat["id"]] = None
    return _ARTICLES[cat["id"]]


def article_in_official_text(cat, article):
    """True/False when the official text could be read, None when it could not."""
    arts = official_articles(cat)
    return None if arts is None else article in arts


QUOTES = {"‘": "'", "’": "'", "“": '"', "”": '"', "«": '"', "»": '"'}


def normalise(text):
    text = unicodedata.normalize("NFKC", text or "")
    for k, v in QUOTES.items():
        text = text.replace(k, v)
    text = re.sub("­\\s*", "", text)               # soft hyphen and the line break after it
    text = re.sub("[‐‑-]\\s*", "", text)       # hyphens and line-end hyphenation
    text = text.lower()
    text = re.sub(r"[^\w%'\"]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def official_text(folder):
    pdfs = sorted(f for f in os.listdir(os.path.join(ROOT, folder)) if f.lower().endswith(".pdf"))
    txts = sorted(f for f in os.listdir(os.path.join(ROOT, folder)) if f.lower().endswith(".txt"))
    if txts:
        with open(os.path.join(ROOT, folder, txts[0]), encoding="utf-8") as fh:
            return fh.read()
    if not pdfs:
        raise FileNotFoundError(f"no PDF or TXT in {folder}")
    if not shutil.which("pdftotext"):
        raise FileNotFoundError("pdftotext not installed (poppler-utils); or add a .txt next to the PDF")
    out = subprocess.run(["pdftotext", os.path.join(ROOT, folder, pdfs[0]), "-"], capture_output=True, text=True, check=True)
    return out.stdout


def check_library(lib, text, min_words=6):
    counts = {"exact": 0, "partial": 0, "missing": 0, "skipped": 0}
    misses = []
    for n in lib["requirement_nodes"]:
        if not n.get("assessable"):
            continue
        words = normalise(n.get("description")).split()
        if len(words) < min_words:
            counts["skipped"] += 1
            continue
        joined = " ".join(words)
        if joined in text:
            counts["exact"] += 1
        elif " ".join(words[:8]) in text and " ".join(words[-8:]) in text:
            counts["partial"] += 1
            misses.append((n.get("ref_id") or n.get("urn"), "partial"))
        else:
            counts["missing"] += 1
            misses.append((n.get("ref_id") or n.get("urn"), "missing"))
    return counts, misses


def run_library_checks(d, rep, verbose):
    rows = []
    for cat in d["catalogues"]:
        if not cat["imported_library"]:
            continue
        print(f"… checking {cat['id']} against {cat['official_text']}", flush=True)
        try:
            text = normalise(official_text(cat["official_text"]))
        except (FileNotFoundError, subprocess.CalledProcessError) as exc:
            rep.error(f"library {cat['id']}: {exc}")
            continue
        lib = load_library(cat["imported_library"])
        counts, misses = check_library(lib, text)
        checked = counts["exact"] + counts["partial"] + counts["missing"]
        pct = round(100 * counts["exact"] / checked, 1) if checked else 0.0
        rows.append({"catalogue": cat["id"], "library": cat["imported_library"], "library_version": str(lib.get("version", "")),
                     "library_date": lib.get("publication_date", ""), "checked": checked, "exact": counts["exact"],
                     "partial": counts["partial"], "missing": counts["missing"], "skipped": counts["skipped"],
                     "exact_pct": pct, "checked_on": dt.date.today().isoformat()})
        if pct < 90:
            rep.warn(f"library {cat['id']}: only {pct}% of requirements match the official text word for word")
        if verbose:
            for ref, kind in misses:
                print(f"   [{kind}] {cat['id']}:{ref}")
    if rows:
        os.makedirs(os.path.dirname(P["library_checks"]), exist_ok=True)
        with open(P["library_checks"], "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"Written: {rel(P['library_checks'])}")
        for r in rows:
            print(f"   {r['catalogue']:<20} exact {r['exact']:>4}/{r['checked']:<4} ({r['exact_pct']}%)  partial {r['partial']}  missing {r['missing']}")


def cmd_check(args):
    rep = Report()
    d = load_all(rep)
    if rep.errors:
        rep.print()
        return 1
    claim_ids = check_data(d, rep, args.max_age)
    cats = check_catalogues(d, rep)
    check_links(d, rep, claim_ids, cats)
    if args.libraries:
        run_library_checks(d, rep, args.verbose)
    # generated files must be current
    expected = {P["verification_md"]: render_verification(d), P["export"]: render_export(d)}
    for path, content in expected.items():
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != content:
            msg = f"{rel(path)} is out of date: run python3 scripts/grc.py build"
            # fresh library results always change the export: that is expected, not an error
            (rep.warn if args.libraries and path == P["export"] else rep.error)(msg)
    rep.print()
    return 1 if rep.errors else 0


# ---------------------------------------------------------------- report

def front_matter(path):
    with open(path, encoding="utf-8") as fh:
        if fh.readline().strip() != "---":
            return None
        meta = {}
        for line in fh:
            if line.strip() == "---":
                return meta
            m = re.match(r"^([a-z_]+):\s*(.*?)\s*(#.*)?$", line)
            if m:
                meta[m.group(1)] = m.group(2)
    return None


def cmd_report(args):
    today = dt.date.today()
    rows = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in (".git", "texts", "data", "node_modules")]
        for f in files:
            if not f.endswith(".md") or f in ("README.md", "note-template.md"):
                continue
            path = os.path.join(base, f)
            meta = front_matter(path)
            if meta is None:
                continue
            status = meta.get("verification", "missing") or "missing"
            reviewed = meta.get("last_reviewed", "")
            day = parse_date(reviewed)
            age = (today - day).days if day else "?"
            if isinstance(age, int) and age > args.max_age:
                status += "(STALE)"
            rows.append((status, reviewed or "-", str(age), rel(path)))
    print(f"{'STATUS':<16} {'REVIEWED':<12} {'AGE':<6} NOTE")
    for r in sorted(rows):
        print(f"{r[0]:<16} {r[1]:<12} {r[2]:<6} {r[3]}")
    d = load_all()
    print("\nClaims register (data/claims/claims.csv):")
    for code, label in STATUS.items():
        print(f"  {label:<12} {sum(1 for c in d['claims'] if c['status'] == code):>4}  {code}")
    print(f"  {'❌':<12} {sum(1 for c in d['claims'] if c['corrected'] == 'yes'):>4}  corrected (also counted above)")
    print(f"\nCross-links: {len(d['links'])}   Catalogues: {len(d['catalogues'])}")
    return 0


# ---------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(prog="grc.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="regenerate VERIFICATION.md and the JSON export")
    b.add_argument("--check", action="store_true", help="only check that generated files are up to date")
    c = sub.add_parser("check", help="validate the data")
    c.add_argument("--libraries", action="store_true", help="also check imported libraries against official texts (slow)")
    c.add_argument("--max-age", type=int, default=183, help="warn when a claim was last checked more than N days ago (default 183)")
    c.add_argument("--verbose", action="store_true", help="list every library requirement that does not match")
    r = sub.add_parser("report", help="status of notes and claims")
    r.add_argument("--max-age", type=int, default=180, help="flag notes reviewed more than N days ago (default 180)")
    args = ap.parse_args(argv)
    return {"build": cmd_build, "check": cmd_check, "report": cmd_report}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
