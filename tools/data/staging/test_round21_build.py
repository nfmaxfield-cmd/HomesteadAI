"""Tests for round21_build (drafter round 21, 2026-12-24): the first round with `set` edits to live entries.

Run:  cd tools && python3 -m pytest -q data/staging/test_round21_build.py
Guards run on the base table (live, or drug_doses.before_21merge.json after a merge) and on small fakes. Calculator
checks run in a subprocess on a temp copy of the patched table; the live table and module are never written.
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


def _sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def _patched():
    errs, tmp = rb.check(rb.BASE, STORED)
    assert errs == [], errs
    return tmp


def _calc(tmp, calls, module="live"):
    """calls: (medicine, age, weight, indication, pregnant). Returns the replies."""
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        shutil.copy(os.path.join(TOOLS, "data", "growth_limits.json"), d)
        code = ("import json,sys,importlib.util; sys.path.insert(0, %r)\n"
                "if sys.argv[2] == 'live':\n    from homestead_tools.calc_safety import drug_dose\n"
                "else:\n    s = importlib.util.spec_from_file_location('m', sys.argv[2]); m = importlib.util.module_from_spec(s)\n"
                "    s.loader.exec_module(m); drug_dose = m.drug_dose\n"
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
    p = subprocess.run([sys.executable, os.path.join(HERE, "round21_build.py"), "--validate-only"],
                       capture_output=True, text=True)
    assert p.returncode == 0 and "check: no errors" in p.stdout, p.stdout + p.stderr


def test_every_set_lists_before_after_and_a_quote_found_in_the_files():
    assert [s["sid"] for s in STORED["sets"]] == ["a1", "b1", "b2", "c1", "c2", "d1"]
    for s in STORED["sets"]:
        assert "before" in s and "after" in s and s["before"] != s["after"]
        for q in s["quotes"]:
            assert q["quote"] in open(os.path.join(HERE, q["file"]), encoding="utf-8").read(), (s["sid"], q["file"])
    for q in STORED["code"]["quotes"]:
        assert q["quote"] in open(os.path.join(HERE, q["file"]), encoding="utf-8").read()


def test_only_listed_values_change_and_nothing_is_dropped():
    tmp = _patched()
    ch = rb.changes(rb.BASE, tmp)
    vals = {(i, k) for i, k, kd in ch if kd == "value changed"}
    assert vals == {("zinc_oral_diarrhoea_child", "alternative_doses"), ("oxytocin_pph_prevention", "min_age_years"),
                    ("oxytocin_pph_treatment", "min_age_years"), ("benzylpenicillin_wound_prophylaxis_adult",
                    "confirm_condition"), ("benzylpenicillin_wound_prophylaxis_child", "confirm_condition"),
                    ("levonorgestrel_emergency_contraception", "indication")}
    assert all(kd.startswith("appended") or kd == "value changed" for _, _, kd in ch)
    B = {e["id"]: e for e in rb.BASE["entries"]}
    T = {e["id"]: e for e in tmp["entries"]}
    za, zb = B["zinc_oral_diarrhoea_child"]["alternative_doses"], T["zinc_oral_diarrhoea_child"]["alternative_doses"]
    assert len(za) == len(zb) and za[1:] == zb[1:]
    assert {k for k in za[0] if za[0][k] != zb[0][k]} == {"max_age_years"}
    assert len(tmp["entries"]) == len(rb.BASE["entries"])
    for i in T:
        assert T[i]["status"] == B[i]["status"]
    assert T["oxytocin_pph_prevention"]["status"] == "Verified"
    # the old EC indication is kept word for word in a field note
    assert any(rb.LNG_OLD in n for n in T["levonorgestrel_emergency_contraception"]["field_notes"])


def test_guard_refuses_wrong_before_unlisted_change_new_number_and_missing_quote():
    p = copy.deepcopy(STORED)
    p["sets"][0]["before"] = 0.6
    assert any("not the listed before value" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["sets"][1]["after"] = 13
    assert any("copied-from" in e or "numbers not" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["sets"][5]["after"] += " within 72 hours"     # 72 is on the entry: allowed; 99 is not
    assert rb.check(rb.BASE, p)[0] == []
    p["sets"][5]["after"] += " 99"
    assert any("numbers not on the entry" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["sets"][3]["quotes"][0]["quote"] = "a sentence nobody wrote"
    assert any("quote not found" in e for e in rb.check(rb.BASE, p)[0])
    p = copy.deepcopy(STORED)
    p["appends"][0]["append"]["warnings"] = ["x"]   # an append not listed in the sets is still listed: fine
    errs, _ = rb.check(rb.BASE, p)
    assert errs == []
    tmp = _patched()
    t2 = copy.deepcopy(tmp)
    t2["entries"][0]["route"] = "changed"
    assert any(kd == "value changed" for _, _, kd in rb.changes(tmp, t2))


def test_copied_values_match_their_sources():
    T = {e["id"]: e for e in _patched()["entries"]}
    assert T["zinc_oral_diarrhoea_child"]["alternative_doses"][0]["max_age_years"] == \
        T["vitamin_a_measles_under6m"]["max_age_years"] == T["zinc_oral_diarrhoea_child"]["alternative_doses"][3]["max_age_years"]
    for k in ("oxytocin_pph_prevention", "oxytocin_pph_treatment"):
        assert T[k]["min_age_years"] == T["oxytocin_labour_second_twin"]["min_age_years"] == 12
        assert any(c.startswith("Under 12 years: refused") and "CHOSEN" in c for c in T[k]["contraindications"])
    for s in ("adult", "child"):
        p, m = T["benzylpenicillin_wound_prophylaxis_" + s]["confirm_condition"], \
            T["metronidazole_wound_prophylaxis_" + s]["confirm_condition"]
        assert p["keywords"] == m["keywords"] and p["requires_any_word"] == m["requires_any_word"]
        assert "benzylpenicillin_wound_infection_adult" in p["question"]
    new = T["levonorgestrel_emergency_contraception"]["indication"]
    assert new.startswith("emergency contraception after unprotected sex") and new.endswith(": woman 16 and over")
    assert "," not in new.split(":")[0]


# ------------------------------------------------------------------ calculator, patched table
def test_zinc_bands_do_not_overlap_at_6_months():
    r = _calc(_patched(), [("zinc", 0.5, 7.5, "diarrhoea", None), ("zinc", 0.3, 6, "diarrhoea", None),
                           ("zinc", 0.4995, 7.5, "diarrhoea", None)])
    a = _alts(r[0])
    assert r[0]["id"] == "zinc_oral_diarrhoea_child"
    assert a["Infant under 6 months"] is False and a["MSF Acute diarrhoea: under 6 months 10 mg once daily for 10 days"] is False
    assert a["MSF Acute diarrhoea: 20 mg once daily for 10 days (6 months to 5 years)"] is True
    assert r[1]["id"] == "zinc_oral_diarrhoea_child" and "error" not in r[1]
    # known edge (MED_DRAFT_21 weak spot): between 0.499 and 0.5 nothing applies (library 0.499 encoding) - refused
    assert "error" in r[2] and "doses" not in r[2]
    live = _calc(rb.BASE, [("zinc", 0.5, 7.5, "diarrhoea", None)])[0]
    assert _alts(live)["Infant under 6 months"] is True       # the overlap this round removes


def test_oxytocin_pph_min_age_12():
    calls = []
    for i in ("oxytocin_pph_prevention", "oxytocin_pph_treatment"):
        calls += [("oxytocin", 11.9, 40, i, True), ("oxytocin", 12, 40, i, True), ("oxytocin", 5, 18, i, True),
                  ("oxytocin", 25, 60, i, None)]
    r = _calc(_patched(), calls)
    for k in (0, 4):
        assert "Not covered under age 12" in r[k]["error"] and "fixed_dose" not in r[k] and "doses" not in r[k]
        assert r[k + 1].get("id") and "error" not in r[k + 1]
        assert "error" in r[k + 2]
        assert "error" in r[k + 3]          # pregnancy_only still refuses pregnant=None
    assert r[1]["status"] == "Verified"
    before = _calc(rb.BASE, [("oxytocin", 5, 18, "oxytocin_pph_prevention", True)])[0]
    assert before.get("id") == "oxytocin_pph_prevention"   # the gap this round closes


def test_benzylpenicillin_prophylaxis_gated_like_metronidazole():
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
    ])
    for k in (0, 1, 5):
        assert {c["id"] for c in r[k]["confirm"]} == {"benzylpenicillin_wound_prophylaxis_adult",
                                                      "benzylpenicillin_wound_prophylaxis_child"}, r[k]
        assert "fixed_dose" not in r[k]
    assert r[2]["id"] == r[4]["id"] == "benzylpenicillin_wound_prophylaxis_adult" and "8-12 million IU" in r[2]["fixed_dose"]
    assert r[3]["id"] == "benzylpenicillin_wound_prophylaxis_child"
    assert r[6]["id"] == "benzylpenicillin_wound_infection_adult"
    assert r[7]["id"] == "benzylpenicillin_leptospirosis_adult"
    assert r[8].get("confirm")
    live = _calc(rb.BASE, [("penicillin G", 30, 70, "prophylaxis", None)])[0]
    assert live.get("id") == "benzylpenicillin_wound_prophylaxis_adult"   # ungated before this round


def test_levonorgestrel_redose_and_double_dose_calls_route():
    L9 = ["emergency contraception, vomited within 2 hours", "after rape, on efavirenz",
          "emergency contraception, double dose", "emergency contraception, taking rifampicin",
          "emergency contraception, enzyme-inducing medicines", "emergency contraception, repeat dose after vomiting"]
    KEEP = ["emergency contraception after unprotected sex", "emergency contraception",
            "emergency contraception after unprotected sex: woman 16 and over",
            "levonorgestrel_emergency_contraception", None]
    calls = [("levonorgestrel", 25, 60, i, None) for i in L9 + KEEP] + [("levonorgestrel", 25, 60, "pain", None),
                                                                        ("Plan B", 14, 50, L9[0], None)]
    r = _calc(_patched(), calls)
    for k in range(len(L9) + len(KEEP)):
        assert r[k].get("id") == "levonorgestrel_emergency_contraception", (calls[k], r[k])
        assert "Vomited: MSF within 2 hours" in r[k]["fixed_dose"]
        assert _alts(r[k])["Taking enzyme-inducing medicines: double dose"] is True
    assert "error" in r[-2]
    assert r[-1].get("id") == "levonorgestrel_emergency_contraception"
    live = _calc(rb.BASE, [calls[0], calls[1]])
    assert all("error" in x for x in live)              # vetter B round 20a L9, before this round
    # every old call still gives the same dose fields
    old = _calc(rb.BASE, [("levonorgestrel", 25, 60, i, None) for i in KEEP])
    new = r[len(L9):len(L9) + len(KEEP)]
    for a, b in zip(old, new):
        assert all(a.get(x) == b.get(x) for x in ("fixed_dose", "dose", "doses", "other_doses", "arithmetic"))


# ------------------------------------------------------------------ (e) bool weight, staged module
def _staged():
    s = importlib.util.spec_from_file_location("r21_staged_calc", rb.CALC_OUT)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def test_staged_module_is_live_plus_the_guard_only():
    src = open(rb.CALC_PATH, encoding="utf-8").read()
    new = open(rb.CALC_OUT, encoding="utf-8").read()
    assert new == rb.build_calc(src) and new.replace(rb.CALC_INSERT, "", 1) == src
    diff = open(rb.CALC_DIFF, encoding="utf-8").read().splitlines()
    assert not [l for l in diff if l.startswith("-") and not l.startswith("---")]


def test_bool_weight_refused_and_numbers_unchanged(monkeypatch):
    # the staged copy lives in staging/, so its default data folder would be wrong: point both modules at tools/data
    monkeypatch.setenv("HOMESTEAD_TOOLDATA", os.path.join(TOOLS, "data"))
    monkeypatch.delenv("HOMESTEAD_GROWTH", raising=False)
    m = _staged()
    for kw in ({"weight": True}, {"weight": False}, {"weight_kg": True}, {"weight": True, "weight_kg": True}):
        w = kw.pop("weight", None)
        r = m.drug_dose("paracetamol", 30, w, weight_unit="kg", **kw)
        assert r["error"].startswith("WEIGHT IS NOT A NUMBER - NO DOSE GIVEN") and "dose_mg" not in r, kw
    r = m.drug_dose("paracetamol", 4, True, weight_unit="lb")
    assert r["error"].startswith("WEIGHT IS NOT A NUMBER")
    # "live" = the base module (the live calc_safety.py before the merge, its archived copy after it)
    s = importlib.util.spec_from_file_location("r21_base_calc", rb.CALC_PATH)
    live = importlib.util.module_from_spec(s)
    s.loader.exec_module(live)
    for args, kw in ((("paracetamol", 30, 70), {"weight_unit": "kg"}), (("paracetamol", 4, 16), {"weight_unit": "kg"}),
                     (("paracetamol", 4, 35.3), {"weight_unit": "lb"}), (("paracetamol", 30, 1), {"weight_unit": "kg"}),
                     (("paracetamol", 30, 70), {"weight_unit": "kg", "weight_confirmed": True}),
                     (("paracetamol", 30, None), {"weight_unit": "kg"}), (("paracetamol", 30, "x"), {"weight_unit": "kg"})):
        assert m.drug_dose(*args, **kw) == live.drug_dose(*args, **kw), (args, kw)
    assert live.drug_dose("paracetamol", 30, True, weight_unit="kg") != m.drug_dose("paracetamol", 30, True, weight_unit="kg")


# ------------------------------------------------------------------ merge script (validate only; never --merge)
@pytest.mark.skipif(MERGED, reason="round 21 merged: the live table is no longer the base")
def test_merge_script_validate_only_writes_nothing():
    h_t, h_c = _sha(rb.LIVE_REAL), _sha(rb.CALC_REAL)
    p = subprocess.run([sys.executable, os.path.join(HERE, "round21_merge.py")], capture_output=True, text=True)
    assert p.returncode == 0 and "validate only" in p.stdout, p.stdout + p.stderr
    assert _sha(rb.LIVE_REAL) == h_t and _sha(rb.CALC_REAL) == h_c
    assert not os.path.exists(rb.BACKUP) and not os.path.exists(rb.CALC_BACKUP)
