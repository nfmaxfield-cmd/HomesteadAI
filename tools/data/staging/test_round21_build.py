"""Tests for round21_build (drafter round 21, 2026-12-24; rewritten by the round 21 merger for the lead's rulings).

Run:  cd tools && python3 -m pytest -q data/staging/test_round21_build.py
Guards run on the base table (live, or drug_doses.before_21merge.json after a merge) and on small fakes. Calculator
checks run in a subprocess on a temp copy of the patched table with the STAGED module; the live files are never
written.
"""
import copy
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import round21_build as rb  # noqa: E402

STORED = json.load(open(rb.PATCH_PATH, encoding="utf-8"))
MERGED = os.path.exists(rb.BACKUP)
SID = {s["sid"]: k for k, s in enumerate(STORED["sets"])}


def _sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def _patched():
    errs, tmp = rb.check(rb.BASE, STORED)
    assert errs == [], errs
    return tmp


def _calc(tmp, calls, module=None):
    """calls: (medicine, age, weight, indication, pregnant). module: a .py path (default: the staged module)."""
    module = module or rb.CALC_OUT
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        shutil.copy(os.path.join(TOOLS, "data", "growth_limits.json"), d)
        code = ("import json,sys,importlib.util; sys.path.insert(0, %r)\n"
                "s = importlib.util.spec_from_file_location('m', sys.argv[2]); m = importlib.util.module_from_spec(s)\n"
                "s.loader.exec_module(m); drug_dose = m.drug_dose\n"
                "out=[]\nfor m_,a,w,i,p in json.loads(sys.argv[1]):\n"
                "    out.append(drug_dose(m_, a, w, indication=i, pregnant=p, weight_unit='kg', weight_confirmed=True))\n"
                "print(json.dumps(out, default=str))\n") % TOOLS
        p = subprocess.run([sys.executable, "-I", "-c", code, json.dumps(calls), module],
                           env=dict(os.environ, HOMESTEAD_TOOLDATA=d), capture_output=True, text=True)
        assert p.returncode == 0, p.stderr
        return json.loads(p.stdout)


def _alts(r):
    return {d.get("label"): d.get("applies") for d in (r.get("other_doses") or []) + (r.get("doses") or [])}


# ------------------------------------------------------------------ build and guards
def test_stored_files_equal_build_and_base_shas():
    assert rb.stored_equal_build() == []
    assert STORED["base_sha256"] == _sha(rb.LIVE_PATH) == rb.EXPECTED_BASE_SHA256
    assert STORED["base_calc_sha256"] == _sha(rb.CALC_PATH) == rb.EXPECTED_CALC_SHA256
    assert STORED["base_server_sha256"] == _sha(rb.SERVER_PATH) == rb.EXPECTED_SERVER_SHA256
    p = subprocess.run([sys.executable, os.path.join(HERE, "round21_build.py"), "--validate-only"],
                       capture_output=True, text=True)
    assert p.returncode == 0 and "check: no errors" in p.stdout, p.stdout + p.stderr


def test_every_set_lists_before_after_and_a_quote_found_in_the_files():
    assert [s["sid"] for s in STORED["sets"]] == ["c1", "c2", "d1", "l1"] + ["x%d" % i for i in range(1, 10)]
    assert [d["sid"] for d in STORED["dropped"]] == ["a1", "b1", "b2"]
    for s in STORED["sets"]:
        assert "before" in s and "after" in s and s["before"] != s["after"]
        assert s["quotes"]
        for q in s["quotes"]:
            assert q["quote"] in open(os.path.join(HERE, q["file"]), encoding="utf-8").read(), (s["sid"], q["file"])
    for c in STORED["code"]:
        for q in c["quotes"]:
            assert q["quote"] in open(os.path.join(HERE, q["file"]), encoding="utf-8").read()


def test_only_listed_values_change_and_nothing_is_dropped():
    tmp = _patched()
    ch = rb.changes(rb.BASE, tmp)
    vals = {(i, k) for i, k, kd in ch if kd == "value changed"}
    assert vals == {("benzylpenicillin_wound_prophylaxis_adult", "confirm_condition"),
                    ("benzylpenicillin_wound_prophylaxis_child", "confirm_condition"),
                    ("levonorgestrel_emergency_contraception", "indication"),
                    ("levonorgestrel_emergency_contraception", "alternative_doses"),
                    ("zinc_oral_diarrhoea_child", "alternative_doses"),
                    ("vitamin_a_measles_under6m", "max_age_years"), ("vitamin_a_measles_under6m", "max_age_exclusive"),
                    ("vitamin_a_routine_under6m", "max_age_years"), ("vitamin_a_routine_under6m", "max_age_exclusive"),
                    ("vitamin_d_rickets_under3m", "max_age_years"), ("vitamin_d_rickets_under3m", "max_age_exclusive")}
    top = {(k, kd) for i, k, kd in ch if i is None}
    assert top == {("field_notes", "top keys added: lead_if_any_word, max_age_exclusive"), ("merge_log", "top appended +1")}
    assert all(kd.startswith(("appended", "top")) or kd == "value changed" for _, _, kd in ch)
    B = {e["id"]: e for e in rb.BASE["entries"]}
    T = {e["id"]: e for e in tmp["entries"]}
    za, zb = B["zinc_oral_diarrhoea_child"]["alternative_doses"], T["zinc_oral_diarrhoea_child"]["alternative_doses"]
    assert len(za) == len(zb) and za[1:3] == zb[1:3]
    assert {k for k in set(za[0]) | set(zb[0]) if za[0].get(k) != zb[0].get(k)} == {"max_age_exclusive"}
    assert {k for k in set(za[3]) | set(zb[3]) if za[3].get(k) != zb[3].get(k)} == {"max_age_years", "max_age_exclusive"}
    la, lb = B["levonorgestrel_emergency_contraception"]["alternative_doses"], \
        T["levonorgestrel_emergency_contraception"]["alternative_doses"]
    assert la[1:] == lb[1:] and {k for k in lb[0] if la[0].get(k) != lb[0][k]} == {"lead_if_any_word"}
    assert len(tmp["entries"]) == len(rb.BASE["entries"])
    for i in T:
        assert T[i]["status"] == B[i]["status"]
    # dropped sets: oxytocin PPH min age stays null, with the ruling recorded
    for k in ("oxytocin_pph_prevention", "oxytocin_pph_treatment"):
        assert T[k]["min_age_years"] is None and T[k]["contraindications"] == B[k]["contraindications"]
        assert any("no hard refusal of a life-saving drug on a chosen age alone" in n for n in T[k]["field_notes"])
    assert zb[0]["max_age_years"] == 0.5
    # the old EC indication is kept word for word in a field note
    assert any(rb.LNG_OLD in n for n in T["levonorgestrel_emergency_contraception"]["field_notes"])


def test_guard_refuses_wrong_before_unlisted_change_new_number_and_missing_quote():
    p = copy.deepcopy(STORED)
    p["sets"][SID["x2"]]["before"] = 0.6
    assert any("not the listed before value" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["sets"][SID["x4"]]["after"] = 0.51
    assert any("copied-from" in e or "numbers not" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["sets"][SID["x5"]]["after"] = False
    assert any("may only be true" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["sets"][SID["d1"]]["after"] += " within 72 hours"     # 72 is on the entry: allowed; 99 is not
    assert rb.check(rb.BASE, p)[0] == []
    p["sets"][SID["d1"]]["after"] += " 99"
    assert any("numbers not on the entry" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["sets"][SID["c1"]]["quotes"][0]["quote"] = "a sentence nobody wrote"
    assert any("quote not found" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["appends"][0]["append"]["disagreements"] = ["a new number 77"]
    assert any("numbers not on the entry" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["sets"].append(dict(p["dropped"][1], quotes=p["sets"][0]["quotes"], copied_from=[], why="x", chosen=None))
    assert any("dropped set" in e for e in rb.check(rb.BASE, p)[0])
    tmp = _patched()
    t2 = copy.deepcopy(tmp)
    t2["entries"][0]["route"] = "changed"
    assert any(kd == "value changed" for _, _, kd in rb.changes(tmp, t2))
    t2 = copy.deepcopy(tmp)
    t2["excluded"] = "x"
    assert any(kd == "top value changed" for _, _, kd in rb.changes(tmp, t2))


def test_copied_values_match_their_sources():
    T = {e["id"]: e for e in _patched()["entries"]}
    z = T["zinc_oral_diarrhoea_child"]["alternative_doses"]
    assert z[0]["max_age_years"] == z[3]["max_age_years"] == z[2]["min_age_years"] == T["zinc_oral_diarrhoea_child"]["min_age_years"]
    assert z[0]["max_age_exclusive"] is z[3]["max_age_exclusive"] is True
    for a, b in (("vitamin_a_measles_under6m", "vitamin_a_measles_6to11m"), ("vitamin_a_routine_under6m",
                 "vitamin_a_routine_6to11m"), ("vitamin_d_rickets_under3m", "vitamin_d_rickets_3to11m")):
        assert T[a]["max_age_years"] == T[b]["min_age_years"] and T[a]["max_age_exclusive"] is True
    # not touched (wording not 'under X' as printed, or a re-read is needed): listed as open in MED_MERGE_21.md
    for k in ("vitamin_d_prevention_infant", "levothyroxine_0to3m", "levothyroxine_3to6m"):
        assert "max_age_exclusive" not in T[k]
    for s in ("adult", "child"):
        p, m = T["benzylpenicillin_wound_prophylaxis_" + s]["confirm_condition"], \
            T["metronidazole_wound_prophylaxis_" + s]["confirm_condition"]
        assert p["keywords"] == m["keywords"] and p["requires_any_word"] == m["requires_any_word"]
        assert "benzylpenicillin_wound_infection_adult" in p["question"]
    new = T["levonorgestrel_emergency_contraception"]["indication"]
    assert new.startswith("emergency contraception after unprotected sex") and new.endswith(": woman 16 and over")
    assert "," not in new.split(":")[0] and "threw up" in new and "enzyme inducers" in new
    assert T["levonorgestrel_emergency_contraception"]["alternative_doses"][0]["lead_if_any_word"] == rb.LNG_LEAD


# ------------------------------------------------------------------ calculator, patched table + staged module
def test_under_bands_have_no_gap_and_no_overlap():
    t = _patched()
    ages = (0.25, 0.499, 0.4995, 0.49999, 0.5, 0.5001)
    r = _calc(t, [("zinc", a, 7.5, "diarrhoea", None) for a in ages])
    W, M = "Infant under 6 months", "MSF Acute diarrhoea: under 6 months 10 mg once daily for 10 days"
    for a, x in zip(ages, r):
        assert x["id"] == "zinc_oral_diarrhoea_child" and "error" not in x, (a, x)
        under = a < 0.5
        assert _alts(x)[W] is under and _alts(x)[M] is under, a
        assert bool(x.get("main_dose_withheld")) is under, a
    r = _calc(t, [("vitamin A", a, 7.5, "measles", None) for a in ages] +
              [("vitamin A", a, 7.5, "routine vitamin A supplementation (prevention)", None) for a in ages])
    assert [x.get("id") for x in r] == ["vitamin_a_measles_under6m"] * 4 + ["vitamin_a_measles_6to11m"] * 2 + \
        ["vitamin_a_routine_under6m"] * 4 + ["vitamin_a_routine_6to11m"] * 2
    r = _calc(t, [("vitamin D", a, 5.5, "rickets", None) for a in (0.2, 0.2499, 0.24995, 0.25, 0.3)])
    assert [x.get("id") for x in r] == ["vitamin_d_rickets_under3m"] * 3 + ["vitamin_d_rickets_3to11m"] * 2
    base = _calc(rb.BASE, [("zinc", 0.4995, 7.5, "diarrhoea", None), ("vitamin A", 0.4995, 7.5, "measles", None),
                           ("zinc", 0.5, 7.5, "diarrhoea", None)], module=rb.CALC_PATH)
    assert _alts(base[0]).get(M) is not True and "error" in base[1]   # the gaps this round closes
    assert _alts(base[2])[W] is True                                 # the overlap this round closes


def test_exclusive_refusal_text_and_age_display():
    t = _patched()
    r = _calc(t, [("vitamin A", 0.5, 7.5, "vitamin_a_measles_under6m", None),
                  ("oxytocin", 11.999, 40, "oxytocin_labour_second_twin", True),
                  ("vitamin A", 0.4995, 7.5, "vitamin_a_measles_6to11m", None)])
    assert r[0]["error"].startswith("Only covers age under 0.5 years (person is 0.5)")
    assert "(person is 11.999)" in r[1]["error"]
    assert "Not covered under age 0.5 years (person is 0.4995)" in r[2]["error"]


def test_oxytocin_pph_unchanged_no_min_age():
    calls = [("oxytocin", 11, 40, i, True) for i in ("oxytocin_pph_prevention", "oxytocin_pph_treatment")] + \
            [("oxytocin", 25, 60, "oxytocin_pph_prevention", None)]
    new, old = _calc(_patched(), calls), _calc(rb.BASE, calls, module=rb.CALC_PATH)
    assert new[0]["id"] == "oxytocin_pph_prevention" and new[1]["id"] == "oxytocin_pph_treatment"
    for a, b in zip(old, new):
        assert all(a.get(x) == b.get(x) for x in ("fixed_dose", "dose", "doses", "other_doses", "error"))
    assert "error" in new[2]          # pregnancy_only still refuses pregnant=None


def test_benzylpenicillin_prophylaxis_gated_like_metronidazole_and_no_wound():
    U = "wound at high risk of infection"
    r = _calc(_patched(), [
        ("penicillin G", 30, 70, U, None),                                       # 0 confirm
        ("penicillin G", 30, 70, "prophylaxis", None),                           # 1 confirm (vetter B 20b O5 case)
        ("penicillin G", 30, 70, U + ", wound", None),                           # 2 adult dose
        ("penicillin G", 8, 25, U + ", wound", None),                            # 3 child dose
        ("penicillin G", 30, 70, "benzylpenicillin_wound_prophylaxis_adult", None),  # 4 id
        ("penicillin G", 30, 70, U + ", wound? no", None),                       # 5 negated
        ("penicillin G", 30, 70, "wound infection", None),                       # 6 treatment, ungated
        ("penicillin G", 30, 70, "leptospirosis", None),                         # 7 unchanged
        ("metronidazole", 30, 70, U, None),                                      # 8 unchanged confirm
        ("penicillin G", 30, 70, U + ", no wound", None),                        # 9 'no wound' (vetter B O3)
        ("metronidazole", 30, 70, U + ", no wound", None),                       # 10
        ("metronidazole", 30, 70, U + ", no open wound", None),                  # 11
        ("metronidazole", 30, 70, U + ", wound", None),                          # 12 dose
        ("metronidazole", 30, 70, "high risk wound", None),                      # 13 dose
    ])
    for k in (0, 1, 5, 9):
        assert {c["id"] for c in r[k]["confirm"]} == {"benzylpenicillin_wound_prophylaxis_adult",
                                                      "benzylpenicillin_wound_prophylaxis_child"}, r[k]
        assert "fixed_dose" not in r[k]
    assert r[10].get("confirm") and "fixed_dose" not in r[10], r[10]
    assert (r[11].get("confirm") or r[11].get("error")) and "fixed_dose" not in r[11], r[11]   # 'open': no match
    assert r[2]["id"] == r[4]["id"] == "benzylpenicillin_wound_prophylaxis_adult" and "8-12 million IU" in r[2]["fixed_dose"]
    assert r[3]["id"] == "benzylpenicillin_wound_prophylaxis_child"
    assert r[6]["id"] == "benzylpenicillin_wound_infection_adult"
    assert r[7]["id"] == "benzylpenicillin_leptospirosis_adult"
    assert r[8].get("confirm")
    assert r[12]["id"] == r[13]["id"] == "metronidazole_wound_prophylaxis_adult"
    live = _calc(rb.BASE, [("penicillin G", 30, 70, "prophylaxis", None), ("metronidazole", 30, 70, U + ", no wound", None)],
                 module=rb.CALC_PATH)
    assert live[0].get("id") == "benzylpenicillin_wound_prophylaxis_adult"   # ungated before this round
    assert live[1].get("id") == "metronidazole_wound_prophylaxis_adult"      # 'no wound' gave the dose before


def test_levonorgestrel_routes_and_inducer_calls_lead_with_the_double_dose():
    L9 = ["emergency contraception, vomited within 2 hours", "after rape, on efavirenz",
          "emergency contraception, double dose", "emergency contraception, taking rifampicin",
          "emergency contraception, enzyme-inducing medicines", "emergency contraception, repeat dose after vomiting",
          "emergency contraception, on enzyme inducers", "emergency contraception, threw up", "not on enzyme inducers",
          "emergency contraception, taking rifampin"]
    KEEP = ["emergency contraception after unprotected sex", "emergency contraception",
            "emergency contraception after unprotected sex: woman 16 and over",
            "levonorgestrel_emergency_contraception", None, rb.LNG_NEW, rb.LNG_NEW.split(":")[0]]
    calls = [("levonorgestrel", 25, 60, i, None) for i in L9 + KEEP] + [("levonorgestrel", 25, 60, "pain", None),
                                                                        ("Plan B", 14, 50, L9[0], None)]
    r = _calc(_patched(), calls)
    D2 = "Taking enzyme-inducing medicines: double dose"
    for k in range(len(L9) + len(KEEP)):
        assert r[k].get("id") == "levonorgestrel_emergency_contraception", (calls[k], r[k])
        assert "Vomited: MSF within 2 hours" in r[k]["fixed_dose"]
        assert _alts(r[k])[D2] is True
    lead = {i for i, x in zip(L9 + KEEP, r) if "lead_dose" in x}
    assert lead == {"after rape, on efavirenz", "emergency contraception, taking rifampicin",
                    "emergency contraception, enzyme-inducing medicines", "emergency contraception, on enzyme inducers",
                    "emergency contraception, taking rifampin"}
    for i, x in zip(L9 + KEEP, r):
        if i in lead:
            assert list(x)[0] == "lead_dose" and x["lead_dose"]["label"] == D2 and x["lead_dose"]["fixed_dose"].startswith("3 mg")
            assert x["warnings"][0].startswith("LEAD DOSE:")
            assert x["fixed_dose"] == r[len(L9)]["fixed_dose"]            # main dose still shown, unchanged
    assert r[L9.index("not on enzyme inducers")]["warnings"][0].startswith("CHECK:")
    assert "error" in r[-2]
    assert r[-1].get("id") == "levonorgestrel_emergency_contraception" and "lead_dose" not in r[-1]
    live = _calc(rb.BASE, [calls[0], calls[1]], module=rb.CALC_PATH)
    assert all("error" in x for x in live)              # vetter B round 20a L9, before this round
    # every old call still gives the same dose fields
    old = _calc(rb.BASE, [("levonorgestrel", 25, 60, i, None) for i in KEEP[:5]], module=rb.CALC_PATH)
    new = r[len(L9):len(L9) + 5]
    for a, b in zip(old, new):
        assert all(a.get(x) == b.get(x) for x in ("fixed_dose", "dose", "doses", "other_doses", "arithmetic"))


# ------------------------------------------------------------------ code: staged modules
def _load(path, name):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def test_staged_modules_are_the_build_of_the_base():
    src = open(rb.CALC_PATH, encoding="utf-8").read()
    assert open(rb.CALC_OUT, encoding="utf-8").read() == rb.build_calc(src)
    ssrc = open(rb.SERVER_PATH, encoding="utf-8").read()
    assert open(rb.SERVER_OUT, encoding="utf-8").read() == rb.build_server(ssrc)
    for old, new in rb.CALC_EDITS + rb.SERVER_EDITS:
        assert old != new
    with pytest.raises(AssertionError):
        rb.build_calc(src.replace("def _over_max(age, mx):", "def _over_max(age, mx_):"))


def test_bool_numbers_refused_and_numbers_unchanged(monkeypatch):
    # the staged copy lives in staging/, so its default data folder would be wrong: point both modules at tools/data
    monkeypatch.setenv("HOMESTEAD_TOOLDATA", os.path.join(TOOLS, "data"))
    monkeypatch.delenv("HOMESTEAD_GROWTH", raising=False)
    m = _load(rb.CALC_OUT, "r21_staged_calc")
    for kw in ({"weight": True}, {"weight": False}, {"weight_kg": True}, {"weight": True, "weight_kg": True}):
        w = kw.pop("weight", None)
        r = m.drug_dose("paracetamol", 30, w, weight_unit="kg", **kw)
        assert r["error"].startswith("WEIGHT IS NOT A NUMBER - NO DOSE GIVEN") and "dose_mg" not in r, kw
    for kw in ({"strength_mg": True}, {"strength_per_ml": False}):
        r = m.drug_dose("paracetamol", 30, 70, weight_unit="kg", **kw)
        assert "IS NOT A NUMBER - NO DOSE GIVEN" in r["error"] and "dose" not in r
    for a in (True, False):
        r = m.drug_dose("paracetamol", a, 10, weight_unit="kg")
        assert r["error"].startswith("AGE_YEARS IS NOT A NUMBER - NO DOSE GIVEN")
    base = _load(rb.CALC_PATH, "r21_base_calc")
    for args, kw in ((("paracetamol", 30, 70), {"weight_unit": "kg"}), (("paracetamol", 4, 16), {"weight_unit": "kg"}),
                     (("paracetamol", 4, 35.3), {"weight_unit": "lb"}), (("paracetamol", 30, 1), {"weight_unit": "kg"}),
                     (("paracetamol", 30, 70), {"weight_unit": "kg", "weight_confirmed": True}),
                     (("paracetamol", 5, 18), {"weight_unit": "kg", "strength_mg": 250}),
                     (("paracetamol", 30, None), {"weight_unit": "kg"}), (("paracetamol", 30, "x"), {"weight_unit": "kg"})):
        assert m.drug_dose(*args, **kw) == base.drug_dose(*args, **kw), (args, kw)
    assert base.drug_dose("paracetamol", True, 10, indication="paracetamol_oral_child", weight_unit="kg").get("dose")  # the hole closed


def test_unit_helpers():
    m = _load(rb.CALC_OUT, "r21_staged_calc2")
    assert m._over_max(0.5, 0.5) is False and m._over_max(0.5, 0.5, True) is True
    assert m._over_max(0.4995, 0.5, True) is False and m._over_max(5.995, 5.99) is False
    assert m._fmt_age(0.0218) == "0.0218" and m._fmt_age(0.4995) == "0.4995" and m._fmt_age(1 / 12) == "0.08333"
    assert m._fmt_age(11.999, 12) == "11.999" and m._fmt_age(12) == "12" and m._fmt_age(0.49999, 0.5) == "0.49999"
    assert m._negated_words("no wound") == {"wound"} and "wound" not in m._negated_words("no fever, wound")
    assert "wound" in m._negated_words("without a wound") and "wound" in m._negated_words("no open wound")
    assert m._negated_words("wound at high risk of infection, wound") == set()


# ------------------------------------------------------------------ merge script (validate only; never --merge)
@pytest.mark.skipif(MERGED, reason="round 21 merged: the live table is no longer the base")
def test_merge_script_validate_only_writes_nothing():
    h = [_sha(p) for p in (rb.LIVE_REAL, rb.CALC_REAL, rb.SERVER_REAL)]
    p = subprocess.run([sys.executable, os.path.join(HERE, "round21_merge.py")], capture_output=True, text=True)
    assert p.returncode == 0 and "validate only" in p.stdout, p.stdout + p.stderr
    assert [_sha(x) for x in (rb.LIVE_REAL, rb.CALC_REAL, rb.SERVER_REAL)] == h
    assert not any(os.path.exists(x) for x in (rb.BACKUP, rb.CALC_BACKUP, rb.SERVER_BACKUP))


@pytest.mark.skipif(not MERGED, reason="round 21 not merged yet")
def test_merged_live_files_are_the_staged_ones():
    assert open(rb.CALC_REAL, encoding="utf-8").read() == open(rb.CALC_OUT, encoding="utf-8").read()
    assert open(rb.SERVER_REAL, encoding="utf-8").read() == open(rb.SERVER_OUT, encoding="utf-8").read()
    assert json.load(open(rb.LIVE_REAL, encoding="utf-8")) == _patched()
