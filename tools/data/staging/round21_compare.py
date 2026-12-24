"""Round 21 whole-table before/after compare (drafter 2026-12-24). Writes nothing outside a temp folder and the
summary file round21_compare.txt.

  python3 round21_compare.py            # before = base table + live module; after = patched table + staged module

Part 1, data: every field that differs between the base table and the patched table (value changes list before
and after). Part 2, calculator: every medicine name and alternative name x 9 age/weight pairs x pregnant
None (and True for names that have a pregnancy-only entry) x 23 general indications plus each name's ids and main uses, run (A) base table + live calc_safety,
(B) patched table + live calc_safety, (C) patched table + staged round21_calc_safety.py. A->B diffs must all be on
the 5 touched medicines and are classed by set; B->C must be 0 (the bool guard changes no numeric call).
Part 3: bool weights on the staged module.
"""
import collections, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import round21_build as rb  # noqa: E402

OUT = os.path.join(HERE, "round21_compare.txt")
GEN = [None, "emergency", "diarrhoea", "infection", "wound", "prophylaxis", "wound at high risk of infection",
       "wound at high risk of infection, wound", "wound infection", "heavy bleeding after birth",
       "prevention of heavy bleeding after birth", "bleeding", "labour", "emergency contraception",
       "emergency contraception after unprotected sex", "emergency contraception after unprotected sex: woman 16 and over",
       "emergency contraception, vomited within 2 hours", "after rape, on efavirenz", "emergency contraception, double dose",
       "vomiting", "pain", "fever", "allergy"]
AW = [(0.02, 3.5), (0.4995, 7.5), (0.5, 7.5), (1, 10), (5, 18), (11, 35), (15, 50), (30, 70), (70, 70)]
TOUCHED_IDS = sorted({s["id"] for s in rb.PATCH["sets"]})

RUNNER = r'''
import json, sys, importlib.util
sys.path.insert(0, %(tools)r)
mod = sys.argv[1]
if mod == "live":
    import homestead_tools.calc_safety as cs
else:
    spec = importlib.util.spec_from_file_location("r21cs", mod); cs = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cs)
_o = cs.load_table; _c = {}
def _cached(path=None):
    k = path or "d"
    if k not in _c: _c[k] = _o(path)
    return _c[k]
cs.load_table = _cached
calls = json.load(open(sys.argv[2])); out = {}
for key, (n, a, w, i, p) in calls.items():
    try:
        r = cs.drug_dose(n, a, w, indication=i, pregnant=p, weight_unit="kg")
    except Exception as ex:
        r = {"EXC": repr(ex)}
    out[key] = json.dumps(r, sort_keys=True, default=str)
json.dump(out, open(sys.argv[3], "w"))
'''


def kind(r):
    r = json.loads(r)
    if "EXC" in r:
        return "EXCEPTION"
    if "confirm" in r:
        return "confirm"
    if "choose" in r:
        return "choose"
    if "error" in r:
        return "error"
    return "dose"


def main():
    base = rb.BASE
    errs, tmp = rb.check(base, rb.PATCH)
    lines = ["Round 21 compare (drafter 2026-12-24). Base sha256 %s; check: %s" % (
        rb.sha(rb.LIVE_PATH)[:16], "no errors" if not errs else errs), "", "PART 1 - data (base -> patched)"]
    B = {e["id"]: e for e in base["entries"]}
    T = {e["id"]: e for e in tmp["entries"]}
    for i, k, kd in rb.changes(base, tmp):
        lines.append("  %s.%s: %s" % (i, k, kd))
        if kd == "value changed":
            ov, nv = B[i].get(k, rb.ABSENT), T[i].get(k, rb.ABSENT)
            if k == "alternative_doses":
                for j, (x, y) in enumerate(zip(ov, nv)):
                    for f in sorted(set(x) | set(y)):
                        if x.get(f) != y.get(f):
                            lines.append("      [%d].%s: %r -> %r" % (j, f, x.get(f), y.get(f)))
            else:
                lines.append("      before: %s" % json.dumps(ov, ensure_ascii=False)[:400])
                lines.append("      after:  %s" % json.dumps(nv, ensure_ascii=False)[:400])
    lines.append("  entries %d -> %d; statuses of set entries unchanged: %s" % (
        len(B), len(T), all(B[i]["status"] == T[i]["status"] for i in TOUCHED_IDS)))

    by = collections.defaultdict(set)
    preg_names = set()
    for e in base["entries"]:
        if e.get("pregnancy_only"):
            preg_names |= {e["name"]} | set(e.get("alternative_names") or [])
        for n in [e["name"]] + list(e.get("alternative_names") or []):
            by[n].add(e["id"])
    calls = {}
    for n in sorted(by):
        inds = GEN + sorted(by[n]) + sorted({B[i]["indication"].split(":")[0].split(",")[0].strip() for i in by[n]}) \
            + sorted({T[i]["indication"].split(":")[0].split(",")[0].strip() for i in by[n]})
        for a, w in AW:
            for p in ((None, True) if n in preg_names else (None,)):
                for ind in dict.fromkeys(inds):
                    calls["%s|%s|%s|%s|%s" % (n, a, w, ind, p)] = (n, a, w, ind, p)
    with tempfile.TemporaryDirectory() as d:
        da, db = os.path.join(d, "a"), os.path.join(d, "b")
        for x, t in ((da, base), (db, tmp)):
            os.makedirs(x)
            json.dump(t, open(os.path.join(x, "drug_doses.json"), "w"), ensure_ascii=False)
            shutil.copy(os.path.join(TOOLS, "data", "growth_limits.json"), x)
        cf = os.path.join(d, "calls.json")
        json.dump(calls, open(cf, "w"))
        res, procs = {}, {}
        for tag, data, mod in (("A", da, "live"), ("B", db, "live"), ("C", db, rb.CALC_OUT)):  # run in parallel
            o = os.path.join(d, tag + ".json")
            procs[tag] = (o, subprocess.Popen([sys.executable, "-I", "-c", RUNNER % {"tools": TOOLS}, mod, cf, o],
                                              env=dict(os.environ, HOMESTEAD_TOOLDATA=data),
                                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True))
        for tag, (o, pr) in procs.items():
            _, err = pr.communicate()
            assert pr.returncode == 0, err[-2000:]
            res[tag] = json.load(open(o))
    A, Bc, C = res["A"], res["B"], res["C"]
    names_touched = {n for n in by if by[n] & set(TOUCHED_IDS)}
    lines += ["", "PART 2 - calculator: %d calls per run (A base+live module, B patched+live module, C patched+staged "
              "module)" % len(calls)]
    exc = [k for r in (A, Bc, C) for k, v in r.items() if kind(v) == "EXCEPTION"]
    lines.append("  exceptions: %d" % len(exc))
    diff = [k for k in calls if A[k] != Bc[k]]
    cls = collections.Counter()
    unexplained = []
    for k in diff:
        n, a, w, ind, p = calls[k]
        ka, kb = kind(A[k]), kind(Bc[k])
        ra, rb_ = json.loads(A[k]), json.loads(Bc[k])
        ids = {ra.get("id"), rb_.get("id")} | {c["id"] for c in ra.get("confirm", []) + rb_.get("confirm", [])}
        if n not in names_touched:
            unexplained.append(k)
            continue
        if ids & {"zinc_oral_diarrhoea_child"} or n.lower().startswith("zinc"):
            tag = "a1 zinc"
        elif ids & {"oxytocin_pph_prevention", "oxytocin_pph_treatment"} or "oxytocin" in k.lower() or n in (
                "Pitocin", "Syntocinon", "oxytocin injection"):
            tag = "b oxytocin"
        elif ids & {"benzylpenicillin_wound_prophylaxis_adult", "benzylpenicillin_wound_prophylaxis_child"} or \
                "Benzylpenicillin" in A[k]:
            tag = "c penicillin"
        elif "levonorgestrel" in A[k].lower() or "levonorgestrel" in Bc[k].lower():
            tag = "d levonorgestrel"
        else:
            unexplained.append(k)
            continue
        if ka == kb == "dose":
            # same entry and the same dose numbers?
            same_id = ra.get("id") == rb_.get("id")
            dose_keys = ("doses", "fixed_dose", "dose_mg", "dose", "adult_dose")
            same_dose = all(ra.get(x) == rb_.get(x) for x in dose_keys)
            same_other = ra.get("other_doses") == rb_.get("other_doses")
            sub = "dose -> dose, %s, %s, %s" % ("same entry" if same_id else "OTHER ENTRY",
                                                "same dose fields" if same_dose else "DOSE FIELDS DIFFER",
                                                "same other_doses" if same_other else "other_doses differ")
        else:
            sub = "%s -> %s" % (ka, kb)
            if ka == kb:
                sub += " (text only)"
            else:
                sub += " at age %s" % a
        cls[(tag, sub)] += 1
    lines.append("  A->B changed: %d; unexplained: %d" % (len(diff), len(unexplained)))
    for (tag, sub), c in sorted(cls.items()):
        lines.append("    %-18s %-60s %d" % (tag, sub, c))
    for k in unexplained[:20]:
        lines.append("    UNEXPLAINED " + k)
    # examples per class, for the record
    seen = set()
    lines.append("  examples (first per class):")
    for k in diff:
        n, a, w, ind, p = calls[k]
        key = (kind(A[k]), kind(Bc[k]), n.split()[0].lower())
        if key in seen:
            continue
        seen.add(key)
        lines.append("    %s | %s y %s kg | %r | pregnant=%s : %s -> %s" % (n, a, w, ind, p, key[0], key[1]))
    bc = [k for k in calls if Bc[k] != C[k]]
    lines.append("  B->C changed (staged module vs live module, patched table): %d" % len(bc))
    for k in bc[:10]:
        lines.append("    CHANGED " + k)

    # part 3: bool weights
    import importlib.util
    open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")   # parts 1-2 kept even if part 3 fails
    os.environ.setdefault("HOMESTEAD_TOOLDATA", os.path.join(TOOLS, "data"))  # staged copy lives in staging/
    spec = importlib.util.spec_from_file_location("r21cs_p3", rb.CALC_OUT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    lines += ["", "PART 3 - bool weights (staged module, live table)"]
    for kw in ({"weight": True}, {"weight": False}, {"weight_kg": True}, {"weight": 1}):
        w = kw.pop("weight", None)
        r = m.drug_dose("paracetamol", 30, w, weight_unit="kg", **kw)
        lines.append("  %s%s -> %s" % ("weight=%r" % w if w is not None else "", ", ".join("%s=%r" % x for x in kw.items()),
                                        (r.get("error") or "dose")[:60]))
    open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 1 if (unexplained or bc or exc or errs) else 0


if __name__ == "__main__":
    sys.exit(main())
