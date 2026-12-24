"""Post-merge check of medicine round 21 (POSTCHECK_21.md, 2026-12-24): tests for the two fixes it applied
(P1 EC lead negation, P2 strength numbers) and its age-edge sweep. Run from tools/: python3 -m pytest -q"""
import math
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(TOOLS, "data")
sys.path.insert(0, TOOLS)
from homestead_tools import calc_safety as cs  # noqa: E402
from homestead_tools import server as srv  # noqa: E402

pytestmark = pytest.mark.skipif(not os.path.exists(os.path.join(DATA, "drug_doses.before_21merge.json")),
                                reason="round 21 not merged yet")
P = dict(indication="paracetamol_oral_child", weight_unit="kg")


@pytest.fixture(autouse=True)
def _real_table(monkeypatch):
    monkeypatch.setenv("HOMESTEAD_TOOLDATA", DATA)


def _ec(ind):
    return cs.drug_dose("levonorgestrel", 25, 60, indication=ind, weight_unit="kg")


# ------------------------------------------------------------------ P1: a negated lead word gives CHECK, not LEAD
@pytest.mark.parametrize("ind", ["emergency contraception, no rifampin", "emergency contraception, no enzyme inducers",
                                 "emergency contraception, no inducers", "emergency contraception, not on efavirenz",
                                 "emergency contraception, not taking rifampin"])
def test_negated_inducer_gives_check_not_lead(ind):
    r = _ec(ind)
    assert r.get("id") == "levonorgestrel_emergency_contraception", r.get("error")
    assert "lead_dose" not in r and r["warnings"][0].startswith("CHECK:"), ind
    assert r["fixed_dose"].startswith("One 1.5 mg tablet")        # main dose still shown, nothing removed
    assert any(o.get("fixed_dose", "").startswith("3 mg") for o in r["other_doses"])


@pytest.mark.parametrize("ind", ["after rape, on efavirenz", "on rifampin", "taking enzyme inducers",
                                 "emergency contraception, on rifampin, no vomiting"])
def test_named_inducer_still_leads(ind):
    r = _ec(ind)
    assert list(r)[0] == "lead_dose" and r["lead_dose"]["fixed_dose"].startswith("3 mg"), ind
    assert r["warnings"][0].startswith("LEAD DOSE:")


def test_threw_up_routes_and_carries_the_redose_text_without_a_lead():
    r = _ec("emergency contraception, threw up")
    assert r["id"] == "levonorgestrel_emergency_contraception" and "lead_dose" not in r
    assert "another tablet should be taken immediately" in str(r)


# ------------------------------------------------------------------ P2: strength must be a finite number above 0
@pytest.mark.parametrize("k", ["strength_mg", "strength_per_ml"])
@pytest.mark.parametrize("v", [-5, 0, 0.0, "abc", "", "true", float("nan"), float("inf"), [250], {}])
def test_bad_strength_refused_direct_and_call_tool(k, v):
    r = cs.drug_dose("paracetamol", 5, 18, **P, **{k: v})
    assert "IS NOT A USABLE NUMBER - NO DOSE GIVEN" in r["error"] and "dose" not in r, (k, v)
    if not (isinstance(v, float) and not math.isfinite(v)):        # NaN/inf are not JSON
        t = srv.call_tool("drug_dose", dict(medicine="paracetamol", age_years=5, weight=18, **P, **{k: v}))
        assert "IS NOT A USABLE NUMBER" in t["error"], (k, v)


@pytest.mark.parametrize("k,v,ref", [("strength_mg", "250", 250), ("strength_mg", 500.0, 500),
                                     ("strength_per_ml", "24", 24), ("strength_per_ml", 24.0, 24)])
def test_good_strength_same_as_number(k, v, ref):
    a = cs.drug_dose("paracetamol", 5, 18, **P, **{k: v})
    b = cs.drug_dose("paracetamol", 5, 18, **P, **{k: ref})
    assert "error" not in a and a == b
    assert all(x > 0 for x in (a["dose"].get("give_tablets") or a["dose"].get("give_ml")))


def test_bool_strength_still_refused_as_not_a_number():
    r = cs.drug_dose("paracetamol", 5, 18, **P, strength_mg=True)
    assert "STRENGTH_MG IS NOT A NUMBER" in r["error"]


# ------------------------------------------------------------------ age edges: no gap, no overlap
def _u6(r):
    return [o["label"] for o in (r.get("other_doses") or r.get("doses") or []) if o.get("applies") and "under 6 months" in o["label"].lower()]


@pytest.mark.parametrize("d", [-1e-4, -2e-5, -1e-6, -1e-8, 0.0, 1e-8, 1e-6, 1e-4])
def test_edges_at_3_and_6_months(d):
    a = 0.5 + d
    z = cs.drug_dose("zinc", a, 7, indication="diarrhoea", weight_unit="kg")
    if a < 0.5 - 1e-9:
        assert z.get("main_dose_withheld") and len(_u6(z)) == 2, a
    else:
        assert not z.get("main_dose_withheld") and not _u6(z), a
    want = "under6m" if a < 0.5 - 1e-9 else "6to11m"
    for ind, stem in (("measles", "vitamin_a_measles_"),
                      ("routine vitamin A supplementation (prevention)", "vitamin_a_routine_")):
        assert cs.drug_dose("vitamin A", a, 7, indication=ind, weight_unit="kg").get("id") == stem + want, (ind, a)
    a = 0.25 + d
    want = "vitamin_d_rickets_under3m" if a < 0.25 - 1e-9 else "vitamin_d_rickets_3to11m"
    assert cs.drug_dose("vitamin D", a, 5.5, indication="rickets", weight_unit="kg").get("id") == want, a


def test_exclusive_refusal_points_to_the_sibling():
    r = cs.drug_dose("vitamin D", 0.25, 5.5, indication="vitamin_d_rickets_under3m", weight_unit="kg")
    assert r["error"].startswith("Only covers age under 0.25 years (person is 0.25).")
    assert r["use_instead"][0]["id"] == "vitamin_d_rickets_3to11m"
