"""Round 16 merge: before/after comparison of calc_safety over the whole table (old module vs new module, same data).
Usage: python3 round16_calc_compare.py DATA_DIR [OLD_CALC_SAFETY_PY]"""
import importlib.util, json, sys, os

OLD = sys.argv[2] if len(sys.argv) > 2 else "/tmp/r16m/old/calc_safety.py"  # pre-round-16 calc_safety.py (git show 1697a3f:tools/homestead_tools/calc_safety.py)
NEW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "homestead_tools", "calc_safety.py")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def calls(table):
    out = []
    names = sorted({e["name"] for e in table["entries"]})
    for nm in names:
        for ind in (None, "tuberculosis", "TB treatment", "tuberculosis treatment"):
            out.append((nm, 30, 60, ind, None))
    for e in table["entries"]:
        lo = e.get("min_weight_kg") or 3
        hi = e.get("max_weight_kg")
        w = (lo + hi) / 2.0 if hi else max(lo, 70)
        amin = e.get("min_age_years") or 0
        amax = e.get("max_age_years")
        a = (amin + amax) / 2.0 if amax else max(amin, 30)
        if w > 20 and a < 5:
            a = 12
        ind = e.get("indication") or ""
        base = ind.split(":")[0].split(",")[0].strip()
        inds = [ind, base, e["id"], None]
        cc = e.get("confirm_condition") or {}
        for k in cc.get("keywords", []):
            inds += [k, base + " " + k, base + ", " + k + "? no", base + " not " + k, base + ", " + k + " (no)",
                     "no, " + base + " " + k, base + " " + k + " unsure", base + " " + k + ": no",
                     base + " " + k + " - no", base + " " + k + " unknown", "treatment " + base + " " + k]
        for preg in (None, True):
            for i in inds:
                out.append((e["name"], a, w, i, preg))
    return out


def run(mod, data, cl):
    os.environ["HOMESTEAD_TOOLDATA"] = data
    res = []
    for (nm, a, w, i, p) in cl:
        res.append(json.dumps(mod.drug_dose(nm, a, w, indication=i, pregnant=p), sort_keys=True, ensure_ascii=False))
    return res


def kind(s):
    r = json.loads(s)
    for k in ("confirm", "choose", "error"):
        if k in r:
            return k + ("" if k != "error" else ":" + r["error"][:50])
    return "dose:" + str(r.get("id"))


if __name__ == "__main__":
    data = sys.argv[1]
    old = load(OLD, "cs_old")
    new = load(NEW, "cs_new")
    table = json.load(open(os.path.join(data, "drug_doses.json")))
    cl = calls(table)
    ro = run(old, data, cl)
    rn = run(new, data, cl)
    seen = set()
    changed = 0
    for c, a, b in zip(cl, ro, rn):
        if a != b:
            changed += 1
            key = (c[0], c[3], kind(a), kind(b))
            if key in seen:
                continue
            seen.add(key)
            print("CHANGED %s | age %s wt %s | ind=%r | preg=%s\n   before: %s\n   after:  %s" % (
                c[0], c[1], c[2], c[3], c[4], kind(a), kind(b)))
    print("TOTAL calls %d, changed %d (unique shown %d)" % (len(cl), changed, len(seen)))
