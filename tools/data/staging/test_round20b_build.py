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
    # merger round 20b (vetter A O9): FINAL is no longer the pre-vet draft; it is DRAFT + the lead's vet fixes
    assert FINAL == json.loads(json.dumps(rb.build_final(rb.DRAFT), ensure_ascii=False))
    assert FINAL != built


def test_no_controlled_and_no_benzo_entries():
    for n in FINAL["new_entries"]:
        assert "diazepam" not in json.dumps(n).lower() and "benzodiazepine" not in n["name"].lower()
    assert "excluded: controlled" in FINAL["excluded"]


def test_new_entries_single_source_provisional():
    for n in FINAL["new_entries"]:
        hosts = {s["url"].split("/")[2] for s in n["sources"]}
        assert n["status"] == "Provisional" and len(hosts) == 1, n["id"]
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
        ("oxytocin", 28, 70, "oxytocin_labour_second_twin", True), ("oxytocin", 28, 70, "oxytocin_labour_second_twin", None),
        ("oxytocin", 28, 70, "heavy bleeding after birth", True),
        ("silver sulfadiazine", 0.1, 4.5, "burns", None), ("silver sulfadiazine", 0.3, 6, "burns", None),
        ("VariZIG", 28, 70, "chickenpox exposure", None),
        ("metronidazole", 16, 90, "metronidazole_wound_prophylaxis_child", None),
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


# ------------------------------------------------------------------ merger round 20b: one test per lead ruling
def _tmp():
    base = json.load(open(BASE, encoding="utf-8"))
    errs, tmp = rb.check(base, FINAL)
    assert not errs, errs
    return tmp


def _new(i):
    return next(n for n in FINAL["new_entries"] if n["id"] == i)


def _patch(i):
    return next(p for p in FINAL["patches"] if p["id"] == i)["append"]


def _no_dose(r, i):
    return r.get("error") or r.get("confirm") or r.get("choose") or r.get("id") != i


SUPP = ("cefalexin_pyelonephritis_suppression_pregnancy", "nitrofurantoin_pyelonephritis_suppression_pregnancy")
TWIN = "oxytocin_labour_second_twin"


def test_suppression_never_returned_as_treatment():  # A R1 / B1
    calls = []
    for med in ("cefalexin", "nitrofurantoin"):
        for ind in ("pyelonephritis", "kidney infection", "pyelonephritis treatment", "after kidney infection",
                    "treat kidney infection"):
            for preg in (None, False, True):
                calls.append((med, 30, 70, ind, preg))
        calls.append((med, 14, 50, "kidney infection", None))
    for c, r in zip(calls, rb.calc_results(_tmp(), calls)):
        assert all(_no_dose(r, i) for i in SUPP), (c, r.get("id"))
        assert "dose_mg" not in r and not r.get("fixed_dose"), c


def test_suppression_by_id_needs_pregnant_true():
    calls = [("cefalexin", 30, 70, SUPP[0], True), ("cefalexin", 30, 70, SUPP[0], False),
             ("nitrofurantoin", 30, 70, SUPP[1], True), ("nitrofurantoin", 30, 70, SUPP[1], None)]
    r = rb.calc_results(_tmp(), calls)
    assert r[0]["id"] == SUPP[0] and not r[0].get("error")
    assert r[2]["id"] == SUPP[1] and not r[2].get("error")
    assert r[1].get("error") and r[3].get("error")


def test_suppression_text():  # A R2/R3, B4
    for i in SUPP:
        e = _new(i)
        assert e["pregnancy_only"] is True and e["min_age_years"] == 12
        cc = e["confirm_condition"]
        assert cc["keywords"] == ["suppress", "prevent"] and set(cc["excluded_if_any_word"]) == {"treatment", "treat", "treating"}
        assert "ampicillin and gentamicin" in cc["question"]
        assert e["warnings"][0].startswith("NOT treatment of an active kidney infection")
        assert "Women who have pyelonephritis or have had more than one UTI may require suppressive therapy" in e["fixed_dose"]
        assert "during labor and delivery" in e["sources"][0]["quote"]
        assert any("CHOSEN" in f and "min_age_years 12" in f for f in e["field_notes"])
    n = _new(SUPP[1])
    txt = " ".join(n["contraindications"])
    assert "at term, during labor and delivery, or when the onset of labor is imminent" in txt
    assert "G6PD" in txt and "neonatal jaundice" in txt
    for k in ("ceftriaxone_pyelonephritis_adult", "amoxicillin_clavulanate_pyelonephritis_40kg",
              "cefixime_pyelonephritis_adult"):
        a = _patch(k)
        assert "during labor and delivery" in a["sources"][0]["quote"]
        assert "prints no drug names" not in a["field_notes"][0] and "names IV options" in a["field_notes"][0]  # B5


def test_twin_not_returned_without_confirmation():  # B2
    calls = [("oxytocin", 28, 70, "labour", True), ("oxytocin", 28, 70, "no second twin", True),
             ("oxytocin", 28, 70, "second twin", True), ("oxytocin", 28, 70, "labour induction", True),
             ("oxytocin", 28, 70, "second twin bleeding", True), ("oxytocin", 28, 70, TWIN, True),
             ("oxytocin", 5, 20, TWIN, True), ("oxytocin", 28, 70, "second twin, contractions stopped", True),
             ("oxytocin", 28, 70, "second twin, contractions stopped", None)]
    r = rb.calc_results(_tmp(), calls)
    for x in r[:5]:
        assert _no_dose(x, TWIN) and not (x.get("id") == TWIN and x.get("fixed_dose")), x
    assert r[2]["confirm"][0]["id"] == TWIN and "No contractions 15 minutes" in r[2]["confirm"][0]["question"]
    assert r[5]["id"] == TWIN and not r[5].get("error")
    assert r[6].get("error")  # chosen min age 12
    assert r[7]["id"] == TWIN and not r[7].get("error") and r[7].get("fixed_dose")  # genuine confirm doses
    assert r[8].get("error")  # pregnancy_only


def test_twin_text():  # A R4-R6, O1-O3, B6
    e = _new(TWIN)
    t = json.dumps(e, ensure_ascii=False)
    assert e["min_age_years"] == 12 and e["pregnancy_only"] is True
    assert any(w.startswith("inference") and "60 drops/minute" in w and "As for labour induction" in w for w in e["warnings"])
    assert "In the event of foetal distress, uterine hyperkinesia (more than 5 contractions in 10 minutes) or uterine hypertony (absence of uterine relaxation): stop the oxytocin." in t
    for q in ("Prior single low transverse caesarean section.", "Grand multiparity (5 deliveries or more).",
              "Overdistended uterus.", "These factors increase the risk of uterine rupture.",
              "Never administer oxytocin for active management of the third stage of labour before the second twin is delivered.",
              "i.e. 15 milli-units per minute", "15 to 30 minutes", "should not exceed 30 minutes"):
        assert q in t, q
    assert "Which women MSF counts as high-risk was not read" not in t and "vetters re-open)" not in t
    assert any("neither ranked" in d and "15 to 30 minutes" in d for d in e["disagreements"])


def test_verified_pph_keeps_status_and_tags_twin_warning():  # C5, O1
    tmp = _tmp()
    T = {e["id"]: e for e in tmp["entries"]}
    assert T["oxytocin_pph_prevention"]["status"] == "Verified"
    for k in ("oxytocin_pph_prevention", "oxytocin_pph_treatment"):
        w = _patch(k)["warnings"][0]
        assert "single publisher (MSF), not part of the Verified basis" in w and "Never administer oxytocin" in w


def test_who_prophylaxis_list_and_metronidazole_needs_wound():  # A R7, B O5
    for k in ("benzylpenicillin_wound_prophylaxis_adult", "benzylpenicillin_wound_prophylaxis_child",
              "metronidazole_wound_prophylaxis_adult", "metronidazole_wound_prophylaxis_child"):
        t = json.dumps(_new(k), ensure_ascii=False)
        assert "high risk anatomical sites such as hand or foot. etc." in t and "returned as paraphrase" not in t
    calls = [("metronidazole", 30, 70, "prophylaxis", None), ("metronidazole", 16, 90, "prophylaxis", None),
             ("metronidazole", 30, 70, "metronidazole_wound_prophylaxis_adult", None)]
    r = rb.calc_results(_tmp(), calls)
    assert r[0].get("confirm") and r[1].get("confirm") and not r[0].get("fixed_dose")
    assert r[2]["id"] == "metronidazole_wound_prophylaxis_adult" and r[2]["adult_dose_mg"] == 1500


def test_vzig_full_minimum_sentence_text_only():  # A R8
    e = _new("varicella_zoster_immune_globulin_pregnancy")
    t = json.dumps(e, ensure_ascii=False)
    assert "125 IU (one vial) for patients weighing 2.1–10.0 kg" in t and "supplied in 125-IU vials" in t
    assert e["dose_mg_per_kg"] is None and e["adult_dose_mg"] is None and e["min_age_years"] == 12


def test_nhs_unverified_tagged_not_deleted():  # B3
    a = _patch("prednisolone_allergic_inflammatory")
    t = json.dumps(a, ensure_ascii=False)
    assert "blue steroid treatment card" in t and t.count("[unverified: not on page re-read 2026-12-24]") >= 3
    assert "you may be given a card to carry with you" in t and "more than 2 weeks" in t
    assert "Page last reviewed: 14 October 2026" in t
    assert "now has two publishers (MSF, NHS)" not in t


def test_zinc_six_month_edge():  # zinc ruling
    a = _patch("zinc_oral_diarrhoea_child")
    assert "(main)" not in a["disagreements"][0]
    r = rb.calc_results(_tmp(), [("zinc", 0.5, 7, "diarrhoea", None), ("zinc", 0.4, 6, "diarrhoea", None)])
    msf = lambda x: {o["label"][:40]: o["applies"] for o in x.get("other_doses") or []}
    assert msf(r[0])["MSF Acute diarrhoea: under 6 months 10 m"] is False
    assert msf(r[0])["MSF Acute diarrhoea: 20 mg once daily fo"] is True
    assert any(d["label"].startswith("MSF Acute diarrhoea: under 6 months") for d in r[1]["doses"])
