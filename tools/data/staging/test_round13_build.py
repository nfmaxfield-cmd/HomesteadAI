"""Tests for round13_build.apply_patch hardening (merge fixes B1-B5, vetter B round 13, 2026-12-24).

Run:  cd tools/data/staging && python3 -m pytest -q test_round13_build.py
Uses a small FAKE table; never reads or writes the live table except through the module import
(round13_build reads live drug_doses.json at import to build its PATCH in memory; it writes nothing).
"""
import copy
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
# the drafted patch applies to the pre-merge table (live has had round 13 merged into it)
os.environ.setdefault("ROUND13_BASE", os.path.join(HERE, "..", "drug_doses.before_13merge.json"))
import round13_build as rb  # noqa: E402


def fake():
    return {"entries": [{
        "id": "TEST-a", "max_age_years": None, "covers": False,
        "alternative_doses": [{"label": "L0", "max_age_years": None, "covers_outside_main": False, "n": 1}],
        "warnings": ["w0", "w1"], "field_notes": []}]}


def P(**kw):
    p = {"id": "TEST-a"}
    p.update(kw)
    return {"patches": [p]}


def test_good_patch_applies():
    t = fake()
    tmp, errs = rb.apply_patch(t, P(
        set={"max_age_years": 19.99}, set_expect={"max_age_years": None},
        set_items=[{"field": "alternative_doses", "index": 0,
                    "expect": {"label": "L0", "covers_outside_main": False},
                    "set": {"label": "L1", "covers_outside_main": True}},
                   {"field": "warnings", "index": 1, "expect": "w1", "replace": "w1b"}],
        append={"field_notes": ["n"]}))
    assert errs == [] and tmp is not None
    e = tmp["entries"][0]
    assert e["max_age_years"] == 19.99 and e["warnings"] == ["w0", "w1b"] and e["field_notes"] == ["n"]
    assert e["alternative_doses"][0]["label"] == "L1" and e["alternative_doses"][0]["covers_outside_main"] is True
    assert t == fake(), "input table must not change"


def test_B1_negative_and_non_int_index_rejected():
    for idx in (-1, -2, 2, 1.0, True, "0", None):
        tmp, errs = rb.apply_patch(fake(), P(set_items=[
            {"field": "warnings", "index": idx, "expect": "w1", "replace": "X"}]))
        assert tmp is None and errs, idx


def test_B2_key_not_in_expect_never_written():
    tmp, errs = rb.apply_patch(fake(), P(set_items=[
        {"field": "alternative_doses", "index": 0, "expect": {"label": "L0"},
         "set": {"label": "L1", "n": 99}}]))
    assert tmp is None and any("not in expect" in m for m in errs), errs


def test_B3_scalar_set_needs_matching_set_expect():
    tmp, errs = rb.apply_patch(fake(), P(set={"max_age_years": 19.99}))
    assert tmp is None and errs  # missing set_expect
    t = fake()
    t["entries"][0]["max_age_years"] = 17.99  # live changed after drafting
    tmp, errs = rb.apply_patch(t, P(set={"max_age_years": 19.99}, set_expect={"max_age_years": None}))
    assert tmp is None and errs
    tmp, errs = rb.apply_patch(fake(), P(set={"max_age_years": 19.99}, set_expect={"max_age_years": None}))
    assert errs == [] and tmp["entries"][0]["max_age_years"] == 19.99


def test_B4_type_strict_compare():
    for exp in ({"covers_outside_main": 0}, {"n": 1.0}, {"n": True}, {"max_age_years": False}):
        tmp, errs = rb.apply_patch(fake(), P(set_items=[
            {"field": "alternative_doses", "index": 0, "expect": exp, "set": dict(exp)}]))
        assert tmp is None and errs, exp
    tmp, errs = rb.apply_patch(fake(), P(set={"covers": True}, set_expect={"covers": 0}))
    assert tmp is None and errs


def test_B5_any_error_returns_no_copy():
    # first edit is good, second is bad: nothing may come back
    tmp, errs = rb.apply_patch(fake(), P(set_items=[
        {"field": "warnings", "index": 0, "expect": "w0", "replace": "GOOD"},
        {"field": "warnings", "index": 1, "expect": "WRONG", "replace": "BAD"}]))
    assert tmp is None and len(errs) == 1
    errs2, tmp2, changes = rb.check(fake(), {"patches": [{"id": "TEST-a", "set_items": [
        {"field": "warnings", "index": 1, "expect": "WRONG", "replace": "BAD"}]}]})
    assert tmp2 is None and changes == [] and errs2


def test_string_and_dict_forms_not_mixed():
    tmp, errs = rb.apply_patch(fake(), P(set_items=[
        {"field": "warnings", "index": 0, "expect": "w0", "replace": "X", "set": {"a": 1}}]))
    assert tmp is None and errs
    tmp, errs = rb.apply_patch(fake(), P(set_items=[
        {"field": "alternative_doses", "index": 0, "expect": {"label": "L0"}, "replace": "X"}]))
    assert tmp is None and errs


def test_staged_patch_applies_cleanly_to_pre_merge_table():
    import json
    patch = json.load(open(os.path.join(HERE, "round13_live_patch.json"), encoding="utf-8"))
    tmp, errs = rb.apply_patch(copy.deepcopy(rb.LIVE), patch)
    assert errs == [] and tmp is not None
    sets = [p for p in patch["patches"] if p.get("set")]
    assert len(sets) == 2 and all(p["set_expect"] == {"max_age_years": None} for p in sets)
