"""homestead-tools: an offline MCP server (stdio) for LM Studio / AnythingLLM.

Tools: drug_dose, list_medicines, search_cards, get_card.
Every result carries the status of the dose entry or card and what that status
means, so the model can see Provisional / Unverified.

Run:    python server.py            (built-in server, Python standard library only)
        python server.py --sdk      (same tools through the official `mcp` package, if installed)
        python server.py --selftest (prints one search and one dose, then exits)

Env:    HOMESTEAD_TOOLDATA  folder with drug_doses.json and cards_index.json (default tools/data)
        HOMESTEAD_CARDS     cards folder (default <repo>/cards)

The dose numbers come only from calc_safety.drug_dose; this file adds no dose logic.
"""
import json
import os
import sys
from typing import Any

HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(HERE))

from homestead_tools import calc_safety  # noqa: E402
from homestead_tools import cards as cardlib  # noqa: E402

SERVER_NAME = "homestead-tools"
SERVER_VERSION = "1.0.0"
KNOWN_PROTOCOLS = ["2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25", "2026-07-28"]
DOSE_RULE = ("Give only the doses this tool returns, with their warnings and sources. If it returns "
             "an error, do not guess a dose. Check status: Provisional and Unverified entries need "
             "extra care.")
INSTRUCTIONS = ("Offline homestead library. For any medicine dose call drug_dose (never dose from "
                "memory). For any practical question call search_cards, then get_card for the full "
                "card. Always tell the user the card or dose status (Verified, Provisional, "
                "Unverified).")


# ------------------------------------------------------------------ tool functions
def _table():
    return calc_safety.load_table()


def _annotate_uses(res, by_id, meanings):
    for it in res.get("choose") or []:
        it["status_by_id"] = {i: by_id.get(i, {}).get("status") for i in it.get("ids", [])}
    if res.get("choose"):
        res["status_meanings_note"] = "status_by_id gives each entry's status; see table_status_meanings."
    for it in res.get("use_instead") or []:
        st = by_id.get(it.get("id"), {}).get("status")
        it["status"] = st
        it["status_note"] = meanings.get(st, "")


def drug_dose(medicine, age_years, weight=None, indication=None, route=None,
              strength_mg=None, strength_per_ml=None, pregnant=None, weight_confirmed=None,
              weight_unit=None, *, weight_kg=None):
    """Wraps calc_safety.drug_dose and adds status information only. weight_confirmed=True is the same as a
    ', weight confirmed' clause in the indication (round 18 weight-for-age guard; same clause rules).
    Round 19: weight (3rd positional; the number as weighed) is read in weight_unit ('kg', 'lb' or 'g'), which is
    required. weight_kg is a keyword-only legacy name, accepted only with weight_unit 'kg' (lead ruling A R1)."""
    res = calc_safety.drug_dose(medicine, age_years, weight, indication=indication, route=route,
                                strength_mg=strength_mg, strength_per_ml=strength_per_ml,
                                pregnant=pregnant, weight_confirmed=weight_confirmed,
                                weight_unit=weight_unit, weight_kg=weight_kg)
    table = _table()
    meanings = table.get("status_meanings") or {}
    by_id = {e.get("id"): e for e in table.get("entries", [])}
    if isinstance(res, dict):
        e = by_id.get(res.get("id"))
        if e is not None:
            res.setdefault("status", e.get("status"))
            res.setdefault("status_note", meanings.get(e.get("status"), ""))
        _annotate_uses(res, by_id, meanings)
        res["table_status_meanings"] = meanings
        res["dose_rule"] = DOSE_RULE
    return res


def list_medicines(query=None):
    table = _table()
    terms = cardlib._terms(query) if query else []
    out = []
    for e in table.get("entries", []):
        hay = " ".join([str(e.get("id")), str(e.get("name")), str(e.get("indication")),
                        str(e.get("route"))] + [str(a) for a in e.get("alternative_names") or []])
        if terms and not all(cardlib._line_hits([t], hay) for t in terms):
            continue
        item = {"id": e.get("id"), "name": e.get("name"),
                "alternative_names": e.get("alternative_names") or [],
                "indication": e.get("indication"), "route": e.get("route"),
                "status": e.get("status")}
        if e.get("pregnancy_only"):
            item["pregnancy_only"] = True
        if e.get("avoid_in_pregnancy"):
            item["avoid_in_pregnancy"] = True
        out.append(item)
    return {"count": len(out), "query": query, "medicines": out,
            "status_meanings": table.get("status_meanings") or {},
            "excluded": table.get("excluded"),
            "how_to_dose": "Call drug_dose with the name and indication set to the id shown here."}


def search_cards(query, limit=10):
    try:
        limit = max(1, min(50, int(limit)))
    except (TypeError, ValueError):
        limit = 10
    hits = cardlib.search(query, limit=limit)
    res = {"query": query, "count": len(hits), "results": hits,
           "card_status_meanings": cardlib.CARD_STATUS_MEANINGS}
    if not hits:
        res["message"] = "No card matched. Try fewer or simpler words, or search the Kiwix library."
    else:
        res["next"] = "Call get_card with a card_id for the whole card, including its sources."
    return res


def get_card(card_id):
    c = cardlib.get_card(card_id)
    if c is None:
        return {"error": "No card with id '%s'. Use search_cards to find card ids." % card_id}
    note = cardlib.CARD_STATUS_MEANINGS.get(c["status"], "")
    res = {"card_id": c["id"], "title": c["title"], "status": c["status"], "status_note": note,
           "flagged_records": c.get("flagged_records", 0),
           "record_format": "TYPE | label | text | source. Numbers in [ ] refer to SRC lines.",
           "text": "\n".join(c["records"])}
    if c.get("flagged_records"):
        res["flag_note"] = ("Records marked [unsupported] or [unverified] were not confirmed by a "
                            "vetter. Do not rely on them.")
    if any(r.startswith("TOOL") for r in c["records"]):
        res["dose_note"] = "This card names medicines. Get any dose from drug_dose, not from memory."
    return res


# ------------------------------------------------------------------ tool descriptions
_NUM = {"type": "number"}
_STR = {"type": "string"}
TOOLS = [
    {"name": "drug_dose", "fn": drug_dose,
     "description": ("Dose of a medicine from the vetted offline dose table, worked out for one "
                     "person's age and weight. Returns the dose, maximums, warnings, sources and "
                     "the entry's status, or a list of uses to choose from, or an error. Give the weight exactly "
                     "as read on the scale with its unit (weight_unit kg, lb or g); never convert it "
                     "yourself - the tool converts. A call without the unit gets no dose. A weight that "
                     "is not plausible for the age gets CHECK THE WEIGHT and no dose: re-check the "
                     "number and its unit before calling again. Never "
                     "give a dose this tool did not return."),
     "inputSchema": {"type": "object", "properties": {
         "medicine": dict(_STR, description="Medicine name, e.g. paracetamol or acetaminophen"),
         "age_years": dict(_NUM, description="Age in years (e.g. 0.5 for 6 months)"),
         "weight": dict(_NUM, description="Body weight as read on the scale, in the unit given in weight_unit "
                                          "(do not convert it)"),
         "weight_unit": {"type": "string", "enum": ["kg", "lb", "g"], "description": (  # = calc_safety.WEIGHT_UNITS (tested)
             "Unit the person was weighed in: kg (kilograms), lb (pounds) or g (grams). Required; the tool "
             "never assumes kg. Ounces, stone and mg are not accepted.")},
         "indication": dict(_STR, description="What it is for, or an entry id from list_medicines"),
         "route": dict(_STR, description="oral, rectal, IM, IV, topical ... (optional)"),
         "strength_mg": dict(_NUM, description="Tablet strength in mg, to count tablets (optional)"),
         "strength_per_ml": dict(_NUM, description="Liquid strength in mg per mL (optional)"),
         "pregnant": {"type": "boolean", "description": "True if the person is pregnant"},
         "weight_confirmed": {"type": "boolean", "description": (
             "Only after a CHECK THE WEIGHT reply: true if the weight really is the number as entered, in its "
             "weight_unit (re-weighed). Never set it to get past the check without re-checking.")}},
         "required": ["medicine", "age_years", "weight", "weight_unit"]},
     # round 19: these required fields are checked by calc_safety itself (fuller refusal text, legacy
     # weight_kg accepted for weight, ASSUME_KG_WHEN_UNIT_MISSING toggle), not by call_tool's generic check
     "checked_by_fn": ["weight", "weight_unit"],
     # round 19 merge (vetter B O1): weight_kg is no longer offered to the model (a field named kg invites a
     # converted number); older callers may still send it, and calc_safety accepts it only with weight_unit 'kg'
     "legacy_args": ["weight_kg"]},
    {"name": "list_medicines", "fn": list_medicines,
     "description": ("List the medicines in the offline dose table (names, ids, uses, routes, "
                     "status). Optional query filters by name, use or id."),
     "inputSchema": {"type": "object", "properties": {
         "query": dict(_STR, description="Optional words to filter by, e.g. 'fever' or 'amoxicillin'")}}},
    {"name": "search_cards", "fn": search_cards,
     "description": ("Keyword search of the vetted homestead card library (first aid, water, food, "
                     "farming, shelter, repairs ...). Returns card ids, titles, status and the "
                     "matching lines."),
     "inputSchema": {"type": "object", "properties": {
         "query": dict(_STR, description="A few key words, e.g. 'trench foot' or 'pressure canning beans'"),
         "limit": {"type": "integer", "description": "Most cards to return (default 10)", "default": 10}},
         "required": ["query"]}},
    {"name": "get_card", "fn": get_card,
     "description": "Full text of one card (all records and sources) by its id, e.g. H001.",
     "inputSchema": {"type": "object", "properties": {
         "card_id": dict(_STR, description="Card id from search_cards, e.g. H001")},
         "required": ["card_id"]}},
]
TOOL_BY_NAME = {t["name"]: t for t in TOOLS}


def call_tool(name, arguments):
    t = TOOL_BY_NAME.get(name)
    if t is None:
        raise KeyError(name)
    props = t["inputSchema"]["properties"]
    legacy = t.get("legacy_args", ())
    args = {k: v for k, v in (arguments or {}).items() if (k in props or k in legacy) and v is not None}
    missing = [k for k in t["inputSchema"].get("required", []) if k not in args
               and k not in t.get("checked_by_fn", ())]
    if missing:
        return {"error": "Missing argument(s): %s" % ", ".join(missing)}
    return t["fn"](**args)


# ------------------------------------------------------------------ built-in stdio server
def _result_payload(res):
    text = json.dumps(res, ensure_ascii=False, indent=1)
    is_err = isinstance(res, dict) and "error" in res and not res.get("doses")
    return {"content": [{"type": "text", "text": text}], "isError": bool(is_err)}


def handle(msg):
    """Handle one JSON-RPC message. Returns a response dict, or None for notifications."""
    mid = msg.get("id")
    method = msg.get("method")
    if mid is None:  # notification (e.g. notifications/initialized)
        return None

    def ok(result):
        return {"jsonrpc": "2.0", "id": mid, "result": result}

    def err(code, text):
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": text}}

    params = msg.get("params") or {}
    if method == "initialize":
        asked = params.get("protocolVersion")
        return ok({"protocolVersion": asked if asked in KNOWN_PROTOCOLS else KNOWN_PROTOCOLS[2],
                   "capabilities": {"tools": {"listChanged": False}},
                   "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                   "instructions": INSTRUCTIONS})
    if method == "ping":
        return ok({})
    if method == "tools/list":
        return ok({"tools": [{"name": t["name"], "description": t["description"],
                              "inputSchema": t["inputSchema"]} for t in TOOLS]})
    if method == "tools/call":
        name = params.get("name")
        if name not in TOOL_BY_NAME:
            return err(-32602, "Unknown tool: %s" % name)
        try:
            res = call_tool(name, params.get("arguments") or {})
        except Exception as e:  # report to the model instead of crashing the server
            return ok({"content": [{"type": "text", "text": "Tool failed: %s: %s"
                                    % (type(e).__name__, e)}], "isError": True})
        return ok(_result_payload(res))
    if method in ("resources/list", "prompts/list"):
        return ok({method.split("/")[0]: []})
    return err(-32601, "Method not found: %s" % method)


def serve_builtin(stdin=None, stdout=None):
    if stdin is None:
        stdin = sys.stdin
        stdin.reconfigure(encoding="utf-8", errors="replace")  # MCP messages are UTF-8 (Windows default is not)
    if stdout is None:
        stdout = sys.stdout
        stdout.reconfigure(encoding="utf-8", newline="\n")
    for line in stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        else:
            batch = msg if isinstance(msg, list) else [msg]
            out = [r for r in (handle(m) for m in batch if isinstance(m, dict)) if r is not None]
            resp = out if isinstance(msg, list) else (out[0] if out else None)
        if resp:
            stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            stdout.flush()


# ------------------------------------------------------------------ optional SDK server
def sdk_schema_patch(app):
    """Lead ruling A R2 (round 19 merge): make the SDK's advertised drug_dose schema require weight and
    weight_unit, with the unit enum, as the built-in schema does. It touches a private attribute of the mcp
    package (2.x), so any failure leaves the SDK schema as it was (calc_safety still refuses a call with no
    unit). Returns True if the schema was patched."""
    try:
        params = app._tool_manager.get_tool("drug_dose").parameters
        built = TOOL_BY_NAME["drug_dose"]["inputSchema"]
        params["required"] = list(built["required"])
        params["properties"].pop("weight_kg", None)      # legacy name: accepted, not offered (vetter B O1)
        params["properties"]["weight_unit"]["enum"] = list(built["properties"]["weight_unit"]["enum"])
        for k, v in built["properties"].items():   # same field schema (type, enum, description) as built-in
            if k in params["properties"]:
                params["properties"][k] = json.loads(json.dumps(v))   # vetter B round 21 R2: Any has no type
        return True
    except Exception as e:  # noqa: BLE001 - a schema patch must never stop the server
        sys.stderr.write("SDK schema patch skipped (%s: %s); calc_safety still refuses a missing unit.\n"
                         % (type(e).__name__, e))
        return False


def build_sdk_app():
    """The SDK server object with all four tools registered (used by serve_sdk and the schema test).
    Same tools through the official `mcp` package (version 2.x API: MCPServer)."""
    from mcp.server.mcpserver import MCPServer

    app = MCPServer(SERVER_NAME, instructions=INSTRUCTIONS, version=SERVER_VERSION)

    @app.tool(name="drug_dose", description=TOOL_BY_NAME["drug_dose"]["description"])
    # vetter B round 21 (R2; lead ruling 4): the number and true/false arguments are passed through RAW (Any), as
    # on the built-in path. With float/bool annotations pydantic (lax mode) turned JSON true into 1.0 (a 1 kg weight
    # or a 1-year age) and "yes"/"true"/1 into pregnant=True or weight_confirmed=True before calc_safety could see
    # them. calc_safety does all the type checks itself (bool refusal, "must be numbers", pregnant must be exactly
    # True). The advertised schema is copied from the built-in one by sdk_schema_patch (number/boolean types).
    def _drug_dose(medicine: str, age_years: Any, weight: Any = None,
                   weight_unit: str | None = None, indication: str | None = None,
                   route: str | None = None, strength_mg: Any = None,
                   strength_per_ml: Any = None, pregnant: Any = None,
                   weight_confirmed: Any = None, weight_kg: Any = None) -> str:
        # round 19: weight and weight_unit have Python defaults so a missing one reaches calc_safety's refusal
        # text (the SDK would otherwise answer with a bare validation error). The advertised schema is patched
        # below to mark them required, with the unit enum (lead ruling A R2). weight_kg stays accepted for older
        # callers but is taken out of the advertised schema (vetter B O1), as on the built-in path.
        return json.dumps(drug_dose(medicine, age_years, weight, indication, route,
                                    strength_mg, strength_per_ml, pregnant, weight_confirmed,
                                    weight_unit, weight_kg=weight_kg),
                          ensure_ascii=False, indent=1)

    sdk_schema_patch(app)

    @app.tool(name="list_medicines", description=TOOL_BY_NAME["list_medicines"]["description"])
    def _list_medicines(query: str | None = None) -> str:
        return json.dumps(list_medicines(query), ensure_ascii=False, indent=1)

    @app.tool(name="search_cards", description=TOOL_BY_NAME["search_cards"]["description"])
    def _search_cards(query: str, limit: int = 10) -> str:
        return json.dumps(search_cards(query, limit), ensure_ascii=False, indent=1)

    @app.tool(name="get_card", description=TOOL_BY_NAME["get_card"]["description"])
    def _get_card(card_id: str) -> str:
        return json.dumps(get_card(card_id), ensure_ascii=False, indent=1)

    return app


def serve_sdk():
    """Same tools through the official `mcp` package (version 2.x API: MCPServer)."""
    build_sdk_app().run("stdio")


def selftest():
    """Plain-ASCII check the owner can run in PowerShell."""
    print("Cards folder:", cardlib.cards_dir())
    print("Cards loaded:", len(cardlib.load_cards()))
    print("Medicines in dose table:", list_medicines()["count"])
    s = search_cards("burn", limit=1)
    top = s["results"][0] if s["results"] else None
    print("Search 'burn' top card:", top and "%s (%s)" % (top["card_id"], top["status"]))
    d = drug_dose("paracetamol", 30, weight=70, weight_unit="kg")
    print("Dose check paracetamol 30 y 70 kg:",
          "answered" if "error" not in d else "ERROR " + d["error"][:100],
          "| status:", d.get("status"))
    print("SELFTEST DONE")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--selftest" in argv:
        selftest()
        return
    if "--sdk" in argv:
        try:
            serve_sdk()
            return
        except ImportError as e:
            sys.stderr.write("mcp package not usable (%s); using the built-in server.\n" % e)
    serve_builtin()


if __name__ == "__main__":
    main()
