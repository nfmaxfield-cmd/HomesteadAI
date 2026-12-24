"""Round 19 (drafter, 2026-12-24): explicit weight unit. Tests the staging module round19_calc_safety.py and
round19_server.py against the live modules (tools/homestead_tools/calc_safety.py, server.py), real data.
Run: cd tools && python3 -m pytest -q data/staging/test_round19_unit.py"""
import importlib.util
import json
import math
import os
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
    assert k["error"].replace("Weigh again or re-check the units and call again with the number as weighed and its "
                              "weight_unit (kg, lb or g) - do not convert it yourself.",
                              "Weigh again or re-check the units and call again with the weight in kg.").replace(
        "This weight cannot be confirmed (see the rule above); re-check the number and its unit.",
        "This weight cannot be confirmed as kg (see the rule above); re-enter it in kg.") == lv["error"]


def test_kg_gated_reply_only_wording_changes():
    for a, w in ((0.5, 12.0), (3, 30.8), (10, 70), (30, 14.0), (30, 160), (8, 2.0), (0.5, 3800)):
        r = cs.drug_dose(HR, a, w, indication=OK, weight_unit="kg")
        lv = live.drug_dose(HR, a, w, indication=OK)
        assert set(r) == set(lv) and {k: v for k, v in r.items() if k not in ("error", "weight_units_warning")} == \
            {k: v for k, v in lv.items() if k not in ("error", "weight_units_warning")}, (a, w)


def test_low_warning_with_lb_unit():
    # 10 y entered 40 lb = 18.1 kg: under the 5th percentile, over 1/10 of the 95th -> warning only (ruling 5)
    r = cs.drug_dose(HR, 10, 40, indication=OK, weight_unit="lb")
    assert not gated(r) and "CHECK UNITS" in r["weight_units_warning"] and "entered as 40 lb" in r["weight_units_warning"]
    assert r["weight_check"]["hints_kg"]["if_unit_was_kg_kg"] == 40.0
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
    assert "weight_kg" in props and "2.2" not in props["weight"]["description"]
    r = srv.call_tool("drug_dose", {"medicine": HR, "age_years": 4, "weight": 24.3, "weight_unit": "lb",
                                    "indication": OK})
    assert abs(r["weight_kg"] - 24.3 * LB) < 1e-9 and r["weight_entered"]["unit"] == "lb" and "dose_rule" in r
    r2 = srv.call_tool("drug_dose", {"medicine": HR, "age_years": 4, "weight_kg": 24.3, "weight_unit": "lb",
                                     "indication": OK})
    assert r2 == r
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
                props = getattr(tools["drug_dose"], "input_schema", None) or tools["drug_dose"].inputSchema; props = props["properties"]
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
