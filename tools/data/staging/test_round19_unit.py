"""Round 19 (drafter, 2026-12-24): explicit weight unit. Tests the staging module round19_calc_safety.py and
round19_server.py against the live modules (tools/homestead_tools/calc_safety.py, server.py), real data.
Run: cd tools && python3 -m pytest -q data/staging/test_round19_unit.py"""
import importlib.util
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(TOOLS, "data")
LIVE_DIR = os.path.join(TOOLS, "homestead_tools")
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


os.environ.setdefault("HOMESTEAD_TOOLDATA", DATA)
cs = _load(os.path.join(HERE, "round19_calc_safety.py"), "r19_calc_safety")
# "live" = the round 18 calculator: the live module now; after the round 19 merge, the archived pre-merge copy
_BEFORE = os.path.join(LIVE_DIR, "calc_safety.before_19merge.py")
live = _load(_BEFORE if os.path.exists(_BEFORE) else os.path.join(LIVE_DIR, "calc_safety.py"), "r19_live_calc_safety")
srv = _load(os.path.join(HERE, "round19_server.py"), "r19_server")
srv.calc_safety = cs  # the staging server wraps the staging calculator

HR, OK = "HR fixed-dose combination", "TB prevention, active TB ruled out"
LB = float(json.load(open(os.path.join(DATA, "growth_limits.json"), encoding="utf-8"))["units"]["pound_kg"])
AGES = (0, 0.02, 0.1, 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4, 4.5, 5, 5.5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17,
        18, 25, 35, 45, 55, 65, 75, 85)


@pytest.fixture(autouse=True)
def _real_data(monkeypatch):
    monkeypatch.setenv("HOMESTEAD_TOOLDATA", DATA)
    monkeypatch.setattr(cs, "ASSUME_KG_WHEN_UNIT_MISSING", False)


def _strip(r):
    return {k: v for k, v in r.items() if k != "weight_entered"} if isinstance(r, dict) else r


def gated(r):
    return str(r.get("error", "")).startswith("CHECK THE WEIGHT")


def unit_refused(r):
    return str(r.get("error", "")).startswith("WEIGHT UNIT") and r.get("weight_unit_required") is True


def mid(age):
    lo, hi = cs.weight_check(age, 1e-6)["sourced_range_kg"]
    return round((lo + hi) / 2.0, 1)


def kind(r):
    if gated(r):
        return "gate"
    for k in ("confirm", "choose", "error"):
        if k in r:
            return k
    return "dose:" + str(r.get("id"))


# ------------------------------------------------------------------ unit parsing
@pytest.mark.parametrize("u,want", [
    ("kg", "kg"), ("KG", "kg"), (" kg ", "kg"), ("Kg.", "kg"), ("kgs", "kg"), ("Kilograms", "kg"), ("\tkilo\n", "kg"),
    ("lb", "lb"), ("LB", "lb"), ("lbs", "lb"), ("Lbs.", "lb"), (" pounds ", "lb"), ("Pound", "lb"),
    ("g", "g"), ("G", "g"), (" grams", "g"), ("GRAM", "g"), ("g.", "g")])
def test_unit_aliases(u, want):
    assert cs.parse_weight_unit(u) == (want, None)


@pytest.mark.parametrize("u,why", [
    (None, "missing"), ("", "missing"), ("   ", "missing"), (".", "missing"),
    ("kgg", "bad"), ("k g", "bad"), ("kilo grams", "bad"), ("lb kg", "bad"), ("1", "bad"), ("kg/lb", "bad"),
    ("lb/kg", "bad"), ("#", "bad"), ("kilogram s", "bad"), ("lbs..", "bad"), ("kgs!", "bad"),
    (1, "bad"), (0, "bad"), (True, "bad"), (["kg"], "bad"), ({"u": "kg"}, "bad"), (b"kg", "bad"), (2.2, "bad"),
    ("mg", "refused:milligrams"), ("MG", "refused:milligrams"), ("mcg", "refused:micrograms"),
    ("\u00b5g", "refused:micrograms"), ("oz", "refused:ounces"), ("Ounces", "refused:ounces"),
    ("lb oz", "refused:ounces"), ("lb and oz", "refused:ounces"), ("st", "refused:stone"),
    ("stone", "refused:stone"), ("ton", "refused:tonnes"), ("t", "refused:tonnes")])
def test_unit_rejects(u, why):
    assert cs.parse_weight_unit(u) == (None, why)


@pytest.mark.parametrize("u", [None, "", "  ", "kgg", "mg", "oz", "stone", 1, True, "lb kg", "lbs/kg"])
def test_bad_or_missing_unit_gives_no_dose(u):
    for med, a, w, ind in ((HR, 30, 70, OK), ("paracetamol", 6, 20, "paracetamol_oral_child"),
                           ("paracetamol", 0.5, 7.5, "paracetamol_oral_child"), (HR, 0.5, 3800, OK)):
        r = cs.drug_dose(med, a, w, indication=ind, weight_unit=u)
        assert unit_refused(r) and "dose" not in r and "doses" not in r, (u, med, a, w)
        assert r["weight_unit_options"] == ["kg", "lb", "g"]
        assert ("MISSING" in r["error"]) == (u is None or (isinstance(u, str) and u.strip() == ""))
        assert "do not convert it yourself" in r["error"]


def test_missing_unit_refused_for_every_medicine_name():
    names = sorted({e["name"] for e in cs.load_table()["entries"]})
    for nm in names:
        r = cs.drug_dose(nm, 30, 70)
        assert unit_refused(r) and "MISSING" in r["error"], nm
        assert live.drug_dose(nm, 30, 70).get("error", "").startswith("WEIGHT UNIT") is False


def test_unknown_medicine_keeps_old_reply_with_or_without_unit():
    for u in (None, "kg", "lb", "oz"):
        assert cs.drug_dose("Nonexistentium", 30, 70, weight_unit=u) == live.drug_dose("Nonexistentium", 30, 70)


def test_weight_and_legacy_name():
    a = cs.drug_dose(HR, 30, weight=70, weight_unit="kg", indication=OK)
    b = cs.drug_dose(HR, 30, 70, weight_unit="kg", indication=OK)
    c = cs.drug_dose(HR, 30, weight_kg=70, weight=70.0, weight_unit="kg", indication=OK)
    assert a == b == c == live.drug_dose(HR, 30, 70, indication=OK)
    d = cs.drug_dose(HR, 30, weight_kg=70, weight=154.3, weight_unit="lb", indication=OK)
    assert "Give the weight once" in d["error"] and "dose" not in d
    e = cs.drug_dose(HR, 30, weight_unit="kg", indication=OK)
    assert e["error"].startswith("weight missing") and "dose" not in e


# ------------------------------------------------------------------ conversion at many ages
def test_kg_unit_equals_live_for_plausible_weights():
    for a in AGES:
        w = mid(a)
        for med, ind in ((HR, OK), ("paracetamol", "paracetamol_oral_child"), ("paracetamol", "paracetamol_oral_adult"),
                         ("ibuprofen", None), ("amoxicillin", None)):
            r = cs.drug_dose(med, a, w, indication=ind, weight_unit="kg")
            assert r == live.drug_dose(med, a, w, indication=ind), (med, a, w)
            assert "weight_entered" not in r


@pytest.mark.parametrize("unit,factor", [("lb", None), ("g", 1000.0)])
def test_lb_and_g_convert_before_every_check(unit, factor):
    for a in AGES:
        real = mid(a)
        v = real / LB if unit == "lb" else real * factor
        for med, ind in ((HR, OK), ("paracetamol", "paracetamol_oral_child"), ("paracetamol", "paracetamol_oral_adult")):
            r = cs.drug_dose(med, a, v, indication=ind, weight_unit=unit)
            kg = v * LB if unit == "lb" else v / 1000.0
            assert abs(kg - real) < 1e-6
            assert _strip(r) == cs.drug_dose(med, a, kg, indication=ind, weight_unit="kg"), (unit, med, a)
            assert _strip(r) == live.drug_dose(med, a, kg, indication=ind)
            if "error" not in r or not r["error"].startswith(("age_years", "No vetted")):
                assert r["weight_entered"]["unit"] == unit and r["weight_entered"]["value"] == v
                assert r["weight_entered"]["weight_kg"] == kg
                assert ("lb x %s" % LB in r["weight_entered"]["conversion"]) == (unit == "lb")


def test_lb_odd_case_and_spaces_same_reply():
    base = cs.drug_dose("paracetamol", 8, 55.1, indication="paracetamol_oral_child", weight_unit="lb")
    for u in ("LB", " lbs ", "Pounds", "lb.", "\tPOUND "):
        r = cs.drug_dose("paracetamol", 8, 55.1, indication="paracetamol_oral_child", weight_unit=u)
        assert r == base
    assert base["dose"] and abs(base["weight_kg"] - 55.1 * LB) < 1e-9


# ------------------------------------------------------------------ round 18 known misses, now caught
# MED_MERGE_18 "Known weak spots": a light person entered in pounds whose pound number lies inside the age's own
# sourced kg range got a normal dose of about 2.2 x the right weight. Real kg values inside each listed range.
KNOWN_MISSES = [(4, 11.0), (4, 11.3), (4.5, 11.5), (4.5, 12.0), (8, 21.6), (9, 24.7), (10, 26.8), (11, 30.6),
                (12, 32.4), (13, 40.1), (14, 42.0), (14, 43.8), (15, 48.0), (17, 51.2), (25, 53.3), (35, 56.8),
                (45, 56.8), (55, 54.2), (65, 54.4), (75, 52.3), (85, 47.6)]


@pytest.mark.parametrize("a,real", KNOWN_MISSES)
def test_round18_known_misses_caught_with_unit(a, real):
    lbs = round(real / LB, 1)              # what the scale shows in pounds
    med, ind = ("paracetamol", "paracetamol_oral_child" if a < 12 else "paracetamol_oral_adult")
    old = live.drug_dose(med, a, lbs, indication=ind)
    assert not gated(old) and "dose" in old and abs(old["weight_kg"] - lbs) < 1e-9   # the miss, live
    new = cs.drug_dose(med, a, lbs, indication=ind, weight_unit="lb")
    if gated(new):
        # round 19 merge, lead ruling A R4: a light real weight in lb whose number read as kg is inside the sourced
        # range (e.g. 14 y 42 kg = 92.6 lb) now needs "weight confirmed"; confirmed, it is the same as before
        assert new["weight_check"]["confirmable"] and "vetter A R4" in new["weight_check"]["rule"]
        new = cs.drug_dose(med, a, lbs, indication=ind, weight_unit="lb", weight_confirmed=True)
        ref = live.drug_dose(med, a, lbs * LB, indication=ind)
        assert abs(new["weight_kg"] - real) < 0.05 and "weight_confirmed_note" in new
        assert json.dumps(new["dose"], sort_keys=True) == json.dumps(ref["dose"], sort_keys=True)
        assert cs.drug_dose(med, a, lbs, indication=ind, weight_unit="kg") == old
        return
    assert not gated(new) and abs(new["weight_kg"] - real) < 0.05
    ref = live.drug_dose(med, a, lbs * LB, indication=ind)
    assert set(_strip(new)) == set(ref)
    # a light real weight (e.g. 14 y 42 kg, under the 5th percentile) keeps the round 18 warning; only its unit
    # hints / wording differ (they read the entered pounds number)
    assert {k: v for k, v in _strip(new).items() if k not in ("weight_check", "weight_units_warning")} == \
        {k: v for k, v in ref.items() if k not in ("weight_check", "weight_units_warning")}
    if "weight_check" in ref:
        assert new["weight_check"]["rule"] == ref["weight_check"]["rule"] and "entered as" in new["weight_units_warning"]
    if old["dose"].get("mg_per_dose") is not None and new["dose"].get("mg_per_dose") is not None:
        assert new["dose"]["mg_per_dose"] <= old["dose"]["mg_per_dose"]
    # the same pounds number given (wrongly) as kg is still the round 18 miss: the unit is only as good as the caller
    assert cs.drug_dose(med, a, lbs, indication=ind, weight_unit="kg") == old


def test_known_miss_four_year_old_pounds_dose_differs():
    old = live.drug_dose("paracetamol", 4, 24.3, indication="paracetamol_oral_child")
    new = cs.drug_dose("paracetamol", 4, 24.3, indication="paracetamol_oral_child", weight_unit="lb")
    assert old["weight_kg"] == 24.3 and abs(new["weight_kg"] - 11.02) < 0.01
    assert json.dumps(old["dose"], sort_keys=True) != json.dumps(new["dose"], sort_keys=True)


# ------------------------------------------------------------------ round 18 guard kept
def test_guard_still_gates_after_conversion():
    r = cs.drug_dose("paracetamol", 4, 240, indication="paracetamol_oral_child", weight_unit="lb")
    assert gated(r) and r["weight_check"]["confirmable"] and "entered as 240 lb" in r["error"]
    assert r["weight_check"]["hints_kg"] == {"if_unit_was_kg_kg": 240.0, "if_unit_was_g_kg": 0.24}
    assert "Is the unit right?" in r["error"] and r["weight_entered"]["unit"] == "lb"
    g = cs.drug_dose(HR, 0.5, 3800000, indication=OK, weight_unit="g")       # 3800 kg: grams rule
    assert gated(g) and g["weight_check"]["confirmable"] is False
    assert "if pounds" in g["error"] and "re-check the number and its unit" in g["error"]
    n = cs.drug_dose(HR, 0.02, 3500, indication=OK, weight_unit="g")           # newborn 3.5 kg in grams
    assert not gated(n) and abs(n["weight_kg"] - 3.5) < 1e-12
    k = cs.drug_dose(HR, 0.5, 3800, indication=OK, weight_unit="kg")           # grams typed as kg: still caught
    assert gated(k) and k["weight_check"]["confirmable"] is False
    lv = live.drug_dose(HR, 0.5, 3800, indication=OK)
    assert k["weight_check"] == lv["weight_check"] and "do not convert it yourself" in k["error"]
    # round 19 merge (vetter B O2): the kg reply gives no converted pounds / grams number
    assert "1723.65" not in k["error"] and "same number and weight_unit 'lb' or 'g'" in k["error"]
    assert "1723.65" in lv["error"]


def test_kg_gated_reply_only_wording_changes():
    for a, w in ((0.5, 12.0), (3, 30.8), (10, 70), (30, 14.0), (30, 160), (8, 2.0), (0.5, 3800)):
        r = cs.drug_dose(HR, a, w, indication=OK, weight_unit="kg")
        lv = live.drug_dose(HR, a, w, indication=OK)
        # round 19 merge (vetter A O1): hint_arithmetic shows weights under 0.01 kg with 3 significant figures
        def strip(x):
            x = {k: v for k, v in x.items() if k not in ("error", "weight_units_warning")}
            if "weight_check" in x:
                x["weight_check"] = {k: v for k, v in x["weight_check"].items() if k != "hint_arithmetic"}
            return x
        assert set(r) == set(lv) and strip(r) == strip(lv), (a, w)


def test_low_warning_with_lb_unit():
    # 10 y entered 40 lb = 18.1 kg: under the 5th percentile, over 1/10 of the 95th -> warning only (ruling 5) in
    # the draft. Round 19 merge, lead ruling A R4: 40 read as kg is inside the sourced range, so it is gated
    r = cs.drug_dose(HR, 10, 40, indication=OK, weight_unit="lb")
    assert gated(r) and r["weight_check"]["confirmable"] and "entered as 40 lb" in r["error"]
    assert "If 40 lb really is the person's weight as weighed" in r["error"]
    assert r["weight_check"]["hints_kg"]["if_unit_was_kg_kg"] == 40.0
    assert r["weight_check"]["hint_inside_sourced_range"]["if_unit_was_kg_kg"] is True
    c = cs.drug_dose(HR, 10, 40, indication=OK, weight_unit="lb", weight_confirmed=True)
    assert "dose" in c and "as weighed (40 lb)" in c["weight_confirmed_note"]
    # with the toggle off, the draft's warning-only reply (ruling 5)
    old = cs.LB_KG_READING_GATE
    try:
        cs.LB_KG_READING_GATE = False
        r = cs.drug_dose(HR, 10, 40, indication=OK, weight_unit="lb")
        assert not gated(r) and "CHECK UNITS" in r["weight_units_warning"] and "entered as 40 lb" in r["weight_units_warning"]
    finally:
        cs.LB_KG_READING_GATE = old
    k = cs.drug_dose(HR, 10, 18.0, indication=OK, weight_unit="kg")
    assert k["weight_units_warning"].endswith(cs._KG_RECALL)


def test_confirm_with_lb_and_negation_guard():
    lbs = 12.0 / LB                      # 0.5 y at 12 kg, above WHO 3 SD: gated, confirmable
    r = cs.drug_dose(HR, 0.5, lbs, indication=OK, weight_unit="lb")
    assert gated(r) and r["confirm_phrase"] == "weight confirmed"
    c = cs.drug_dose(HR, 0.5, lbs, indication=OK, weight_unit="lb", weight_confirmed=True)
    assert "dose" in c and "weight_confirmed_note" in c and "entered as" in c["weight_confirmed_note"]
    assert "weight_confirmed_caution" in c
    c2 = cs.drug_dose(HR, 0.5, lbs, indication=OK + ", weight confirmed", weight_unit="lb")
    assert _strip(c2) == _strip(c)
    for bad in (", weight not confirmed", ", unsure but weight confirmed", ", no, weight confirmed"):
        assert gated(cs.drug_dose(HR, 0.5, lbs, indication=OK + bad, weight_unit="lb")), bad
    assert gated(cs.drug_dose(HR, 0.5, lbs, indication=OK + ", weight not confirmed", weight_unit="lb",
                              weight_confirmed=True))


def test_condition_confirm_still_asked_with_units():
    for u, w in (("kg", 20), ("lb", 20 / LB), ("g", 20000)):
        r = cs.drug_dose("Gentamicin", 6, w, indication="gentamicin_open_fracture_contaminated_child".replace("_", " "),
                         weight_unit=u)
        lv = live.drug_dose("Gentamicin", 6, 20, indication="gentamicin_open_fracture_contaminated_child".replace("_", " "))
        assert kind(r) == kind(lv), u
        assert "dose" not in r or "dose" in lv


# ------------------------------------------------------------------ non-finite and bad numbers
@pytest.mark.parametrize("u", ["kg", "lb", "g", " LB "])
@pytest.mark.parametrize("a,w", [(5, float("nan")), (float("nan"), 20), (5, float("inf")), (float("inf"), 20),
                                 (5, float("-inf")), (5, "x"), ("x", 20), (5, [20])])
def test_non_finite_and_non_numbers(u, a, w):
    r = cs.drug_dose("paracetamol", a, w, weight_unit=u)
    assert r == {"error": "age_years and weight_kg must be numbers."}, (u, a, w)


@pytest.mark.parametrize("u", ["kg", "lb", "g"])
def test_zero_negative_weight(u):
    for w in (0, -5):
        assert cs.drug_dose(HR, 5, w, indication=OK, weight_unit=u) == live.drug_dose(HR, 5, w, indication=OK)


def test_tiny_and_huge_converted_values():
    assert cs.drug_dose(HR, 5, 1e-300, indication=OK, weight_unit="g") == live.drug_dose(HR, 5, 1e-303, indication=OK) \
        or gated(cs.drug_dose(HR, 5, 1e-300, indication=OK, weight_unit="g"))
    h = cs.drug_dose(HR, 30, 1e308, indication=OK, weight_unit="lb")
    assert gated(h) and h["weight_check"]["confirmable"] is False


# ------------------------------------------------------------------ compatibility toggle
def test_toggle_on_restores_old_reply(monkeypatch):
    monkeypatch.setattr(cs, "ASSUME_KG_WHEN_UNIT_MISSING", True)
    for med, a, w, ind in ((HR, 30, 70, OK), (HR, 0.5, 3800, OK), (HR, 10, 18.0, OK), (HR, 0.5, 12.0, OK + ", weight confirmed"),
                           ("paracetamol", 4, 24.3, None), ("Nonexistentium", 3, 14, None), (HR, float("nan"), 3, OK)):
        r = cs.drug_dose(med, a, w, indication=ind)
        lv = live.drug_dose(med, a, w, indication=ind)
        if "weight_unit_note" in r:
            assert "compatibility toggle" in r.pop("weight_unit_note")
        assert r == lv, (med, a, w)
    r = cs.drug_dose(HR, 4, 24.3, indication=OK, weight_unit="lb")        # an explicit unit is still used
    assert abs(r["weight_kg"] - 24.3 * LB) < 1e-9 and "weight_unit_note" not in r


def test_toggle_default_off():
    src = open(os.path.join(HERE, "round19_calc_safety.py"), encoding="utf-8").read()
    assert "\nASSUME_KG_WHEN_UNIT_MISSING = False\n" in src


# ------------------------------------------------------------------ server
def test_server_schema_and_wrapping():
    t = srv.TOOL_BY_NAME["drug_dose"]
    props, req = t["inputSchema"]["properties"], t["inputSchema"]["required"]
    assert req == ["medicine", "age_years", "weight", "weight_unit"]
    assert props["weight_unit"]["enum"] == list(cs.WEIGHT_UNITS)
    assert "weight_kg" not in props and "2.2" not in props["weight"]["description"]   # vetter B O1
    r = srv.call_tool("drug_dose", {"medicine": HR, "age_years": 4, "weight": 24.3, "weight_unit": "lb",
                                    "indication": OK})
    assert abs(r["weight_kg"] - 24.3 * LB) < 1e-9 and r["weight_entered"]["unit"] == "lb" and "dose_rule" in r
    r2 = srv.call_tool("drug_dose", {"medicine": HR, "age_years": 4, "weight_kg": 24.3, "weight_unit": "lb",
                                     "indication": OK})
    assert "WEIGHT NAME AND UNIT DISAGREE" in r2["error"] and "dose" not in r2       # lead ruling A R1
    r3 = srv.call_tool("drug_dose", {"medicine": HR, "age_years": 4, "weight_kg": 11, "weight_unit": "kg",
                                     "indication": OK})
    assert r3 == srv.call_tool("drug_dose", {"medicine": HR, "age_years": 4, "weight": 11, "weight_unit": "kg",
                                             "indication": OK})                    # legacy name still accepted
    m = srv.call_tool("drug_dose", {"medicine": HR, "age_years": 4, "weight": 24.3, "indication": OK})
    assert unit_refused(m) and "MISSING" in m["error"]                  # calc_safety's text, not "Missing argument(s)"
    assert srv.call_tool("drug_dose", {"medicine": HR})["error"] == "Missing argument(s): age_years"
    w = srv.drug_dose(HR, 0.5, 12.0 / LB, indication=OK, weight_unit="lb", weight_confirmed=True)
    assert "dose" in w and "weight_confirmed_note" in w
    p = srv._result_payload(m)
    assert p["isError"] is True


def _temp_tree():
    d = tempfile.mkdtemp(prefix="r19_tree_")
    pkg = os.path.join(d, "homestead_tools")
    shutil.copytree(LIVE_DIR, pkg, ignore=shutil.ignore_patterns("__pycache__", "test_*"))
    shutil.copy(os.path.join(HERE, "round19_calc_safety.py"), os.path.join(pkg, "calc_safety.py"))
    shutil.copy(os.path.join(HERE, "round19_server.py"), os.path.join(pkg, "server.py"))
    return d, pkg


def test_cli_unit_flag():
    d, pkg = _temp_tree()
    env = dict(os.environ, HOMESTEAD_TOOLDATA=DATA, PYTHONIOENCODING="utf-8")
    cli = os.path.join(pkg, "calc_safety.py")
    p = subprocess.run([sys.executable, cli, HR, "0.5", "3800", OK], capture_output=True, text=True, env=env)
    assert p.returncode == 0 and unit_refused(json.loads(p.stdout))
    p = subprocess.run([sys.executable, cli, HR, "0.02", "3800", "--unit", "g", OK], capture_output=True, text=True,
                       env=env)
    r = json.loads(p.stdout)
    assert not gated(r) and abs(r["weight_kg"] - 3.8) < 1e-12
    p = subprocess.run([sys.executable, cli, HR, "0.5", "3800", OK, "--unit", "kg"], capture_output=True, text=True,
                       env=env)
    assert gated(json.loads(p.stdout))
    shutil.rmtree(d)


def test_stdio_builtin_and_sdk():
    """Round 18 'new tests needed': the MCP SDK path, now with weight_unit (builtin path too)."""
    try:
        import anyio
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        import mcp.server.mcpserver  # noqa: F401
    except ImportError:
        pytest.skip("mcp package not installed")
    d, pkg = _temp_tree()
    env = dict(os.environ, HOMESTEAD_TOOLDATA=DATA, PYTHONIOENCODING="utf-8",
               HOMESTEAD_CARDS_INDEX=os.path.join(d, "cards_index.json"))

    async def run(extra):
        params = StdioServerParameters(command=sys.executable, args=[os.path.join(pkg, "server.py")] + extra, env=env)
        async with stdio_client(params) as (rd, wr):
            async with ClientSession(rd, wr) as s:
                await s.initialize()
                tools = {t.name: t for t in (await s.list_tools()).tools}
                sch = getattr(tools["drug_dose"], "input_schema", None) or tools["drug_dose"].inputSchema
                props = sch["properties"]
                # round 19 merge, lead ruling A R2: both paths advertise the unit as required, with the enum
                assert sch["required"] == ["medicine", "age_years", "weight", "weight_unit"], extra
                assert props["weight_unit"]["enum"] == ["kg", "lb", "g"] and "weight_kg" not in props, extra
                assert "weight_unit" in props and "weight" in props
                r = json.loads((await s.call_tool("drug_dose", {
                    "medicine": HR, "age_years": 4, "weight": 24.3, "weight_unit": "lb",
                    "indication": OK})).content[0].text)
                assert abs(r["weight_kg"] - 24.3 * LB) < 1e-9 and r["weight_entered"]["unit"] == "lb"
                m = json.loads((await s.call_tool("drug_dose", {
                    "medicine": HR, "age_years": 4, "weight": 24.3, "indication": OK})).content[0].text)
                assert unit_refused(m)
                c = json.loads((await s.call_tool("drug_dose", {
                    "medicine": HR, "age_years": 0.5, "weight": 12.0 / LB, "weight_unit": "LB",
                    "indication": OK, "weight_confirmed": True})).content[0].text)
                assert "dose" in c and "weight_confirmed_note" in c

    anyio.run(run, ["--sdk"])
    anyio.run(run, [])
    shutil.rmtree(d)


# ------------------------------------------------------------------ round 19 merge (lead rulings, 2026-12-24)
import inspect  # noqa: E402

TB = "TB prevention, active TB ruled out"


def test_merge_r1_signature_weight_positional_weight_kg_keyword_only():
    for mod in (cs, srv):
        ps = inspect.signature(mod.drug_dose).parameters
        assert list(ps)[2] == "weight" and ps["weight_kg"].kind is inspect.Parameter.KEYWORD_ONLY
    a = cs.drug_dose(HR, 4, 24.3, indication=OK, weight_unit="lb")          # new positional form
    b = cs.drug_dose(HR, 4, weight=24.3, indication=OK, weight_unit="lb")
    assert a == b and abs(a["weight_kg"] - 24.3 * LB) < 1e-9
    with pytest.raises(TypeError):
        cs.drug_dose(HR, 4, 24.3, OK, None, None, None, None, None, "lb", 24.3)   # weight_kg is not positional


@pytest.mark.parametrize("u", ["lb", "g", "LBS", "grams", " Lb. "])
def test_merge_r1_weight_kg_with_other_unit_refused(u):
    for kw in ({"weight_kg": 13.6}, {"weight_kg": 13.6, "weight": 13.6}):
        r = cs.drug_dose(HR, 10, indication=OK, weight_unit=u, **kw)
        assert "WEIGHT NAME AND UNIT DISAGREE" in r["error"] and "dose" not in r and r["weight_unit_required"]
        assert srv.drug_dose(HR, 10, indication=OK, weight_unit=u, **kw)["error"] == r["error"]


def test_merge_r1_weight_kg_with_kg_still_accepted():
    assert cs.drug_dose(HR, 30, weight_kg=70, indication=OK, weight_unit="kg") == \
        cs.drug_dose(HR, 30, 70, indication=OK, weight_unit="kg")
    assert unit_refused(cs.drug_dose(HR, 30, weight_kg=70, indication=OK))        # still needs the unit


def test_merge_r2_sdk_schema_matches_builtin():
    try:
        import mcp.server.mcpserver  # noqa: F401
    except ImportError:
        pytest.skip("mcp package not installed")
    app = srv.build_sdk_app()
    sdk = app._tool_manager.get_tool("drug_dose").parameters
    built = srv.TOOL_BY_NAME["drug_dose"]["inputSchema"]
    assert sdk["required"] == built["required"] == ["medicine", "age_years", "weight", "weight_unit"]
    assert sdk["properties"]["weight_unit"]["enum"] == built["properties"]["weight_unit"]["enum"] == list(cs.WEIGHT_UNITS)
    assert sorted(sdk["properties"]) == sorted(built["properties"]) and "weight_kg" not in sdk["properties"]
    for k, v in built["properties"].items():
        assert sdk["properties"][k].get("description") == v.get("description"), k


def test_merge_r2_sdk_patch_failure_is_safe():
    class Broken:
        pass
    assert srv.sdk_schema_patch(Broken()) is False


def _who(age):
    return cs._who_band(age, cs.load_growth())[:2]


def test_merge_r3_grams_slip_at_half_year_not_confirmable():
    r = cs.drug_dose(HR, 0.5, 3.5, indication=OK + ", weight confirmed", weight_unit="g")
    assert gated(r) and r["weight_check"]["confirmable"] is False and "dose" not in r
    assert "0.0035 kg" in r["error"] and "inference" in r["weight_check"]["rule"]
    assert "(The weight confirm phrase does not apply to this weight.)" in r["error"]
    k = cs.drug_dose(HR, 0.5, 0.0035, indication=OK, weight_unit="kg", weight_confirmed=True)
    assert gated(k) and k["weight_check"]["confirmable"] is False
    # live (round 18) gave a dose here: the hole the floor closes
    assert "dose" in live.drug_dose(HR, 0.5, 0.0035, indication=OK + ", weight confirmed")


def test_merge_r3_079kg_at_half_year_stays_confirmable_under_1y():
    # 7.9 kg typed as 0.79 kg at 6 months: under 1 y the floor is -3 SD / 10 (room for premature babies), so this
    # is still gated and confirmable - a known residual (MED_MERGE_19 weak spots), with the baby caution
    lo, hi = _who(0.5)
    assert 0.79 > lo / 10.0
    r = cs.drug_dose(HR, 0.5, 0.79, indication=OK, weight_unit="kg")
    assert gated(r) and r["weight_check"]["confirmable"] is True
    c = cs.drug_dose(HR, 0.5, 0.79, indication=OK, weight_unit="kg", weight_confirmed=True)
    assert "dose" in c and "weight_confirmed_caution" in c


def test_merge_r3_floor_grid_0_to_60_months():
    for m in range(0, 61):
        age = m / 12.0
        lo, hi = _who(age)
        base = lo if age < 1.0 else hi
        f = base / 10.0
        below = cs.weight_check(age, f - 1e-6)
        at = cs.weight_check(age, f)
        above = cs.weight_check(age, f + 1e-6)
        assert below["confirmable"] is False and at["confirmable"] is False, m
        assert above["confirmable"] is True and above["problem"] == "low", m
        assert ("lowest" if age < 1.0 else "highest") in at["rule"] and "inference" in at["rule"]
        r = cs.drug_dose(HR, age, f, indication=OK + ", weight confirmed", weight_unit="kg")
        assert gated(r) and "dose" not in r, m


def test_merge_r3_two_and_five_years():
    for a, w in ((2, 1.2), (4.9, 1.3)):
        r = cs.drug_dose(HR, a, w, indication=OK, weight_unit="kg", weight_confirmed=True)
        assert gated(r) and r["weight_check"]["confirmable"] is False, (a, w)


def test_merge_r3_toggle(monkeypatch):
    monkeypatch.setattr(cs, "UNDER5_FLOOR", None)
    a, b = cs.weight_check(0.5, 0.0035), live.weight_check(0.5, 0.0035)
    assert a.pop("hint_arithmetic") != b.pop("hint_arithmetic") and a == b     # only O1's small-number display
    monkeypatch.setattr(cs, "UNDER5_FLOOR", "lo")
    assert cs.weight_check(2, 1.2)["confirmable"] is True        # the drafter's version: bottom of the band only
    assert cs.weight_check(2, _who(2)[0] / 10.0)["confirmable"] is False


def test_merge_r3_no_new_number():
    src = open(os.path.join(HERE, "round19_calc_safety.py"), encoding="utf-8").read()
    assert '\nUNDER5_FLOOR = "hi_from_1y"\n' in src
    i = src.index("def _under5_floor_rule")
    body = src[i:src.index("\ndef ", i + 10)]
    import re as _re
    assert "/ 10.0" in body and set(_re.findall(r"(?<![\w.])\d+(?:\.\d+)?", body)) <= {"10.0", "19", "10", "1", "3", "5"}


@pytest.mark.parametrize("a,real", [(10, 30.0), (8, 25.0), (30, 60.0), (60, 60.0)])
def test_merge_r4_kg_number_sent_as_lb_is_gated(a, real):
    """Vetter A R4: the person is `real` kg on a kg scale, but the caller says 'lb'."""
    lo, hi = cs.weight_check(a, real * LB)["sourced_range_kg"]
    assert lo <= real <= hi
    r = cs.drug_dose("paracetamol", a, real, weight_unit="lb",
                     indication="paracetamol_oral_child" if a < 12 else "paracetamol_oral_adult")
    assert gated(r) and r["weight_check"]["confirmable"] and "dose" not in r and "vetter A R4" in r["weight_check"]["rule"]
    assert "so the dose is given" not in r["error"]


def test_merge_r4_not_triggered_when_kg_reading_is_outside_range():
    # 10 y, 6 lb (2.7 kg): read as kg, 6 kg is also below the range - the over-5 floor (not R4) handles it
    r = cs.drug_dose(HR, 10, 6, indication=OK, weight_unit="lb")
    assert gated(r) and r["weight_check"]["confirmable"] is False and "vetter A R4" not in r["weight_check"]["rule"]
    # g entries are not touched by R4
    g = cs.drug_dose(HR, 10, 18000, indication=OK, weight_unit="g")
    assert not gated(g) and "weight_units_warning" in g


def test_merge_o1_small_weights_shown():
    assert cs._fmt_w(0.0035) == "0.0035" and cs._fmt_w(0.00351234) == "0.00351" and cs._fmt_w(12.345) == "12.35"
    assert cs._fmt_w(0.01) == cs._fmt(0.01) and cs._fmt_w(None) == "None"
    r = cs.drug_dose(HR, 0.5, 3.5, indication=OK, weight_unit="g")
    assert "= 0 kg" not in r["error"] and " 0 kg " not in r["error"] and "3.5 g / 1000 = 0.0035 kg" in r["error"]


def test_merge_o3_confirm_wording_lb_g():
    lbs = 12.0 / LB
    r = cs.drug_dose(HR, 0.5, 26.5, indication=OK, weight_unit="lb")
    assert "If 26.5 lb really is the person's weight as weighed" in r["error"]
    c = cs.drug_dose(HR, 0.5, 26.5, indication=OK, weight_unit="lb", weight_confirmed=True)
    assert "real weight as weighed (26.5 lb)" in c["weight_confirmed_note"] and " in kg," not in c["weight_confirmed_note"]
    g = cs.drug_dose(HR, 0.5, 12000, indication=OK, weight_unit="g", weight_confirmed=True)
    assert "as weighed (12000 g)" in g["weight_confirmed_note"]
    k = cs.drug_dose(HR, 0.5, 12.0, indication=OK, weight_unit="kg", weight_confirmed=True)
    assert "real weight in kg" in k["weight_confirmed_note"]
    d = srv.TOOL_BY_NAME["drug_dose"]["inputSchema"]["properties"]["weight_confirmed"]["description"]
    assert "in its weight_unit" in d and "that many kg" not in d
    assert lbs  # noqa


@pytest.mark.parametrize("u", ["\uff4b\uff47", "\u338f", "\uff2b\uff27.", "\uff4c\uff42", "\u338e"])
def test_merge_o4_nfkc(u):
    unit, why = cs.parse_weight_unit(u)
    if u == "\u338e":                     # the mg sign folds to "mg": refused with its own message
        assert unit is None and why == "refused:milligrams"
    else:
        assert unit in ("kg", "lb") and why is None
    assert cs.parse_weight_unit("\u03bcg") == (None, "refused:micrograms")
    assert cs.parse_weight_unit("\u00b5g") == (None, "refused:micrograms")


def test_merge_o5_no_dose_reply_does_not_say_dose_given():
    for u, w in (("kg", 30), ("g", 30000)):
        r = cs.drug_dose("paracetamol", 30, w, indication="paracetamol_oral_child", weight_unit=u)
        assert "dose" not in r and "doses" not in r and "weight_units_warning" in r
        assert "so the dose is given" not in r["weight_units_warning"]
        assert "so the dose is given" not in r["weight_check"]["rule"] and "No dose is in this reply." in r["weight_units_warning"]
    d = cs.drug_dose("paracetamol", 30, 30, indication="paracetamol_oral_adult", weight_unit="kg")
    assert "dose" in d and "so the dose is given" in d["weight_units_warning"]       # a dose reply keeps it


def test_merge_b_o2_kg_replies_give_no_converted_number():
    k = cs.drug_dose(HR, 4, 60, indication=OK, weight_unit="kg")            # 60 kg at 4 y: gated
    assert gated(k) and "call again with the same number and weight_unit 'lb' or 'g'" in k["error"]
    p = _fmt_lb = cs._fmt(60 * LB)
    assert p not in k["error"] and "if in pounds" not in k["error"]
    assert k["weight_check"]["hints_kg"]["if_entered_in_pounds_kg"] == round(60 * LB, 2)   # data field kept
    w = cs.drug_dose("paracetamol", 30, 30, indication="paracetamol_oral_adult", weight_unit="kg")
    assert "13.61" not in w["weight_units_warning"] and w["weight_units_warning"].endswith(cs._KG_RECALL)
    assert _fmt_lb


def test_merge_migration_idempotent(tmp_path):
    mig = _load(os.path.join(HERE, "round19_migrate_tests.py"), "r19_migrate")
    src = ('r = drug_dose("x", 4, 16)\nr = cs.drug_dose("x", 4, 16, indication="a")\n'
           'a = srv.call_tool("drug_dose", {"medicine": "x", "age_years": 4, "weight_kg": 16})\n'
           'p = subprocess.run([sys.executable, os.path.join(HERE, "calc_safety.py"), "x", "4", "16"])\n'
           'q = live.drug_dose("x", 4, 16)\n')
    once, n, k, c = mig.migrate(src)
    assert (n, k, c) == (2, 1, 1) and "live.drug_dose(\"x\", 4, 16)" in once
    twice, n2, k2, c2 = mig.migrate(once)
    assert twice == once and (n2, k2, c2) == (0, 0, 0)


def _later_backups(live_name):
    """(round, path) of every <name>.before_<NN>merge.py with NN > 19, oldest first (vetter B round 21)."""
    stem = live_name[:-3]
    out = []
    for f in os.listdir(LIVE_DIR):
        m = re.match(r"%s\.before_(\d+)[a-z]?merge\.py$" % re.escape(stem), f)
        if m and int(m.group(1)) > 19:
            out.append((int(m.group(1)), os.path.join(LIVE_DIR, f)))
    return sorted(out)


def test_merge_live_modules_are_round19():
    """Round 19's modules went live at the round 19 merge. A later merge that replaces one backs it up as
    <name>.before_<NN>merge.py (NN > 19): then the first such backup must be the round 19 module (round 19's
    code is what was replaced, unedited), and the live module must be that newest round's staged
    roundNN_<name>.py. With no later backup, the live module must still be the round 19 module."""
    if not os.path.exists(_BEFORE):
        pytest.skip("not merged yet")
    rd = lambda p: open(p, encoding="utf-8").read()  # noqa: E731
    for a, b in (("round19_calc_safety.py", "calc_safety.py"), ("round19_server.py", "server.py")):
        later = _later_backups(b)
        if not later:
            assert rd(os.path.join(HERE, a)) == rd(os.path.join(LIVE_DIR, b)), b
            continue
        assert rd(later[0][1]) == rd(os.path.join(HERE, a)), "%s: first later backup is not round 19's" % b
        newest = os.path.join(HERE, "round%d_%s" % (later[-1][0], b))
        assert os.path.exists(newest), "%s: no staged module for the round %d merge" % (b, later[-1][0])
        assert rd(newest) == rd(os.path.join(LIVE_DIR, b)), "%s: live is not round %d's staged module" % (b, later[-1][0])
