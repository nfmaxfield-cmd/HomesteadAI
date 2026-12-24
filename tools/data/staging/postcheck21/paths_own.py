"""Post-check 21: own cases on 4 paths (direct, call_tool, built-in stdio, SDK stdio). Full-reply compare."""
import sys, os, json, subprocess, math
TOOLS = sys.argv[1]; sys.path.insert(0, TOOLS)
os.environ["HOMESTEAD_TOOLDATA"] = os.path.join(TOOLS, "data")
from homestead_tools import calc_safety as cs
from homestead_tools import server as srv
SERVER = os.path.join(TOOLS, "homestead_tools", "server.py")
B = dict(medicine="paracetamol", weight_unit="kg", indication="paracetamol_oral_child")
OXY = dict(medicine="oxytocin", weight_unit="kg", age_years=30, weight=65, indication="oxytocin_pph_prevention")
NAN = float("nan"); INF = float("inf")
CASES = []
for v in (True, False, None, "true", "yes", 1, "1", 0, "false", "False", 1.0):
    CASES.append(("oxy pregnant=%r" % (v,), dict(OXY, pregnant=v)))
    CASES.append(("para pregnant=%r" % (v,), dict(B, age_years=5, weight=18, pregnant=v)))
    CASES.append(("wconf=%r" % (v,), dict(B, age_years=5, weight=60, weight_confirmed=v)))
for v in (True, False, "true", "false", "5", "abc", "", NAN, "nan", "NaN", INF, "inf", -1, None):
    CASES.append(("age=%r" % (v,), dict(B, age_years=v, weight=18)))
    CASES.append(("weight=%r" % (v,), dict(B, age_years=5, weight=v)))
    CASES.append(("weight_kg=%r" % (v,), dict(B, age_years=5, weight_kg=v)))
for k in ("strength_mg", "strength_per_ml"):
    for v in (True, False, "true", "250", NAN, 0, -5):
        CASES.append(("%s=%r" % (k, v), dict(B, age_years=5, weight=18, **{k: v})))
NONJSON = lambda a: any(isinstance(v, float) and not math.isfinite(v) for v in a.values())
def norm(r): return json.loads(json.dumps(r, ensure_ascii=False, default=str).replace("NaN", '"NaN"').replace("Infinity", '"Infinity"')) if not isinstance(r, str) else r
def direct(a):
    a = dict(a); m = a.pop("medicine"); age = a.pop("age_years", None); w = a.pop("weight", None)
    try: return norm(cs.drug_dose(m, age, w, **a))
    except Exception as e: return {"EXC": repr(e)}
def calltool(a):
    try: return norm(srv.call_tool("drug_dose", a))
    except Exception as e: return {"EXC": repr(e)}
def builtin_all():
    p = subprocess.Popen([sys.executable, SERVER], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    out = []
    for i, (n, a) in enumerate(CASES):
        p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i + 1, "method": "tools/call", "params": {"name": "drug_dose", "arguments": {k: v for k, v in a.items() if v is not None}}}) + "\n"); p.stdin.flush()
        line = p.stdout.readline(); j = json.loads(line)
        if "result" not in j: out.append({"RPCERR": j.get("error")}); continue
        t = j["result"]["content"][0]["text"]
        try: out.append(norm(json.loads(t)))
        except ValueError: out.append({"TEXT": t})
    p.stdin.close(); p.wait(); return out
def sdk_all():
    import anyio
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    out = []
    async def run():
        async with stdio_client(StdioServerParameters(command=sys.executable, args=[SERVER, "--sdk"], env=dict(os.environ))) as (rd, wr):
            async with ClientSession(rd, wr) as s:
                await s.initialize()
                for n, a in CASES:
                    try:
                        r = await s.call_tool("drug_dose", {k: v for k, v in a.items() if v is not None})
                        t = r.content[0].text
                        try: out.append(norm(json.loads(t)))
                        except ValueError: out.append({"TEXT": t, "is_error": r.is_error})
                    except Exception as e:
                        out.append({"SDKEXC": repr(e)[:200]})
    anyio.run(run); return out
def summ(r):
    if "EXC" in r or "SDKEXC" in r or "RPCERR" in r or "TEXT" in r: return "!! " + json.dumps(r)[:110]
    if "error" in r and not r.get("doses"): return "ERR " + r["error"][:80]
    if "confirm" in r: return "CONFIRM"
    return "DOSE %s w=%s a=%s preg=%s" % (r.get("id"), r.get("weight_kg"), r.get("age_years"), r.get("pregnant"))
bi = builtin_all(); sd = sdk_all()
bad = 0
for (n, a), b, s in zip(CASES, bi, sd):
    d, c = direct({k: v for k, v in a.items() if v is not None}), calltool({k: v for k, v in a.items() if v is not None})
    same3 = (c == b == s); sub = isinstance(d, dict) and all(c.get(k) == v for k, v in d.items())
    flag = "" if same3 and sub else "   <== DIFFER (3same=%s direct-subset=%s)" % (same3, sub)
    if flag: bad += 1
    print("%-26s %s%s" % (n, summ(c), flag))
    if flag: print("     direct:", summ(d), "\n     builtin:", summ(b), "\n     sdk:", summ(s))
print("CASES", len(CASES), "DIFFERING", bad)
