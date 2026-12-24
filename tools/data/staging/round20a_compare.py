# round 19 merge (2026-12-24): drug_dose calls on the live module name weight_unit='kg' (round19_migrate_tests.py)
# Round 20a merger: whole-table calculator compare. Usage: python3 -I round20a_compare.py <data dir holding drug_doses.json> <out.json> <union table json>. Run once on the backup, once on live, then diff the two outputs.
import json, os, sys, collections
TOOLS = "/home/claude/homesteadai/tools"
sys.path.insert(0, TOOLS)
data = sys.argv[1]; out = sys.argv[2]
os.environ["HOMESTEAD_TOOLDATA"] = data
os.environ["HOMESTEAD_GROWTH"] = os.path.join(TOOLS, "data", "growth_limits.json")
import homestead_tools.calc_safety as cs
_orig = cs.load_table
_c = {}
def _cached(path=None):
    k = path or 'default'
    if k not in _c:
        _c[k] = _orig(path)
    return _c[k]
cs.load_table = _cached
from homestead_tools.calc_safety import drug_dose
T = json.load(open(sys.argv[3]))  # union table for names/ids
by = collections.defaultdict(set)
for e in T["entries"]:
    for n in [e["name"]] + list(e.get("alternative_names") or []):
        by[n].add(e["id"])
GEN = [None, "emergency", "sick", "steroid", "steroid sick day, fever, usual dose under 10 mg", "pneumonia", "wound",
       "HIV PEP within 72 hours", "HIV PEP", "fever", "hepatitis B vaccination", "emergency contraception",
       "emergency contraception after unprotected sex", "allergy", "infection", "pain"]
E_ = {e["id"]: e for e in T["entries"]}
AW = [(0.02, 3.5), (1, 10), (5, 18), (10, 30), (15, 50), (30, 70), (70, 70)]
res = {}
for n in sorted(by):
    inds = GEN + sorted(by[n]) + sorted({E_[i]["indication"].split(":")[0].split(",")[0].strip() for i in by[n]})
    for a, w in AW:
        for i in inds:
            try:
                r = drug_dose(n, a, w, indication=i, weight_unit='kg')
            except Exception as ex:
                r = {"EXC": repr(ex)}
            res["%s|%s|%s|%s" % (n, a, w, i)] = json.dumps(r, sort_keys=True, default=str)
json.dump(res, open(out, "w"))
print(len(res))
