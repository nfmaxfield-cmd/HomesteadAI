#!/usr/bin/env python3
"""Coverage check: planning/master_list.psv against the card files. Stdlib only.

Reports master-list rows with no card, card files with no master-list row, and
counts by priority (P1/P2/P3) and by card status. Writes tools/data/COVERAGE.md.

Run:  python3 tools/coverage_check.py [--root DIR] [--out FILE]
"""
import argparse
import glob
import os
import re
import sys
from collections import Counter, defaultdict

HEADER_RE = re.compile(r"^CARD \| (\S+) \| (.+?) \| status (\w+)")


def load_master(root):
    rows = {}
    with open(os.path.join(root, "planning", "master_list.psv"), encoding="utf-8") as fh:
        head = fh.readline().rstrip("\n").split("|")
        for line in fh:
            parts = line.rstrip("\n").split("|")
            if not parts or not parts[0].strip():
                continue
            rows[parts[0].strip()] = dict(zip(head, parts))
    return rows


def load_cards(root):
    cards = {}
    for f in sorted(glob.glob(os.path.join(root, "cards", "batch*", "H*.md"))):
        cid = os.path.splitext(os.path.basename(f))[0]
        with open(f, encoding="utf-8") as fh:
            m = HEADER_RE.match(fh.readline().strip())
        status = m.group(3) if m else "bad header"
        cards[cid] = {"status": status, "batch": os.path.basename(os.path.dirname(f)),
                      "title": m.group(2) if m else ""}
    return cards


def coverage(root):
    master = load_master(root)
    cards = load_cards(root)
    no_card = [cid for cid in master if cid not in cards]
    no_row = [cid for cid in cards if cid not in master]
    by_pri = defaultdict(Counter)
    for cid, row in master.items():
        pri = row.get("Priority", "?").strip() or "?"
        by_pri[pri]["rows"] += 1
        if cid in cards:
            by_pri[pri]["cards"] += 1
            by_pri[pri][cards[cid]["status"]] += 1
    statuses = Counter(c["status"] for c in cards.values())
    by_batch = defaultdict(Counter)
    for c in cards.values():
        by_batch[c["batch"]][c["status"]] += 1
    return master, cards, no_card, no_row, by_pri, statuses, by_batch


def write_md(root, out, master, cards, no_card, no_row, by_pri, statuses, by_batch):
    sts = ["Verified", "Provisional", "Unverified"]
    md = ["# Coverage: master list vs cards", "",
          "Made by tools/coverage_check.py from planning/master_list.psv and cards/batch*/H*.md.", "",
          "Master-list rows: %d. Card files: %d. Rows with a card: %d. Rows with no card: %d. Cards with no row: %d."
          % (len(master), len(cards), len(master) - len(no_card), len(no_card), len(no_row)), "",
          "Card statuses (all cards): " + ", ".join("%s %d" % (s, statuses.get(s, 0)) for s in sts + sorted(set(statuses) - set(sts))), "",
          "## By priority", "", "| Priority | Rows | With card | % | Verified | Provisional | Unverified |", "|---|---|---|---|---|---|---|"]
    for p in sorted(by_pri):
        c = by_pri[p]
        md.append("| %s | %d | %d | %d%% | %d | %d | %d |" % (p, c["rows"], c["cards"], round(100.0 * c["cards"] / max(c["rows"], 1)),
                                                        c["Verified"], c["Provisional"], c["Unverified"]))
    md += ["", "## By batch", "", "| Batch | Cards | Verified | Provisional | Unverified |", "|---|---|---|---|---|"]
    for b in sorted(by_batch):
        c = by_batch[b]
        md.append("| %s | %d | %d | %d | %d |" % (b, sum(c.values()), c["Verified"], c["Provisional"], c["Unverified"]))
    md += ["", "## Cards with no master-list row (%d)" % len(no_row), ""]
    md += ["- %s (%s): %s" % (cid, cards[cid]["batch"], cards[cid]["title"]) for cid in sorted(no_row)] or ["- none"]
    md += ["", "## Master-list rows with no card (%d), P1 first" % len(no_card), "",
           "| ID | Priority | Domain | Subcategory |", "|---|---|---|---|"]
    for cid in sorted(no_card, key=lambda c: (master[c].get("Priority", "P9"), c)):
        r = master[cid]
        md.append("| %s | %s | %s | %s |" % (cid, r.get("Priority", ""), r.get("Domain", ""), r.get("Subcategory", "")))
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    out = a.out or os.path.join(a.root, "tools", "data", "COVERAGE.md")
    res = coverage(a.root)
    write_md(a.root, out, *res)
    master, cards, no_card, no_row, by_pri, statuses, _ = res
    for p in sorted(by_pri):
        c = by_pri[p]
        print("%s: %d/%d rows have cards (V %d, P %d, U %d)" % (p, c["cards"], c["rows"], c["Verified"], c["Provisional"], c["Unverified"]))
    print("cards %d, no-card rows %d, no-row cards %d, statuses %s" % (len(cards), len(no_card), len(no_row), dict(statuses)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
