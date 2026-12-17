#!/usr/bin/env python3
"""Mechanical fixes for card lint issues that do not change meaning. Stdlib only.

Only one automatic fix lives here: splitting an overlong record (> 300 chars)
into two records of the SAME type and SAME source field, at a clean boundary,
with the second record labelled "<label> (cont.)". Words, numbers and order are
kept exactly; only the record break is added. A split is made only when:
  - type is FACT, STEP, GAP, NEED, WHY (split at a sentence end) or SEE (split at "; ");
    WARN/STOP/DONT/DECIDE/EXAMPLE/TOOL/ASKS and VET/VET2/SRC are never split;
  - the record has exactly 4 fields;
  - the text carries no scope qualifier that could apply to both halves
    (writer adaptation/arithmetic, vetter notes, [unverified]/[unsupported]);
  - the cut is outside quotes and brackets, not after an abbreviation, and the
    second half does not start with a word that points back (It, This, Both ...);
  - both new lines are <= 300 characters.
Every change is appended to tools/data/lint_fixes.psv (summary) and
tools/data/lint_fixes_detail.jsonl (full before/after lines).

Run:  python3 tools/lint_fix.py --batches R1,R2,R3,R4,R5,R6,R7 [--apply]
Without --apply it only prints what it would do.
"""
import argparse
import datetime
import glob
import json
import os
import re
import sys

MAX_LEN = 300
SENT_TYPES = {"FACT", "STEP", "GAP", "NEED", "WHY"}
SEE_TYPES = {"SEE"}
QUALIFIER_RE = re.compile(r"writer adaptation|writer arithmetic|adaptation|vetter|\bV[12]\b|\[unverified|\[unsupported|\bsplit\b", re.I)
ABBREV_RE = re.compile(r"(?:\b(?:e\.g|i\.e|approx|No|no|Dr|St|vs|ch|p|pp|Fig|fig|Vol|vol|ed|Ed|al|etc|U\.S|Mt|Inc|Ltd|Co|cf|min|max|oz|lb|in|ft|Jr|Sr|Prof|Rev|rev|Sec|sec|Tab|tab|Table|approx))\.$")
BACKREF_RE = re.compile(r"^(?:It|Its|This|These|That|Those|They|Them|Their|Such|Both|Same|Then|Otherwise|Also|If so|Here|There|Each|Either|Neither|He|She|Above|Below|However|But|And|Or|So|Instead|Unlike|Again|Still|Thus|Therefore|Hence|Which|Who|Where|When|Too|Plus|Or else|Else|Except|Only|Not|No|Yes)\b")


def balanced(s):
    return (s.count('"') % 2 == 0 and s.count("(") == s.count(")") and s.count("[") == s.count("]")
            and s.count("\u201c") == s.count("\u201d"))


def candidate_cuts(text, rtype):
    """Yield (first, second) text pairs, cut points ordered from the middle out."""
    cuts = []
    if rtype in SENT_TYPES:
        for m in re.finditer(r"[.!?] (?=[A-Z0-9\"\u201c])", text):
            first = text[:m.start() + 1]
            second = text[m.end():]
            if ABBREV_RE.search(first) or re.search(r"\b[A-Z]\.$", first) or re.search(r"\d\.$", first):
                continue
            cuts.append((first, second))
    elif rtype in SEE_TYPES:
        for m in re.finditer(r"; ", text):
            cuts.append((text[:m.start()], text[m.end():]))
    mid = len(text) / 2.0
    cuts.sort(key=lambda fs: abs(len(fs[0]) - mid))
    for first, second in cuts:
        if not first.strip() or not second.strip():
            continue
        if not balanced(first) or not balanced(second):
            continue
        if BACKREF_RE.match(second):
            continue
        yield first, second


def next_label(label, used):
    base = re.sub(r"\s*\(cont\.?(?: \d+)?\)$", "", label)
    for n in [None, 2, 3, 4, 5, 6]:
        cand = "%s (cont.)" % base if n is None else "%s (cont. %d)" % (base, n)
        if cand not in used and cand != label:
            return cand
    return None


def try_split(line, used_labels):
    parts = line.split(" | ")
    if len(parts) != 4:
        return None, "not 4 fields"
    rtype, label, text, src = parts
    if rtype not in SENT_TYPES | SEE_TYPES:
        return None, "type %s not split" % rtype
    if QUALIFIER_RE.search(text):
        return None, "scope qualifier in text"
    new_label = next_label(label, used_labels)
    if not new_label:
        return None, "no label"
    for first, second in candidate_cuts(text, rtype):
        a = " | ".join([rtype, label, first, src])
        b = " | ".join([rtype, new_label, second, src])
        if len(a) <= MAX_LEN and len(b) <= MAX_LEN:
            joined = first + ("; " if rtype in SEE_TYPES else " ") + second
            assert joined == text, "split changed the text"
            return (a, b), "ok"
    return None, "no clean cut"


def process(path, apply, log, detail, today):
    card = os.path.splitext(os.path.basename(path))[0]
    batch = os.path.basename(os.path.dirname(path))
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    lines = raw.split("\n")
    changed = True
    nchg = 0
    skipped = []
    while changed:
        changed = False
        used = {l.split(" | ")[1] for l in lines if l.count(" | ") >= 1}
        for i, line in enumerate(lines):
            if len(line) <= MAX_LEN or i == 0:
                continue
            res, why = try_split(line, used)
            if res is None:
                continue
            a, b = res
            lines[i:i + 1] = [a, b]
            log.append([today, card, batch, str(i + 1), "split_overlong",
                        "%s %d chars -> %d + %d; label '%s' added" % (line.split(" | ")[0], len(line), len(a), len(b), b.split(" | ")[1])])
            detail.append({"date": today, "card": card, "batch": batch, "line": i + 1, "fix": "split_overlong",
                           "before": [line], "after": [a, b]})
            nchg += 1
            changed = True
            break
    for i, line in enumerate(lines):
        if len(line) > MAX_LEN and i:
            _, why = try_split(line, {l.split(" | ")[1] for l in lines if " | " in l})
            skipped.append((card, i + 1, line.split(" | ")[0], why))
    if nchg and apply:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
    return nchg, skipped


def main(argv=None):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=root)
    ap.add_argument("--batches", required=True, help="e.g. R1,R2,R3")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv)
    today = datetime.date.today().isoformat()
    log, detail, skipped, total = [], [], [], 0
    for b in a.batches.split(","):
        for f in sorted(glob.glob(os.path.join(a.root, "cards", "batch" + b.strip(), "H*.md"))):
            n, sk = process(f, a.apply, log, detail, today)
            total += n
            skipped.extend(sk)
    if a.apply and log:
        out = os.path.join(a.root, "tools", "data")
        p = os.path.join(out, "lint_fixes.psv")
        new = not os.path.exists(p)
        with open(p, "a", encoding="utf-8") as fh:
            if new:
                fh.write("date|card|batch|line|fix|detail\n")
            for r in log:
                fh.write("|".join(x.replace("|", "/") for x in r) + "\n")
        with open(os.path.join(out, "lint_fixes_detail.jsonl"), "a", encoding="utf-8") as fh:
            for d in detail:
                fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    print("splits: %d (%s)" % (total, "applied" if a.apply else "dry run"))
    from collections import Counter
    print("still overlong:", Counter((s[2], s[3]) for s in skipped).most_common())
    return 0


if __name__ == "__main__":
    sys.exit(main())
