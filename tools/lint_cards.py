#!/usr/bin/env python3
"""Lint the HomesteadAI card library (card format v2). Standard library only.

Checks every cards/batch*/H*.md and writes:
  tools/data/LINT_REPORT.md   (summary + per-type lists)
  tools/data/lint_report.psv  (card|batch|line|issue|severity|detail)

Run:   python3 tools/lint_cards.py
Options (used by the test on a fixture):
  --root DIR       repo root (default: the folder above tools/)
  --out DIR        where to write the report (default: <root>/tools/data)
  --quiet          print only the counts

Severities: error = breaks the format or a rule; warn = should be fixed by a
writer/vetter; info = report only (may be a false positive, or allowed).
"""
import argparse
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

ALLOWED_TYPES = {
    "CARD", "ASKS", "FACT", "STEP", "WARN", "STOP", "DONT", "NEED", "GAP", "SEE",
    "SRC", "VET", "VET2", "WHY", "VARIANT", "DECIDE", "ASK", "EXAMPLE", "TOOL",
}
NO_FAIL_LONG = {"VET", "VET2", "SRC"}
MAX_LEN = 300
ID_RE = r"H\d{3}[a-z]?"
HEADER_RE = re.compile(r"^CARD \| (" + ID_RE + r") \| (.+?) \| status (Verified|Provisional|Unverified)$")
# Citation markers: [3], [1, 2], [1-3], [1, ch. 14], [R1] (repo sources)
CITE_RE = re.compile(r"\[(R?\d+(?:\s*[,\u2013-]\s*R?\d+)*)(?:[,;][^\]]*)?\]")
H_REF_RE = re.compile(r"\b(" + ID_RE + r")\b")
K_REF_RE = re.compile(r"\bK\d{3}\b")
DOSE_RE = re.compile(r"(\b\d+(?:[.,]\d+)?\s?(?:mg|mcg|\u00b5g|micrograms?|milligrams?)\b(?!\s*/\s*(?:l|L|litre|liter|dL|m3)\b)|mg\s*/\s*kg|mg per kg|\b\d+(?:[.,]\d+)?\s?m[lL]\s*/\s*kg)")
DOSE_EXEMPT_RE = re.compile(
    r"veterinar|\bvet\b|livestock|animal|\bdogs?\b|\bcats?\b|horse|cattle|\bcows?\b|goats?|sheep|\bpigs?\b|swine|poultry|"
    r"chicken|\bhens?\b|\bORS\b|oral rehydration|rehydration salt|\bfood|diet|nutri|mg/L|ppm|soil|water|\bfeeds?\b|\brations?\b",
    re.I)
MARK_RE = re.compile(r"\[(unverified|unsupported)\b", re.I)
TIER_RE = re.compile(r"\bTier\s*([123])\b", re.I)


def split_record(line):
    return [p.strip() for p in line.split(" | ")]


def cite_ids(text):
    """Return the set of source labels cited in text, e.g. {'[1]', '[3]', '[R2]'}."""
    out = set()
    # "H043 [3]" points at another card's source list, not this card's
    text = re.sub(r"\b" + ID_RE + r"\s*\[[^\]]*\]", " ", text)
    for m in CITE_RE.finditer(text):
        body = m.group(1)
        for part in re.split(r"\s*,\s*", body):
            r = re.match(r"(R?)(\d+)\s*[\u2013-]\s*R?(\d+)$", part)
            if r:
                a, b = int(r.group(2)), int(r.group(3))
                if 0 < b - a < 30:
                    out.update("[%s%d]" % (r.group(1), i) for i in range(a, b + 1))
                    continue
            r = re.match(r"(R?\d+)$", part)
            if r:
                out.add("[%s]" % r.group(1))
    return out


def load_master_ids(root):
    ids = {}
    path = os.path.join(root, "planning", "master_list.psv")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for i, line in enumerate(fh):
                parts = line.rstrip("\n").split("|")
                if i == 0 or not parts or not re.match(ID_RE + "$", parts[0]):
                    continue
                ids[parts[0]] = parts
    return ids


def load_dose_ids(root):
    path = os.path.join(root, "tools", "data", "drug_doses.json")
    if not os.path.exists(path):
        return set()
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    entries = data.get("entries", data) if isinstance(data, dict) else data
    return {e["id"] for e in entries if isinstance(e, dict) and "id" in e}


_PREG_ONLY = None


def pregnancy_only_ids(root=None):
    """Ids whose entries carry pregnancy_only (the calculator refuses them unless pregnant=True)."""
    global _PREG_ONLY
    if _PREG_ONLY is None:
        root = root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        path = os.path.join(root, "tools", "data", "drug_doses.json")
        _PREG_ONLY = set()
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
            entries = data.get("entries", data) if isinstance(data, dict) else data
            _PREG_ONLY = {e["id"] for e in entries if isinstance(e, dict) and e.get("pregnancy_only")}
    return _PREG_ONLY


def card_files(root):
    return sorted(glob.glob(os.path.join(root, "cards", "batch*", "H*.md")))


def tool_dose_ids(rec_parts, dose_ids=()):
    """Ids named in a TOOL | drug_dose record. Explicit forms: '(id: a, b)',
    'entry x', 'indication="x"', or a bracket holding only snake_case ids such as
    '(tranexamic_acid_trauma_adult / tranexamic_acid_trauma_child)'. Bare
    snake_case words elsewhere count only when they are real table ids
    (so flags like avoid_in_pregnancy are not read as ids)."""
    text = " | ".join(rec_parts[1:])
    snake = r"[a-z][a-z0-9]*(?:_[a-z0-9]+)+"
    ids = set()
    for m in re.finditer(r"\(ids?:\s*([^)]+)\)", text):
        ids.update(re.findall(snake, m.group(1)))
    for m in re.finditer(r"\bentry\s+(" + snake + ")", text):
        ids.add(m.group(1))
    for m in re.finditer(r'indication\s*=\s*"(' + snake + ')"', text):
        ids.add(m.group(1))
    for m in re.finditer(r"\(((?:" + snake + r")(?:\s*[/,;]\s*(?:" + snake + r"))*)\)", text):
        ids.update(re.findall(snake, m.group(1)))
    ids.update(t for t in re.findall(snake, text) if t in dose_ids)
    ids.discard("drug_dose")
    return ids


def lint_card(path, known_ids, master_ids, dose_ids):
    issues = []
    card = os.path.splitext(os.path.basename(path))[0]
    batch = os.path.basename(os.path.dirname(path))

    def add(line_no, issue, sev, detail):
        issues.append((card, batch, line_no, issue, sev, detail.replace("|", "/").replace("\n", " ")))

    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")

    first = lines[0] if lines else ""
    m = HEADER_RE.match(first)
    status = None
    if not m:
        add(1, "header_bad", "error", first[:160])
    else:
        status = m.group(3)
        if m.group(1) != card:
            add(1, "header_id_mismatch", "error", "line 1 id %s, file %s" % (m.group(1), card))

    src_labels = {}      # '[1]' -> tier or None
    src_lines = {}
    cited = defaultdict(list)  # '[1]' -> [line numbers]
    records = []
    for i, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        parts = split_record(line)
        rtype = parts[0]
        records.append((i, line, parts))
        if rtype not in ALLOWED_TYPES:
            add(i, "unknown_type", "error", "type %r: %s" % (rtype[:40], line[:120]))
        if len(parts) < 3:
            add(i, "malformed", "error", "%d field(s): %s" % (len(parts), line[:140]))
        elif re.search(r"[^ ]\|[^ ]|[^ ]\| | \|[^ ]", line) and line.count("|") != line.count(" | "):
            add(i, "separator_spacing", "warn", line[:140])
        if len(line) > MAX_LEN:
            sev = "info" if rtype in NO_FAIL_LONG else "warn"
            add(i, "overlong", sev, "%s %d chars: %s" % (rtype, len(line), line[:100]))
        if rtype == "SRC" and len(parts) >= 2:
            label = parts[1]
            tm = TIER_RE.search(line)
            src_labels[label] = int(tm.group(1)) if tm else None
            src_lines[label] = i
            continue
        if rtype in ("VET", "VET2"):
            continue
        for c in cite_ids(line):
            cited[c].append(i)

    # citations
    norm_src = set(src_labels)
    for c, where in sorted(cited.items()):
        if c not in norm_src:
            add(where[0], "cite_no_src", "warn", "%s cited on line(s) %s; no SRC %s" % (c, ",".join(map(str, where[:8])), c))
    for label, ln in src_labels.items():
        if re.match(r"^\[R?\d+\]$", label) and label not in cited:
            add(src_lines[label], "src_uncited", "info", "SRC %s never cited" % label)

    # references
    for i, line, parts in records:
        rtype = parts[0]
        if rtype in ("SRC", "VET", "VET2", "CARD"):
            continue
        for k in K_REF_RE.findall(line):
            add(i, "see_K_dead" if rtype == "SEE" else "ref_K_dead", "warn" if rtype == "SEE" else "info", "%s in %s: %s" % (k, rtype, line[:120]))
        for h in set(H_REF_RE.findall(line)):
            if h == card:
                continue
            if h not in known_ids and h not in master_ids:
                add(i, "see_H_dead" if rtype == "SEE" else "ref_H_dead", "warn" if rtype == "SEE" else "info",
                    "%s has no card and no master_list row: %s" % (h, line[:120]))

    # TOOL drug_dose
    for i, line, parts in records:
        if parts[0] == "TOOL" and len(parts) > 1 and parts[1] == "drug_dose":
            ids = tool_dose_ids(parts, dose_ids)
            if not ids:
                add(i, "tool_dose_no_id", "warn", line[:140])
            for d in sorted(ids - dose_ids):
                add(i, "tool_dose_unknown_id", "error", "%s not in drug_doses.json" % d)
            # added 2026-12-23: pregnancy-only entries are refused unless the call passes pregnant=True
            called = set(re.findall(r'indication\s*=\s*"([a-z0-9_]+)"', line))
            for m in re.finditer(r"\(ids?:\s*([^)]+)\)", line):
                called.update(re.findall(r"[a-z][a-z0-9]*(?:_[a-z0-9]+)+", m.group(1)))
            # added 2026-12-24 (round 19 merge): drug_dose needs weight_unit; a call text without it would get
            # WEIGHT UNIT MISSING (no dose)
            for m in re.finditer(r"drug_dose\(([^()]*)\)", line):
                if m.group(1).strip() and "weight_unit" not in m.group(1):
                    add(i, "tool_dose_no_weight_unit", "error",
                        "drug_dose call text has no weight_unit: %s" % m.group(0)[:100])
            preg = sorted(called & pregnancy_only_ids())
            if preg and "drug_dose(" in line and not re.search(r"pregnant\s*=\s*True", line):
                add(i, "tool_dose_pregnancy_flag", "error", "%s is pregnancy_only; the call needs pregnant=True" % ", ".join(preg))

    # possible human doses outside TOOL/SRC/VET
    for i, line, parts in records:
        if parts[0] in ("TOOL", "SRC", "VET", "VET2", "CARD"):
            continue
        if DOSE_RE.search(line) and not DOSE_EXEMPT_RE.search(line):
            add(i, "possible_dose", "info", line[:160])

    # Verified checks
    if status == "Verified":
        for i, line, parts in records:
            if parts[0] in ("VET", "VET2"):
                continue
            if MARK_RE.search(line):
                add(i, "verified_has_mark", "error", line[:140])
        tiers = [t for t in src_labels.values() if t is not None]
        if src_labels and tiers and all(t == 3 for t in tiers):
            add(1, "verified_tier3_only", "error", "all SRC are Tier 3")
        for i, line, parts in records:
            if parts[0] in ("SRC", "VET", "VET2", "CARD"):
                continue
            cs = [c for c in cite_ids(line) if c in src_labels]
            if cs and all(src_labels[c] == 3 for c in cs):
                add(i, "verified_tier3_only", "error", "record cites only Tier 3 %s: %s" % (",".join(sorted(cs)), line[:100]))
    return issues, status


def run(root, out_dir=None, quiet=False):
    out_dir = out_dir or os.path.join(root, "tools", "data")
    master = load_master_ids(root)
    doses = load_dose_ids(root)
    files = card_files(root)
    known = {os.path.splitext(os.path.basename(f))[0] for f in files}
    all_issues, statuses = [], Counter()
    for f in files:
        iss, st = lint_card(f, known, master, doses)
        all_issues.extend(iss)
        statuses[st or "bad header"] += 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "lint_report.psv"), "w", encoding="utf-8") as fh:
        fh.write("card|batch|line|issue|severity|detail\n")
        for r in all_issues:
            fh.write("|".join(str(x) for x in r) + "\n")
    counts = Counter((r[3], r[4]) for r in all_issues)
    by_batch = defaultdict(Counter)
    for r in all_issues:
        by_batch[r[1]][r[3]] += 1
    md = ["# Card lint report", "",
          "Made by tools/lint_cards.py. %d card files checked. Full list: tools/data/lint_report.psv." % len(files), "",
          "Card statuses: " + ", ".join("%s %d" % kv for kv in sorted(statuses.items())), "",
          "| Issue | Severity | Count |", "|---|---|---|"]
    for (iss, sev), n in sorted(counts.items(), key=lambda kv: (kv[0][1], -kv[1])):
        md.append("| %s | %s | %d |" % (iss, sev, n))
    md += ["", "Severity: error = breaks format or a rule; warn = writer/vetter should fix; info = report only "
           "(VET/VET2/SRC long lines are allowed; possible_dose may be a false positive).", "",
           "## By batch", "", "| Batch | " + " | ".join(sorted({r[3] for r in all_issues})) + " |",
           "|---|" + "---|" * len({r[3] for r in all_issues})]
    kinds = sorted({r[3] for r in all_issues})
    for b in sorted(by_batch):
        md.append("| %s | " % b + " | ".join(str(by_batch[b][k]) for k in kinds) + " |")
    md += ["", "## Errors and warnings (first 400)", ""]
    shown = 0
    for r in all_issues:
        if r[4] in ("error", "warn") and shown < 400:
            md.append("- %s (%s) line %s, %s: %s" % (r[0], r[1], r[2], r[3], r[5]))
            shown += 1
    with open(os.path.join(out_dir, "LINT_REPORT.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")
    if not quiet:
        for (iss, sev), n in sorted(counts.items()):
            print("%-24s %-5s %d" % (iss, sev, n))
    return all_issues, statuses


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--out")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    issues, _ = run(a.root, a.out, a.quiet)
    errors = sum(1 for r in issues if r[4] == "error")
    print("issues: %d (errors %d)" % (len(issues), errors))
    return 0


if __name__ == "__main__":
    sys.exit(main())
