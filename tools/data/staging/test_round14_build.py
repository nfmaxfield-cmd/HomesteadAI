"""Tests for round14_build merge fixes B6-B8 (vetter B round 14, 2026-12-24).

Run:  cd tools/data/staging && python3 -m pytest -q test_round14_build.py
check() is exercised on a small FAKE table (validate() is fed the fake table, so only the shape/guard errors
are asserted). The B8 test runs the script with --validate-only against a temp copy of the stored patch.
round14_build reads the pre-merge live table at import to build its PATCH in memory; it writes nothing.
"""
import copy
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
# the drafted patch applies to the pre-merge table (live has had round 14 merged into it)
BASE = os.path.join(HERE, "..", "drug_doses.before_14merge.json")
os.environ.setdefault("ROUND14_BASE", BASE)
import round14_build as rb  # noqa: E402


def fake():
    return {"entries": [{"id": "TEST-a", "status": "Provisional", "max_age_years": None,
                         "warnings": ["w0"], "field_notes": [], "sources": []}]}


def P(**kw):
    p = {"id": "TEST-a"}
    p.update(kw)
    return {"patches": [p]}


def guard_errs(patch):
    errs, tmp, changes = rb.check(fake(), patch)
    return errs, tmp


def test_b6_set_refused_inside_check():
    # vetter B's case: a set with a matching set_expect used to pass check()
    errs, tmp = guard_errs(P(set={"status": "Verified"}, set_expect={"status": "Provisional"},
                             append={"field_notes": ["n"]}))
    assert tmp is None and any("append-only" in e for e in errs), errs


def test_b6_set_items_refused_inside_check():
    errs, tmp = guard_errs(P(set_items=[{"field": "warnings", "index": 0, "expect": "w0", "replace": "x"}],
                             append={"field_notes": ["n"]}))
    assert tmp is None and any("append-only" in e for e in errs), errs


def test_b6_empty_set_keys_refused():
    errs, tmp = guard_errs(P(set={}, set_items=[], append={"field_notes": ["n"]}))
    assert tmp is None and errs, errs


def test_b7_unknown_keys_refused():
    for bad in ({"apend": {"field_notes": ["n"]}, "append": {"field_notes": ["n"]}},
                {"remove": ["warnings"], "append": {"field_notes": ["n"]}},
                {"archive_and_remove": True, "append": {"field_notes": ["n"]}}):
        errs, tmp = guard_errs(P(**bad))
        assert tmp is None and any("keys not allowed" in e for e in errs), (bad, errs)


def test_b7_append_shape():
    for bad in ({}, {"append": {}}, {"append": {"field_notes": "not a list"}}, {"append": ["x"]}):
        errs, tmp = guard_errs(P(**bad))
        assert tmp is None and errs, (bad, errs)


def test_good_append_only_passes_guard():
    assert rb.shape_errors(P(append={"field_notes": ["n"]})) == []
    # the drafted PATCH and the stored patch pass the guard
    assert rb.shape_errors(rb.PATCH) == []
    stored = json.load(open(os.path.join(HERE, "round14_live_patch.json"), encoding="utf-8"))
    assert rb.shape_errors(stored) == []


def test_drafted_patch_on_base_changes_nothing():
    base = json.load(open(BASE, encoding="utf-8"))
    errs, tmp, changes = rb.check(base, rb.PATCH)
    assert errs == [] and tmp is not None and changes == [], (errs, changes)


def _run_validate_only(stored_patch, tmpdir):
    """Run a copy of the script in tmpdir (so OUT_PATH points at the temp stored patch)."""
    src = open(os.path.join(HERE, "round14_build.py"), encoding="utf-8").read()
    script = os.path.join(tmpdir, "round14_build.py")
    open(script, "w", encoding="utf-8").write(src.replace(
        'TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))', "TOOLS = %r" % os.path.abspath(os.path.join(HERE, "..", ".."))))
    json.dump(stored_patch, open(os.path.join(tmpdir, "round14_live_patch.json"), "w", encoding="utf-8"),
              ensure_ascii=False)
    env = dict(os.environ, ROUND14_BASE=os.path.abspath(BASE))
    return subprocess.run([sys.executable, script, "--validate-only"], env=env, capture_output=True, text=True)


def test_b8_stored_vs_built_mismatch_is_error(tmp_path):
    good = json.loads(json.dumps(rb.PATCH, ensure_ascii=False))
    r = _run_validate_only(good, str(tmp_path))
    assert r.returncode == 0, r.stdout + r.stderr
    bad = copy.deepcopy(good)
    bad["patches"][0]["append"]["field_notes"].append("an extra note")
    r = _run_validate_only(bad, str(tmp_path))
    assert r.returncode == 1 and "differs from the PATCH" in r.stdout, r.stdout + r.stderr
