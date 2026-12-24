"""usage: grid_run.py MODULE DATADIR OUT  (run with -I). Own grid for post-check 21."""
import sys, json, os, re, importlib.util
mod, data, out = sys.argv[1:4]
os.environ["HOMESTEAD_TOOLDATA"] = data
s = importlib.util.spec_from_file_location("m", mod); cs = importlib.util.module_from_spec(s); s.loader.exec_module(cs)
t = json.load(open("/home/claude/homesteadai/tools/data/drug_doses.before_21merge.json"))  # same call list both sides
AGES = [0, 0.005, 0.0218, 0.0219, 0.05, 0.0829, 0.083, 0.12, 0.2499, 0.24999, 0.25, 0.2501, 0.33, 0.49, 0.499, 0.4999, 0.49999,
        0.5, 0.50001, 0.75, 0.99, 1, 1.5, 2, 3, 4.99, 5, 6.5, 8, 9.99, 10, 11.5, 11.99, 11.9999, 12, 13, 14.99, 15, 15.99, 16, 17.5, 18, 25, 40, 60, 80]
def wt(a):  # rough median weight by age (mechanics, only to get past the growth guard; weight_confirmed=True too)
    pts = [(0, 3.4), (0.25, 6), (0.5, 7.6), (1, 9.6), (2, 12), (5, 18), (8, 25), (10, 32), (12, 40), (15, 55), (18, 65), (99, 70)]
    for (a0, w0), (a1, w1) in zip(pts, pts[1:]):
        if a <= a1: return round(w0 + (w1 - w0) * (a - a0) / (a1 - a0), 2)
calls = []
for e in t["entries"]:
    inds = [e["id"], cs._base_use(e["indication"]), e["indication"]]
    for a in AGES:
        for p in ((None, True) if e.get("pregnancy_only") else (None,)):
            for ind in inds:
                calls.append((e["name"], a, wt(a), ind, p, e.get("route")))
NUM = re.compile(r"\d+(?:[.,]\d+)?")
def sig_block(b):
    if not isinstance(b, dict): return None
    keep = {}
    for k, v in sorted(b.items()):
        if k in ("label", "source", "note", "notes", "when", "not_applies_reason", "limits", "age_range"): continue
        if isinstance(v, bool) or v is None: continue
        if isinstance(v, (int, float)): keep[k] = v
        elif isinstance(v, list) and all(isinstance(x, (int, float)) for x in v): keep[k] = v
        elif isinstance(v, str) and k in ("fixed_dose", "dose", "dose_text", "frequency", "max_daily", "regimen"): keep[k] = NUM.findall(v)
        elif isinstance(v, dict): keep[k] = sig_block(v)
    return keep
res = {}
for c in calls:
    n, a, w, ind, p, route = c
    try:
        r = cs.drug_dose(n, a, w, indication=ind, pregnant=p, weight_unit="kg", weight_confirmed=True)
    except Exception as ex:
        res[json.dumps(c)] = {"EXC": repr(ex)}; continue
    if "error" in r and "fixed_dose" not in r and "dose" not in r: kind = "error"
    elif "confirm" in r: kind = "confirm"
    elif "choose" in r: kind = "choose"
    else: kind = "dose"
    main = None if r.get("main_dose_withheld") else sig_block({k: v for k, v in r.items() if k in ("dose", "fixed_dose", "mg_low", "mg_high", "max_daily_mg", "dose_mg_per_kg")})
    alts = sorted([(o.get("label"), json.dumps(sig_block(o), sort_keys=True)) for o in (r.get("other_doses") or []) + (r.get("doses") or []) if o.get("applies")])
    lead = sig_block(r.get("lead_dose")) if r.get("lead_dose") else None
    res[json.dumps(c)] = {"kind": kind, "id": r.get("id"), "main": main, "alts": alts, "lead": lead, "err": (r.get("error") or "")[:120]}
json.dump(res, open(out, "w"))
print(len(calls))
