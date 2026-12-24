# round 19 merge (2026-12-24): drug_dose calls on the live module name weight_unit='kg' (round19_migrate_tests.py)
"""Round 18 weight-for-age plausibility guard (merged 2026-12-24): calc_safety.weight_check / drug_dose,
growth_limits.json, the confirm clause and server.drug_dose(weight_confirmed=..., weight_unit='kg').
Draft tests (against the staging copy) stay in data/staging/test_round18_guard.py; this file tests the live
module with the lead's merge rulings (MED_MERGE_18.md). Uses the REAL dose table.
Run: cd tools && python3 -m pytest -q homestead_tools/test_weight_guard.py"""
import importlib.util
import json
import math
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
DATA = os.path.join(TOOLS, "data")
sys.path.insert(0, TOOLS)

from homestead_tools import calc_safety as cs  # noqa: E402

_sp = importlib.util.spec_from_file_location("cs_before18", os.path.join(HERE, "calc_safety.before_18merge.py"))
before = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(before)

HR, OK = "HR fixed-dose combination", "TB prevention, active TB ruled out"
G = json.load(open(os.path.join(DATA, "growth_limits.json"), encoding="utf-8"))


@pytest.fixture(autouse=True)
def _real_data(monkeypatch):
    # other test files point HOMESTEAD_TOOLDATA at fixtures; these tests use the real table
    monkeypatch.setenv("HOMESTEAD_TOOLDATA", DATA)


def dose(a, w, ind=OK, med=HR, **kw):
    return cs.drug_dose(med, a, w, indication=ind, **kw, weight_unit='kg')


def gated(r):
    return ("weight_check" in r and "error" in r and r["error"].startswith("CHECK THE WEIGHT")
            and "dose" not in r and "doses" not in r and "fixed_dose" not in r)


def has_dose(r):
    return "dose" in r or "doses" in r or "fixed_dose" in r


# ---------------------------------------------------------------- data file shape (draft "new tests" list)
def test_growth_file_complete_and_monotonic():
    w = G["who_0_5"]
    for sex in ("boys", "girls"):
        assert sorted(int(k) for k in w[sex]) == list(range(61))
        lo = [w[sex][str(m)][0] for m in range(61)]
        hi = [w[sex][str(m)][1] for m in range(61)]
        assert lo == sorted(lo) and hi == sorted(hi), sex
        assert all(a < b for a, b in zip(lo, hi))
    n = G["nhanes_5_plus"]
    for sex in ("male", "female"):
        assert sorted(int(k) for k in n[sex]) == list(range(5, 20))
    for part in ("adult_male", "adult_female"):
        assert set(n[part]) == {"20-29", "30-39", "40-49", "50-59", "60-69", "70-79", "80+"}
    assert G["units"]["pound_kg"] == 0.45359237
    assert w["boys"]["0"] == [2.1, 5.0] and w["girls"]["60"] == [12.1, 29.5]
    assert "NOT re-opened" in w["verification"]["girls"]   # girls values rest on the drafter's single read


# ---------------------------------------------------------------- unit mistakes (carried from the draft)
@pytest.mark.parametrize("age,real_kg", [(0.02, 3.3), (0.25, 6.0), (0.5, 7.5), (1, 9.6), (2, 12.2), (3, 14.0), (4.5, 17.0)])
def test_under5_grams_and_pounds(age, real_kg):
    assert gated(dose(age, real_kg * 1000))
    rp = dose(age, round(real_kg / 0.45359237, 1))
    assert gated(rp), (age, rp)


# Follow-up ruling (ruling 6 reverted, MED_MERGE_18.md): with CEILING_SMOOTHING OFF the ceiling for 5-17 y is the
# age's own-year 95th, so these pound entries at real weights (the ranges ruling 6 let through) are caught again.
# Each pair is (age, real kg); entry = real kg / 0.45359237 rounded to 0.1. Under "next_year" they were all missed.
POUNDS_CAUGHT_AGAIN = [(5.5, 15.5), (6, 17.0), (7, 20.0), (8, 25.0), (9, 28.0), (10, 32.0), (11, 33.5), (12, 40.0),
                       (13, 44.0), (14, 50.0), (16, 50.0)]


@pytest.mark.parametrize("age,real_kg", POUNDS_CAUGHT_AGAIN)
def test_pounds_caught_again_after_revert(age, real_kg):
    lb = round(real_kg / 0.45359237, 1)
    assert cs.CEILING_SMOOTHING is None
    assert gated(dose(age, real_kg * 1000))
    r = dose(age, lb)
    assert gated(r) and r["weight_check"]["confirmable"] is True, (age, lb)
    assert gated(before_draft_guard(age, lb))                       # same as the vetted draft
    assert has_dose(dose(age, lb, OK + ", weight confirmed"))      # a real heavy child can still be confirmed


@pytest.mark.parametrize("age,real_kg", POUNDS_CAUGHT_AGAIN)
def test_pounds_missed_with_next_year_toggle(monkeypatch, age, real_kg):
    # the old ruling 6 behaviour is kept behind the toggle: these were the known misses
    monkeypatch.setattr(cs, "CEILING_SMOOTHING", "next_year")
    assert not gated(dose(age, round(real_kg / 0.45359237, 1)))


def test_eight_year_old_pounds_caught_again():
    r = dose(8, 55.1)                       # 25 kg entered in pounds
    # round 19 merge (vetter B O2): the kg reply asks for the same number with weight_unit 'lb' instead of
    # giving the converted number; the arithmetic stays in weight_check
    assert gated(r) and "55.1 x 0.45359237 = 24.99 kg (if pounds" in r["weight_check"]["hint_arithmetic"]
    assert "call again with the same number and weight_unit 'lb' or 'g'" in r["error"] and "24.99" not in r["error"]


def before_draft_guard(age, w):
    spec = importlib.util.spec_from_file_location("r18draft", os.path.join(DATA, "staging", "round18_calc_safety.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.drug_dose(HR, age, w, indication=OK)


@pytest.mark.parametrize("age,real_kg", [(6, 20.0), (15, 55.0), (17, 60.0), (5.5, 18.0)])
def test_child_grams_and_pounds(age, real_kg):
    assert gated(dose(age, real_kg * 1000))
    rp = dose(age, round(real_kg / 0.45359237, 1))
    assert gated(rp), age
    assert rp["weight_check"]["confirmable"] is True


def test_vetter_b_r17_example_grams_infant():
    r = dose(0.5, 3800)
    assert gated(r) and r["weight_check"]["confirmable"] is False
    assert "3800 / 1000 = 3.8 kg (if grams)" in r["weight_check"]["hint_arithmetic"]   # round 19 merge, B O2
    assert "weight_unit 'lb' or 'g'" in r["error"]
    assert gated(dose(0.5, 3800, OK + ", weight confirmed"))


def test_known_miss_teen_pounds_documented():
    # 14 y, real 42 kg entered as 92.6 lb: under the own-year 95th (99.8 kg) - NOT caught (weak spot, as in the draft)
    assert not gated(dose(14, 92.6))


# ---------------------------------------------------------------- ruling 1: adults above the 95th are gated (A-F1)
def test_adult_high_gated_and_confirmable():
    r = cs.drug_dose("Gentamicin", 30, 700, indication="gentamicin_severe_adult", weight_unit='kg')
    assert gated(r) and r["weight_check"]["confirmable"] is True and r["confirm_phrase"] == "weight confirmed"
    r = dose(30, 154.3)                     # 70 kg entered in pounds
    assert gated(r) and r["weight_check"]["confirmable"] is True
    r = dose(30, 154.3, OK + ", weight confirmed")
    assert has_dose(r) and "weight_confirmed_note" in r
    assert r["dose"] == before.drug_dose(HR, 30, 154.3, indication=OK)["dose"]
    assert cs.weight_check(30, 139.9) is None and not gated(dose(30, 139.9))
    assert cs.weight_check(30, 140)["gate"] is True


def test_adult_warning_only_toggle_default_off(monkeypatch):
    assert cs.ADULT_HIGH_WARN_ONLY is False
    monkeypatch.setattr(cs, "ADULT_HIGH_WARN_ONLY", True)
    r = dose(30, 154.3)
    assert has_dose(r) and "CHECK UNITS" in r["weight_units_warning"] and r["weight_check"]["gate"] is False
    assert cs.weight_check(12, 100)["gate"] is True          # toggle is adults only


# ---------------------------------------------------------------- ruling 2: >= 10 x ceiling not confirmable (B-B1)
@pytest.mark.parametrize("med,a,w,ind,route", [
    ("ceftriaxone", 0.08, 1500, "severe bacterial infection; weight confirmed", None),
    ("paracetamol", 0.08, 1500, "Pain and fever; weight confirmed", "oral"),
    ("ceftriaxone", 10, 1500, "severe bacterial infection; weight confirmed", None),
    ("ceftriaxone", 3, 494, "severe bacterial infection; weight confirmed", None),
    ("Gentamicin", 30, 1500, "gentamicin_severe_adult, weight confirmed", None),
    ("Gentamicin", 18, 1999.9, "gentamicin_severe_adult, weight confirmed", None),   # B-L3
])
def test_ten_x_ceiling_not_confirmable(med, a, w, ind, route):
    r = cs.drug_dose(med, a, w, indication=ind, route=route, weight_unit='kg')
    assert gated(r), r
    assert r["weight_check"]["confirmable"] is False and "confirm_phrase" not in r
    assert "does not apply to this weight" in r["error"]


def test_ten_x_edges():
    hi = max(G["who_0_5"]["boys"]["1"][1], G["who_0_5"]["girls"]["1"][1])
    assert cs.weight_check(0.08, 10 * hi)["confirmable"] is False
    assert cs.weight_check(0.08, 10 * hi - 0.1)["confirmable"] is True
    p95 = max(G["nhanes_5_plus"]["adult_male"]["30-39"][1], G["nhanes_5_plus"]["adult_female"]["30-39"][1])
    assert cs.weight_check(30, 10 * p95)["confirmable"] is False
    assert cs.weight_check(30, 10 * p95 - 1)["confirmable"] is True
    assert cs.weight_check(30, 2000)["confirmable"] is False


# ---------------------------------------------------------------- ruling 3: confirm clause allow-list
def test_confirm_path():
    r = dose(0.5, 12.0)
    assert gated(r) and r["confirm_phrase"] == "weight confirmed"
    want = before.drug_dose(HR, 0.5, 12.0, indication=OK)["dose"]
    for ind in (OK + ", weight confirmed", OK + "; Weight Confirmed", "weight confirmed, " + OK,
                OK + ", weight  confirmed", OK + ", weight confirmed yes", OK + ", weight confirmed: yes",
                OK + ", weight confirmed - yes", OK + ", weight confirmed.", OK + "\nweight confirmed"):
        r2 = dose(0.5, 12.0, ind)
        assert has_dose(r2) and "weight_confirmed_note" in r2, ind
        assert r2["dose"] == want


ADVERSARIAL = [
    # vetter B B3 (doubt words in the same clause)
    ", unsure but weight confirmed", ", maybe weight confirmed", ", if weight confirmed",
    # vetter B B4 (other ways of saying no / asking)
    "; was the weight confirmed", "; ask whether weight confirmed", "; weight confirmed by nobody",
    "; weight confirmed = false", "; weight confirmed: none", "; weight confirmed: nope", "; weight confirmed: n",
    "; weight confirmed - wrong", "; weight confirmed incorrectly", "; Mum says weight confirmed is wrong",
    '; note: "weight confirmed"',
    # vetter B correctly-refused list and the draft's negation list
    ", weight confirmed? no", ", weight confirmed: no", ", weight confirmed (no)", ", weight confirmed - no",
    ", weight confirmed unsure", ", no, weight confirmed", ", weight confirmed maybe", ", weight confirmed unknown",
    ", weight confirmed?", ", weight isn't confirmed", ", weight not confirmed", ", unconfirmed weight",
    ", not, weight confirmed", "; 'weight confirmed' was not said", ", weight confirmed\u2014no",
    ", weight confirmd", ", weigth confirmed", ", weight-confirmed", ", weight was confirmed",
    # vetter A F2 (doubt / exclusion beside the phrase)
    ", weight confirmed (active TB not ruled out)", "; treatment weight confirmed",
    # exact clause plus a doubting clause about the weight (negation guard on the remaining text)
    ", weight confirmed, weight unsure", ", weight not confirmed, weight confirmed",
    ", weight confirmed, weight confirmed?",
]


@pytest.mark.parametrize("tail", ADVERSARIAL)
def test_adversarial_confirm_strings_refused(tail):
    r = dose(0.5, 17.6, OK + tail)       # 6-month-old, 8 kg entered in pounds
    assert gated(r), (tail, r)


@pytest.mark.parametrize("tail", ADVERSARIAL)
def test_adversarial_strings_never_give_a_dose_at_normal_weight_unless_live_did(tail):
    # at a plausible weight the guard is silent; the indication text decides, and it must never be looser than
    # the pre-merge module given the same text without the weight phrase handling (B3: live refused)
    r = dose(30, 70, OK + tail)
    rb = before.drug_dose(HR, 30, 70, indication=OK + tail)
    if not has_dose(rb):
        assert not has_dose(r), (tail, r)


def test_b3_doubt_at_normal_weight_refused():
    for t in (", unsure but weight confirmed", ", maybe weight confirmed", ", if weight confirmed"):
        assert not has_dose(dose(30, 70, OK + t)), t


def test_a_f2_examples():
    r = dose(10, 30, OK + ", weight confirmed (active TB not ruled out)")
    assert not has_dose(r), r
    r = dose(10, 30, "TB prevention; treatment weight confirmed")
    rt = dose(10, 30, "TB prevention, treatment")
    assert not has_dose(r) and not has_dose(rt)
    assert r.get("error", "")[:30] == rt.get("error", "")[:30]


def test_unmatched_phrase_message():
    r = dose(0.5, 12.0, OK + ", weight confirmed? no")
    assert "does not count" in r["error"]


def test_weight_confirm_does_not_confirm_condition():
    r = cs.drug_dose(HR, 0.5, 7.0, indication="TB prevention, weight confirmed", weight_unit='kg')
    rl = before.drug_dose(HR, 0.5, 7.0, indication="TB prevention")
    assert r == rl
    r = cs.drug_dose(HR, 0.5, 7.0, indication="TB prevention", weight_confirmed=True, weight_unit='kg')
    assert r == rl


def test_split_keeps_other_text():
    assert cs._split_weight_confirm("a, weight confirmed, b") == ("a, b", True)
    assert cs._split_weight_confirm("weight confirmed") == (None, True)
    assert cs._split_weight_confirm("a, maybe weight confirmed") == ("a, maybe weight confirmed", False)
    assert cs._split_weight_confirm("a") == ("a", None)
    assert cs._split_weight_confirm(None) == (None, None)


# ---------------------------------------------------------------- ruling 4: NaN / inf (A-F3, B-B2)
@pytest.mark.parametrize("a,w", [(float("nan"), 10), (3, float("nan")), (3, float("inf")), (float("inf"), 10),
                                 ("nan", 70), (0.5, "nan"), (0.5, "inf"), ("-inf", 10), (3, float("-inf"))])
def test_non_finite_rejected(a, w):
    r = cs.drug_dose("paracetamol", a, w, weight_unit='kg')
    assert r == {"error": "age_years and weight_kg must be numbers."}
    r = cs.drug_dose(HR, a, w, indication=OK, weight_unit='kg')
    assert r == {"error": "age_years and weight_kg must be numbers."}


# ---------------------------------------------------------------- ruling 5: > 5 y under the 5th -> warning only (B-M1)
def test_low_over5_warning_only():
    r = cs.drug_dose("ceftriaxone", 30, 14.0, indication="severe bacterial infection", weight_unit='kg')
    assert has_dose(r) or "choose" in r or "confirm" in r
    assert "weight_units_warning" in r and r["weight_check"]["gate"] is False and r["weight_check"]["problem"] == "low"
    assert "decimal point" in r["weight_units_warning"]
    w = cs.weight_check(8, 4.83)          # between 95th/10 and the 5th: warning, not gate
    assert w["gate"] is False and w["problem"] == "low"
    assert cs.weight_check(8, 4.82)["gate"] is True and cs.weight_check(8, 4.82)["confirmable"] is False
    p5 = min(G["nhanes_5_plus"]["male"]["8"][0], G["nhanes_5_plus"]["female"]["8"][0])
    assert cs.weight_check(8, p5) is None
    assert cs.weight_check(5.0, 12.0)["gate"] is True      # at 5.0 the WHO band (gate) still applies


# ---------------------------------------------------------------- ceiling smoothing toggle (ruling 6 reverted)
def test_ceiling_off_is_own_year_95th_weak_spots():
    # default OFF: own-year 95th (as in the vetted draft). Known weak spots, safe direction (extra confirm requests):
    assert cs.CEILING_SMOOTHING is None
    assert cs.weight_check(5.0, 29.5) is None                                   # WHO 60 mo 3 SD
    w = cs.weight_check(5.01, 29.0)                                             # 5.0 y step: 28.5 kg own-year 95th
    assert w["gate"] is True and w["confirmable"] is True and "(28.5 kg)" in w["rule"]
    w = cs.weight_check(16.5, 110)                                              # 16 y dip: 102.0 < 114.5 (15 y)
    assert w["gate"] is True and w["confirmable"] is True and "(102 kg)" in w["rule"]
    for k in range(5, 18):
        own = max(G["nhanes_5_plus"]["male"][str(k)][1], G["nhanes_5_plus"]["female"][str(k)][1])
        assert cs.weight_check(k + 0.5, own) is None and cs.weight_check(k + 0.5, own + 0.01)["problem"] == "high"
        assert cs.weight_check(k + 0.5, 10 * own)["confirmable"] is False          # 10 x rule on own-year ceiling
        assert cs.weight_check(k + 0.5, 10 * own - 0.1)["confirmable"] is True


def test_ceiling_next_year_mode(monkeypatch):
    monkeypatch.setattr(cs, "CEILING_SMOOTHING", "next_year")
    assert cs.weight_check(5.0, 29.5) is None and cs.weight_check(5.01, 29.0) is None    # B-L1 step gone
    assert cs.weight_check(16.5, 110) is None                                          # B-L2 dip gone
    p95_17 = max(G["nhanes_5_plus"]["male"]["17"][1], G["nhanes_5_plus"]["female"]["17"][1])
    p95_18 = max(G["nhanes_5_plus"]["male"]["18"][1], G["nhanes_5_plus"]["female"]["18"][1])
    c = max(p95_17, p95_18)
    assert cs.weight_check(17.5, c) is None and cs.weight_check(17.5, c + 0.1)["gate"] is True
    assert cs.weight_check(18, 120.5) is None and cs.weight_check(18, 120.6)["gate"] is True   # adult row from 18
    c9 = max(G["nhanes_5_plus"]["male"]["9"][1], G["nhanes_5_plus"]["female"]["9"][1])
    assert cs.weight_check(8, c9) is None and cs.weight_check(8, c9 + 0.01)["problem"] == "high"
    assert "higher of this year and next year" in cs.weight_check(8, c9 + 0.01)["rule"]


def test_ceiling_running_max_mode(monkeypatch):
    monkeypatch.setattr(cs, "CEILING_SMOOTHING", "running_max")
    n = G["nhanes_5_plus"]
    who60 = max(G["who_0_5"]["boys"]["60"][1], G["who_0_5"]["girls"]["60"][1])
    assert cs.weight_check(5.01, 29.0) is None and cs.weight_check(5.01, who60) is None       # step gone
    assert cs.weight_check(5.01, who60 + 0.01)["problem"] == "high"
    c15 = max(n["male"]["15"][1], n["female"]["15"][1])
    assert cs.weight_check(16.5, 110) is None and cs.weight_check(16.5, c15) is None           # dip gone
    assert cs.weight_check(16.5, c15 + 0.01)["problem"] == "high"
    for k in range(5, 18):
        run = max([who60] + [max(n["male"][str(y)][1], n["female"][str(y)][1]) for y in range(5, k + 1)])
        assert cs.weight_check(k + 0.5, run) is None and cs.weight_check(k + 0.5, run + 0.01)["gate"] is True
    assert gated(dose(8, 55.1))             # running max keeps the 8 y pounds catch (48.2 kg ceiling)
    assert "highest of all years" in cs.weight_check(8, 60)["rule"]
    assert cs.weight_check(18, 120.6)["gate"] is True                                        # adults unchanged


def test_ceiling_bad_mode(monkeypatch):
    monkeypatch.setattr(cs, "CEILING_SMOOTHING", "bogus")
    with pytest.raises(ValueError):
        cs.weight_check(8, 30)


# ---------------------------------------------------------------- ruling 7: baby caution (wording only)
def test_baby_confirmed_caution():
    r = dose(0.5, 12.0, OK + ", weight confirmed")
    assert "weight_confirmed_caution" in r and not any(ch.isdigit() for ch in r["weight_confirmed_caution"].replace("1 year", ""))
    r = dose(2, 25.0, OK + ", weight confirmed")
    assert "weight_confirmed_note" in r and "weight_confirmed_caution" not in r


# ---------------------------------------------------------------- plausible weights unchanged
@pytest.mark.parametrize("a,w", [(0.02, 3.3), (0.5, 7.5), (2, 12), (4, 16), (7, 23), (12, 40), (16, 60), (30, 70), (70, 80)])
def test_plausible_weights_identical_to_before(a, w):
    for med, ind in [(HR, OK), ("Paracetamol", None), ("Ibuprofen", None)]:
        assert cs.drug_dose(med, a, w, indication=ind, weight_unit='kg') == before.drug_dose(med, a, w, indication=ind)


def test_bad_inputs_unchanged():
    assert cs.drug_dose(HR, "x", 3800, weight_unit='kg') == before.drug_dose(HR, "x", 3800)
    assert cs.drug_dose("Nonexistentium", 0.5, 3800, weight_unit='kg') == before.drug_dose("Nonexistentium", 0.5, 3800)
    assert cs.drug_dose(HR, 0.5, 0, weight_unit='kg') == before.drug_dose(HR, 0.5, 0)


# ---------------------------------------------------------------- server and CLI
def test_server_weight_confirmed_argument(monkeypatch):
    from homestead_tools import server
    monkeypatch.setattr(server, "_table", lambda: cs.load_table())
    r = server.drug_dose(HR, 0.5, 12.0, indication=OK, weight_unit='kg')
    assert gated(r) and "dose_rule" in r
    r = server.drug_dose(HR, 0.5, 12.0, indication=OK, weight_confirmed=True, weight_unit='kg')
    assert has_dose(r) and "weight_confirmed_note" in r and r.get("status")
    r = server.call_tool("drug_dose", {"medicine": HR, "age_years": 0.5, "weight_kg": 12.0, "weight_unit": "kg", "indication": OK,
                                       "weight_confirmed": True})
    assert has_dose(r)
    r = server.drug_dose(HR, 0.5, 12.0, indication=OK + ", weight not confirmed", weight_confirmed=True, weight_unit='kg')
    assert gated(r)                       # the same clause rules apply to the argument
    r = server.drug_dose(HR, 0.5, 3800, indication=OK, weight_confirmed=True, weight_unit='kg')
    assert gated(r) and r["weight_check"]["confirmable"] is False
    props = server.TOOL_BY_NAME["drug_dose"]["inputSchema"]["properties"]
    assert props["weight_confirmed"]["type"] == "boolean"


def test_cli_gram_weight():
    env = dict(os.environ, HOMESTEAD_TOOLDATA=DATA, PYTHONIOENCODING="utf-8")
    p = subprocess.run([sys.executable, os.path.join(HERE, "calc_safety.py"), "--unit", "kg", HR, "0.5", "3800", OK],
                       capture_output=True, text=True, env=env)
    assert p.returncode == 0, p.stderr
    r = json.loads(p.stdout)
    assert gated(r) and r["weight_check"]["confirmable"] is False


def test_known_miss_small_four_year_old_pounds_documented():
    # 4 y, real 11 kg entered as 24.3 lb: under the WHO 3 SD ceiling - NOT caught (weak spot, as in the draft)
    assert not gated(dose(4, 24.3))
