"""Tests for round17_build (drafter round 17, 2026-12-24). Pattern follows test_round14_build.py.

Run:  cd tools/data/staging && python3 -m pytest -q test_round17_build.py
Guards are exercised on a small FAKE table; the draft itself is checked against the base table (ROUND17_BASE, default
the live table; after a merge point it at drug_doses.before_17merge.json). Calculator checks run on a temp copy.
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
_B = os.path.join(HERE, "..", "drug_doses.before_17merge.json")
os.environ.setdefault("ROUND17_BASE", _B if os.path.exists(_B) else os.path.join(HERE, "..", "drug_doses.json"))
BASE = os.environ["ROUND17_BASE"]
import round17_build as rb  # noqa: E402


def fake():
    return {"entries": [{"id": "TEST-a", "status": "Provisional", "warnings": ["w0"], "field_notes": [], "sources": []}]}


def D(*patches, new=None):
    return {"patches": list(patches), "new_entries": new or []}


def test_shape_guard_refuses_set_and_unknown_keys():
    for bad in ({"id": "TEST-a", "set": {"status": "Verified"}, "append": {"field_notes": ["n"]}},
                {"id": "TEST-a", "set_items": [], "append": {"field_notes": ["n"]}},
                {"id": "TEST-a", "apend": {"field_notes": ["n"]}, "append": {"field_notes": ["n"]}},
                {"id": "TEST-a", "remove": ["warnings"], "append": {"field_notes": ["n"]}}):
        assert any("keys not allowed" in e for e in rb.shape_errors(D(bad))), bad


def test_shape_guard_append_shape():
    for bad in ({"id": "TEST-a"}, {"id": "TEST-a", "append": {}}, {"id": "TEST-a", "append": {"field_notes": "x"}},
                {"id": "TEST-a", "append": {"field_notes": []}}, {"id": "TEST-a", "append": ["x"]}):
        assert rb.shape_errors(D(bad)), bad
    assert rb.shape_errors(D({"id": "TEST-a", "append": {"field_notes": ["n"]}})) == []


def test_live_changes_detects_edits_not_appends():
    a = fake()
    b = copy.deepcopy(a)
    b["entries"][0]["warnings"].append("new")
    assert rb.live_changes(a, b) == []
    b["entries"][0]["warnings"][0] = "edited"
    assert rb.live_changes(a, b)
    c = copy.deepcopy(a)
    c["entries"][0]["status"] = "Verified"
    assert rb.live_changes(a, c)


def test_draft_on_base_is_clean_and_append_only():
    base = json.load(open(BASE, encoding="utf-8"))
    errs, tmp = rb.check(base, rb.DRAFT)
    assert errs == [] and tmp is not None, errs
    assert len(tmp["entries"]) == len(base["entries"]) + 5
    assert rb.live_changes(base, tmp) == []
    assert {p["id"] for p in rb.DRAFT["patches"]} == {
        "hr_fdc_tb_prevention_3hr_25to29kg", "hr_fdc_tb_prevention_3hr_30to34kg", "hr_fdc_tb_prevention_3hr_35to64kg",
        "hr_fdc_tb_prevention_3hr_65kg", "isoniazid_tb_child_under30kg"}


def test_stored_files_equal_build():
    built = json.loads(json.dumps(rb.DRAFT, ensure_ascii=False))
    for f in ("round17_draft.json", "round17_final_patch.json"):
        assert json.load(open(os.path.join(HERE, f), encoding="utf-8")) == built, f


def test_new_entries_gates_and_bands():
    N = {e["id"]: e for e in rb.DRAFT["new_entries"]}
    tpl = rb.E["hr_fdc_tb_prevention_3hr_25to29kg"]["confirm_condition"]
    for e in N.values():
        assert e["status"] == "Provisional"
        cc = e["confirm_condition"]
        for k in ("keywords", "requires_any_word", "excluded_if_any_word"):
            assert cc[k] == tpl[k], (e["id"], k)
        assert e["avoid_in_pregnancy"] is True
        assert e["min_age_years"] is None and e["max_age_years"] is None
        assert e["sources"][0]["url"] == rb.UMSF
    assert N["hr_fdc_tb_prevention_3hr_child_under4kg"]["newborn_ok"] is True
    assert all(not N[i]["newborn_ok"] for i in rb.CHILD_IDS[1:])
    want = {"hr_fdc_tb_prevention_3hr_child_4to7_9kg": "1 dispersible tablet ",
            "hr_fdc_tb_prevention_3hr_child_8to11_9kg": "2 dispersible tablets ",
            "hr_fdc_tb_prevention_3hr_child_12to15_9kg": "3 dispersible tablets ",
            "hr_fdc_tb_prevention_3hr_child_16to24_9kg": "4 dispersible tablets "}
    for i, s in want.items():
        assert s in N[i]["fixed_dose"], i
    u4 = N["hr_fdc_tb_prevention_3hr_child_under4kg"]["fixed_dose"]
    assert "2 ml per kg" in u4 and "NOT printed (GAP)" in u4


def test_65kg_msf_alternative_is_printed_count():
    p = next(p for p in rb.DRAFT["patches"] if p["id"] == "hr_fdc_tb_prevention_3hr_65kg")
    alt = p["append"]["alternative_doses"][0]
    assert alt["source_url"] == rb.UMSF and "'≥ 35' | '−' | '4 tab'" in alt["quote"]
    assert alt["min_weight_kg"] == 35 and alt["max_weight_kg"] is None and alt["covers_outside_main"] is False
    assert "Drafter arithmetic" in alt["fixed_dose"]


def test_isoniazid_alt_text_only():
    p = next(p for p in rb.DRAFT["patches"] if p["id"] == "isoniazid_tb_child_under30kg")
    alt = p["append"]["alternative_doses"][0]
    assert alt["dose_mg_per_kg"] is None and "10 mg/kg/d (10 to 15 mg/kg/d)" in alt["quote"]
    assert p["append"]["sources"][0]["url"] == rb.USTB


def _calc(tmp, calls):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "out=[]\nfor m,a,w,i,p in json.loads(sys.argv[1]):\n"
                "    r = drug_dose(m, a, w, indication=i, pregnant=p)\n"
                "    out.append({'id': r.get('id'), 'error': r.get('error'), 'confirm': bool(r.get('confirm')),"
                " 'choose': [c['use'] for c in r.get('choose') or []]})\n"
                "print(json.dumps(out))\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(calls)], env=env, capture_output=True, text=True)
        assert p.returncode == 0, p.stderr
        return json.loads(p.stdout.strip().splitlines()[-1])


def test_calculator_on_temp_copy():
    base = json.load(open(BASE, encoding="utf-8"))
    errs, tmp = rb.check(base, rb.DRAFT)
    assert not errs
    HR = "HR fixed-dose combination"
    OK = "TB prevention, active TB ruled out"
    calls = [(HR, 0.02, 2.5, OK, None), (HR, 0.5, 4, OK, None), (HR, 0.8, 7.99, OK, None), (HR, 1, 8, OK, None),
             (HR, 3, 12, OK, None), (HR, 5, 16, OK, None), (HR, 7, 24.99, OK, None), (HR, 8, 25, OK, None),
             (HR, 3, 12, "TB prevention", None), (HR, 3, 12, "TB prevention, active TB not ruled out", None),
             (HR, 3, 12, "tuberculosis treatment", None), (HR, 0.02, 4.2, OK, None)]
    r = _calc(tmp, calls)
    ids = [x["id"] for x in r[:8]]
    assert ids == ["hr_fdc_tb_prevention_3hr_child_under4kg", "hr_fdc_tb_prevention_3hr_child_4to7_9kg",
                   "hr_fdc_tb_prevention_3hr_child_4to7_9kg", "hr_fdc_tb_prevention_3hr_child_8to11_9kg",
                   "hr_fdc_tb_prevention_3hr_child_12to15_9kg", "hr_fdc_tb_prevention_3hr_child_16to24_9kg",
                   "hr_fdc_tb_prevention_3hr_child_16to24_9kg", "hr_fdc_tb_prevention_3hr_25to29kg"]
    assert all(not x["error"] for x in r[:8])
    assert r[8]["confirm"] and r[9]["confirm"]          # confirm gate + negation guard
    assert not any(u.startswith("TB prevention") for u in r[10]["choose"])  # treatment never reaches prevention
    assert r[11]["error"]                               # 4.2 kg newborn refused (newborn_ok false from 4 kg)


def _run_validate_only(stored, tmpdir):
    src = open(os.path.join(HERE, "round17_build.py"), encoding="utf-8").read()
    src = src.replace('TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))', "TOOLS = %r" % TOOLS)
    src = src.replace('LIVE_REAL = os.path.join(HERE, "..", "drug_doses.json")',
                      "LIVE_REAL = %r" % os.path.abspath(os.path.join(HERE, "..", "drug_doses.json")))
    script = os.path.join(tmpdir, "round17_build.py")
    open(script, "w", encoding="utf-8").write(src)
    json.dump(stored, open(os.path.join(tmpdir, "round17_draft.json"), "w", encoding="utf-8"), ensure_ascii=False)
    env = dict(os.environ, ROUND17_BASE=os.path.abspath(BASE))
    return subprocess.run([sys.executable, script, "--validate-only"], env=env, capture_output=True, text=True)


def test_validate_only_mismatch_is_error(tmp_path):
    good = json.loads(json.dumps(rb.DRAFT, ensure_ascii=False))
    r = _run_validate_only(good, str(tmp_path))
    assert r.returncode == 0, r.stdout + r.stderr
    bad = copy.deepcopy(good)
    bad["patches"][0]["append"]["field_notes"].append("an extra note")
    r = _run_validate_only(bad, str(tmp_path))
    assert r.returncode == 1 and "differs from the DRAFT" in r.stdout, r.stdout + r.stderr
