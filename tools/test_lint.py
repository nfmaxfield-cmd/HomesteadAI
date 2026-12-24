#!/usr/bin/env python3
"""Tests for tools/lint_cards.py, tools/lint_fix.py and tools/coverage_check.py on a
small fixture built in a temp folder. Stdlib only.

Run:  python3 tools/test_lint.py
"""
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import coverage_check  # noqa: E402
import lint_cards  # noqa: E402
import lint_fix  # noqa: E402

LONG_A = "First sentence about drums and valves that runs on for a good while to take up room " + "x" * 60 + "."
LONG_B = "Second sentence about filters and screens that also runs on for a while to take room " + "y" * 60 + "."

CARDS = {
    "batchR1/H001.md": [
        "CARD | H001 | Good card | status Provisional",
        "FACT | a | Water boils at 100 C at sea level [1]. | [1]",
        "SEE | related | H002 Other card; H999 Missing card; K123 old card | ",
        "TOOL | drug_dose | paracetamol (id: paracetamol_oral_child) | dose from the table only",
        "TOOL | drug_dose | madeupicine (id: madeup_drug) | dose from the table only",
        "TOOL | drug_dose | ibuprofen, pain | dose from the table only",
        "STEP | dose | Give 500 mg twice a day. | [1]",
        "FACT | vet | Veterinary: 200 mcg/kg in cattle. | [1]",
        "FACT | xref | H002 [4] has the same table. | [1]",
        "FACT | split-me | %s %s | [1]" % (LONG_A, LONG_B),
        "WARN | no-split | %s %s | [1]" % (LONG_A, LONG_B),
        "BOGUS | x | unknown type | [1]",
        "FACT | only two",
        "SRC | [1] | Some extension page, 2020, https://example.edu | Tier 1",
        "SRC | [2] | Never cited page | Tier 1",
        "FACT | c3 | Cites a missing source [3]. | [3]",
    ],
    "batchR1/H002.md": [
        "CARD | H003 | Wrong id in header | status Verified",
        "FACT | a | Something [unverified: one source]. | [1]",
        "FACT | b | Only a blog says so. | [1]",
        "SRC | [1] | A blog | Tier 3",
    ],
}
MASTER = "ID|Domain|Subcategory|Covers|Priority|Regional|Best source|Evidence\n" \
         "H001|Water|W|w|P1|No|x|y\nH004|Food|F|f|P2|No|x|y\n"
DOSES = {"entries": [{"id": "paracetamol_oral_child"}]}


class Base(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        for rel, lines in CARDS.items():
            p = os.path.join(self.root, "cards", rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w") as fh:
                fh.write("\n".join(lines) + "\n")
        os.makedirs(os.path.join(self.root, "planning"))
        with open(os.path.join(self.root, "planning", "master_list.psv"), "w") as fh:
            fh.write(MASTER)
        os.makedirs(os.path.join(self.root, "tools", "data"))
        with open(os.path.join(self.root, "tools", "data", "drug_doses.json"), "w") as fh:
            json.dump(DOSES, fh)

    def tearDown(self):
        shutil.rmtree(self.root)

    def issues(self):
        iss, _ = lint_cards.run(self.root, quiet=True)
        return iss

    def kinds(self, card):
        return [(r[3], r[2]) for r in self.issues() if r[0] == card]


class TestLint(Base):
    def test_header_and_types(self):
        k1 = [k for k, _ in self.kinds("H001")]
        self.assertIn("unknown_type", k1)
        self.assertIn("malformed", k1)
        self.assertIn(("header_id_mismatch", 1), self.kinds("H002"))

    def test_citations(self):
        k = self.kinds("H001")
        self.assertIn(("cite_no_src", 16), k)
        self.assertIn(("src_uncited", 15), k)
        # "H002 [4]" is another card's source, not a missing [4] here
        self.assertFalse(any(r[3] == "cite_no_src" and "[4]" in r[5] for r in self.issues()))

    def test_links(self):
        k = [x for x, _ in self.kinds("H001")]
        self.assertIn("see_H_dead", k)   # H999
        self.assertIn("see_K_dead", k)   # K123
        dead = [r[5] for r in self.issues() if r[3] == "see_H_dead"]
        self.assertTrue(all("H999" in d for d in dead))   # H002 exists as a file

    def test_tool_dose(self):
        rows = [r for r in self.issues() if r[0] == "H001" and r[3].startswith("tool_dose")]
        self.assertEqual(sorted(r[3] for r in rows), ["tool_dose_no_id", "tool_dose_unknown_id"])
        self.assertIn("madeup_drug", [r[5] for r in rows if r[3] == "tool_dose_unknown_id"][0])

    def test_tool_dose_weight_unit(self):
        # round 19 merge: a TOOL drug_dose call text without weight_unit is an error
        p = os.path.join(self.root, "cards", "batchR1", "H005.md")
        with open(p, "w") as fh:
            fh.write("\n".join([
                "CARD | H005 | Unit card | status Provisional",
                'TOOL | drug_dose | paracetamol (id: paracetamol_oral_child) | call drug_dose("paracetamol", age, weight, indication="paracetamol_oral_child") | x',
                'TOOL | drug_dose | paracetamol (id: paracetamol_oral_child) | call drug_dose("paracetamol", age, weight, weight_unit=unit, indication="paracetamol_oral_child") | x',
                'TOOL | drug_dose | paracetamol (id: paracetamol_oral_child) | call drug_dose("paracetamol", age, weight) | x',
            ]) + "\n")
        rows = [r for r in self.issues() if r[0] == "H005" and r[3] == "tool_dose_no_weight_unit"]
        self.assertEqual(sorted(r[2] for r in rows), [2, 4])
        self.assertTrue(all(r[4] == "error" for r in rows))

    def test_possible_dose(self):
        lines = [r[2] for r in self.issues() if r[3] == "possible_dose"]
        self.assertEqual(lines, [7])   # veterinary line exempt

    def test_overlong_and_verified(self):
        k = self.kinds("H001")
        self.assertIn(("overlong", 10), k)
        k2 = [x for x, _ in self.kinds("H002")]
        self.assertIn("verified_has_mark", k2)
        self.assertIn("verified_tier3_only", k2)

    def test_reports_written(self):
        self.issues()
        self.assertTrue(os.path.exists(os.path.join(self.root, "tools", "data", "LINT_REPORT.md")))
        self.assertTrue(os.path.exists(os.path.join(self.root, "tools", "data", "lint_report.psv")))


class TestFix(Base):
    def test_split_clean_only(self):
        lint_fix.main(["--root", self.root, "--batches", "R1", "--apply"])
        with open(os.path.join(self.root, "cards", "batchR1", "H001.md")) as fh:
            lines = fh.read().split("\n")
        fact = [l for l in lines if l.startswith("FACT | split-me")]
        self.assertEqual(fact, ["FACT | split-me | %s | [1]" % LONG_A,
                                "FACT | split-me (cont.) | %s | [1]" % LONG_B])
        self.assertTrue(any(l.startswith("WARN | no-split") and len(l) > 300 for l in lines))
        with open(os.path.join(self.root, "tools", "data", "lint_fixes.psv")) as fh:
            self.assertEqual(len(fh.read().strip().split("\n")), 2)
        self.assertFalse(any(r[3] == "overlong" and r[0] == "H001" and r[5].startswith("FACT")
                             for r in self.issues()))


class TestCoverage(Base):
    def test_counts(self):
        master, cards, no_card, no_row, by_pri, statuses, _ = coverage_check.coverage(self.root)
        self.assertEqual(no_card, ["H004"])
        self.assertEqual(no_row, ["H002"])
        self.assertEqual(by_pri["P1"]["cards"], 1)
        self.assertEqual(by_pri["P1"]["Provisional"], 1)
        self.assertEqual(statuses["Verified"], 1)


if __name__ == "__main__":
    unittest.main()
