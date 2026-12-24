# round 19 merge (2026-12-24): drug_dose calls on the live module name weight_unit='kg' (round19_migrate_tests.py)
"""Tests for round20a_build (drafter round 20a, 2026-12-24). Pattern follows test_round17_build.py.

Run:  cd tools/data/staging && python3 -m pytest -q test_round20a_build.py
Guards run on a small FAKE table; the draft is checked against the base table (ROUND20A_BASE, default the live table;
after a merge point it at drug_doses.before_20amerge.json). Calculator checks run on a temp copy.
"""
import copy
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
_B = os.path.join(HERE, "..", "drug_doses.before_20amerge.json")
os.environ.setdefault("ROUND20A_BASE", _B if os.path.exists(_B) else os.path.join(HERE, "..", "drug_doses.json"))
BASE = os.environ["ROUND20A_BASE"]
import round20a_build as rb  # noqa: E402
import round20a_final as rf  # noqa: E402  (merger: lead rulings on the two vets)

FINAL = json.load(open(os.path.join(HERE, "round20a_final_patch.json"), encoding="utf-8"))
DRAFTF = json.load(open(os.path.join(HERE, "round20a_draft.json"), encoding="utf-8"))


def base():
    return json.load(open(BASE, encoding="utf-8"))


def fake():
    return {"entries": [{"id": "TEST-a", "status": "Provisional", "warnings": ["w0"], "field_notes": [], "sources": []}]}


def D(*patches, new=None):
    return {"patches": list(patches), "new_entries": new or []}


def test_shape_guard_refuses_set_and_unknown_keys():
    for bad in ({"id": "TEST-a", "set": {"status": "Verified"}, "append": {"field_notes": ["n"]}},
                {"id": "TEST-a", "remove": ["warnings"], "append": {"field_notes": ["n"]}}):
        assert any("keys not allowed" in e for e in rb.shape_errors(D(bad))), bad
    for bad in ({"id": "TEST-a"}, {"id": "TEST-a", "append": {}}, {"id": "TEST-a", "append": {"field_notes": "x"}}):
        assert rb.shape_errors(D(bad)), bad


def test_live_changes_detects_edits_not_appends():
    a = fake()
    b = copy.deepcopy(a)
    b["entries"][0]["warnings"].append("new")
    assert rb.live_changes(a, b) == []
    b["entries"][0]["warnings"][0] = "edited"
    assert rb.live_changes(a, b)


def test_draft_on_base_is_clean_and_append_only():
    b = base()
    errs, tmp = rb.check(b, rb.DRAFT)
    assert errs == [], errs
    assert rb.live_changes(b, tmp) == []
    assert {p["id"] for p in rb.DRAFT["patches"]} == {
        "levonorgestrel_emergency_contraception", "tetanus_vaccine_wound_7plus", "amoxicillin_severe",
        "amoxicillin_severe_adult"}
    assert {n["id"] for n in rb.DRAFT["new_entries"]} == {
        "tenofovir_lamivudine_hiv_pep", "dolutegravir_hiv_pep", "hepatitis_b_vaccine_under20",
        "hepatitis_b_vaccine_20plus", "prednisolone_sick_day_under10mg"}
    L = {e["id"]: e for e in b["entries"]}
    T = {e["id"]: e for e in tmp["entries"]}
    for p in rb.DRAFT["patches"]:
        assert T[p["id"]]["status"] == L[p["id"]]["status"]


def test_stored_files_equal_build():
    built = json.loads(json.dumps(rb.DRAFT, ensure_ascii=False))
    assert DRAFTF == built
    # merge: final = draft + lead rulings (round20a_final.py)
    assert FINAL == json.loads(json.dumps(rf.build(DRAFTF), ensure_ascii=False))
    assert FINAL != DRAFTF


def test_new_entries_shape():
    N = {e["id"]: e for e in rb.DRAFT["new_entries"]}
    for e in N.values():
        assert e["status"] == "Provisional"
        assert e["newborn_ok"] is False
        assert all(s["date"] == rb.D for s in e["sources"])
    assert N["tenofovir_lamivudine_hiv_pep"]["min_age_years"] == 10
    assert N["tenofovir_lamivudine_hiv_pep"]["min_weight_kg"] == 30
    assert N["dolutegravir_hiv_pep"]["min_weight_kg"] == 20
    assert N["hepatitis_b_vaccine_under20"]["max_age_years"] == 19.99
    assert N["hepatitis_b_vaccine_20plus"]["min_age_years"] == 20
    assert "0.5 mL (10 mcg)" in N["hepatitis_b_vaccine_under20"]["fixed_dose"]
    assert "1 mL (20 mcg)" in N["hepatitis_b_vaccine_20plus"]["fixed_dose"]
    for i in ("tenofovir_lamivudine_hiv_pep", "dolutegravir_hiv_pep", "prednisolone_sick_day_under10mg"):
        assert N[i]["confirm_condition"]["keywords"]
    # no new entry carries a controlled substance or a computed mg dose
    for e in N.values():
        assert e["dose_mg_per_kg"] is None and e["max_single_dose_mg"] is None


def test_text_only_msf_alternative():
    p = next(p for p in rb.DRAFT["patches"] if p["id"] == "amoxicillin_severe")
    alt = p["append"]["alternative_doses"][0]
    assert alt["dose_mg_per_kg"] is None and alt["source_url"] == rb.UMSFP
    assert "40 to 45 mg/kg (max. 1 g) 2 times daily for 5 days" in alt["quote"]


def test_guard_catches_ungated_pep():
    d = copy.deepcopy(rb.DRAFT)
    for n in d["new_entries"]:
        if n["id"] == "tenofovir_lamivudine_hiv_pep":
            del n["confirm_condition"]
    errs, _ = rb.check(base(), d)
    assert any("must carry a confirm_condition" in e for e in errs)


def _calc(tmp, calls):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "out=[]\nfor m,a,w,i,p in json.loads(sys.argv[1]):\n"
                "    out.append(drug_dose(m, a, w, indication=i, pregnant=p, weight_unit='kg'))\n"
                "print(json.dumps(out, default=str))\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(calls)], env=env, capture_output=True, text=True)
        assert p.returncode == 0, p.stderr
        return json.loads(p.stdout)


def _tmp():
    errs, tmp = rb.check(base(), FINAL)
    assert errs == [], errs
    return tmp


def test_calculator_gates_and_bands():
    r = _calc(_tmp(), [
        ("TDF/3TC", 25, 60, "HIV PEP after rape", None),                       # 0 confirm
        ("TDF/3TC", 25, 60, "HIV PEP after rape, within 72 hours", None),      # 1 dose
        ("TDF/3TC", 25, 60, "HIV PEP after rape, not within 72 hours", None),  # 2 negated -> confirm
        ("TDF/3TC", 25, 60, "HIV treatment, within 72 hours", None),           # 3 refused
        ("TDF/3TC", 12, 29, "HIV PEP, within 72 hours", None),                 # 4 under 30 kg
        ("dolutegravir", 8, 19, "HIV PEP, within 72 hours", None),             # 5 under 20 kg
        ("hepatitis B vaccine", 19.99, 60, "hepatitis B vaccination", None),   # 6
        ("hepatitis B vaccine", 20, 60, "hepatitis B vaccination", None),      # 7
        ("hepatitis B vaccine", 0.02, 3.5, "hepatitis B vaccination", None),   # 8 newborn refused
        ("prednisolone", 50, 70, "steroid sick day", None),                    # 9 confirm
        ("prednisolone", 50, 70, "steroid sick day, fever, usual dose under 10 mg", None),       # 10 dose
        ("prednisolone", 50, 70, "steroid sick day, fever, usual dose not under 10 mg", None),   # 11 negated
        ("prednisolone", 12, 40, "steroid sick day, fever, usual dose under 10 mg", None),       # 12 under 18
    ])
    assert r[0].get("confirm") and not r[0].get("fixed_dose")
    assert r[1]["id"] == "tenofovir_lamivudine_hiv_pep" and "300 mg/lamivudine 300 mg" in r[1]["fixed_dose"]
    assert r[2].get("confirm") and not r[2].get("fixed_dose")
    assert r[3].get("error") and not r[3].get("fixed_dose")
    assert r[4].get("error") and not r[4].get("fixed_dose")
    assert r[5].get("error") and not r[5].get("fixed_dose")
    assert r[6]["id"] == "hepatitis_b_vaccine_under20" and not r[6].get("error")
    assert r[7]["id"] == "hepatitis_b_vaccine_20plus" and not r[7].get("error")
    assert r[8].get("error") and not r[8].get("fixed_dose")
    assert r[9].get("confirm") and not r[9].get("fixed_dose")
    assert r[10]["id"] == "prednisolone_sick_day_under10mg" and "5mg twice daily" in r[10]["fixed_dose"]
    assert r[11].get("confirm") and not r[11].get("fixed_dose")
    assert r[12].get("error") and not r[12].get("fixed_dose")


def test_existing_uses_unchanged():
    tmp = _tmp()
    b = base()
    calls = [("levonorgestrel", 25, 60, "emergency contraception after unprotected sex", None),
             ("tetanus vaccine", 25, 60, "wound", None),
             ("amoxicillin", 3, 14, "pneumonia", None),
             ("amoxicillin", 40, 70, "pneumonia", None)]
    new, old = _calc(tmp, calls), _calc(b, calls)
    for n, o in zip(new, old):
        assert n.get("id") == o.get("id")
        assert n.get("fixed_dose") == o.get("fixed_dose") and n.get("arithmetic") == o.get("arithmetic")


def _run_validate_only(stored, tmpdir):
    src = open(os.path.join(HERE, "round20a_build.py"), encoding="utf-8").read()
    src = src.replace('TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))', "TOOLS = %r" % TOOLS)
    src = src.replace('LIVE_REAL = os.path.join(HERE, "..", "drug_doses.json")',
                      "LIVE_REAL = %r" % os.path.abspath(os.path.join(HERE, "..", "drug_doses.json")))
    script = os.path.join(tmpdir, "round20a_build.py")
    open(script, "w", encoding="utf-8").write(src)
    json.dump(stored, open(os.path.join(tmpdir, "round20a_draft.json"), "w", encoding="utf-8"), ensure_ascii=False)
    env = dict(os.environ, ROUND20A_BASE=os.path.abspath(BASE))
    return subprocess.run([sys.executable, script, "--validate-only"], env=env, capture_output=True, text=True)


def test_validate_only_mismatch_is_error(tmp_path):
    good = json.loads(json.dumps(rb.DRAFT, ensure_ascii=False))
    r = _run_validate_only(good, str(tmp_path))
    assert r.returncode == 0, r.stdout + r.stderr
    bad = copy.deepcopy(good)
    bad["patches"][0]["append"]["field_notes"].append("an extra note")
    r = _run_validate_only(bad, str(tmp_path))
    assert r.returncode == 1 and "differs from the DRAFT" in r.stdout, r.stdout + r.stderr


# ---------------------------------------------------------------- merger (lead rulings 1-12, 2026-12-24)
def _F(eid):
    return next(n for n in FINAL["new_entries"] if n["id"] == eid)


def _P(eid):
    return next(p for p in FINAL["patches"] if p["id"] == eid)["append"]


def test_ruling1_pep_source_positive_gets_dose_after_confirming():
    for eid in ("tenofovir_lamivudine_hiv_pep", "dolutegravir_hiv_pep"):
        cc = _F(eid)["confirm_condition"]
        assert "positive" not in cc["excluded_if_any_word"]
        for w in ("treatment", "treat", "treating", "prep", "art", "living", "already"):
            assert w in cc["excluded_if_any_word"]
        assert rf.EXPOSED_Q in cc["question"]
        assert any(rf.EXPOSED_Q in w for w in _F(eid)["warnings"])
    r = _calc(_tmp(), [
        ("TDF/3TC", 30, 60, "HIV PEP, source partner HIV positive", None),                  # 0 confirm first
        ("TDF/3TC", 30, 60, "source partner HIV positive, within 72 hours", None),          # 1 dose
        ("TDF/3TC", 30, 60, "HIV PEP, within 72 hours, source partner HIV positive", None), # 2 dose
        ("dolutegravir", 30, 60, "source partner HIV positive, within 72 hours", None),     # 3 dose
        ("TDF/3TC", 30, 60, "HIV positive", None),                                          # 4 confirm, no dose
        ("TDF/3TC", 30, 60, "living with HIV, within 72 hours", None),                      # 5 refused
        ("TDF/3TC", 30, 60, "already has HIV, HIV PEP within 72 hours", None),              # 6 refused
        ("TDF/3TC", 30, 60, "ART, HIV PEP within 72 hours", None),                          # 7 refused
        ("TDF/3TC", 30, 60, "PrEP within 72 hours", None),                                  # 8 refused
        ("TDF/3TC", 30, 60, "HIV PEP within 72 hours? no", None),                           # 9 negated
    ])
    assert r[0].get("confirm") and rf.EXPOSED_Q in r[0]["confirm"][0]["question"] and not r[0].get("fixed_dose")
    assert r[1]["id"] == "tenofovir_lamivudine_hiv_pep" and "300 mg/lamivudine 300 mg" in r[1]["fixed_dose"]
    assert r[2]["id"] == "tenofovir_lamivudine_hiv_pep" and r[2].get("fixed_dose")
    assert r[3]["id"] == "dolutegravir_hiv_pep" and r[3]["fixed_dose"].startswith("Never alone")
    assert r[4].get("confirm") and not r[4].get("fixed_dose")
    for x in r[5:9]:
        assert x.get("error") and not x.get("fixed_dose")
    assert r[9].get("confirm") and not r[9].get("fixed_dose")


def test_ruling2_within_3_days_matches():
    r = _calc(_tmp(), [("TDF/3TC", 30, 60, "HIV PEP, within 3 days", None)])
    assert r[0]["id"] == "tenofovir_lamivudine_hiv_pep" and r[0].get("fixed_dose")


def test_rulings3to5_sick_day_gate_and_order():
    pr = _F("prednisolone_sick_day_under10mg")
    cc = pr["confirm_condition"]
    assert cc["requires_any_word"] == ["fever", "temperature", "vomiting", "diarrhoea", "diarrhea", "injury", "shock"]
    assert "less than 10 mg" in cc["keywords"] and "under 10 mg" in cc["keywords"]
    cold = "Mild illness (for example, a cold) without a fever: Continue taking your usual steroid dose."
    for quote in (cold, "A fever (a high temperature of 38°C or more)", "Mild vomiting or diarrhoea",
                  "Physical injury or severe shock (for example, a bereavement or traffic accident)"):
        assert quote in cc["question"] and any(quote in w for w in pr["warnings"]), quote
    base = pr["indication"].split(":")[0]
    assert "emergency" not in pr["indication"].lower() and "carries a steroid card" in pr["indication"].split(":", 1)[1]
    assert "emergency" not in base.lower()
    w = [x for x in pr["warnings"] if "hydrocortisone_severe_allergic_adult" in x]
    assert w and all("DIFFERENT USE" in x and "GAP" in x for x in w)
    r = _calc(_tmp(), [
        ("prednisolone", 40, 70, "sick, usual dose under 10 mg", None),                           # 0 cold case
        ("prednisolone", 40, 70, "unwell, usual dose less than 10 mg", None),                     # 1 no symptom
        ("prednisolone", 40, 70, "steroid sick day, fever, usual dose less than 10 mg", None),    # 2 dose
        ("prednisolone", 40, 70, "vomiting, usual dose under 10 mg", None),                       # 3 dose
        ("prednisolone", 40, 70, "mild illness cold without a fever, usual dose under 10 mg", None),  # 4 no dose
        ("prednisolone", 3, 14, "emergency", None),                                               # 5 not sick-day
        ("prednisolone", 40, 70, "steroid emergency card", None),                                 # 6 not sick-day
        ("prednisolone", 40, 70, None, None),                                                     # 7 choose order
    ])
    for x in r[0:2]:
        assert x.get("confirm") and cold in x["confirm"][0]["question"] and not x.get("fixed_dose")
    assert r[2]["id"] == "prednisolone_sick_day_under10mg" and "5mg twice daily" in r[2]["fixed_dose"]
    assert r[3]["id"] == "prednisolone_sick_day_under10mg" and r[3].get("fixed_dose")
    assert not r[4].get("fixed_dose")
    for x in r[5:7]:
        assert not x.get("confirm") and not x.get("fixed_dose")
    assert r[7].get("choose") and "sick-day" not in r[7]["choose"][0]["use"]


def test_ruling6_min_age_18_labelled_chosen():
    pr = _F("prednisolone_sick_day_under10mg")
    assert pr["min_age_years"] == 18
    assert any("CHOSEN" in n and "writer" in n and "children" in n for n in pr["field_notes"])


def test_ruling7_dolutegravir_never_alone():
    dt = _F("dolutegravir_hiv_pep")
    assert dt["fixed_dose"].startswith("Never alone: only with a two-drug backbone")
    assert any("not drafted - GAP, get help" in w for w in dt["warnings"])


def test_ruling8_tetanus_tagged_unverified():
    tp = _P("tetanus_vaccine_wound_7plus")
    tag = "[unverified: not found on re-read]"
    assert tag in tp["warnings"][0] and tag in tp["disagreements"][0] and tag in tp["sources"][0]["quote"]
    assert "MSF 2014 is the older MSF document" in tp["disagreements"][0] and "not ranked" in tp["disagreements"][0]


def test_ruling9_amoxicillin_text_only_both_readings():
    ap = _P("amoxicillin_severe")
    alt = ap["alternative_doses"][0]
    assert alt["dose_mg_per_kg"] is None and alt["min_age_years"] is None and alt["max_age_years"] is None
    assert "Children 6 months to 15 years, outpatient" in alt["when"] and "under 5" in alt["when"]
    assert any("not found on" in d and "30 mg/kg 3 times daily" in d for d in ap["disagreements"])


def test_rulings10_11_text():
    tl = _F("tenofovir_lamivudine_hiv_pep")
    assert any('"Or emtricitabine."' in w for w in tl["warnings"])
    assert any("INCLUSIVE" in n and "'over" in n and "calculator convention" in n for n in tl["field_notes"])
    for eid in ("hepatitis_b_vaccine_under20", "hepatitis_b_vaccine_20plus"):
        assert any("alternate schedules" in w and "11-19 y 1 mL" in w for w in _F(eid)["warnings"])
    r = _calc(_tmp(), [("TDF/3TC", 10, 30, "HIV PEP within 72 hours", None)])
    assert r[0].get("fixed_dose")
