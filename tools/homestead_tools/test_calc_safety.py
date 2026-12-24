# round 19 merge (2026-12-24): drug_dose calls on the live module name weight_unit='kg' (round19_migrate_tests.py)
"""Tests for calc_safety.drug_dose using FAKE test data only.

Run:  PYTHONPATH=tools python3 tools/homestead_tools/test_calc_safety.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["HOMESTEAD_TOOLDATA"] = os.path.join(HERE, "test_data")

from homestead_tools import calc_safety as cs  # noqa: E402
from homestead_tools.calc_safety import drug_dose  # noqa: E402


def test_data_is_fake():
    t = cs.load_table()
    assert t["entries"], "test data missing"
    for e in t["entries"]:
        assert e["id"].startswith("TEST-"), e["id"]
        assert e["name"] in ("testamol", "testacillin", "testpreg"), e["name"]


def test_name_and_alt_names():
    a = drug_dose("testamol", 10, 30, indication="fever", route="Oral", weight_unit='kg')
    b = drug_dose("  TestAMOL ", 10, 30, indication="fever", route="Oral", weight_unit='kg')
    c = drug_dose("test a mol", 10, 30, indication="fever", route="Oral", weight_unit='kg')
    d = drug_dose("TM-BRAND", 10, 30, indication="fever", route="Oral", weight_unit='kg')
    for r in (a, b, c, d):
        assert r.get("id") == "TEST-testamol-oral", r
    assert "error" in drug_dose("nothingamol", 10, 30, weight_unit='kg')


def test_route_filter():
    r = drug_dose("testamol", 10, 30, indication="fever", route="rectal", weight_unit='kg')
    assert r["id"] == "TEST-testamol-rectal", r
    r = drug_dose("testamol", 10, 30, indication="fever", route="IV", weight_unit='kg')
    assert "error" in r and "Listed routes" in r["error"], r
    # no route: oral and rectal share a use -> must choose
    r = drug_dose("testamol", 10, 30, indication="fever", weight_unit='kg')
    assert "choose" in r and {c["route"] for c in r["choose"]} == {"oral", "rectal"}, r
    r = drug_dose("testamol", 10, 30, indication="fever or pain", weight_unit='kg')
    assert "choose" in r, r  # two routes for the same use


def test_choose_list_radiation_first():
    r = drug_dose("testamol", 10, 30, route="oral", weight_unit='kg')
    assert "choose" in r, r
    assert "radiation" in r["choose"][0]["use"].lower(), r["choose"]
    r = drug_dose("testacillin", 10, 30, weight_unit='kg')
    assert "choose" in r and len(r["choose"]) >= 4, r
    uses = {c["use"] for c in r["choose"]}
    assert "bladder infection in women" in uses and "ear infection" in uses
    # 'bladder infection' matches two different main uses -> choose
    r = drug_dose("testacillin", 3, 14, indication="bladder infection", weight_unit='kg')
    assert "choose" in r and len(r["choose"]) == 2, r


def test_exact_id_match():
    r = drug_dose("testacillin", 3, 14, indication="TEST-testacillin-bladder-women", weight_unit='kg')
    assert r["id"] == "TEST-testacillin-bladder-women", r


def test_whole_word_fallback():
    r = drug_dose("testacillin", 30, 70, indication="malaria prevention", weight_unit='kg')
    assert "error" in r and "No vetted testacillin entry for 'malaria prevention'" in r["error"], r
    assert "Listed uses" in r["error"]
    r = drug_dose("testacillin", 30, 70, indication="prevention after a tick bite", weight_unit='kg')
    assert r.get("id") == "TEST-testacillin-tick", r
    r = drug_dose("testacillin", 30, 70, indication="bladder infection in men", weight_unit='kg')
    assert r.get("id") == "TEST-testacillin-bladder-men", r
    r = drug_dose("testacillin", 30, 70, indication="men with bladder infection", weight_unit='kg')
    assert r.get("id") == "TEST-testacillin-bladder-men", r
    r = drug_dose("testacillin", 3, 14, indication="women's bladder infection", weight_unit='kg')
    assert r.get("id") == "TEST-testacillin-bladder-women", r
    # women entry must never be picked for men, even when men entry is the only one tried
    t = cs.load_table()
    only_women = [e for e in t["entries"] if e["id"] == "TEST-testacillin-bladder-women"]
    assert cs._match_indication(only_women, "bladder infection in men") == []
    assert cs._match_indication(only_women, "men bladder infection") == []
    # ids are not scored in fallback
    assert cs._match_indication(only_women, "testacillin bladder") == []
    # stopwords only -> no match
    assert cs._match_indication(t["entries"], "dose for child") == []


def test_dose_arithmetic_and_caps():
    r = drug_dose("testamol", 10, 30, indication="TEST-testamol-oral", weight_unit='kg')
    d = r["dose"]
    assert d["mg_low"] == 300 and d["mg_high"] == 450, d
    assert "10-15 mg/kg x 30 kg = 300-450 mg" in r["arithmetic"], r["arithmetic"]
    assert d["capped_at_max_single_dose"] is False
    # single-dose cap: 15 x 80 = 1200 -> 1000
    r = drug_dose("testamol", 30, 80, indication="TEST-testamol-oral", weight_unit='kg')
    assert r["dose"]["mg_high"] == 1000 and r["dose"]["mg_low"] == 800, r["dose"]
    assert r["dose"]["capped_at_max_single_dose"] is True
    assert "capped" in r["arithmetic"]
    # daily: 1000 x 4 = 4000 vs min(4000, 50*80=4000) -> ok
    assert r["dose"]["daily_limit_reached"] is False, r["dose"]
    # daily per-kg cap: 15 x 30 = 450 x 4 = 1800 > 50*30 = 1500
    r = drug_dose("testamol", 10, 30, indication="TEST-testamol-oral", weight_unit='kg')
    assert r["dose"]["max_daily_mg_for_this_person"] == 1500
    assert r["dose"]["daily_limit_reached"] is True and "1500" in r["dose"]["daily_limit_note"]
    # daily mg cap: weight 100 -> per-kg 5000, max_daily_mg 4000 wins
    r = drug_dose("testamol", 30, 100, indication="TEST-testamol-oral", weight_unit='kg')
    assert r["dose"]["max_daily_mg_for_this_person"] == 4000


def test_ml_and_tablets():
    r = drug_dose("testamol", 10, 30, indication="TEST-testamol-oral", strength_per_ml=20, weight_unit='kg')
    assert r["dose"]["give_ml"] == [15.0, 22.5], r["dose"]
    # 40 kg: 400-600 mg, 500 mg tablet -> 0.8 -> 0.5, 1.2 -> 1.0
    r = drug_dose("testamol", 12, 40, indication="TEST-testamol-oral", strength_mg=500, weight_unit='kg')
    assert r["dose"]["give_tablets"] == [0.5, 1.0], r["dose"]
    assert r["dose"]["tablet_mg"] == [250, 500]
    assert "rounded DOWN to the nearest half tablet" in r["arithmetic"]
    # tablet too strong
    r = drug_dose("testamol", 1, 10, indication="TEST-testamol-oral", strength_mg=500, weight_unit='kg')
    assert r["dose"]["give_tablets"][1] == 0 and "too strong" in r["dose"]["tablet_note"]


def test_always_included_fields():
    r = drug_dose("testamol", 10, 30, indication="TEST-testamol-oral", weight_unit='kg')
    for k in ("status", "warnings", "contraindications", "seek_help", "disagreements", "sources"):
        assert k in r, k
    assert r["sources"][0]["url"]


def test_other_doses_listed():
    r = drug_dose("testamol", 10, 30, indication="TEST-testamol-oral", weight_unit='kg')
    od = r["other_doses"]
    assert len(od) == 2
    assert od[0]["applies"] is True and od[0]["mg_low"] == 600 and od[0]["mg_high"] == 600
    assert od[1]["applies"] is False and "12" in od[1]["not_for_this_person"]
    # alternative uses its own cap (900), not the main one
    r = drug_dose("testamol", 30, 80, indication="TEST-testamol-oral", weight_unit='kg')
    assert r["other_doses"][0]["mg_high"] == 900


def test_over_max_edge():
    assert cs._over_max(5.995, 5.99) is False
    assert cs._over_max(5.99, 5.99) is False
    assert cs._over_max(6.0, 5.99) is True
    assert cs._over_max(5.5, 5.5) is False
    assert cs._over_max(5.51, 5.5) is True
    assert cs._over_max(10, None) is False
    r = drug_dose("testacillin", 5.995, 20, indication="TEST-testacillin-bladder-women", weight_unit='kg')
    assert "dose" in r, r
    r = drug_dose("testacillin", 6.0, 20, indication="TEST-testacillin-bladder-women", weight_unit='kg')
    assert "error" in r and "above age" in r["error"], r


def test_min_age():
    r = drug_dose("testacillin", 0.5, 7, indication="TEST-testacillin-bladder-women", weight_unit='kg')
    assert "error" in r and "under age" in r["error"], r


def test_max_weight_and_sibling_pointer():
    r = drug_dose("testacillin", 14, 50, indication="TEST-testacillin-ear-child", weight_unit='kg')
    assert "error" in r and "under 40 kg" in r["error"], r
    assert "Another vetted entry covers this age and weight" in r["error"]
    assert [s["id"] for s in r["use_instead"]] == ["TEST-testacillin-ear-adult"]
    # exactly at max_weight is excluded
    r = drug_dose("testacillin", 14, 40, indication="TEST-testacillin-ear-child", weight_unit='kg')
    assert "use_instead" in r, r
    # by main use, the covering entry is chosen automatically
    r = drug_dose("testacillin", 14, 50, indication="ear infection", weight_unit='kg')
    assert r["id"] == "TEST-testacillin-ear-adult", r
    assert r["dose"]["mg_high"] == 500  # 10 x 50 capped at 500
    r = drug_dose("testacillin", 3, 14, indication="ear infection", weight_unit='kg')
    assert r["id"] == "TEST-testacillin-ear-child", r
    # no sibling covers -> plain error with seek_help
    r = drug_dose("testacillin", 0.2, 5, indication="ear infection", weight_unit='kg')
    assert "error" in r and "use_instead" not in r and r["seek_help"], r


def test_covers_outside_main():
    r = drug_dose("testacillin", 0.5, 7, indication="wound infection", weight_unit='kg')
    assert r.get("main_dose_withheld") and "under age 1" in r["main_dose_withheld"], r
    assert r["sources_disagree_on_limit"] == cs.SOURCES_DISAGREE_TEXT
    assert "stricter" not in r["sources_disagree_on_limit"].lower()
    assert len(r["doses"]) == 1 and r["doses"][0]["label"].startswith("TEST source B")
    assert r["doses"][0]["mg_low"] == 56
    assert "dose" not in r
    # alternative's own limits respected: newborn below alt min age -> error
    r = drug_dose("testacillin", 0.02, 3.5, indication="wound infection", weight_unit='kg')
    assert "error" in r and "doses" not in r, r
    # main covers -> main dose, alternative B not for this person (over 0.99 -> under 1)
    r = drug_dose("testacillin", 2, 12, indication="wound infection", weight_unit='kg')
    assert r["dose"]["mg_low"] == 120
    assert r["other_doses"][0]["applies"] is False
    assert r["other_doses"][1]["applies"] is True


def test_adult_only_fixed_dose():
    r = drug_dose("testacillin", 17.9, 60, indication="tick bite", weight_unit='kg')
    assert "error" in r and "adult-only" in r["error"], r
    r = drug_dose("testacillin", 18, 60, indication="tick bite", weight_unit='kg')
    assert r.get("fixed_dose", "").startswith("adult"), r
    assert r["dose"]["mg_high"] == 200 and r["adult_dose_mg"] == 200


def test_newborn_refusal():
    r = drug_dose("testamol", 0.05, 3.5, indication="TEST-testamol-oral", weight_unit='kg')
    assert "error" in r and "Newborn" in r["error"], r
    r = drug_dose("testamol", 0.1, 4, indication="TEST-testamol-oral", weight_unit='kg')
    assert "dose" in r, r
    # newborn_ok entry allowed
    r = drug_dose("testamol", 0.01, 3.5, indication="radiation", weight_unit='kg')
    assert r["id"] == "TEST-testamol-radiation" and "dose" in r, r
    # min_age set replaces newborn rule (rectal min 0.25 -> refused by min age, not newborn text)
    r = drug_dose("testamol", 0.05, 3.5, indication="fever", route="rectal", weight_unit='kg')
    assert "error" in r and "under age" in r["error"], r


def test_bad_input():
    assert "error" in drug_dose("testamol", "x", 30, weight_unit='kg')
    assert "error" in drug_dose("testamol", 5, 0, weight_unit='kg')


def test_frequency_parsing():
    f = cs._doses_per_day
    assert f({"frequency": "every 6 hours"}) == [4, 4]
    assert f({"frequency": "every 4-6 hours"}) == [4, 6]
    assert f({"frequency": "twice a day"}) == [2, 2]
    assert f({"frequency": "3 times a day"}) == [3, 3]
    assert f({"frequency": "once"}) == [1, 1]
    assert f({"frequency": "as needed"}) is None
    assert f({"doses_per_day": [2, 3]}) == [2, 3]


if __name__ == "__main__":
    n = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            n += 1
            print("ok", name)
    print("%d tests passed" % n)


def test_frequency_daily_forms():
    """'twice daily' and 'N times daily' were read as once a day (found by med vet 2026-12-17)."""
    from homestead_tools.calc_safety import _doses_per_day as d
    assert d({"frequency": "twice daily"}) == [2.0, 2.0]
    assert d({"frequency": "3 times daily"}) == [3.0, 3.0]
    assert d({"frequency": "2 or 3 times daily"}) == [2.0, 3.0]
    assert d({"frequency": "3-4 times a day"}) == [3.0, 4.0]
    assert d({"frequency": "once daily"}) == [1.0, 1.0]
    print("frequency daily forms ok")


if __name__ == "__main__":
    test_frequency_daily_forms()


def test_small_dose_rounding():
    """Small doses must not round to 0 or up (vet B 2026-12-17: 3 kg newborn epinephrine showed 0.0 mg)."""
    from homestead_tools.calc_safety import _r_mg, _floor_ml
    assert _r_mg(0.03) == 0.03 and _r_mg(0.075) == 0.075 and _r_mg(14.06) == 14.1
    assert _floor_ml(0.075) == 0.07 and _floor_ml(0.03) == 0.03 and _floor_ml(2.37) == 2.3
    print("small dose rounding ok")


if __name__ == "__main__":
    test_small_dose_rounding()


def test_pregnancy_only_refuses_unless_pregnant():
    for age, w in [(1, 10), (5, 18), (30, 60)]:
        r = drug_dose("testpreg", age, w, indication="TEST-pregonly", weight_unit='kg')
        assert "error" in r and "pregnancy" in r["error"].lower(), r
        assert "doses" not in r
    r = drug_dose("testpreg", 30, 60, indication="TEST-pregonly", pregnant=True, weight_unit='kg')
    assert "error" not in r, r


def test_avoid_in_pregnancy_warns_when_pregnant():
    r = drug_dose("testpreg", 30, 60, indication="TEST-avoidpreg", pregnant=True, weight_unit='kg')
    assert "error" not in r and "pregnancy_warning" in r, r
    r = drug_dose("testpreg", 30, 60, indication="TEST-avoidpreg", weight_unit='kg')
    assert "error" not in r and "pregnancy_warning" not in r, r


def test_small_daily_totals_not_rounded_away():
    assert cs._r_mg(0.15) == 0.15 and cs._r_mg(0.075) == 0.075


def test_sibling_pointer_counts_alternatives():
    # round 18 merge: 1.5 kg at 0.008 y is under the WHO -3 SD band, so the weight is confirmed (preterm newborn)
    r = drug_dose("testpreg", 0.008, 1.5, indication="TEST-nb-late", weight_confirmed=True, weight_unit='kg')
    assert "use_instead" in r and any(x["id"] == "TEST-nb-early" for x in r["use_instead"]), r


def test_frequency_weekly_forms():
    """'once a week' was read as once a day (found by round 8a writer 2026-12-23)."""
    from homestead_tools.calc_safety import _doses_per_day as d
    assert d({"frequency": "once a week"}) is None
    assert d({"frequency": "once weekly for 3 weeks"}) is None
    assert d({"frequency": "twice daily for 2 weeks"}) == [2.0, 2.0]
    assert d({"frequency": "once daily for 6 months"}) == [1.0, 1.0]
    assert d({"frequency": "every 8 hours for 1 week"}) == [3.0, 3.0]


def test_confirm_condition_gate():
    """Condition-only entries (e.g. severe allergy) ask before dosing (added 2026-12-23). Fake data only."""
    import copy
    real = cs.load_table
    t = copy.deepcopy(real())
    e = next(x for x in t["entries"] if x["name"] == "testacillin")
    e["confirm_condition"] = {"keywords": ["allerg"], "question": "Severe allergy?"}
    t["entries"] = [e]
    cs.load_table = lambda path=None: t
    try:
        r = drug_dose("testacillin", 10, 30, weight_unit='kg')
        assert "confirm" in r and "doses" not in r, r
        r = drug_dose("testacillin", 10, 30, indication="allergy " + e["indication"], weight_unit='kg')
        r2 = drug_dose("testacillin", 10, 30, indication=e["id"], weight_unit='kg')
        assert "confirm" not in r2, r2
    finally:
        cs.load_table = real


def test_refusal_names_all_matched_entries():
    """When several entries share a use and none covers the person, the refusal names every
    entry's limits, nearest first (fixed 2026-12-23, round 10 vets A and B: newborn lactulose
    said 'not covered under age 15'; macrogol at 12 named the infant entry). Fake data only."""
    import copy
    real = cs.load_table
    t = copy.deepcopy(real())
    base = next(x for x in t["entries"] if x["id"] == "TEST-testacillin-wound")
    def mk(id_, **lim):
        e = copy.deepcopy(base)
        e.update(id=id_, indication="TEST bowel use: band", alternative_doses=[],
                 min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None,
                 newborn_ok=False, adult_dose_mg=None, adult_dose=None, fixed_dose=None)
        e.update(lim)
        return e
    t["entries"] = [mk("TEST-bowel-adult", min_age_years=15),
                    mk("TEST-bowel-infant", min_age_years=0.083, max_age_years=0.99),
                    mk("TEST-bowel-child", min_age_years=1, max_age_years=11.99),
                    mk("TEST-bowel-under1", max_age_years=0.99)]
    cs.load_table = lambda path=None: t
    try:
        r = drug_dose("testacillin", 0.02, 3.5, indication="TEST bowel use", weight_unit='kg')
        assert "error" in r and "No vetted dose covers this person" in r["error"], r
        assert r["id"] != "TEST-bowel-adult", r
        assert r["id"] in ("TEST-bowel-infant", "TEST-bowel-under1"), r
        assert "under age 15" not in r["error"].split("Others:")[0], r
        assert {c["id"] for c in r["checked_entries"]} == {e["id"] for e in t["entries"]}
        assert r["checked_entries"][-1]["id"] == "TEST-bowel-adult"
        assert "age 15 years and over" in r["error"]
        r = drug_dose("testacillin", 12, 40, indication="TEST bowel use", weight_unit='kg')
        assert r["id"] == "TEST-bowel-child", r
        assert "above age 11.99" in r["error"].split("Others:")[0], r
        # one entry covers -> dose as before
        r = drug_dose("testacillin", 5, 18, indication="TEST bowel use", weight_unit='kg')
        assert r["id"] == "TEST-bowel-child" and "dose" in r, r
        # a single matched entry keeps the old message
        r = drug_dose("testacillin", 0.5, 7, indication="TEST-bowel-child", weight_unit='kg')
        assert r["error"].startswith("Not covered under age 1 years"), r
        assert "checked_entries" not in r
    finally:
        cs.load_table = real


def test_first_call_takes_entry_whose_alternative_covers():
    """Lead decision round 13 (vetter B C1, 2026-12-24): when several entries share a use and no
    MAIN dose covers the person, the first entry whose covers_outside_main alternative covers
    them is chosen, so that dose comes on the first call (before: only use_instead). A main
    dose that covers still wins. Fake data only (mirrors the age-gated WHO 25-<30 kg TB entry)."""
    import copy
    real = cs.load_table
    t = copy.deepcopy(real())
    base = next(x for x in t["entries"] if x["id"] == "TEST-testacillin-wound")
    alt0 = copy.deepcopy(base["alternative_doses"][0])

    def mk(id_, alts=(), **lim):
        e = copy.deepcopy(base)
        e.update(id=id_, indication="TEST band use: phase", alternative_doses=list(alts),
                 min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None,
                 newborn_ok=False, adult_dose_mg=None, adult_dose=None, fixed_dose="TEST main " + id_)
        e.update(lim)
        return e

    def alt(label, cover, **lim):
        a = copy.deepcopy(alt0)
        a.update(label=label, dose_mg_per_kg=None, fixed_dose="TEST alt " + label, covers_outside_main=cover,
                 min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None)
        a.update(lim)
        return a

    t["entries"] = [
        mk("TEST-band-30to34", [alt("WHO child", False, max_age_years=19.99)], min_weight_kg=30, max_weight_kg=35),
        mk("TEST-band-25to29", [alt("MSF any age", True, min_weight_kg=25, max_weight_kg=30)],
           min_weight_kg=25, max_weight_kg=30, max_age_years=19.99),
        mk("TEST-band-35", [], min_weight_kg=35)]
    cs.load_table = lambda path=None: t
    try:
        for age in (20, 40):
            for w in (25, 27, 29.99):
                r = drug_dose("testacillin", age, w, indication="TEST band use", weight_unit='kg')
                assert r.get("id") == "TEST-band-25to29", r
                assert "error" not in r and "use_instead" not in r, r
                assert "above age 19.99" in r["main_dose_withheld"], r
                assert r["sources_disagree_on_limit"] == cs.SOURCES_DISAGREE_TEXT
                assert [d["label"] for d in r["doses"]] == ["MSF any age"], r
                assert "dose" not in r and "fixed_dose" not in r, r
                # the explicit id gives the same answer
                r2 = drug_dose("testacillin", age, w, indication="TEST-band-25to29", weight_unit='kg')
                assert r2["doses"] == r["doses"] and r2["main_dose_withheld"] == r["main_dose_withheld"]
        # under 20: unchanged, main dose with the alternative shown alongside
        for age in (15, 19, 19.995):
            r = drug_dose("testacillin", age, 27, indication="TEST band use", weight_unit='kg')
            assert r["id"] == "TEST-band-25to29" and r["fixed_dose"] == "TEST main TEST-band-25to29", r
            assert "main_dose_withheld" not in r and r["other_doses"][0]["applies"] is True, r
        # a covering main dose still wins over an alternative that covers
        for age in (15, 40):
            r = drug_dose("testacillin", age, 32, indication="TEST band use", weight_unit='kg')
            assert r["id"] == "TEST-band-30to34" and r["fixed_dose"] == "TEST main TEST-band-30to34", r
        # nobody covers (main or alternative): the multi-entry refusal as before
        r = drug_dose("testacillin", 40, 20, indication="TEST band use", weight_unit='kg')
        assert "No vetted dose covers this person" in r["error"] and "checked_entries" in r, r
    finally:
        cs.load_table = real


# ---------------------------------------------------------------- round 14 regression (LIVE table)
# These read the real tools/data/drug_doses.json (not the fake test data) because they pin the merged
# round-14 WHO-PQ TB090 alternatives on the adult TB tablet entries (merge 2026-12-24, vetters A and B).
LIVE_TABLE = os.path.join(os.path.dirname(HERE), "data", "drug_doses.json")
HRZE_GENERIC = ("HRZE fixed-dose combination", "tuberculosis intensive phase fixed-dose combination")


def _live_hrze(age, weight):
    real = cs.load_table
    live = real(LIVE_TABLE)
    cs.load_table = lambda path=None: live
    try:
        return drug_dose(HRZE_GENERIC[0], age, weight, indication=HRZE_GENERIC[1], weight_unit='kg')
    finally:
        cs.load_table = real


def _pq(r):
    return [d for d in r.get("other_doses", []) if d["label"].startswith("WHO-PQ TB090")]


def test_r14_adult_27kg_gets_two_covering_doses():
    for age in (20, 40):
        r = _live_hrze(age, 27)
        assert r["id"] == "hrze_fdc_tb_intensive_25to29kg", r
        assert "error" not in r and "use_instead" not in r, r
        assert "above age 19.99" in r["main_dose_withheld"], r
        labels = [d["label"] for d in r["doses"]]
        assert len(labels) == 2, labels
        assert labels[0].startswith("MSF/PIH Appendix 13") and labels[1].startswith("WHO-PQ TB090"), labels


def test_r14_age40_32kg_who_pq_applies():
    r = _live_hrze(40, 32)
    assert r["id"] == "hrze_fdc_tb_intensive_30to34kg" and "fixed_dose" in r, r
    pq = _pq(r)
    assert len(pq) == 1 and pq[0]["applies"] is True, pq


def test_r14_age40_60kg_not_applying_65kg_applying():
    r = _live_hrze(40, 60)
    assert r["id"] == "hrze_fdc_tb_intensive_55kg", r
    pq = _pq(r)
    assert len(pq) == 1 and pq[0]["applies"] is False, pq  # 55-<65 kg: WHO-PQ 4 = MSF/PIH 4, recorded as a warning
    r = _live_hrze(40, 65)
    assert r["id"] == "hrze_fdc_tb_intensive_55kg", r
    pq = _pq(r)
    assert len(pq) == 1 and pq[0]["applies"] is True, pq


# ---------------------------------------------------------------- round 15 regression (LIVE table)
# Pin the merged round-15 WHO-PQ TB068/TB085 HR 75/150 continuation alternatives (merge 2026-12-24, vetters A and B).
HR_GENERIC = ("HR fixed-dose combination", "tuberculosis continuation phase fixed-dose combination")


def _live_hr(age, weight):
    real = cs.load_table
    live = real(LIVE_TABLE)
    cs.load_table = lambda path=None: live
    try:
        return drug_dose(HR_GENERIC[0], age, weight, indication=HR_GENERIC[1], weight_unit='kg')
    finally:
        cs.load_table = real


def _pq15(r):
    return [d for d in r.get("other_doses", []) if d["label"].startswith("WHO-PQ TB068")]


def test_r15_adult_27kg_gets_two_covering_continuation_doses():
    for age in (20, 40):
        r = _live_hr(age, 27)
        assert r["id"] == "hr_fdc_tb_continuation_25to29kg", r
        assert "error" not in r and "use_instead" not in r, r
        assert "above age 19.99" in r["main_dose_withheld"], r
        labels = [d["label"] for d in r["doses"]]
        assert len(labels) == 2, labels
        assert labels[0].startswith("MSF/PIH Appendix 13") and labels[1].startswith("WHO-PQ TB068"), labels


def test_r15_age40_32kg_who_pq_applies():
    r = _live_hr(40, 32)
    assert r["id"] == "hr_fdc_tb_continuation_30to34kg" and "fixed_dose" in r, r
    pq = _pq15(r)
    assert len(pq) == 1 and pq[0]["applies"] is True, pq


def test_r15_age40_60kg_not_applying_65kg_applying():
    r = _live_hr(40, 60)
    assert r["id"] == "hr_fdc_tb_continuation_55kg", r
    pq = _pq15(r)
    assert len(pq) == 1 and pq[0]["applies"] is False, pq  # 55-<65 kg: WHO-PQ 4 = MSF/PIH 4, recorded as a warning
    r = _live_hr(40, 65)
    assert r["id"] == "hr_fdc_tb_continuation_55kg", r
    pq = _pq15(r)
    assert len(pq) == 1 and pq[0]["applies"] is True, pq


def test_r15_under_25kg_refused():
    for age in (15, 20, 40):
        r = _live_hr(age, 24.99)
        assert "error" in r and "fixed_dose" not in r and not r.get("doses"), r


# ---------------------------------------------------------------- round 16 calculator safety fixes (2026-12-24)
def _gated_tick(cc):
    """Fake data: the testacillin tick-bite prevention entry, gated with confirm_condition cc."""
    import copy
    t = copy.deepcopy(cs.load_table())
    e = next(x for x in t["entries"] if x["id"] == "TEST-testacillin-tick")
    e["confirm_condition"] = cc
    e["indication"] = "tick bite prevention (preventive; only once bite confirmed): single dose"
    t["entries"] = [x for x in t["entries"] if x["name"] == "testacillin"]
    return t


def _with_table(t, fn):
    real = cs.load_table
    cs.load_table = lambda path=None: t
    try:
        return fn()
    finally:
        cs.load_table = real


def test_negation_guard_refuses_negated_confirmations():
    """Vetter B round 16 build finding: '... ruled out? no' and '(no)' used to confirm (substring match)."""
    t = _gated_tick({"keywords": ["bite confirmed"], "question": "Bite confirmed?"})
    base = "tick bite prevention"
    neg = [base + " bite confirmed? no", base + " bite confirmed: no", base + " bite confirmed - no",
           base + " bite confirmed (no)", "no, " + base + " bite confirmed", base + " bite not confirmed",
           base + " bite confirmed unsure", base + " bite confirmed unknown", base + " bite confirmed?",
           base + " bite confirmed isn't", base + " if bite confirmed", base + " bite confirmed no"]
    for ind in neg:
        r = _with_table(t, lambda: drug_dose("testacillin", 30, 70, indication=ind, weight_unit='kg'))
        assert "confirm" in r or "error" in r, (ind, r)
        assert "dose" not in r and "doses" not in r, (ind, r)
    assert not cs._negated("uncomplicated malaria, no severe signs")  # 'no' as a qualifier, not an answer
    for ind in (base + " bite confirmed", "TEST-testacillin-tick"):
        r = _with_table(t, lambda: drug_dose("testacillin", 30, 70, indication=ind, weight_unit='kg'))
        assert "confirm" not in r and r.get("id") == "TEST-testacillin-tick" and "dose" in r, (ind, r)


def test_excluded_and_required_words():
    """Round 16 lead fix (i): a treatment word never matches a prevention entry; a prevention word is
    needed to confirm; the entry id still works; 'preventive treatment' counts as prevention."""
    t = _gated_tick({"keywords": ["bite confirmed"], "question": "Bite confirmed?",
                     "requires_any_word": ["prevention", "preventive"],
                     "excluded_if_any_word": ["treat", "treatment"]})
    for ind in ("tick bite treatment bite confirmed", "treat tick bite, bite confirmed",
                "tick bite prevention, treatment, bite confirmed"):
        r = _with_table(t, lambda: drug_dose("testacillin", 30, 70, indication=ind, weight_unit='kg'))
        assert "error" in r and "dose" not in r and "confirm" not in r, (ind, r)
    r = _with_table(t, lambda: drug_dose("testacillin", 30, 70, indication="tick bite confirmed", weight_unit='kg'))
    assert "confirm" in r and "dose" not in r, r  # keyword but no prevention word
    for ind in ("tick bite prevention, bite confirmed", "tick bite preventive treatment bite confirmed",
                "TEST-testacillin-tick"):
        r = _with_table(t, lambda: drug_dose("testacillin", 30, 70, indication=ind, weight_unit='kg'))
        assert r.get("id") == "TEST-testacillin-tick" and "confirm" not in r and "dose" in r, (ind, r)


# ---------------------------------------------------------------- round 16 regression (LIVE table)
HR16 = "HR fixed-dose combination"
TPT_OK = "TB prevention, active TB ruled out"


def _live16(age, weight, ind, pregnant=None):
    real = cs.load_table
    live = real(LIVE_TABLE)
    cs.load_table = lambda path=None: live
    try:
        return drug_dose(HR16, age, weight, indication=ind, pregnant=pregnant, weight_unit='kg')
    finally:
        cs.load_table = real


def test_r16_band_edges():
    want = [(25, "25to29kg"), (29.99, "25to29kg"), (30, "30to34kg"), (34.99, "30to34kg"), (35, "35to64kg"),
            (64.99, "35to64kg"), (65, "65kg"), (80, "65kg")]
    for age in (15, 20, 40):
        r = _live16(age, 24.99, TPT_OK)
        # round 17 merge (2026-12-24): under 25 kg is now covered by the MSF Table 16.2 child bands (HR 50/75
        # dispersible); before round 17 this asserted a refusal ("no TB-prevention dose under 25 kg").
        assert r.get("id") == "hr_fdc_tb_prevention_3hr_child_16to24_9kg" and "fixed_dose" in r, r
        for w, tail in want:
            r = _live16(age, w, TPT_OK)
            assert r.get("id") == "hr_fdc_tb_prevention_3hr_" + tail and "fixed_dose" in r, (age, w, r)


def test_r16_65kg_main_is_stricter_mg_only():
    r = _live16(40, 70, TPT_OK)
    assert r["id"] == "hr_fdc_tb_prevention_3hr_65kg", r
    fd = r["fixed_dose"]
    assert "STRICTER" in fd and "300 mg" in fd and "600 mg" in fd and "4 tablets" not in fd, fd
    who = [d for d in r["other_doses"] if d["label"].startswith("WHO-PQ TB068/TB085")]
    assert len(who) == 1 and who[0]["applies"] is True and "5 tablets" in who[0]["fixed_dose"], who


def test_r16_confirm_gate_and_keywords():
    for ind in ("TB prevention", "latent TB infection", "active TB ruled out", "tuberculosis active TB ruled out",
                "TB prevention, active TB not ruled out", "TB prevention, TB disease not excluded",
                "TB prevention active TB ruled out? no", "TB prevention, active TB ruled out (no)",
                "TB prevention active TB ruled out: no", "TB prevention, active TB ruled out - no",
                "TB prevention, active TB ruled out unsure"):
        r = _live16(40, 50, ind)
        assert ("confirm" in r or "error" in r) and "fixed_dose" not in r and not r.get("doses"), (ind, r)
    for ind in (TPT_OK, "TB prevention, TB disease ruled out", "TB prevention, active TB excluded",
                "TB prevention, TB disease excluded", "latent TB, TB disease excluded",
                "TB preventive treatment, active TB ruled out", "hr_fdc_tb_prevention_3hr_35to64kg"):
        r = _live16(40, 50, ind)
        assert r.get("id") == "hr_fdc_tb_prevention_3hr_35to64kg", (ind, r)


def test_r16_treatment_never_returns_prevention():
    for ind in ("TB treatment active TB ruled out", "tuberculosis treatment", "TB treatment",
                "TB disease treatment, active TB ruled out", "TB prevention continuation active TB ruled out",
                "intensive TB prevention active TB ruled out", "treat TB, TB disease excluded",
                "tuberculosis", None):
        for w in (27, 50, 70):
            r = _live16(40, w, ind)
            ids = [r.get("id")] + [i for u in r.get("choose", []) for i in u["ids"]] + \
                  [c["id"] for c in r.get("confirm", [])]
            if ind in ("tuberculosis", None):
                assert "choose" in r, (ind, r)   # generic call: choose, never a dose
                continue
            assert not any("prevention" in str(i) for i in ids), (ind, w, r)


def test_r16_continuation_unchanged_and_pregnancy_warning():
    r = _live16(40, 60, "tuberculosis continuation phase")
    assert r.get("id") == "hr_fdc_tb_continuation_55kg", r
    for w in (28, 60, 70):
        r = _live16(30, w, TPT_OK, pregnant=True)
        assert "fixed_dose" in r and r.get("pregnancy_warning"), (w, r)
        assert any("postpartum" in c for c in r["pregnancy_cautions"]), r


# ---------------------------------------------------------------- confirm use-text fix (2026-12-24)
# The entry's own use text (full indication, or the main use a "choose" reply shows) used to count as
# confirming the condition when it carried the confirm keyword. It is now removed before the keyword check.
_GENUINE = {"allerg": ", severe allergy", "uncomplicated": ", uncomplicated", "prevent": ", prevention",
            "long-lasting": ", recurring", "active tb ruled out": ", active TB ruled out",
            # round 20a merge (2026-12-24): HIV PEP and prednisolone sick-day gates
            "within 72 hours": ", within 72 hours", "less than 10 mg": ", fever, usual dose less than 10 mg",
            # round 20b merge (2026-12-24): suppression after pyelonephritis, second twin, WHO wound prophylaxis
            "suppress": ", suppression", "contractions stopped": ", contractions stopped", "wound": ", wound"}



def test_every_live_confirm_keyword_has_a_genuine_phrase():
    """Round 19 merge (vetter B R1): a new gated entry must add its first confirm keyword to _GENUINE, so the
    use-text test fails with a clear message instead of a KeyError."""
    table = cs.load_table(LIVE_TABLE)
    assert len(table["entries"]) > 100
    missing = sorted({e["confirm_condition"]["keywords"][0] for e in table["entries"]
                      if (e.get("confirm_condition") or {}).get("keywords")
                      and e["id"] != "nifedipine_hape_prevention_adult"} - set(_GENUINE))   # special-cased above
    assert not missing, "add these confirm keywords to _GENUINE: %s" % missing

ADULT_AGE_FOR_TEST = 18


def _live_gated():
    live = cs.load_table(LIVE_TABLE)
    out = []
    for e in live["entries"]:
        cc = e.get("confirm_condition") or {}
        if not cc.get("keywords"):
            continue
        lo, hi = e.get("min_weight_kg") or 3, e.get("max_weight_kg")
        w = (lo + hi) / 2.0 if hi else max(lo, 70)
        a0, a1 = e.get("min_age_years") or 0, e.get("max_age_years")
        a = (a0 + a1) / 2.0 if a1 else max(a0, 30)
        if w > 20 and a < 5:
            a = 12
        if w < 20 and not a1 and a >= ADULT_AGE_FOR_TEST:
            a = max(a0, 1)   # round 18 merge: a child weight band at age 30 is a non-confirmable decimal-slip weight
        out.append((e, a, w))
    return live, out


def _call(live, e, a, w, ind):
    # round 18 merge: the generated (age, weight) pairs are not always plausible (e.g. 9 y at 70 kg), so the
    # weight is confirmed; these tests are about condition confirms, which the weight phrase never confirms
    return _with_table(live, lambda: drug_dose(e["name"], a, w, indication=ind, route=e.get("route"),
                                               weight_confirmed=True, weight_unit='kg'))


def test_use_text_alone_never_confirms():
    live, gated = _live_gated()
    assert len(gated) >= 17, len(gated)
    for e, a, w in gated:
        for ind in (e["indication"], cs._base_use(e["indication"]), e["indication"].upper(),
                    "  " + "  ".join(e["indication"].split()) + " "):
            r = _call(live, e, a, w, ind)
            assert "confirm" in r and e["id"] in [c["id"] for c in r["confirm"]], (e["id"], ind, r)
            assert "dose" not in r and "fixed_dose" not in r and not r.get("doses"), (e["id"], ind, r)


def test_use_text_plus_genuine_confirm_doses():
    live, gated = _live_gated()
    for e, a, w in gated:
        kw = e["confirm_condition"]["keywords"][0]
        if e["id"] == "nifedipine_hape_prevention_adult":
            inds = ["adult with past HAPE"]   # extra words after the main use do not match this entry's use
        else:
            inds = [cs._base_use(e["indication"]) + _GENUINE[kw]]   # the "use" a choose reply shows
        for ind in inds:
            r = _call(live, e, a, w, ind)
            assert r.get("id") == e["id"] and "confirm" not in r, (e["id"], ind, r)


def test_use_text_fix_keeps_id_negation_and_word_rules():
    live, gated = _live_gated()
    for e, a, w in gated:
        r = _call(live, e, a, w, e["id"])
        assert r.get("id") == e["id"] and "confirm" not in r, (e["id"], r)
    base = cs._base_use(next(e for e, a, w in gated if e["id"].startswith("hr_fdc_tb_prevention"))["indication"])
    for ind in (base + ", active TB ruled out? no", base + ", active TB not ruled out", "TB prevention"):
        r = _live16(40, 50, ind)
        assert "confirm" in r and "fixed_dose" not in r, (ind, r)
    r = _live16(40, 50, "TB treatment, active TB ruled out")
    assert not any("prevention" in str(i) for i in [r.get("id")] + [c["id"] for c in r.get("confirm", [])]), r
    r = _live16(40, 50, "tuberculosis, active TB ruled out")   # no prevention word: requires_any_word
    assert "fixed_dose" not in r, r
    r = _live16(40, 50, TPT_OK)
    assert r.get("id") == "hr_fdc_tb_prevention_3hr_35to64kg", r
