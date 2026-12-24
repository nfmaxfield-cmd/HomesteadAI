# round 19 merge (2026-12-24): drug_dose calls on the live module name weight_unit='kg' (round19_migrate_tests.py)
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
import round17_fixes as rf  # noqa: E402

FINAL = json.load(open(os.path.join(HERE, "round17_final_patch.json"), encoding="utf-8"))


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
    # merger round 17: the draft stays the drafter original; the final patch = round17_fixes.fixes(draft)
    built = json.loads(json.dumps(rb.DRAFT, ensure_ascii=False))
    assert json.load(open(os.path.join(HERE, "round17_draft.json"), encoding="utf-8")) == built
    assert json.load(open(os.path.join(HERE, "round17_final_patch.json"), encoding="utf-8")) == \
        json.loads(json.dumps(rf.fixes(built), ensure_ascii=False))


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
                "    r = drug_dose(m, a, w, indication=i, pregnant=p, weight_unit='kg')\n"
                "    out.append({'id': r.get('id'), 'error': r.get('error'), 'confirm': bool(r.get('confirm')),"
                " 'choose': [c['use'] for c in r.get('choose') or []]})\n"
                "print(json.dumps(out))\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(calls)], env=env, capture_output=True, text=True)
        assert p.returncode == 0, p.stderr
        return json.loads(p.stdout.strip().splitlines()[-1])


def test_calculator_on_temp_copy():
    base = json.load(open(BASE, encoding="utf-8"))
    errs, tmp = rb.check(base, FINAL)
    assert not errs
    HR = "HR fixed-dose combination"
    OK = "TB prevention, active TB ruled out"
    # round 18 merge: 0.5 y at 4 kg is now under the WHO -3 SD band (weight check); the band edge is tested at 0.1 y
    calls = [(HR, 0.02, 2.5, OK, None), (HR, 0.1, 4, OK, None), (HR, 0.8, 7.99, OK, None), (HR, 1, 8, OK, None),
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
    # merger round 17, lead ruling 1 (A-F1/B-F3): a 4.2 kg newborn now gets the 4 to 7.9 kg band
    assert r[11]["id"] == "hr_fdc_tb_prevention_3hr_child_4to7_9kg" and not r[11]["error"]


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


# ---------------------------------------------------------------- merger round 17 (lead rulings + vetter fixes)
def _final_tmp():
    base = json.load(open(BASE, encoding="utf-8"))
    errs, tmp = rb.check(base, FINAL)
    assert errs == [] and tmp is not None, errs
    return tmp


def test_final_rulings_applied():
    N = {e["id"]: e for e in FINAL["new_entries"]}
    assert N["hr_fdc_tb_prevention_3hr_child_under4kg"]["newborn_ok"] is True
    assert N["hr_fdc_tb_prevention_3hr_child_4to7_9kg"]["newborn_ok"] is True
    assert all(not N[i]["newborn_ok"] for i in rb.CHILD_IDS[2:])          # larger bands as drafted
    assert any("inference (lead ruling 2026-12-24)" in x for x in N["hr_fdc_tb_prevention_3hr_child_4to7_9kg"]["field_notes"])
    assert not any(x.startswith("newborn_ok false") for x in N["hr_fdc_tb_prevention_3hr_child_4to7_9kg"]["field_notes"])
    u4 = N["hr_fdc_tb_prevention_3hr_child_under4kg"]
    assert "NOT printed (GAP)" in u4["fixed_dose"]                          # ruling 2: GAP kept
    w = " ".join(u4["warnings"])
    assert "ONLY from HR 50/75 dispersible tablets" in w and "This dose IS weight-based" in w
    assert "multiply 2 ml" in w and "how long the made-up solution keeps" in w
    for e in N.values():
        assert e["alternative_doses"][0]["label"].startswith("CDC/NTCA 2020 (adults and children)")
    s = json.dumps(FINAL, ensure_ascii=False)
    assert "Candidate for Verified" not in s and "NOT independent of WHO-PQ" in s
    iso = next(p for p in FINAL["patches"] if p["id"] == "isoniazid_tb_child_under30kg")["append"]
    assert "stoptb.org/node/15449" in iso["sources"][0]["source"] and "mg/kg/day" in iso["sources"][0]["source"]
    assert not any("WHO is a publisher independent of MSF" in x for x in iso["field_notes"])


def test_f7a_newborn_4_2kg_gets_1_tablet():
    r = _calc(_final_tmp(), [("HR fixed-dose combination", 0.02, 4.2, "TB prevention, active TB ruled out", None)])
    assert r[0]["id"] == "hr_fdc_tb_prevention_3hr_child_4to7_9kg" and not r[0]["error"]
    N = {e["id"]: e for e in FINAL["new_entries"]}
    assert "1 dispersible tablet " in N["hr_fdc_tb_prevention_3hr_child_4to7_9kg"]["fixed_dose"]


def test_f7b_under25_never_gets_adult_no_dose_line():
    tmp = _final_tmp()
    T = {e["id"]: e for e in tmp["entries"]}
    OK = "TB prevention, active TB ruled out"
    calls = [("HR fixed-dose combination", a, w, OK, None)
             for a, w in ((0.02, 2.5), (0.3, 4), (1, 8), (3, 12), (5, 16), (7, 24.99))]
    for x in _calc(tmp, calls):
        assert x["id"] and x["id"].startswith("hr_fdc_tb_prevention_3hr_child_"), x
        assert not any("this table has no TB-prevention dose under 25 kg" in h for h in T[x["id"]]["seek_help"])


def test_f7c_nothing_computed_without_maximum():
    for e in FINAL["new_entries"]:
        assert e["dose_mg_per_kg"] is None, e["id"]
        assert all(a["dose_mg_per_kg"] is None for a in e["alternative_doses"]), e["id"]
    for p in FINAL["patches"]:
        assert all(a["dose_mg_per_kg"] is None for a in p["append"].get("alternative_doses", [])), p["id"]


def test_f7d_negated_confirm_on_child_weight():
    r = _calc(_final_tmp(), [("HR fixed-dose combination", 3, 12, "TB prevention, active TB not excluded", None)])
    assert r[0]["confirm"] and not r[0]["id"], r
