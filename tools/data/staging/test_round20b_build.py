"""Tests for round20b_build (drafter round 20b, 2026-12-24). Pattern follows test_round17_build.py.

Run:  cd tools/data/staging && python3 -m pytest -q test_round20b_build.py
"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
_B = os.path.join(HERE, "..", "drug_doses.before_20bmerge.json")
os.environ.setdefault("ROUND20B_BASE", _B if os.path.exists(_B) else os.path.join(HERE, "..", "drug_doses.json"))
BASE = os.environ["ROUND20B_BASE"]
import round20b_build as rb  # noqa: E402

FINAL = json.load(open(os.path.join(HERE, "round20b_final_patch.json"), encoding="utf-8"))


def D(*patches, new=None):
    return {"patches": list(patches), "new_entries": new or []}


def test_shape_guard_refuses_set_and_unknown_keys():
    for bad in ({"id": "TEST-a", "set": {"status": "Verified"}, "append": {"field_notes": ["n"]}},
                {"id": "TEST-a", "remove": ["warnings"], "append": {"field_notes": ["n"]}}):
        assert any("keys not allowed" in e for e in rb.shape_errors(D(bad))), bad
    for bad in ({"id": "TEST-a"}, {"id": "TEST-a", "append": {}}, {"id": "TEST-a", "append": {"field_notes": "x"}}):
        assert rb.shape_errors(D(bad)), bad


def test_append_to_string_field_is_refused():
    t = {"entries": [{"id": "TEST-a", "field_notes": "a string", "sources": []}]}
    tmp, errs = rb.apply_draft(t, D({"id": "TEST-a", "append": {"field_notes": ["n"]}}))
    assert tmp is None and errs


def test_live_changes_detects_edits_not_appends():
    a = {"entries": [{"id": "TEST-a", "warnings": ["w0"], "status": "Provisional"}]}
    b = copy.deepcopy(a); b["entries"][0]["warnings"].append("new")
    assert rb.live_changes(a, b) == []
    b["entries"][0]["warnings"][0] = "edited"
    assert rb.live_changes(a, b)


def test_draft_on_base_is_clean_and_append_only():
    base = json.load(open(BASE, encoding="utf-8"))
    errs, tmp = rb.check(base, FINAL)
    assert errs == [] and tmp is not None, errs
    assert len(tmp["entries"]) == len(base["entries"]) + len(FINAL["new_entries"]) == len(base["entries"]) + 13
    assert rb.live_changes(base, tmp) == []


def test_stored_files_equal_build():
    built = json.loads(json.dumps(rb.DRAFT, ensure_ascii=False))
    assert json.load(open(os.path.join(HERE, "round20b_draft.json"), encoding="utf-8")) == built
    assert FINAL == built  # pre-vet


def test_no_controlled_and_no_benzo_entries():
    for n in FINAL["new_entries"]:
        assert "diazepam" not in json.dumps(n).lower() and "benzodiazepine" not in n["name"].lower()
    assert "excluded: controlled" in FINAL["excluded"]


def test_new_entries_single_source_provisional():
    for n in FINAL["new_entries"]:
        assert n["status"] == "Provisional" and len({s["url"] for s in n["sources"]}) == 1, n["id"]
        assert all(s["date"] == rb.D for s in n["sources"])


def test_unclear_child_penicillin_treatment_not_drafted():
    ids = {n["id"] for n in FINAL["new_entries"]}
    assert "benzylpenicillin_wound_infection_child" not in ids
    a = next(n for n in FINAL["new_entries"] if n["id"] == "benzylpenicillin_wound_infection_adult")
    assert any(x.startswith("DROPPED") for x in a["field_notes"])


def test_calculator_routes():
    base = json.load(open(BASE, encoding="utf-8"))
    _, tmp = rb.check(base, FINAL)
    r = rb.calc_results(tmp, [
        ("oxytocin", 28, 70, "second twin", True), ("oxytocin", 28, 70, "second twin", None),
        ("oxytocin", 28, 70, "heavy bleeding after birth", True),
        ("silver sulfadiazine", 0.1, 4.5, "burns", None), ("silver sulfadiazine", 0.3, 6, "burns", None),
        ("VariZIG", 28, 70, "chickenpox exposure", None),
        ("metronidazole", 16, 90, "wound at high risk of infection", None),
        ("metronidazole", 16, 80, "wound infection", None),
        ("Benzylpenicillin", 8, 25, "wound infection", None),
        ("Benzylpenicillin", 30, 70, "leptospirosis", None),
        ("zinc", 2, 12, "diarrhoea", None)])
    assert r[0]["id"] == "oxytocin_labour_second_twin" and not r[0].get("error")
    assert r[1].get("error")                                          # pregnancy_only
    assert "second twin" not in [c["use"] for c in r[2]["choose"]]   # bleeding never reaches the twin entry
    assert r[3].get("error") and not r[4].get("error")               # under 2 months refused
    assert r[5].get("error")
    assert "capped at the maximum single dose of 1500 mg" in r[6]["arithmetic"]
    assert "capped at the maximum single dose of 500 mg" in r[7]["arithmetic"]
    assert r[8].get("error")                                         # child penicillin treatment: no entry
    assert r[9]["id"] == "benzylpenicillin_leptospirosis_adult"      # existing use unchanged
    assert any(o["label"].startswith("MSF Acute diarrhoea: 20 mg") and o["applies"] for o in r[10]["other_doses"])
