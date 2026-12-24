# round 19 merge (2026-12-24): drug_dose calls on the live module name weight_unit='kg' (round19_migrate_tests.py)
"""Tests for server.py, cards.py and build_index.py using FAKE data only
(test_data/drug_doses.json and the fixture cards in test_data/cards).

Run:  cd tools && python3 -m pytest -q homestead_tools
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TEST_DATA = os.path.join(HERE, "test_data")
FIX_CARDS = os.path.join(TEST_DATA, "cards")
TMP = tempfile.mkdtemp(prefix="homestead_test_")
os.environ["HOMESTEAD_TOOLDATA"] = TEST_DATA
os.environ["HOMESTEAD_CARDS"] = FIX_CARDS
os.environ["HOMESTEAD_CARDS_INDEX"] = os.path.join(TMP, "cards_index.json")  # never write into the repo

from homestead_tools import calc_safety, cards, server  # noqa: E402

SERVER = os.path.join(HERE, "server.py")


def _env():
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    return env


# ------------------------------------------------------------------ drug_dose
def test_drug_dose_wraps_calc_exactly():
    cases = [
        (("testamol", 10, 30), {"indication": "fever", "route": "Oral"}),
        (("testacillin", 30, 70), {}),                      # several uses -> choose
        (("nothingamol", 10, 30), {}),                      # not in table
        (("testpreg", 30, 60), {"indication": "TEST-pregonly"}),  # refused unless pregnant
        (("testpreg", 30, 60), {"indication": "TEST-avoidpreg", "pregnant": True}),
        (("testamol", 10, 30), {"indication": "fever", "route": "Oral", "strength_mg": 500}),
    ]
    for args, kw in cases:
        raw = calc_safety.drug_dose(*args, **kw, weight_unit='kg')
        wrapped = server.drug_dose(*args, **kw, weight_unit='kg')
        for k, v in raw.items():
            if k in ("choose", "use_instead"):  # only status fields added to each item
                for a, b in zip(v, wrapped[k]):
                    assert {x: y for x, y in b.items() if not x.startswith("status")} == a
            else:
                assert wrapped[k] == v, (args, kw, k)
        assert "table_status_meanings" in wrapped and "dose_rule" in wrapped


def test_drug_dose_carries_status():
    r = server.drug_dose("testamol", 10, 30, indication="fever", route="Oral", weight_unit='kg')
    assert r["status"] == "Provisional"
    assert r["status_note"] == calc_safety.load_table()["status_meanings"]["Provisional"]
    c = server.drug_dose("testacillin", 30, 70, weight_unit='kg')
    assert c["choose"] and all(it["status_by_id"] for it in c["choose"])
    for it in c["choose"]:
        for i, st in it["status_by_id"].items():
            assert st == "Provisional", (i, st)


def test_call_tool_arguments():
    assert "error" in server.call_tool("drug_dose", {"medicine": "testamol"})  # missing age/weight
    r = server.call_tool("drug_dose", {"medicine": "testamol", "age_years": 10, "weight_kg": 30, "weight_unit": "kg",
                                       "indication": "fever", "route": "Oral", "junk": 1,
                                       "strength_mg": None})
    assert r["id"] == "TEST-testamol-oral"


# ------------------------------------------------------------------ list_medicines
def test_list_medicines():
    r = server.list_medicines()
    assert r["count"] == len(calc_safety.load_table()["entries"])
    assert all(m["status"] for m in r["medicines"]) and r["status_meanings"]
    q = server.list_medicines("bladder")
    assert {m["id"] for m in q["medicines"]} == {"TEST-testacillin-bladder-women",
                                                 "TEST-testacillin-bladder-men"}
    assert server.list_medicines("TM-BRAND")["count"] >= 1  # alternative name
    assert server.list_medicines("zzznothing")["count"] == 0
    preg = {m["id"]: m for m in server.list_medicines("testpreg")["medicines"]}
    assert preg["TEST-pregonly"].get("pregnancy_only") is True


# ------------------------------------------------------------------ cards
def test_search_cards():
    r = server.search_cards("boil creek water")
    assert r["results"][0]["card_id"] == "H901"
    top = r["results"][0]
    assert top["status"] == "Provisional" and top["status_note"]
    assert any("rolling boil" in ln for ln in top["matching_lines"])
    assert top["flagged_records"] == 1
    w = server.search_cards("splitting wood")
    assert w["results"][0]["card_id"] == "H902" and w["results"][0]["status"] == "Unverified"
    assert server.search_cards("H902")["results"][0]["card_id"] == "H902"
    assert server.search_cards("qqqq zzzz")["count"] == 0
    assert len(server.search_cards("TEST", limit=1)["results"]) == 1


def test_get_card():
    c = server.get_card("h901")
    assert c["card_id"] == "H901" and c["status"] == "Provisional" and c["status_note"]
    assert c["text"].startswith("CARD | H901") and "SRC | [1]" in c["text"]
    assert c["flag_note"] and c["dose_note"]
    c2 = server.get_card("H902")
    assert "" not in c2["text"].split("\n")  # blank lines dropped
    assert "error" in server.get_card("H999")


def test_pipe_inside_text():
    p = cards.split_record("FACT | pipe | A text with a | pipe inside it | [1]")
    assert p == ["FACT", "pipe", "A text with a | pipe inside it", "[1]"]


def test_index_build_and_stale_file():
    tmp_cards = os.path.join(TMP, "cards")
    shutil.copytree(FIX_CARDS, tmp_cards, dirs_exist_ok=True)
    idx = os.path.join(TMP, "idx2.json")
    old = (os.environ.get("HOMESTEAD_CARDS"), os.environ.get("HOMESTEAD_CARDS_INDEX"))
    os.environ["HOMESTEAD_CARDS"] = tmp_cards
    os.environ["HOMESTEAD_CARDS_INDEX"] = idx
    try:
        data = cards.build_index()
        assert data["card_count"] == 2
        saved = json.load(open(idx, encoding="utf-8"))
        c = {x["id"]: x for x in saved["cards"]}["H901"]
        for k in ("id", "title", "status", "path", "asks", "record_count"):
            assert k in c
        assert c["asks"] == ["How long do I boil creek water?"] and c["record_count"] == 7
        # edit a card after indexing: the edit must be found, not the stale index
        f = os.path.join(tmp_cards, "batchT", "H902.md")
        with open(f, "a", encoding="utf-8") as fh:
            fh.write("FACT | new | TEST newword quokka | [1]\n")
        os.utime(f, (time.time() + 5, time.time() + 5))
        assert server.search_cards("quokka")["results"][0]["card_id"] == "H902"
        # missing index: falls back to scanning files
        os.remove(idx)
        cards._MEM.clear()
        assert server.get_card("H901")["card_id"] == "H901"
    finally:
        os.environ["HOMESTEAD_CARDS"], os.environ["HOMESTEAD_CARDS_INDEX"] = old
        cards._MEM.clear()


def test_real_library_parses():
    """Every real card file parses with a known status (no web, read-only)."""
    real = os.path.join(os.path.dirname(os.path.dirname(HERE)), "cards")
    files = cards.card_files(real)
    if not files:
        return
    for f in files:
        c = cards.parse_card(f, real)
        assert c["status"] in cards.CARD_STATUS_MEANINGS, (f, c["status"])
        assert c["records"][0].startswith("CARD"), f


# ------------------------------------------------------------------ stdio round trip
def _rpc(proc, msg):
    proc.stdin.write(json.dumps(msg) + "\n")
    proc.stdin.flush()
    if "id" not in msg:
        return None
    return json.loads(proc.stdout.readline())


def test_stdio_round_trip_builtin():
    proc = subprocess.Popen([sys.executable, SERVER], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, encoding="utf-8", env=_env())
    try:
        init = _rpc(proc, {"jsonrpc": "2.0", "id": 1, "method": "initialize",
                           "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                                      "clientInfo": {"name": "test", "version": "0"}}})
        assert init["result"]["protocolVersion"] == "2025-06-18"
        assert init["result"]["serverInfo"]["name"] == "homestead-tools"
        _rpc(proc, {"jsonrpc": "2.0", "method": "notifications/initialized"})
        tl = _rpc(proc, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        names = {t["name"] for t in tl["result"]["tools"]}
        assert names == {"drug_dose", "list_medicines", "search_cards", "get_card"}
        r = _rpc(proc, {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                        "params": {"name": "drug_dose", "arguments": {
                            "medicine": "testamol", "age_years": 10, "weight_kg": 30, "weight_unit": "kg",
                            "indication": "fever", "route": "Oral"}}})
        body = json.loads(r["result"]["content"][0]["text"])
        assert r["result"]["isError"] is False
        assert body == json.loads(json.dumps(server.drug_dose("testamol", 10, 30, indication="fever",
                                                              route="Oral", weight_unit='kg')))
        s = _rpc(proc, {"jsonrpc": "2.0", "id": 4, "method": "tools/call",
                        "params": {"name": "search_cards", "arguments": {"query": "boil"}}})
        assert json.loads(s["result"]["content"][0]["text"])["results"][0]["card_id"] == "H901"
        e = _rpc(proc, {"jsonrpc": "2.0", "id": 5, "method": "tools/call",
                        "params": {"name": "get_card", "arguments": {"card_id": "H999"}}})
        assert e["result"]["isError"] is True
        u = _rpc(proc, {"jsonrpc": "2.0", "id": 6, "method": "nope"})
        assert u["error"]["code"] == -32601
        bad = proc.stdin.write("not json\n") and proc.stdin.flush()
        assert bad is None
        assert json.loads(proc.stdout.readline())["error"]["code"] == -32700
    finally:
        proc.stdin.close()
        proc.wait(timeout=10)


def test_stdio_round_trip_sdk():
    """Official mcp client against both the --sdk server and the built-in server."""
    try:
        import anyio
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        import mcp.server.mcpserver  # noqa: F401
    except ImportError:
        return

    async def run(extra):
        params = StdioServerParameters(command=sys.executable, args=[SERVER] + extra, env=_env())
        async with stdio_client(params) as (rd, wr):
            async with ClientSession(rd, wr) as s:
                await s.initialize()
                tools = await s.list_tools()
                assert {t.name for t in tools.tools} == {"drug_dose", "list_medicines",
                                                         "search_cards", "get_card"}
                r = await s.call_tool("drug_dose", {"medicine": "testamol", "age_years": 10,
                                                    "weight_kg": 30, "weight_unit": "kg", "indication": "fever",
                                                    "route": "Oral"})
                body = json.loads(r.content[0].text)
                assert body["id"] == "TEST-testamol-oral" and body["status"] == "Provisional"
                g = await s.call_tool("get_card", {"card_id": "H901"})
                assert json.loads(g.content[0].text)["status"] == "Provisional"

    anyio.run(run, ["--sdk"])
    anyio.run(run, [])


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
