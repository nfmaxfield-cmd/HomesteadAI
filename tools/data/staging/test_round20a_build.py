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
    assert FINAL == DRAFTF  # pre-vet: final = draft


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
                "    out.append(drug_dose(m, a, w, indication=i, pregnant=p))\n"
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
        ("prednisolone", 50, 70, "steroid sick day, usual dose under 10 mg", None),       # 10 dose
        ("prednisolone", 50, 70, "steroid sick day, usual dose not under 10 mg", None),   # 11 negated
        ("prednisolone", 12, 40, "steroid sick day, usual dose under 10 mg", None),       # 12 under 18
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
