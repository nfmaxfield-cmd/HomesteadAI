"""Round 21 whole-table before/after compare (drafter 2026-12-24; rewritten by the round 21 merger the same day for
the lead's rulings). Writes nothing outside a temp folder and the summary file round21_compare.txt.

  python3 round21_compare.py            # before = base table + base module; after = patched table + staged module

Part 1, data: every field that differs between the base table and the patched table.
Part 2, calculator: every medicine name and alternative name x 12 age/weight pairs (boundary ages 0.0219, 0.24995,
0.4995, 0.5, 11.999 included) x pregnant None (and True for names that have a pregnancy-only entry) x general
indications plus each name's ids and old and new main uses. Runs: A base table + base module and C patched table + staged round21_calc_safety.py. Every A->C difference is classed:
  - text only: same reply kind and the same dose signature (entry id, main dose numbers, and for each dose block
    that applies its label and numbers);
  - otherwise: kind change or a change in which dose blocks apply. A dose block that applies before and after with
    DIFFERENT numbers is a dose-number change: must be 0.
Each class names the medicine and an example. Part 3: bool inputs on the staged module.
Exit 1 on any exception, any dose-number change, or a change on a medicine outside the expected list.
"""
import collections, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import round21_build as rb  # noqa: E402

OUT = os.path.join(HERE, "round21_compare.txt")
GEN_ALL = [None, "emergency", "diarrhoea", "infection", "wound", "prophylaxis", "bleeding", "measles", "vomiting",
           "pain", "fever", "allergy"]
# the specific phrases are run for every name that has a touched entry or a gated (confirm_condition) entry
GEN = [None, "emergency", "diarrhoea", "infection", "wound", "prophylaxis", "wound at high risk of infection",
       "wound at high risk of infection, wound", "wound at high risk of infection, no wound",
       "wound at high risk of infection, wound? no", "high risk wound", "no wound", "wound infection",
       "heavy bleeding after birth", "prevention of heavy bleeding after birth", "bleeding", "labour",
       "emergency contraception", "emergency contraception after unprotected sex",
       "emergency contraception after unprotected sex: woman 16 and over",
       "emergency contraception, vomited within 2 hours", "after rape, on efavirenz", "emergency contraception, double dose",
       "emergency contraception, on enzyme inducers", "not on enzyme inducers", "emergency contraception, threw up",
       "emergency contraception, taking rifampin", "measles", "rickets", "routine vitamin A supplementation (prevention)",
       "vomiting", "pain", "fever", "allergy", "tb prevention", "hiv exposure", "post-exposure prophylaxis",
       "sick day", "second twin"]
AW = [(0.02, 3.5), (0.0219, 3.5), (0.24995, 5.5), (0.4995, 7.5), (0.5, 7.5), (1, 10), (5, 18), (11, 35),
      (11.999, 40), (15, 50), (30, 70), (70, 70)]
# medicines whose replies may change in round 21 (sets, or the code: 'no wound' / required-word rule, age display)
EXPECTED_SIG = {"zinc", "vitamin a", "vitamin d", "benzylpenicillin", "metronidazole", "levonorgestrel"}

RUNNER = r'''
import json, sys, importlib.util
sys.path.insert(0, %(tools)r)
spec = importlib.util.spec_from_file_location("r21cs", sys.argv[1]); cs = importlib.util.module_from_spec(spec)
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
    out[key] = json.dumps(r, default=str)
json.dump(out, open(sys.argv[3], "w"))
'''

NUM_KEYS = ("dose_mg_per_kg", "fixed_dose", "mg_low", "mg_high", "mg", "ml_low", "ml_high", "tablets", "frequency",
            "max_single_dose_mg", "max_daily_mg", "max_daily_mg_per_kg", "duration", "arithmetic", "per_dose",
            "units", "dose")


def kind(r):
    if "EXC" in r:
        return "EXCEPTION"
    for k in ("confirm", "choose"):
        if k in r:
            return k
    if "error" in r and not r.get("doses"):
        return "error"
    return "dose"


def _blk(b):
    return json.dumps({k: v for k, v in b.items() if k not in ("label", "when", "source_url", "quote", "applies",
                                                               "not_for_this_person")}, sort_keys=True, default=str)


def sig(r):
    """(id, main dose, {label: numbers} of applying blocks). Text fields are left out."""
    if kind(r) != "dose":
        return (kind(r), r.get("id"), tuple(sorted(c.get("id") for c in r.get("confirm", []))))
    main = json.dumps([r.get("dose"), r.get("fixed_dose"), r.get("adult_dose"), r.get("adult_dose_mg"),
                       r.get("duration"), r.get("main_dose_withheld") is not None], sort_keys=True, default=str)
    blocks = {b.get("label"): _blk(b) for b in (r.get("other_doses") or []) + (r.get("doses") or []) if b.get("applies")}
    return ("dose", r.get("id"), main, json.dumps(blocks, sort_keys=True))


def group(n, ra, rc):
    s = (n + " " + json.dumps([ra.get("id"), rc.get("id"), ra.get("name"), rc.get("name")])).lower()
    for g in ("zinc", "vitamin a", "vitamin_a", "vitamin d", "vitamin_d", "benzylpenicillin", "penicillin",
              "metronidazole", "levonorgestrel"):
        if g in s:
            return {"vitamin_a": "vitamin a", "vitamin_d": "vitamin d", "penicillin": "benzylpenicillin"}.get(g, g)
    return n.lower()


def run_all(base, tmp, base_mod):
    by = collections.defaultdict(set)
    preg_names = set()
    B = {e["id"]: e for e in base["entries"]}
    T = {e["id"]: e for e in tmp["entries"]}
    for e in base["entries"]:
        if e.get("pregnancy_only"):
            preg_names |= {e["name"]} | set(e.get("alternative_names") or [])
        for n in [e["name"]] + list(e.get("alternative_names") or []):
            by[n].add(e["id"])
    touched = {s["id"] for s in rb.PATCH["sets"]} | {e["id"] for e in base["entries"] if e.get("confirm_condition")}
    calls = {}
    for n in sorted(by):
        inds = (GEN if by[n] & touched else GEN_ALL) + sorted(by[n]) + sorted({rb.re.split(r"[:,]", B[i]["indication"])[0].strip() for i in by[n]}) \
            + sorted({rb.re.split(r"[:,]", T[i]["indication"])[0].strip() for i in by[n]})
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
        for tag, data, mod in (("A", da, base_mod), ("C", db, rb.CALC_OUT)):  # in parallel
            o = os.path.join(d, tag + ".json")
            procs[tag] = (o, subprocess.Popen([sys.executable, "-I", "-c", RUNNER % {"tools": TOOLS}, mod, cf, o],
                                              env=dict(os.environ, HOMESTEAD_TOOLDATA=data),
                                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True))
        for tag, (o, pr) in procs.items():
            _, err = pr.communicate()
            assert pr.returncode == 0, err[-2000:]
            res[tag] = json.load(open(o))
    return calls, res


_DEC = rb.re.compile(r"\d+\.\d+")
LNG_OLD_MAIN, LNG_NEW_MAIN = rb.LNG_OLD.split(":")[0], rb.LNG_NEW.split(":")[0]


def _r2(m):
    x = round(float(m.group(0)), 2)
    return str(int(x)) if x == int(x) else ("%g" % x)


def explain_text(ra, rc):
    """Why two replies with the same dose signature differ, or None if the difference is not one of the round's
    known text changes. Labels: notes (lists appended to), lead (lead_dose / LEAD or CHECK warning), lng-use (the
    levonorgestrel use text), exclusive (the 'under X' wording), age-display (ages shown to more figures)."""
    a, c = json.loads(json.dumps(ra)), json.loads(json.dumps(rc))
    why = set()
    gap_ids = {s["id"] for s in rb.PATCH["sets"] if s["path"][-1] == "max_age_exclusive"}
    if "error" in a and "error" in c and "use_instead" in c and "use_instead" not in a and \
            {u["id"] for u in c["use_instead"]} <= gap_ids:
        return {"gap closed: the refusal now points to the sibling entry that covers this age (use_instead)"}
    for k in ("lead_dose", "lead_reason"):
        if k in c and k not in a:
            c.pop(k)
            why.add("lead")
    if isinstance(c.get("warnings"), list) and c["warnings"] and str(c["warnings"][0]).startswith(
            ("LEAD DOSE:", "CHECK: the call names")) and c["warnings"][1:] == (a.get("warnings") or []):
        c["warnings"] = c["warnings"][1:]
        why.add("lead")
    for k in list(c):
        if isinstance(a.get(k), list) and isinstance(c[k], list) and len(c[k]) > len(a[k]) and c[k][:len(a[k])] == a[k]:
            c[k] = c[k][:len(a[k])]
            why.add("notes")
    sa, sc = json.dumps(a, ensure_ascii=False, sort_keys=True), json.dumps(c, ensure_ascii=False, sort_keys=True)
    if sa == sc:
        return why
    for old, new, tag in ((rb.LNG_NEW, rb.LNG_OLD, "lng-use"), (LNG_NEW_MAIN, LNG_OLD_MAIN, "lng-use"),
                          ("Only covers age under", "Not covered above age", "exclusive")):
        if old in sc:
            sc = sc.replace(old, new)
            why.add(tag)
    for pat, rep in ((r"\bage ([0-9.]+) to under ([0-9.]+) years", r"age \1 to \2 years"),
                     (r"\bage under ([0-9.]+) years", r"age up to \1 years")):
        sc2 = rb.re.sub(pat, rep, sc)
        if sc2 != sc:
            sc = sc2
            why.add("exclusive")
    if sa == sc:
        return why
    na, nc = _DEC.sub(_r2, sa), _DEC.sub(_r2, sc)
    if na == nc:
        return why | {"age-display"}
    return None


def classify(calls, X, Y):
    cls = collections.Counter()
    ex = {}
    number_changes, outside = [], []
    text_why, text_bad = collections.Counter(), []
    for k in calls:
        if X[k] == Y[k]:
            continue
        n, a, w, ind, p = calls[k]
        ra, rc = json.loads(X[k]), json.loads(Y[k])
        g = group(n, ra, rc)
        sa, sc = sig(ra), sig(rc)
        ka, kc = kind(ra), kind(rc)
        if sa == sc:
            why = explain_text(ra, rc)
            if why is None:
                text_bad.append(k)
                sub = "%s, text only, NOT EXPLAINED" % ka
            else:
                tag = " + ".join(sorted(why)) or "(none)"
                text_why[(ka, tag)] += 1
                ex.setdefault(("text", ka, tag), "%s | %s y %s kg | %r | pregnant=%s" % (n, a, w, ind, p))
                continue
        elif ka == kc == "dose" and sa[1] == sc[1] and sa[2] == sc[2]:
            ba, bc = json.loads(sa[3]), json.loads(sc[3])
            same_lab = set(ba) & set(bc)
            if any(ba[x] != bc[x] for x in same_lab):
                number_changes.append(k)
                sub = "DOSE NUMBERS CHANGED"
            else:
                sub = "dose, same main dose; lines that apply: %s%s" % (
                    " ".join("+'%s'" % x[:40] for x in sorted(set(bc) - set(ba))),
                    " ".join("-'%s'" % x[:40] for x in sorted(set(ba) - set(bc))))
        elif ka == kc == "dose":
            if sa[1] == sc[1]:
                number_changes.append(k)
                sub = "DOSE NUMBERS CHANGED (main)"
            else:
                sub = "dose -> dose, OTHER ENTRY %s -> %s" % (sa[1], sc[1])
        else:
            sub = "%s -> %s (%s -> %s)" % (ka, kc, ra.get("id") or (sa[2] if ka == "confirm" else ""),
                                          rc.get("id") or (sc[2] if kc == "confirm" else ""))
        if g not in EXPECTED_SIG and not sub.endswith("text only"):
            outside.append(k)
        cls[(g, sub)] += 1
        ex.setdefault((g, sub), "%s | %s y %s kg | %r | pregnant=%s" % (n, a, w, ind, p))
    return cls, ex, number_changes, outside, text_why, text_bad


def main():
    base = rb.BASE
    errs, tmp = rb.check(base, rb.PATCH)
    lines = ["Round 21 compare (merger 2026-12-24). Base sha256 %s; check: %s" % (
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
                            lines.append("      [%d].%s: %r -> %r" % (j, f, x.get(f, rb.ABSENT), y.get(f, rb.ABSENT)))
            else:
                lines.append("      before: %s" % json.dumps(ov, ensure_ascii=False)[:300])
                lines.append("      after:  %s" % json.dumps(nv, ensure_ascii=False)[:300])
    lines.append("  entries %d -> %d; statuses unchanged: %s" % (
        len(B), len(T), all(B[i]["status"] == T[i]["status"] for i in B)))

    calls, res = run_all(base, tmp, rb.CALC_PATH)
    A, C = res["A"], res["C"]
    lines += ["", "PART 2 - calculator: %d calls per run (A base table + base module, C patched table + staged "
              "module)" % len(calls)]
    exc = [k for r in (A, C) for k, v in r.items() if kind(json.loads(v)) == "EXCEPTION"]
    lines.append("  exceptions: %d" % len(exc))
    total_nc, total_out = 0, 0
    for title, X, Y in (("A->C (whole round)", A, C),):
        cls, ex, nc, out, tw, tb = classify(calls, X, Y)
        if title.startswith("A->C"):
            total_nc, total_out = len(nc), len(out) + len(tb)
        lines.append("  %s changed: %d; dose-number changes: %d; non-text changes outside the expected medicines: %d; "
                     "text-only changes not explained: %d" % (title, sum(cls.values()) + sum(tw.values()), len(nc),
                                                              len(out), len(tb)))
        lines.append("  text only (same reply kind, same dose signature), by cause: %d" % sum(tw.values()))
        for (kd, w), c in sorted(tw.items()):
            lines.append("    %-6s %-40s %6d   e.g. %s" % (kd, w, c, ex[("text", kd, w)][:120]))
        lines.append("  kind or dose-line changes, by medicine:")
        for (g, sub), c in sorted(cls.items()):
            lines.append("    %-16s %-92s %6d   e.g. %s" % (g, sub[:92], c, ex[(g, sub)][:110]))
        for k in (nc + out)[:20]:
            lines.append("    CHECK " + k)
    lines.append("  unchanged A->C: %d" % sum(1 for k in calls if A[k] == C[k]))

    open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")   # parts 1-2 kept even if part 3 fails
    import importlib.util
    os.environ.setdefault("HOMESTEAD_TOOLDATA", os.path.join(TOOLS, "data"))  # staged copy lives in staging/
    spec = importlib.util.spec_from_file_location("r21cs_p3", rb.CALC_OUT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    lines += ["", "PART 3 - bool inputs (staged module, live table)"]
    for kw in ({"weight": True}, {"weight": False}, {"weight_kg": True}, {"weight": 1}, {"age_years": True},
               {"age_years": False}, {"strength_mg": True}, {"strength_per_ml": False}):
        a = dict({"age_years": 30, "weight": 70}, **kw)
        if "weight_kg" in kw:
            a.pop("weight")
        r = m.drug_dose("paracetamol", a.pop("age_years"), a.pop("weight", None), weight_unit="kg", **a)
        lines.append("  %-24s -> %s" % (", ".join("%s=%r" % x for x in kw.items()), (r.get("error") or "dose")[:70]))
    open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 1 if (exc or errs or total_nc or total_out) else 0


if __name__ == "__main__":
    sys.exit(main())
