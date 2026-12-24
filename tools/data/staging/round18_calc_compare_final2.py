"""Round 18 MERGE follow-up (ruling 6 reverted, CEILING_SMOOTHING OFF; lead, 2026-12-24). Same calls as
round18_calc_compare_final.py, plus a pounds-entry miss scan (weight_check only) for every age and mode, and a count of
calls whose reply differs from the ruling-6 merge (bce7c53). Writes round18_calc_compare_final2.txt.
Original docstring: Round 18 MERGE (lead, 2026-12-24): before/after comparison of calc_safety over the whole table (live module vs staging
round18_calc_safety.py, SAME data tools/data/drug_doses.json). Calls = round16_calc_compare.calls(table)
+ the round 17 HR/isoniazid band grid + a unit-mistake grid (grams, pounds, decimal slip)
+ a merge grid (10 x ceiling, non-finite inputs, confirm clauses, low-over-5 warnings, next-year widening).
Usage: python3 round18_calc_compare.py   (writes round18_calc_compare.txt next to this file)"""
import importlib.util, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(TOOLS, "data")
OUT = os.path.join(HERE, "round18_calc_compare_final2.txt")
sys.path.insert(0, HERE)
from round16_calc_compare import calls  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


EXPLAIN = open(os.path.join(HERE, "round18_calc_compare_final2_explain.txt")).read() if os.path.exists(os.path.join(HERE, "round18_calc_compare_final2_explain.txt")) else ""
_DRAFT_EXPLAIN = """
EXPLANATION OF EVERY CHANGED CLASS (drafter, 2026-12-24)
A. existing: dose/choose/confirm/error -> WEIGHT CHECK (high).  All come from (age, weight) pairs that are outside the
   sourced range for the age (list above): (1) the round 17 HR/isoniazid band grid crosses every weight band with ages
   0.02/0.5/3/10 y, so e.g. a 0.5-year-old at 12-120 kg, a 3-year-old at 25-120 kg; (2) the round 16 generator gives an
   entry with no weight limit w=70 kg at its age midpoint, so 6-11-year-olds at 70 kg (95th percentile 34.8-63.4 kg).
   Intended: these pairs are what a gram/pound slip looks like. All are 'confirmable' (the confirm phrase gives the old
   result back). None is a plausible weight for the age by the sourced tables.
B. existing: ... -> WEIGHT CHECK (low).  Pairs under the WHO -3 SD value for ages 0-5 (e.g. a 6-month-old at 1.2-4.2 kg,
   a 3-year-old at 1.2-8 kg). Confirmable. NOTE: real severely underweight infants exist under -3 SD (e.g. 6 months
   at 4-5 kg); they now need the confirm phrase. Weak spot by design (see MED_DRAFT_18).
C. existing: ... -> WEIGHT CHECK (low, not confirmable).  Adults (age 30) or children 5+ at <= one tenth of the age's
   95th percentile: the round 16 generator gives child weight-band entries with no age limit (e.g. HRZ child FDC
   4-25 kg) age 30 with child weights 3.5-12 kg; the band grid gives a 10-year-old 1.2-4.2 kg and a 9-year-old 4 kg.
   Inference: no real person of that age weighs that little (decimal slip). These generator pairs are not real cases.
D. unit-mistake grid: every medicine name x 5 people (0.5 y 7.5 kg, 3 y 14 kg, 8 y 25 kg, 15 y 55 kg, 30 y 70 kg) with
   the weight entered in grams, pounds and with a slipped decimal. Every one is gated except the adult in pounds
   (154.3), which gets the dose plus a CHECK UNITS warning (no sourced adult ceiling). Grams are never confirmable.
E. unit-mistake grid: same outcome kind, fields added (choose->choose 68, confirm->confirm 1, dose -> dose +units
   warning): the adult-in-pounds call (30 y, 154.3 kg) gets 'weight_units_warning' and 'weight_check' added to an
   otherwise unchanged reply.
Unchanged: every other call (4882 of 8198), including all plausible weights; test_round18_guard.py also checks
plausible weights give exactly the live module's reply.
"""


def safe(mod, c):
    nm, a, w, i, p = c
    try:
        return mod.drug_dose(nm, a, w, indication=i, pregnant=p)
    except Exception as e:  # the pre-merge module raises on some non-finite inputs
        return {"error": "EXCEPTION %s: %s" % (type(e).__name__, e)}


def kind(r):
    if "weight_check" in r and str(r.get("error", "")).startswith("CHECK THE WEIGHT"):
        return "WEIGHT CHECK (no dose, %s%s)" % (r["weight_check"]["problem"],
                                                 "" if r["weight_check"]["confirmable"] else ", not confirmable")
    extra = " +units warning" if "weight_units_warning" in r else ""
    for k in ("confirm", "choose", "error"):
        if k in r:
            return k + ("" if k != "error" else ":" + r["error"][:50]) + extra
    return "dose:" + str(r.get("id")) + extra


def main():
    os.environ["HOMESTEAD_TOOLDATA"] = DATA
    old = load(os.path.join(TOOLS, "homestead_tools", "calc_safety.before_18merge.py"), "cs_before")
    new = load(os.path.join(TOOLS, "homestead_tools", "calc_safety.py"), "cs_merged")
    r6 = None
    try:
        src6 = subprocess.run(["git", "show", "bce7c53:tools/homestead_tools/calc_safety.py"], cwd=TOOLS,
                              capture_output=True, text=True, check=True).stdout
        tmp = os.path.join(tempfile.mkdtemp(), "cs_r6.py")
        open(tmp, "w").write(src6)
        r6 = load(tmp, "cs_r6")
    except Exception:
        pass
    table = json.load(open(os.path.join(DATA, "drug_doses.json")))
    # speed only: both modules read the same file on every call; serve them one parsed copy (read-only use)
    old.load_table = new.load_table = (r6 or new).load_table = lambda path=None, _t=table: _t
    HR, OK = "HR fixed-dose combination", "TB prevention, active TB ruled out"
    grid = [(HR, a, w, OK, None) for a in (0.02, 0.5, 3, 10, 30) for w in
            (1.2, 2.5, 3.99, 4, 4.2, 7.99, 8, 11.99, 12, 15.99, 16, 24.99, 25, 29.99, 30, 34.99, 35, 64.99, 65, 120)]
    grid += [("Isoniazid", a, w, "tuberculosis (drug-susceptible) treatment: child under 30 kg", None)
             for a in (0.5, 3, 9) for w in (4, 12, 20, 29, 29.99, 31)]
    names = sorted({e["name"] for e in table["entries"]})
    unit = []
    for nm in names:
        for a, real in ((0.5, 7.5), (3, 14.0), (8, 25.0), (15, 55.0), (30, 70.0)):
            for w in (real, real * 1000, round(real / 0.45359237, 1), round(real / 10, 2)):
                unit.append((nm, a, w, None, None))
    nan, inf = float("nan"), float("inf")
    merge = [("Gentamicin", 30, 700, "gentamicin_severe_adult", None), ("Gentamicin", 30, 1500, "gentamicin_severe_adult", None),
             ("ceftriaxone", 0.08, 1500, "severe bacterial infection; weight confirmed", None),
             ("ceftriaxone", 10, 1500, "severe bacterial infection; weight confirmed", None),
             ("ceftriaxone", 3, 494, "severe bacterial infection; weight confirmed", None),
             ("ceftriaxone", 30, 14.0, "severe bacterial infection", None), ("ceftriaxone", 80, 40, "severe bacterial infection", None),
             (HR, 0.5, nan, OK, None), (HR, nan, 70, OK, None), (HR, 0.5, inf, OK, None), (HR, inf, 10, OK, None),
             (HR, 30, 70, OK + ", unsure but weight confirmed", None), (HR, 30, 70, OK + ", maybe weight confirmed", None),
             (HR, 10, 30, OK + ", weight confirmed (active TB not ruled out)", None),
             (HR, 0.5, 12.0, OK + ", weight confirmed", None), (HR, 0.5, 17.6, OK + "; weight confirmed by nobody", None),
             (HR, 5.01, 29.0, OK, None), (HR, 16.5, 110, OK, None), (HR, 12, 88.2, OK, None)]
    cl, seen, origin = [], set(), {}
    for src, group in (("existing", calls(table) + grid), ("unit-mistake grid", unit), ("merge grid", merge)):
        for c in group:
            k = repr(c)
            if k not in seen:
                seen.add(k)
                cl.append(c)
                origin[k] = src
    by_class, changed, gated_existing = {}, 0, {}
    vs6 = {}
    if r6 is not None:
        for c in cl:
            a6, b6 = safe(r6, c), safe(new, c)
            if json.dumps(a6, sort_keys=True, default=str) != json.dumps(b6, sort_keys=True, default=str):
                vs6.setdefault((origin[repr(c)], kind(a6).split(":")[0], kind(b6).split(":")[0]), []).append(c)
    for c in cl:
        nm, a, w, i, p = c
        ra, rb = safe(old, c), safe(new, c)
        if json.dumps(ra, sort_keys=True, default=str) == json.dumps(rb, sort_keys=True, default=str):
            continue
        changed += 1
        ka, kb = kind(ra), kind(rb)
        if kb.startswith("WEIGHT CHECK"):
            ka = ka.split(":")[0]  # group by before-kind only
        cls = ("same outcome kind, fields added" if ka.split(":")[0] == kb.replace(" +units warning", "").split(":")[0]
               else "outcome kind changed")
        cls = origin[repr(c)] + ": " + cls
        if kb.endswith("+units warning"):
            ka, kb = ka.split(":")[0], kb.split(":")[0].replace(" +units warning", "") + " +units warning"
        by_class.setdefault((cls, ka, kb), []).append(c)
        if origin[repr(c)] == "existing" and kb.startswith("WEIGHT CHECK"):
            ch = rb["weight_check"]
            gated_existing.setdefault((a, w), (ch["rule"][:60], ch["sourced_range_kg"], []))[2].append(nm)
    lines = []
    for (cls, ka, kb), cs in sorted(by_class.items()):
        lines.append("[%s] %s  ->  %s   (%d calls)" % (cls, ka, kb, len(cs)))
        for c in cs[:4]:
            lines.append("     e.g. %s | age %s wt %s | ind=%r | preg=%s" % c)
    lines.append("")
    lines.append("EXISTING-CALL (age, weight) pairs now gated, with the sourced range used (every one must be an implausible pair):")
    for (a, w), (rule, rng, nms) in sorted(gated_existing.items()):
        lines.append("  age %s wt %s: range %s-%s kg; %s; %d calls (e.g. %s)" % (a, w, rng[0], rng[1], rule, len(nms), nms[0]))
    lines.append("TOTAL calls %d, changed %d, change classes %d" % (len(cl), changed, len(by_class)))
    lines.append("")
    lines.append("DIFFERENCE FROM THE RULING-6 MERGE (bce7c53 calc_safety.py, next-year ceiling) - same calls:")
    if r6 is None:
        lines.append("  (git show bce7c53 not available - skipped)")
    for (o, ka, kb), cs in sorted(vs6.items()):
        lines.append("  [%s] %s -> %s  (%d calls; %d distinct (age, weight) pairs)" % (o, ka, kb, len(cs), len({(c[1], c[2]) for c in cs})))
        for c in cs[:3]:
            lines.append("     e.g. %s | age %s wt %s | ind=%r | preg=%s" % c)
    lines.append("  total calls differing from the ruling-6 merge: %d" % sum(len(v) for v in vs6.values()))
    lines.append("")
    lines.append("UNIT-MISTAKE GRID RESULT (138 names x 5 people x real / grams / pounds / decimal slip), after = now:")
    for a, real in ((0.5, 7.5), (3, 14.0), (8, 25.0), (15, 55.0), (30, 70.0)):
        for lab, w in (("grams", real * 1000), ("pounds", round(real / 0.45359237, 1)), ("decimal slip", round(real / 10, 2))):
            n_g = sum(1 for nm in names if kind(safe(new, (nm, a, w, None, None))).startswith("WEIGHT CHECK"))
            lines.append("  %s y real %s kg, %s entry %s: gated %d of %d%s" % (a, real, lab, w, n_g, len(names),
                         "" if n_g == len(names) else "  <-- MISSED %d" % (len(names) - n_g)))
    lines.append("")
    lines.append("POUNDS-ENTRY MISS SCAN (weight_check only, medicine-independent): real kg from the age's lowest to highest")
    lines.append("sourced value (WHO -3 SD..3 SD under 5; NHANES 5th..95th from 5), step 0.1 kg; entry = real / 0.45359237")
    lines.append("rounded to 0.1. A miss = the pounds entry gets no gate (dose given, at most a warning).")
    saved = new.CEILING_SMOOTHING
    for mode in (None, "next_year", "running_max"):
        new.CEILING_SMOOTHING = mode
        lines.append("  mode %s%s:" % (mode or "OFF", " (default)" if mode is None else ""))
        ages = [0.5, 1, 2, 3, 4, 4.5] + [k + 0.5 for k in range(5, 18)] + [25, 35, 45, 55, 65, 75, 85]
        for a in ages:
            r0 = new.weight_check(a, 1e-6)
            lo, hi = r0["sourced_range_kg"]
            miss, x = [], round(lo, 1)
            while x <= hi + 1e-9:
                c = new.weight_check(a, round(x / 0.45359237, 1))
                if c is None or not c["gate"]:
                    miss.append(x)
                x = round(x + 0.1, 1)
            if miss:
                runs, st, pv = [], miss[0], miss[0]
                for m in miss[1:]:
                    if round(m - pv, 1) > 0.1:
                        runs.append((st, pv)); st = m
                    pv = m
                runs.append((st, pv))
                lines.append("    age %s (range %s-%s kg): missed real kg %s" % (a, lo, hi, ", ".join("%s-%s" % r for r in runs)))
            else:
                lines.append("    age %s (range %s-%s kg): none missed" % (a, lo, hi))
    new.CEILING_SMOOTHING = saved
    hdr = ("# round18_calc_compare_final2.txt (ruling 6 reverted, CEILING_SMOOTHING OFF) - drug_dose, homestead_tools/calc_safety.before_18merge.py (before) vs "
           "merged homestead_tools/calc_safety.py (after), SAME data (drug_doses.json, %d entries). Generated by "
           "round18_calc_compare_final2.py 2026-12-24.\n\n" % len(table["entries"]))
    open(OUT, "w", encoding="utf-8").write(hdr + "\n".join(lines) + "\n" + EXPLAIN)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
