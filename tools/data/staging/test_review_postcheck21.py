"""Review of post-check 21 (REVIEW_POSTCHECK_21.md, 2026-12-24): a lead word anywhere after no/without/non in the
same clause gives CHECK, not LEAD; real inducer use still leads or at least gets CHECK; strength edge values.
Run from tools/: python3 -m pytest -q"""
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(TOOLS, "data")
sys.path.insert(0, TOOLS)
from homestead_tools import calc_safety as cs  # noqa: E402

pytestmark = pytest.mark.skipif(not os.path.exists(os.path.join(DATA, "drug_doses.before_21merge.json")),
                                reason="round 21 not merged yet")
P = dict(indication="paracetamol_oral_child", weight_unit="kg")
EC = "emergency contraception, "


@pytest.fixture(autouse=True)
def _real_table(monkeypatch):
    monkeypatch.setenv("HOMESTEAD_TOOLDATA", DATA)


def _ec(ind):
    return cs.drug_dose("levonorgestrel", 25, 60, indication=ind, weight_unit="kg")


# These all route, and gave LEAD DOSE 3 mg after post-check 21 (lead word 3+ words after 'no').
@pytest.mark.parametrize("tail", ["no medicines such as rifampin", "no drugs such as rifampin",
                                  "no medication or rifampin", "no medicines or rifampin",
                                  "no medication such as rifampin or efavirenz", "rape no drugs such as rifampin",
                                  "no rifampin", "no enzyme inducers", "rifampin, no", "no, on rifampin",
                                  "on nevirapine and no rifampin"])
def test_real_negation_never_leads(tail):
    r = _ec(EC + tail)
    assert r.get("id") == "levonorgestrel_emergency_contraception", r.get("error")
    assert "lead_dose" not in r and r["warnings"][0].startswith("CHECK:"), tail
    assert any(o.get("fixed_dose", "").startswith("3 mg") for o in r["other_doses"])


@pytest.mark.parametrize("tail", ["on rifampin", "no vomiting, on carbamazepine", "no vomiting, rifampin",
                                  "on rifampin, no vomiting"])
def test_inducer_in_its_own_clause_still_leads(tail):
    r = _ec(EC + tail)
    assert list(r)[0] == "lead_dose" and r["lead_dose"]["fixed_dose"].startswith("3 mg"), tail


def test_inducer_after_an_unrelated_no_in_the_same_clause_gets_at_least_check():
    r = _ec(EC + "no vomiting on phenytoin")
    assert "lead_dose" in r or r["warnings"][0].startswith("CHECK:")


@pytest.mark.parametrize("k", ["strength_mg", "strength_per_ml"])
@pytest.mark.parametrize("v", [-0.0, "-0", "250 mg", "2,5", "0x10"])
def test_more_bad_strengths_refused(k, v):
    r = cs.drug_dose("paracetamol", 5, 18, **P, **{k: v})
    assert "IS NOT A USABLE NUMBER" in r.get("error", ""), (k, v)


@pytest.mark.parametrize("k", ["strength_mg", "strength_per_ml"])
def test_padded_text_strength_same_as_number(k):
    a = cs.drug_dose("paracetamol", 5, 18, **P, **{k: " 250 "})
    b = cs.drug_dose("paracetamol", 5, 18, **P, **{k: 250})
    assert a == b
