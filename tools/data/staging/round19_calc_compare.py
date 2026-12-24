"""Round 19 (drafter, 2026-12-24): before/after compare for the explicit weight unit.
before = live tools/homestead_tools/calc_safety.py (round 18 merged); after = staging round19_calc_safety.py; SAME data
(tools/data/drug_doses.json). Calls = the round 18 final2 set (round16 generator + HR/isoniazid band grid + unit-mistake
grid + merge grid) + a known-miss grid (MED_MERGE_18 "known weak spots", pounds numbers).
Each call is run in several modes against the live reply:
  A  no unit (the default for every existing caller)           vs live(w)
  B  weight_unit='kg'                                          vs live(w)
  C  no unit, compatibility toggle ASSUME_KG_WHEN_UNIT_MISSING  vs live(w)
  D  same person in pounds:  weight=w/LB, weight_unit='lb'     vs live(w/LB*LB) (exact) and live(w) (kind)
  E  same person in grams:   weight=w*1000, weight_unit='g'    vs live(w*1000/1000) (exact) and live(w) (kind)
  F  known-miss grid: pounds number with 'lb'                  vs live(pounds number) (the round 18 miss)
Every changed class must have an explanation below, or the script fails.
Usage: cd tools && python3 data/staging/round19_calc_compare.py   (writes round19_calc_compare.txt next to it)
Round 19 merge (2026-12-24): after the merge, "before" = the archive homestead_tools/calc_safety.before_19merge.py.
New classes for the lead rulings: R3 (under-5 floor), R4 (lb number whose kg reading is in range: gated), and the
O1 / O5 wording (small weights shown to 3 significant figures; no-dose replies do not say "so the dose is given")."""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(TOOLS, "data")
OUT = os.path.join(HERE, "round19_calc_compare.txt")
sys.path.insert(0, HERE)
os.environ["HOMESTEAD_TOOLDATA"] = DATA
from round16_calc_compare import calls  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def J(r):
    return json.dumps(r, sort_keys=True, default=str)


def kind(r):
    e = str(r.get("error", ""))
    if e.startswith("CHECK THE WEIGHT"):
        return "WEIGHT CHECK (%s%s)" % (r["weight_check"]["problem"],
                                        "" if r["weight_check"]["confirmable"] else ", not confirmable")
    if e.startswith("WEIGHT UNIT"):
        return "UNIT REFUSAL (%s)" % e.split(" - ")[0][len("WEIGHT UNIT "):]
    extra = " +units warning" if "weight_units_warning" in r else ""
    for k in ("confirm", "choose"):
        if k in r:
            return k + extra
    if "error" in r:
        return "error:" + e[:40] + extra
    return "dose" + extra


def norm_wc(wc):
    """weight_check with the merge's wording-only changes undone (O1 small-number display, O5 rule wording)."""
    if not isinstance(wc, dict):
        return wc
    wc = {k: v for k, v in wc.items() if k != "hint_arithmetic"}
    if isinstance(wc.get("rule"), str):
        wc["rule"] = wc["rule"].replace(" - check the units", ", so the dose is given - check the units").replace(
            ", so the dose is given, so the dose is given", ", so the dose is given")
    return wc


def merge_rule(r):
    """'R3' / 'R4' if the reply's weight check comes from a round 19 merge ruling, else None."""
    wc = (r or {}).get("weight_check") or {}
    rule = str(wc.get("rule", ""))
    if "vetter A R4" in rule:
        return "R4"
    if rule.startswith("at or under one tenth of the lowest sourced value") or \
            rule.startswith("at or under one tenth of the highest sourced value"):
        return "R3"
    return None


def strip(r, keys=("weight_entered",)):
    return {k: v for k, v in r.items() if k not in keys} if isinstance(r, dict) else r


# text keys whose wording round 19 changes for kg / lb / g callers (the numbers and weight_check rule stay)
WORDING = ("error", "weight_units_warning", "weight_confirmed_note", "weight_check")

EXPLAIN = {
    ("A", "UNIT REFUSAL"): (
        "Every existing call names no unit, so it now gets 'WEIGHT UNIT MISSING - NO DOSE GIVEN' and the unit question "
        "(intended: kg is never assumed). Only replies for medicines not in the table are unchanged ('No vetted entry' "
        "comes first, so nobody re-weighs for a medicine that is not held). At merge every caller - tests, server "
        "selftest, the H240 card examples, docs - must pass weight_unit (see MED_DRAFT_19 merge steps)."),
    ("B", "same kind, wording"): (
        "weight_unit='kg': the reply is the round 18 reply with the same numbers, gate, confirmability and weight_check; "
        "only the advice wording changes for gated or warned weights: 'call again with the number as weighed and its "
        "weight_unit (kg, lb or g) - do not convert it yourself' replaces 'call again with the weight in kg'; the "
        "not-confirmable line says 're-check the number and its unit'; CHECK UNITS warnings gain one sentence telling "
        "the caller to pass lb or g instead of converting. Intended (the AI should never do the conversion)."),
    ("D", "same kind, wording"): (
        "Same person entered in pounds with weight_unit='lb': identical numbers to the kg reply for weight*0.45359237, "
        "plus 'weight_entered' (number, unit, kg, conversion arithmetic); for gated/warned weights the hints read the "
        "entered pounds number in the other units ('if the number was really kg' / 'if grams') instead of applying a "
        "second pounds conversion, and the text (also the weight_confirmed_note of a confirmed weight) says 'entered as N lb'."),
    ("E", "same kind, wording"): (
        "Same person entered in grams with weight_unit='g': as D, conversion /1000; hints read the number as kg or "
        "pounds."),
    ("D", "kind differs from real kg"): (
        "Pounds entry vs the live reply at the original kg number: differs only where w/0.45359237*0.45359237 is not "
        "exactly w in floating point and the call sits on a band edge (e.g. 3.99 / 4 / 24.99 kg grid points), or the "
        "original kg value was itself a unit mistake (the r18 unit-mistake grid: e.g. 3800 'kg' entered as 8377.6 lb "
        "is still gated, now with a pounds hint). Listed below with the exact reply comparison."),
    ("E", "kind differs from real kg"): "As D for grams.",
    ("F", "miss caught"): (
        "Round 18 known misses (a light person whose pounds number still looks like a real kg weight): live gave a "
        "dose for about 2.2 x the real weight; with weight_unit='lb' the dose is for the real weight. This is the "
        "fix this round is for. error -> dose / error -> error: live refused ibuprofen_oral_child because the pounds "
        "number crossed the entry's 30 kg limit (e.g. 8 y 47.6 'kg'); with 'lb' the real weight (21.6 kg) is inside "
        "the entry and gets its dose; 11 y real 30.6 kg is over 30 kg either way, so the sibling-entry pointer stays, "
        "now for 30.62 kg. Adult paracetamol is a fixed dose (mg_high None in the rows below): the weight changes only "
        "the guard and the weight-limit checks."),
    ("C", "identical"): "Compatibility toggle ON: identical to live apart from the added 'weight_unit_note'.",
    ("B", "merge R3 under-5 floor"): (
        "Lead ruling A R3 / B R6 (vetter A's floor): under 5 y, a weight at or under one tenth of the WHO band (under "
        "1 y: -3 SD / 10; 1-5 y: 3 SD / 10) can no longer be confirmed. Live gated these too, but let 'weight "
        "confirmed' through (e.g. 0.5 y at 0.0035 kg got an HR dose). Inference, no new number. Same gate, now "
        "not confirmable; with the confirm phrase the dose goes away."),
    ("B", "same kind, wording (merge O1/O5)"): (
        "As 'same kind, wording', plus the merge's wording-only weight_check changes: hint_arithmetic shows weights "
        "under 0.01 kg to 3 significant figures (O1), and a no-dose reply's rule no longer says 'so the dose is "
        "given' (O5). Same gate, confirmability and numbers."),
    ("D", "merge R4 lb kg-reading gate"): (
        "Lead ruling A R4 (the owner may overturn): an lb entry that the round 18 rule only warned about (over 5 y, "
        "under the 5th percentile) is gated when the same number read as kg is inside the sourced range - a kg "
        "number sent as 'lb' would get a dose for about 2.2 x too little. Confirmable: a real light person weighed in "
        "lb needs one 'weight confirmed'. Overrides round 18 ruling 5 for lb entries only (toggle LB_KG_READING_GATE)."),
    ("D", "merge R3 under-5 floor"): "As B / merge R3 (the converted kg is at or under the floor).",
    ("D", "kind differs from real kg (merge R3)"): "The same calls as D / merge R3, counted against the live reply at the real kg.",
    ("E", "kind differs from real kg (merge R3)"): "The same calls as E / merge R3, counted against the live reply at the real kg.",
    ("D", "kind differs from real kg (merge R4)"): "The same calls as D / merge R4, counted against the live reply at the real kg.",
    ("C", "merge R3 under-5 floor"): (
        "Toggle ON restores the round 18 unit handling (a missing unit read as kg), not the round 18 guard: the "
        "merge's under-5 floor (R3) applies as for kg. A safety rule, so it is not switched off by the unit toggle "
        "(its own toggle is UNDER5_FLOOR)."),
    ("C", "identical apart from merge O1/O5 wording"): (
        "Toggle ON: identical to live plus 'weight_unit_note', apart from the merge's wording-only weight_check "
        "changes (O1 small-number display, O5 no-dose rule wording)."),
    ("E", "merge R3 under-5 floor"): "As B / merge R3 (the converted kg is at or under the floor).",
    ("D", "same kind, wording (merge O1/O5)"): "As B / same kind, wording (merge O1/O5).",
    ("E", "same kind, wording (merge O1/O5)"): "As B / same kind, wording (merge O1/O5).",
    ("F", "miss caught, confirm needed (merge R4)"): (
        "Known miss with weight_unit='lb' where the pounds number read as kg is inside the sourced range and the real "
        "weight is under the 5th percentile (e.g. 14 y 42 kg = 92.6 lb): lead ruling A R4 asks for 'weight "
        "confirmed' first; the converted kg is the real weight. Still no 2.2 x dose."),
}


def main():
    _arch = os.path.join(TOOLS, "homestead_tools", "calc_safety.before_19merge.py")
    old = load(_arch if os.path.exists(_arch) else os.path.join(TOOLS, "homestead_tools", "calc_safety.py"), "cs_live")
    new = load(os.path.join(HERE, "round19_calc_safety.py"), "cs_r19")
    table = json.load(open(os.path.join(DATA, "drug_doses.json"), encoding="utf-8"))
    old.load_table = new.load_table = lambda path=None, _t=table: _t   # speed only: one parsed copy, read-only
    LB = float(new.load_growth()["units"]["pound_kg"])
    HR, OK = "HR fixed-dose combination", "TB prevention, active TB ruled out"
    grid = [(HR, a, w, OK, None) for a in (0.02, 0.5, 3, 10, 30) for w in
            (1.2, 2.5, 3.99, 4, 4.2, 7.99, 8, 11.99, 12, 15.99, 16, 24.99, 25, 29.99, 30, 34.99, 35, 64.99, 65, 120)]
    grid += [("Isoniazid", a, w, "tuberculosis (drug-susceptible) treatment: child under 30 kg", None)
             for a in (0.5, 3, 9) for w in (4, 12, 20, 29, 29.99, 31)]
    names = sorted({e["name"] for e in table["entries"]})
    unit = []
    for nm in names:
        for a, real in ((0.5, 7.5), (3, 14.0), (8, 25.0), (15, 55.0), (30, 70.0)):
            for w in (real, real * 1000, round(real / LB, 1), round(real / 10, 2)):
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

    def run(mod, c, **kw):
        nm, a, w, i, p = c
        try:
            return mod.drug_dose(nm, a, w, indication=i, pregnant=p, **kw)
        except Exception as e:
            return {"error": "EXCEPTION %s: %s" % (type(e).__name__, e)}

    lines, unexplained = [], []
    classes = {}

    def add(mode, cls, ka, kb, c):
        classes.setdefault((mode, cls, ka, kb), []).append(c)

    live_cache = {}
    for c in cl:
        live_cache[repr(c)] = run(old, c)
    # ---- A: no unit
    nA = 0
    for c in cl:
        ra, rb = live_cache[repr(c)], run(new, c)
        if J(ra) == J(rb):
            continue
        nA += 1
        add("A", "UNIT REFUSAL" if kind(rb).startswith("UNIT REFUSAL") else "OTHER", kind(ra).split(":")[0], kind(rb), c)
    # ---- B: kg
    nB, bad_B = 0, []
    for c in cl:
        ra, rb = live_cache[repr(c)], run(new, c, weight_unit="kg")
        if J(ra) == J(rb):
            continue
        nB += 1
        base = (set(ra) == set(rb) and J(strip(ra, WORDING)) == J(strip(rb, WORDING)) and kind(ra) == kind(rb))
        same = base and J(ra.get("weight_check")) == J(rb.get("weight_check"))
        same_m = base and J(norm_wc(ra.get("weight_check"))) == J(norm_wc(rb.get("weight_check")))
        if same:
            cls = "same kind, wording"
        elif same_m:
            cls = "same kind, wording (merge O1/O5)"
        elif merge_rule(rb) == "R3":
            cls = "merge R3 under-5 floor"
        else:
            cls = "OTHER"
            bad_B.append(c)
        add("B", cls, kind(ra).split(":")[0], kind(rb).split(":")[0], c)
    # ---- C: toggle
    new.ASSUME_KG_WHEN_UNIT_MISSING = True
    nC = 0
    for c in cl:
        ra, rb = live_cache[repr(c)], run(new, c)
        if J(ra) == J(rb):
            continue
        nC += 1
        rs = strip(rb, ("weight_unit_note",))
        if J(ra) == J(rs):
            cls = "identical"
        elif (set(ra) == set(rs) and J(strip(ra, WORDING)) == J(strip(rs, WORDING)) and kind(ra) == kind(rs)
              and J(norm_wc(ra.get("weight_check"))) == J(norm_wc(rs.get("weight_check")))):
            cls = "identical apart from merge O1/O5 wording"
        elif merge_rule(rs) == "R3":
            cls = "merge R3 under-5 floor"
        else:
            cls = "OTHER"
        add("C", cls, kind(ra).split(":")[0], kind(rb).split(":")[0], c)
    new.ASSUME_KG_WHEN_UNIT_MISSING = False
    # ---- D / E: same person in lb / g
    conv = {}
    for mode, u, f_in, f_kg in (("D", "lb", lambda w: w / LB, lambda v: v * LB),
                                ("E", "g", lambda w: w * 1000.0, lambda v: v / 1000.0)):
        n_exact_fail, n_kind = 0, 0
        for c in cl:
            nm, a, w, i, p = c
            try:
                v = f_in(float(w))
            except (TypeError, ValueError):
                v = w
            cu = (nm, a, v, i, p)
            rb = run(new, cu, weight_unit=u)
            try:
                kgv = f_kg(float(v))
            except (TypeError, ValueError):
                kgv = v
            ref_exact = run(old, (nm, a, kgv, i, p))
            base = (set(strip(rb)) == set(ref_exact)
                    and J(strip(strip(rb), WORDING)) == J(strip(ref_exact, WORDING))
                    and kind(strip(rb)) == kind(ref_exact))
            exact = base and J((ref_exact.get("weight_check") or {}).get("rule")) == J((rb.get("weight_check") or {}).get("rule"))
            exact_m = base and J(norm_wc(ref_exact.get("weight_check") or {}).get("rule")) == \
                J(norm_wc(rb.get("weight_check") or {}).get("rule"))
            mr = merge_rule(rb)
            if not exact and exact_m:
                add(mode, "same kind, wording (merge O1/O5)", kind(ref_exact).split(":")[0], kind(rb).split(":")[0], c)
            elif not exact and mr == "R4" and mode == "D":
                add(mode, "merge R4 lb kg-reading gate", kind(ref_exact).split(":")[0], kind(rb).split(":")[0], c)
            elif not exact and mr == "R3":
                add(mode, "merge R3 under-5 floor", kind(ref_exact).split(":")[0], kind(rb).split(":")[0], c)
            elif not exact:
                n_exact_fail += 1
                add(mode, "OTHER (not equal to live at the converted kg)", kind(ref_exact).split(":")[0],
                    kind(rb).split(":")[0], c)
            elif J(ref_exact) != J(strip(rb)):
                add(mode, "same kind, wording", kind(ref_exact).split(":")[0], kind(rb).split(":")[0], c)
            ra = live_cache[repr(c)]
            if kind(ra).split(":")[0] != kind(strip(rb)).split(":")[0]:
                n_kind += 1
                add(mode, "kind differs from real kg" + (" (merge %s)" % mr if mr else ""),
                    kind(ra).split(":")[0], kind(rb).split(":")[0], c)
        conv[mode] = (n_exact_fail, n_kind)
    # ---- F: known misses (MED_MERGE_18), real kg inside each listed miss range; paracetamol and HR
    misses = [(4, 11.0), (4, 11.3), (4.5, 11.5), (4.5, 12.0), (8, 21.6), (9, 24.7), (10, 26.8), (11, 30.6),
              (12, 32.4), (13, 40.1), (14, 42.0), (14, 43.8), (15, 48.0), (17, 51.2), (25, 53.3), (35, 56.8),
              (45, 56.8), (55, 54.2), (65, 54.4), (75, 52.3), (85, 47.6)]
    Frows = []
    for a, real in misses:
        lbs = round(real / LB, 1)
        for nm, ind in (("paracetamol", "paracetamol_oral_child" if a < 12 else "paracetamol_oral_adult"), (HR, OK),
                        ("ibuprofen", "ibuprofen_oral_child" if a < 12 else "ibuprofen_oral_adult")):
            c = (nm, a, lbs, ind, None)
            ra, rb = run(old, c), run(new, c, weight_unit="lb")
            ent = rb.get("weight_entered") or {}
            caught = (str(ra.get("error", "")).startswith("CHECK THE WEIGHT") is False
                      and not str(rb.get("error", "")).startswith("CHECK THE WEIGHT")
                      and ent.get("unit") == "lb" and abs(ent.get("weight_kg", -1) - real) < 0.05)
            r4 = (merge_rule(rb) == "R4" and rb["weight_check"]["confirmable"]
                  and not str(ra.get("error", "")).startswith("CHECK THE WEIGHT"))
            if r4:
                rc = run(new, c, weight_unit="lb", weight_confirmed=True)
                ent = rc.get("weight_entered") or {}
                r4 = ent.get("unit") == "lb" and abs(ent.get("weight_kg", -1) - real) < 0.05
            add("F", "miss caught" if caught else ("miss caught, confirm needed (merge R4)" if r4 else "OTHER"),
                kind(ra).split(":")[0], kind(rb).split(":")[0], c)
            if nm == "paracetamol":
                d0, d1 = ra.get("dose") or {}, rb.get("dose") or {}
                Frows.append("  %s y real %s kg on the scale as %s lb: live dose for %s kg (%s mg per dose, top); round 19 dose for "
                             "%.2f kg (%s mg)%s" % (a, real, lbs, ra.get("weight_kg"), d0.get("mg_high"),
                                                    rb.get("weight_kg") or float("nan"), d1.get("mg_high"),
                                                    "; warning kept" if "weight_units_warning" in rb else ""))
    # ---- report
    lines.append("TOTAL distinct calls %d (existing %d, unit-mistake grid %d, merge grid %d); known-miss grid %d" % (
        len(cl), sum(1 for c in cl if origin[repr(c)] == "existing"),
        sum(1 for c in cl if origin[repr(c)] == "unit-mistake grid"),
        sum(1 for c in cl if origin[repr(c)] == "merge grid"), len(misses) * 3))
    lines.append("Mode A (no unit) changed %d; B (kg) changed %d (%d not wording-only); C (toggle on) changed %d; "
                 "D (lb) not equal to live at converted kg: %d, kind differs from real kg: %d; E (g): %d, %d" % (
                     nA, nB, len(bad_B), nC, conv["D"][0], conv["D"][1], conv["E"][0], conv["E"][1]))
    lines.append("")
    for (mode, cls, ka, kb), cs in sorted(classes.items()):
        lines.append("[%s | %s] %s  ->  %s   (%d calls)" % (mode, cls, ka, kb, len(cs)))
        for c in cs[:3]:
            lines.append("     e.g. %s | age %s wt %s | ind=%r | preg=%s" % c)
        key = (mode, cls)
        if cls.startswith("OTHER") or key not in EXPLAIN:
            unexplained.append((mode, cls, ka, kb, len(cs)))
    lines.append("")
    lines.append("KNOWN-MISS GRID (paracetamol rows):")
    lines += Frows
    lines.append("")
    lines.append("EXPLANATION OF EVERY CHANGED CLASS (drafter, 2026-12-24; merge classes added by the round 19 merger)")
    for (mode, cls), txt in sorted(EXPLAIN.items()):
        if any(k[0] == mode and k[1] == cls for k in classes):
            lines.append("%s / %s: %s" % (mode, cls, txt))
    if unexplained:
        lines.append("")
        lines.append("UNEXPLAINED CLASSES (must be looked at):")
        for u in unexplained:
            lines.append("  %s" % (u,))
    hdr = ("# round19_calc_compare.txt - drug_dose, round 18 calculator (before: %s) vs "
           "round19_calc_safety.py (after, = live after the merge), SAME data (drug_doses.json, %d entries). Generated by "
           "round19_calc_compare.py 2026-12-24.\n\n" % (os.path.basename(old.__file__), len(table["entries"])))
    open(OUT, "w", encoding="utf-8").write(hdr + "\n".join(lines) + "\n")
    print("\n".join(lines))
    return 1 if unexplained else 0


if __name__ == "__main__":
    sys.exit(main())
