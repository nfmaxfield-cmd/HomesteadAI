"""Round 18 staging tests: weight-for-age plausibility guard (round18_calc_safety.py + round18_growth_limits.json).
Run: cd tools && python3 -m pytest -q data/staging/test_round18_guard.py"""
import importlib.util
import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, TOOLS)
os.environ.setdefault("HOMESTEAD_TOOLDATA", os.path.join(TOOLS, "data"))

spec = importlib.util.spec_from_file_location("r18cs", os.path.join(HERE, "round18_calc_safety.py"))
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)
# round 18 merge: "live" here means the module as it was before the merge (archived copy), so these
# draft tests keep testing the draft against the pre-guard behaviour
_sp = importlib.util.spec_from_file_location("cs_before18", os.path.join(TOOLS, "homestead_tools", "calc_safety.before_18merge.py"))
live = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(live)

HR, OK = "HR fixed-dose combination", "TB prevention, active TB ruled out"
G = json.load(open(os.path.join(HERE, "round18_growth_limits.json")))


@pytest.fixture(autouse=True)
def _live_data(monkeypatch):
    # other test files point HOMESTEAD_TOOLDATA at fixtures; these tests use the real table
    monkeypatch.setenv("HOMESTEAD_TOOLDATA", os.path.join(TOOLS, "data"))


def dose(a, w, ind=OK, med=HR, **kw):
    return cs.drug_dose(med, a, w, indication=ind, **kw)


def gated(r):
    return "weight_check" in r and "error" in r and r["error"].startswith("CHECK THE WEIGHT") and "dose" not in r and "doses" not in r


def has_dose(r):
    return "dose" in r or "doses" in r


# ---------------------------------------------------------------- the vetter B example and unit mistakes
def test_vetter_b_example_grams_infant():
    r = dose(0.5, 3800)
    assert gated(r)
    assert r["weight_check"]["hints_kg"]["if_entered_in_grams_kg"] == 3.8
    assert r["weight_check"]["hint_inside_sourced_range"]["if_entered_in_grams_kg"] is False  # 3.8 < 5.1 at 6 months
    assert "3800 / 1000 = 3.8 kg (if grams)" in r["error"]
    assert r["weight_check"]["confirmable"] is False
    assert gated(dose(0.5, 3800, OK + ", weight confirmed"))  # gram-size weights cannot be confirmed


@pytest.mark.parametrize("age,real_kg", [(0.02, 3.3), (0.25, 6.0), (0.5, 7.5), (1, 9.6), (2, 12.2), (3, 14.0), (4.5, 17.0)])
def test_under5_grams_and_pounds(age, real_kg):
    rg = dose(age, real_kg * 1000)
    assert gated(rg)
    lb = round(real_kg / 0.45359237, 1)
    rp = dose(age, lb)
    assert gated(rp), (age, lb)
    assert abs(rp["weight_check"]["hints_kg"]["if_entered_in_pounds_kg"] - real_kg) < 0.1


@pytest.mark.parametrize("age,real_kg", [(6, 20.0), (8, 25.0), (10, 32.0), (12, 40.0), (15, 55.0), (17, 60.0)])
def test_child_grams_and_pounds(age, real_kg):
    assert gated(dose(age, real_kg * 1000))
    rp = dose(age, round(real_kg / 0.45359237, 1))
    assert gated(rp), age
    assert rp["weight_check"]["confirmable"] is True


def test_known_miss_teen_pounds_documented():
    # 14 y, real 42 kg entered as 92.6 lb: under the age-14 95th percentile (99.8 kg) - NOT caught (weak spot, see MED_DRAFT_18)
    assert not gated(dose(14, 92.6))


def test_adult_grams_gated_pounds_warned():
    r = dose(30, 70000)
    assert gated(r) and r["weight_check"]["confirmable"] is False
    r = dose(30, 154)
    assert has_dose(r) and "weight_units_warning" in r and "CHECK UNITS" in r["weight_units_warning"]
    assert r["weight_check"]["gate"] is False
    r = dose(30, 7.0)
    assert gated(r) and r["weight_check"]["problem"] == "low"
    assert r["weight_check"]["hints_kg"]["if_decimal_point_slipped_kg"] == 70.0


# ---------------------------------------------------------------- edges at the sourced limits (plausible weights never gated)
def _who(m):
    b, g = G["who_0_5"]["boys"][str(m)], G["who_0_5"]["girls"][str(m)]
    return min(b[0], g[0]), max(b[1], g[1])


@pytest.mark.parametrize("m", [0, 1, 6, 12, 24, 36, 48, 59, 60])
def test_who_limits_exact_pass_and_just_outside_gated(m):
    lo, hi = _who(m)
    a = m / 12.0
    assert cs.weight_check(a, lo) is None
    assert cs.weight_check(a, hi) is None
    assert cs.weight_check(a, round(lo - 0.01, 2))["problem"] == "low"
    assert cs.weight_check(a, round(hi + 0.01, 2))["problem"] == "high"


def test_between_months_uses_wider_bracket():
    # 6.6 months: floor from month 6 (5.1), ceiling from month 7 (11.4); no interpolated numbers
    a = 6.6 / 12
    assert cs.weight_check(a, 5.1) is None and cs.weight_check(a, 11.4) is None
    assert cs.weight_check(a, 11.41) is not None


def test_age_5_exact_uses_who_and_after_uses_nhanes():
    assert cs.weight_check(5.0, 29.5) is None
    assert cs.weight_check(5.0, 29.6) is not None
    assert cs.weight_check(5.01, 28.5) is None      # NHANES age 5: max 95th 28.5
    assert cs.weight_check(5.01, 28.6)["gate"] is True


def test_nhanes_edges():
    assert cs.weight_check(8, 48.2) is None
    assert cs.weight_check(8, 48.21)["gate"] is True
    assert cs.weight_check(8, 4.82)["problem"] == "low"   # <= 95th/10
    assert cs.weight_check(8, 4.83) is None             # low but not gated (no sourced lower plausibility limit)
    assert cs.weight_check(30, 139.9) is None
    w = cs.weight_check(30, 140)
    assert w["gate"] is False                          # adult: warning only
    assert cs.weight_check(30, 1999.9)["gate"] is False
    assert cs.weight_check(30, 2000)["gate"] is True and cs.weight_check(30, 2000)["confirmable"] is False
    assert cs.weight_check(85, 108)["gate"] is False and cs.weight_check(85, 107.9) is None
    assert cs.weight_check(17.99, 124.6) is None and cs.weight_check(17.99, 124.7)["gate"] is True
    assert cs.weight_check(18, 120.5) is None and cs.weight_check(18, 120.6)["gate"] is False  # adult rule from 18


@pytest.mark.parametrize("a,w", [(0.02, 3.3), (0.5, 7.5), (2, 12), (4, 16), (7, 23), (12, 40), (16, 60), (30, 70), (70, 80)])
def test_plausible_weights_identical_to_live(a, w):
    for med, ind in [(HR, OK), ("Paracetamol", None), ("Ibuprofen", None)]:
        assert cs.drug_dose(med, a, w, indication=ind) == live.drug_dose(med, a, w, indication=ind)


# ---------------------------------------------------------------- confirm path and negation guard
def test_confirm_path():
    r = dose(0.5, 12.0)
    assert gated(r) and r["confirm_phrase"] == "weight confirmed"
    r2 = dose(0.5, 12.0, OK + ", weight confirmed")
    assert has_dose(r2) and "weight_confirmed_note" in r2
    assert r2["dose"] == live.drug_dose(HR, 0.5, 12.0, indication=OK)["dose"]
    assert has_dose(dose(0.5, 12.0, OK + "; Weight Confirmed"))
    assert has_dose(dose(0.5, 12.0, "weight confirmed, " + OK))


@pytest.mark.parametrize("tail", [", weight confirmed? no", ", weight confirmed: no", ", weight confirmed (no)",
                                  ", weight confirmed - no", ", weight confirmed unsure", ", no, weight confirmed",
                                  ", weight confirmed maybe", ", weight confirmed unknown", ", weight confirmed?",
                                  ", weight isn't confirmed", ", weight not confirmed", ", unconfirmed weight"])
def test_negated_confirm(tail):
    r = dose(0.5, 12.0, OK + tail)
    assert gated(r), tail


def test_negated_weight_confirm_note_text():
    r = dose(0.5, 12.0, OK + ", weight confirmed? no")
    assert "negated or doubted" in r["error"]


def test_weight_confirm_does_not_confirm_condition():
    # the condition gate (active TB ruled out) still applies: weight phrase is stripped before matching
    r = cs.drug_dose(HR, 0.5, 7.0, indication="TB prevention, weight confirmed")
    rl = live.drug_dose(HR, 0.5, 7.0, indication="TB prevention")
    assert r == rl


def test_bad_inputs_unchanged():
    assert cs.drug_dose(HR, "x", 3800) == live.drug_dose(HR, "x", 3800)
    assert cs.drug_dose("Nonexistentium", 0.5, 3800) == live.drug_dose("Nonexistentium", 0.5, 3800)
    assert cs.drug_dose(HR, 0.5, 0) == live.drug_dose(HR, 0.5, 0)


def test_growth_file_values_sourced_shape():
    w = G["who_0_5"]
    assert len(w["boys"]) == len(w["girls"]) == 61
    assert w["boys"]["0"] == [2.1, 5.0] and w["girls"]["60"] == [12.1, 29.5]
    assert G["units"]["pound_kg"] == 0.45359237
    assert G["nhanes_5_plus"]["adult_male"]["30-39"] == [65.0, 139.9]
