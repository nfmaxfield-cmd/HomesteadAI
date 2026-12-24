"""Round 21 live tests (vetter B's proposed tests, adopted and adapted by the round 21 merger, 2026-12-24).

Run from tools/:  python3 -m pytest -q data/staging/test_round21_live.py
They test the LIVE modules and the live table, so they are skipped until round 21 is merged. The four-path test
sends the same 22 drug_dose calls (vetter B probes/paths.py) through: direct calc_safety, server.call_tool, the
built-in stdio server and the MCP SDK stdio server; all four must give the same reply.
"""
import json
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(TOOLS, "data")
sys.path.insert(0, TOOLS)
from homestead_tools import calc_safety as cs  # noqa: E402
from homestead_tools import server as srv  # noqa: E402

SERVER = os.path.join(TOOLS, "homestead_tools", "server.py")
P = dict(indication="paracetamol_oral_child", weight_unit="kg")
pytestmark = pytest.mark.skipif(not os.path.exists(os.path.join(DATA, "drug_doses.before_21merge.json")),
                                reason="round 21 not merged yet")


@pytest.fixture(autouse=True)
def _real_table(monkeypatch):
    # other test files point HOMESTEAD_TOOLDATA at fixtures; these tests use the real table (as test_weight_guard)
    monkeypatch.setenv("HOMESTEAD_TOOLDATA", DATA)


@pytest.mark.parametrize("kw", [dict(age_years=True), dict(age_years=False), dict(strength_mg=True),
                                dict(strength_per_ml=False), dict(weight=True), dict(weight_kg=True)])
def test_bool_numbers_refused_direct_and_call_tool(kw):
    a = dict(age_years=5, weight=18)
    a.update(kw)
    if "weight_kg" in kw:
        a.pop("weight")
    r = cs.drug_dose("paracetamol", a.pop("age_years"), a.pop("weight", None), **P, **a)
    assert "IS NOT A NUMBER - NO DOSE GIVEN" in r["error"] and "dose" not in r
    t = srv.call_tool("drug_dose", dict(medicine="paracetamol", age_years=5, weight=18, **P) | kw)
    assert "IS NOT A NUMBER" in t["error"]


def test_numeric_calls_unchanged_by_guard():
    r = cs.drug_dose("paracetamol", 5, 18, **P, strength_mg=250)
    assert r["dose"]["mg_low"] == 270.0 and "error" not in r


# ------------------------------------------------------------------ four paths, 22 cases (lead ruling 4)
B = dict(medicine="paracetamol", weight_unit="kg", indication="paracetamol_oral_child")
OXY = dict(medicine="oxytocin", weight_unit="kg", age_years=30, weight=65, indication="oxytocin_pph_prevention")
CASES = [
    ("weight true", dict(B, age_years=5, weight=True)),
    ("weight false", dict(B, age_years=5, weight=False)),
    ("weight_kg true", dict(B, age_years=5, weight_kg=True)),
    ("weight 18", dict(B, age_years=5, weight=18)),
    ("weight 18.0", dict(B, age_years=5, weight=18.0)),
    ("weight '18'", dict(B, age_years=5, weight="18")),
    ("weight 'true'", dict(B, age_years=5, weight="true")),
    ("weight '18 kg'", dict(B, age_years=5, weight="18 kg")),
    ("weight 1", dict(B, age_years=5, weight=1)),
    ("age true", dict(B, age_years=True, weight=10)),
    ("age false", dict(B, age_years=False, weight=3.5)),
    ("age '5'", dict(B, age_years="5", weight=18)),
    ("age '6 months'", dict(B, age_years="6 months", weight=7.5)),
    ("strength_mg true", dict(B, age_years=5, weight=18, strength_mg=True)),
    ("zinc age 0.4995", dict(medicine="zinc", weight_unit="kg", age_years=0.4995, weight=7.5, indication="diarrhoea")),
    ("oxy preg true", dict(OXY, pregnant=True)),
    ("oxy preg 1", dict(OXY, pregnant=1)),
    ("oxy preg 'true'", dict(OXY, pregnant="true")),
    ("oxy preg 'yes'", dict(OXY, pregnant="yes")),
    ("oxy 11.9 preg true", dict(OXY, age_years=11.9, weight=40, pregnant=True)),
    ("wconf 1", dict(B, age_years=5, weight=60, weight_confirmed=1)),
    ("wconf 'true'", dict(B, age_years=5, weight=60, weight_confirmed="true")),
]


def _direct(a):
    a = dict(a)
    m, age, w = a.pop("medicine"), a.pop("age_years"), a.pop("weight", None)
    return json.loads(json.dumps(cs.drug_dose(m, age, w, **a), ensure_ascii=False))


def _builtin(cases):
    p = subprocess.Popen([sys.executable, SERVER], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
                         env=dict(os.environ, HOMESTEAD_TOOLDATA=DATA))
    out = []
    for i, (_, a) in enumerate(cases):
        p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i + 1, "method": "tools/call",
                                  "params": {"name": "drug_dose", "arguments": a}}) + "\n")
        p.stdin.flush()
        out.append(json.loads(json.loads(p.stdout.readline())["result"]["content"][0]["text"]))
    p.stdin.close()
    p.wait()
    return out


def _sdk(cases):
    anyio = pytest.importorskip("anyio")
    pytest.importorskip("mcp")
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    out = []

    async def run():
        async with stdio_client(StdioServerParameters(command=sys.executable, args=[SERVER, "--sdk"],
                                                         env=dict(os.environ, HOMESTEAD_TOOLDATA=DATA))) as (rd, wr):
            async with ClientSession(rd, wr) as s:
                await s.initialize()
                tl = await s.list_tools()
                out.append([t for t in tl.tools if t.name == "drug_dose"][0].input_schema)
                for _, a in cases:
                    r = await s.call_tool("drug_dose", a)
                    t = r.content[0].text
                    try:
                        out.append(json.loads(t))
                    except ValueError:
                        out.append({"NOT JSON": t})
    anyio.run(run)
    return out


def test_all_22_cases_same_reply_on_all_four_paths():
    sch, *sdk = _sdk(CASES)
    for k, v in srv.TOOL_BY_NAME["drug_dose"]["inputSchema"]["properties"].items():
        assert sch["properties"][k] == v, k          # advertised types survive the Any annotations
    bi = _builtin(CASES)
    assert len(CASES) == 22
    for (n, a), b, s in zip(CASES, bi, sdk):
        d = _direct(a)
        c = json.loads(json.dumps(srv.call_tool("drug_dose", a), ensure_ascii=False))
        assert c == b == s, n                                    # the three server paths: the same reply
        assert all(c.get(k) == v for k, v in d.items()), n       # the server only adds its rule keys to calc_safety's
    R = dict(zip([n for n, _ in CASES], sdk))
    for n in ("weight true", "weight false", "weight_kg true"):
        assert "WEIGHT IS NOT A NUMBER" in R[n]["error"]
    for n in ("age true", "age false"):
        assert "AGE_YEARS IS NOT A NUMBER" in R[n]["error"]
    assert "STRENGTH_MG IS NOT A NUMBER" in R["strength_mg true"]["error"]
    assert R["weight '18'"]["id"] == "paracetamol_oral_child" and R["oxy preg true"]["id"] == "oxytocin_pph_prevention"
    for n in ("oxy preg 1", "oxy preg 'true'", "oxy preg 'yes'"):
        assert "error" in R[n], n                    # only exactly True counts as pregnant
    for n in ("wconf 1", "wconf 'true'"):
        assert "dose" not in R[n], n                 # weight gate kept: only exactly True confirms
    assert R["oxy 11.9 preg true"]["id"] == "oxytocin_pph_prevention"   # lead ruling 2: no min age


def test_sdk_schema_patch_applies():
    pytest.importorskip("mcp")
    app = srv.build_sdk_app()
    params = app._tool_manager.get_tool("drug_dose").parameters
    assert params["properties"]["age_years"] == srv.TOOL_BY_NAME["drug_dose"]["inputSchema"]["properties"]["age_years"]
    assert srv.sdk_schema_patch(app) is True


# ------------------------------------------------------------------ exclusive bounds and display (lead ruling 3)
def _applies(r):
    return [o["label"] for o in (r.get("other_doses") or r.get("doses") or []) if o.get("applies")]


@pytest.mark.parametrize("age", [0.25, 0.499, 0.4995, 0.49999, 182 / 365])
def test_zinc_under_6_months_no_gap(age):
    r = cs.drug_dose("zinc", age, 7, indication="diarrhoea", weight_unit="kg")
    assert "error" not in r and r.get("main_dose_withheld")
    assert "Infant under 6 months" in _applies(r)
    assert "MSF Acute diarrhoea: under 6 months 10 mg once daily for 10 days" in _applies(r)


@pytest.mark.parametrize("age", [0.5, 0.5001, 183 / 365, "0.5"])
def test_zinc_6_months_main_only(age):
    r = cs.drug_dose("zinc", age, 7.8, indication="diarrhoea", weight_unit="kg")
    assert "error" not in r and not r.get("main_dose_withheld")
    assert not any("under 6 months" in x.lower() for x in _applies(r))


def test_vitamin_a_and_d_no_gap_no_overlap():
    for ind, under, over in (("measles", "vitamin_a_measles_under6m", "vitamin_a_measles_6to11m"),
                             ("routine vitamin A supplementation (prevention)", "vitamin_a_routine_under6m",
                              "vitamin_a_routine_6to11m")):
        for a, want in ((0.4995, under), (0.49999, under), (0.5, over)):
            r = cs.drug_dose("vitamin A", a, 7.5, indication=ind, weight_unit="kg")
            assert r.get("id") == want, (a, r.get("error"))
    for a, want in ((0.2499, "vitamin_d_rickets_under3m"), (0.24995, "vitamin_d_rickets_under3m"),
                    (0.25, "vitamin_d_rickets_3to11m")):
        assert cs.drug_dose("vitamin D", a, 5.5, indication="rickets", weight_unit="kg").get("id") == want, a
    r = cs.drug_dose("vitamin A", 0.5, 7.5, indication="vitamin_a_measles_under6m", weight_unit="kg")
    assert r["error"].startswith("Only covers age under 0.5 years (person is 0.5)")


def test_every_exclusive_band_is_followed_without_gap():
    """Vetter B's proposed whole-table check: every max_age_exclusive limit X on an entry is the min_age_years of
    another entry of the same medicine and the same main use, or (on an alternative) of the entry or a line."""
    t = cs.load_table()
    for e in t["entries"]:
        same = [x for x in t["entries"] if x["name"] == e["name"] and
                cs._base_use(x["indication"]).lower() == cs._base_use(e["indication"]).lower()]
        starts = {x.get("min_age_years") for x in same} | {a.get("min_age_years") for x in same
                                                           for a in x.get("alternative_doses") or []}
        for sp in [e] + list(e.get("alternative_doses") or []):
            if sp.get("max_age_exclusive") is True:
                assert sp["max_age_years"] in starts, (e["id"], sp.get("label"))


def test_exclusive_flag_only_changes_the_boundary():
    assert cs._over_max(0.5, 0.5) is False and cs._over_max(0.5, 0.5, True) is True
    assert cs._over_max(0.4995, 0.5, True) is False and cs._over_max(5.995, 5.99) is False


def test_refusal_age_not_rounded_onto_limit_and_under_1_shown_to_4_figures():
    r = cs.drug_dose("oxytocin", 11.999, 40, indication="oxytocin_labour_second_twin", pregnant=True, weight_unit="kg")
    assert "(person is 11.999)" in r["error"]
    r = cs.drug_dose("vitamin A", 0.4995, 7.5, indication="vitamin_a_measles_6to11m", weight_unit="kg")
    assert "Not covered under age 0.5 years (person is 0.4995)" in r["error"]


# ------------------------------------------------------------------ EC lead and 'no wound' (lead rulings 5, 6)
def test_ec_inducer_call_leads_with_the_double_dose():
    r = cs.drug_dose("levonorgestrel", 25, 60, indication="after rape, on efavirenz", weight_unit="kg")
    assert list(r)[0] == "lead_dose" and r["lead_dose"]["fixed_dose"].startswith("3 mg")
    assert r["warnings"][0].startswith("LEAD DOSE:")
    r = cs.drug_dose("levonorgestrel", 25, 60, indication="emergency contraception, threw up", weight_unit="kg")
    assert r["id"] == "levonorgestrel_emergency_contraception" and "lead_dose" not in r


def test_no_wound_does_not_confirm_prophylaxis():
    for m in ("metronidazole", "penicillin G"):
        r = cs.drug_dose(m, 30, 70, indication="wound at high risk of infection, no wound", weight_unit="kg")
        assert r.get("confirm") and "fixed_dose" not in r, m
