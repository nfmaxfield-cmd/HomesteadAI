"""Round 21 medicine DRAFTER build script (2026-12-24). STAGING ONLY - not vetted, not merged. No web was used.

First round allowed to make small `set` edits to LIVE entries. Every set lists its before and after value, is
justified by a quote already in the round 19/20a/20b vet or merge files, and drops nothing (a note is appended).

Scope (lead brief round 21):
 (a) zinc_oral_diarrhoea_child: the WHO/UNICEF under-6-month alternative ends at 0.499 (was 0.5), like MSF's line,
     so the bands do not overlap at exactly 6 months (encoding as vitamin_a_measles_under6m).
 (b) oxytocin_pph_prevention / oxytocin_pph_treatment: min_age_years 12 (was none), CHOSEN, copied from the other
     pregnancy entries. Statuses unchanged (a refusal adds no dose).
 (c) benzylpenicillin_wound_prophylaxis_adult / _child: confirm_condition copied from the metronidazole
     prophylaxis entries (a wound or injury word, or the entry id).
 (d) levonorgestrel_emergency_contraception: main use widened (prefix kept) so re-dose and double-dose calls match.
 (e) calc_safety.drug_dose: a bool weight (True = 1 kg) is refused. Staged as round21_calc_safety.py.

  python3 round21_build.py                  # write round21_patch.json, round21_calc_safety.py(+.diff), validate
  python3 round21_build.py --validate-only  # stored files must equal the build; base sha256 checks; writes nothing
ROUND21_BASE=<path> picks the base table (default: drug_doses.before_21merge.json if it exists, else live).
ROUND21_BASE_CALC=<path> picks the base calc_safety.py (default: calc_safety.before_21merge.py if it exists, else live).
Never writes the live table or the live module.
"""
import copy, difflib, hashlib, json, os, re, sys

D = "2026-12-24"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
LIVE_REAL = os.path.join(HERE, "..", "drug_doses.json")
BACKUP = os.path.join(HERE, "..", "drug_doses.before_21merge.json")
LIVE_PATH = os.environ.get("ROUND21_BASE") or (BACKUP if os.path.exists(BACKUP) else LIVE_REAL)
CALC_REAL = os.path.join(TOOLS, "homestead_tools", "calc_safety.py")
CALC_BACKUP = os.path.join(TOOLS, "homestead_tools", "calc_safety.before_21merge.py")
CALC_PATH = os.environ.get("ROUND21_BASE_CALC") or (CALC_BACKUP if os.path.exists(CALC_BACKUP) else CALC_REAL)
PATCH_PATH = os.path.join(HERE, "round21_patch.json")
CALC_OUT = os.path.join(HERE, "round21_calc_safety.py")
CALC_DIFF = os.path.join(HERE, "round21_calc_safety.diff")

# live table after the round 20b merge + round 19 merge (0e60ea9); live calc_safety.py after the round 19 merge
EXPECTED_BASE_SHA256 = "486ebb95473667fc5d84e2b3af5b86d09657aeede701a874d21576517b57ccb9"
EXPECTED_CALC_SHA256 = "88c3136f156d7a212eb4f3a3699e2f60a2029d228cda68dd68e34e912e02c327"
ABSENT = "<absent>"
R = " (drafter round 21, 2026-12-24)"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


BASE = json.load(open(LIVE_PATH, encoding="utf-8"))
E = {e["id"]: e for e in BASE["entries"]}

# ------------------------------------------------------------------ facts the sets rely on (asserted)
ZN = E["zinc_oral_diarrhoea_child"]
assert ZN["alternative_doses"][0]["label"] == "Infant under 6 months" and ZN["alternative_doses"][0]["max_age_years"] == 0.5
assert ZN["alternative_doses"][3]["label"].startswith("MSF Acute diarrhoea: under 6 months")
assert ZN["alternative_doses"][3]["max_age_years"] == 0.499 and ZN["min_age_years"] == 0.5
assert isinstance(ZN["field_notes"], str)  # notes go to disagreements, as in round 20b
assert E["vitamin_a_measles_under6m"]["max_age_years"] == 0.499
for k in ("oxytocin_pph_prevention", "oxytocin_pph_treatment"):
    assert E[k]["min_age_years"] is None and E[k]["pregnancy_only"] is True
assert E["oxytocin_pph_prevention"]["status"] == "Verified" and E["oxytocin_pph_treatment"]["status"] == "Provisional"
assert E["oxytocin_labour_second_twin"]["min_age_years"] == 12 and E["cefalexin_cystitis_pregnancy"]["min_age_years"] == 12
MET_A, MET_C = E["metronidazole_wound_prophylaxis_adult"], E["metronidazole_wound_prophylaxis_child"]
assert MET_A["confirm_condition"] == MET_C["confirm_condition"]
for k in ("benzylpenicillin_wound_prophylaxis_adult", "benzylpenicillin_wound_prophylaxis_child"):
    assert "confirm_condition" not in E[k] and E[k]["indication"].replace("Benzylpenicillin", "") == \
        E[k.replace("benzylpenicillin", "metronidazole")]["indication"]
LNG = E["levonorgestrel_emergency_contraception"]
LNG_OLD = "emergency contraception after unprotected sex: woman 16 and over"
assert LNG["indication"] == LNG_OLD

MET_Q_TAIL = " If already infected: metronidazole_wound_infection_adult / _child."
assert MET_A["confirm_condition"]["question"].endswith(MET_Q_TAIL)
PEN_Q = (MET_A["confirm_condition"]["question"][:-len(MET_Q_TAIL)] +
         " If already infected: benzylpenicillin_wound_infection_adult (adults; the WHO child penicillin G treatment "
         "line is not in this table - GAP) with metronidazole_wound_infection_adult / _child.")
PEN_CC = {"keywords": list(MET_A["confirm_condition"]["keywords"]),
          "requires_any_word": list(MET_A["confirm_condition"]["requires_any_word"]),
          "question": PEN_Q}

# (d) new main use: the old main use is kept as the prefix; added words are the routing vocabulary of the entry's
# own sourced lines (vomits / another dose / re-administer / double the dose / enzyme-inducing drugs / the MSF list
# in the double-dose alternative), plus "for a woman 16 and over" so the OLD full indication still matches by words
# (its ':' tail is no longer a substring). No new digit (16 is the entry's own min age). Before the first ':' and with no ',' so all of it is main use.
LNG_NEW = ("emergency contraception after unprotected sex or rape for a woman 16 and over (including a repeat or another dose if she vomits "
           "or vomited or is vomiting within hours of the tablet and a double dose if she is taking enzyme-inducing "
           "drugs or medicines or medication such as rifampicin rifabutin efavirenz nevirapine lopinavir ritonavir "
           "phenobarbital phenytoin carbamazepine griseofulvin): woman 16 and over")

# ------------------------------------------------------------------ justification quotes (copied from files)
Q_A = [("MED_VET_20b_B.md", "O2", "At exactly 0.5 years, both 10 mg alternatives (WHO and MSF) show applies=True next to the "
        "20 mg main dose, because the alternatives' max_age 0.5 includes 0.5. The live WHO alternative already does this."),
       ("MED_MERGE_20b.md", "Zinc", "the MSF under-6-month line ends at 0.499 (arithmetic encoding of \"under 6 months\", the "
        "library convention as on vitamin_a_measles_under6m). The MSF 20 mg line starts at 0.5."),
       ("MED_MERGE_20b.md", "Open (lead)", "The live WHO zinc under-6-month alternative and the live oxytocin PPH entries "
        "still have max age 0.5 / no min age. These are live values, and this round was append-only.")]
Q_B = [("MED_VET_20b_B.md", "O1", "The new pregnancy_only entries have no minimum age. pregnant=True at age 5 returns the "
        "twin oxytocin entry, and at 0.5 years returns VariZIG; the live oxytocin entries behave the same."),
       ("MED_VET_20b_B.md", "O1", "If wanted, use the library convention of min_age 12 (from cefalexin_cystitis_pregnancy), "
        "labelled as chosen."),
       ("MED_VET_20b_A.md", "C5", "The warning adds no dose and no limit. It only narrows when to give the drug, so the "
        "Verified dose basis is unchanged.")]
Q_C = [("MED_MERGE_20b.md", "Open (lead)", "Benzylpenicillin wound prophylaxis is not gated; only metronidazole is, as ruled."),
       ("MED_MERGE_20b.md", "WHO wound", "The metronidazole prophylaxis entries now have a `confirm_condition` (a wound or "
        "injury word, or the id)."),
       ("MED_VET_20b_B.md", "O5", "\"metronidazole\" + \"prophylaxis\" with no wound named returns the wound 1500 mg IV entry "
        "for an adult. The risk is low because the indication names the wound; lead decides whether to require \"wound\".")]
Q_D = [("MED_VET_20a_B.md", "L9", "Calls: `levonorgestrel, 25, 60, \"emergency contraception, vomited within 2 hours\"` and "
        "\"after rape, on efavirenz\" → \"No vetted entry\", because the words are not in the base use."),
       ("MED_MERGE_20a.md", "ruling 12", "The keywords can only be fixed by changing the live entry's main use, which "
        "needs a `set`, and round 20a is append-only (the build guard refuses `set`).")]
Q_E = [("MED_VET_19_A.md", "O2", "`weight=True` is read as 1 kg. Refuse bool weights (this was already so in round 18)."),
       ("MED_MERGE_19.md", "Weak spots", "`weight=True` is still read as 1 (vetter A O2, not in the rulings; the guard gates it).")]


def SET(sid, eid, path, before, after, why, quotes, copied_from=None, chosen=None):
    return {"sid": sid, "id": eid, "path": path, "before": before, "after": after, "why": why,
            "quotes": [{"file": f, "item": i, "quote": q} for f, i, q in quotes],
            "copied_from": copied_from or [], "chosen": chosen}


SETS = [
    SET("a1", "zinc_oral_diarrhoea_child", ["alternative_doses", 0, "max_age_years"], 0.5, 0.499,
        "WHO/UNICEF 'infants under six months' encoded as under 6 months (0.499), so at exactly 0.5 y only the 20 mg "
        "main dose and the MSF 20 mg line apply; arithmetic encoding, not a printed figure", Q_A,
        copied_from=[["vitamin_a_measles_under6m", ["max_age_years"]],
                     ["zinc_oral_diarrhoea_child", ["alternative_doses", 3, "max_age_years"]]]),
    SET("b1", "oxytocin_pph_prevention", ["min_age_years"], None, 12,
        "pregnant=True alone let any age through; under 12 is now refused", Q_B,
        copied_from=[["oxytocin_labour_second_twin", ["min_age_years"]], ["cefalexin_cystitis_pregnancy", ["min_age_years"]]],
        chosen="CHOSEN (library convention for pregnancy entries); no source prints an age"),
    SET("b2", "oxytocin_pph_treatment", ["min_age_years"], None, 12,
        "pregnant=True alone let any age through; under 12 is now refused", Q_B,
        copied_from=[["oxytocin_labour_second_twin", ["min_age_years"]], ["cefalexin_cystitis_pregnancy", ["min_age_years"]]],
        chosen="CHOSEN (library convention for pregnancy entries); no source prints an age"),
    SET("c1", "benzylpenicillin_wound_prophylaxis_adult", ["confirm_condition"], ABSENT, PEN_CC,
        "gate like metronidazole_wound_prophylaxis_adult: a wound or injury word, or the entry id", Q_C,
        copied_from=[["metronidazole_wound_prophylaxis_adult", ["confirm_condition"]]]),
    SET("c2", "benzylpenicillin_wound_prophylaxis_child", ["confirm_condition"], ABSENT, PEN_CC,
        "gate like metronidazole_wound_prophylaxis_child: a wound or injury word, or the entry id", Q_C,
        copied_from=[["metronidazole_wound_prophylaxis_child", ["confirm_condition"]]]),
    SET("d1", "levonorgestrel_emergency_contraception", ["indication"], LNG_OLD, LNG_NEW,
        "main use (before the ':') carries the re-dose and double-dose words so those calls match this entry; the old "
        "main use is kept as the prefix (old calls still match by substring)", Q_D),
]

APPENDS = [
    {"id": "zinc_oral_diarrhoea_child", "append": {"disagreements": [
        "Drafter round 21 (2026-12-24, set a1): the WHO/UNICEF under-6-month alternative ('10 mg per day for infants "
        "under six months old') now ends at 0.499 years (was 0.5), the same arithmetic encoding of 'under 6 months' as "
        "the MSF line and vitamin_a_measles_under6m. At exactly 6 months only the 20 mg main dose and the MSF 20 mg line "
        "apply. This closes the round 20b merger's open item. No dose changed." + R]}},
    {"id": "oxytocin_pph_prevention", "append": {
        "contraindications": [
            "Under 12 years: refused by the calculator. CHOSEN: no source prints an age; 12 is copied from the other "
            "pregnancy entries (cefalexin_cystitis_pregnancy, oxytocin_labour_second_twin). Before, pregnant=True "
            "alone let any age through (vetter B round 20b O1)." + R],
        "field_notes": [
            "Drafter round 21 (set b1): min_age_years None -> 12, CHOSEN (library convention; a design of experiment "
            "would not help - it is a source gap). Supersedes the 'Age:' note above for the calculator (the sources "
            "still give no age). Status stays Verified: the change only refuses; it adds no dose, limit or source fact "
            "(vetter A round 20b C5 reasoning)." + R]}},
    {"id": "oxytocin_pph_treatment", "append": {
        "contraindications": [
            "Under 12 years: refused by the calculator. CHOSEN: no source prints an age; 12 is copied from the other "
            "pregnancy entries (cefalexin_cystitis_pregnancy, oxytocin_labour_second_twin). Before, pregnant=True "
            "alone let any age through (vetter B round 20b O1)." + R],
        "field_notes": [
            "Drafter round 21 (set b2): min_age_years None -> 12, CHOSEN (library convention; a design of experiment "
            "would not help - it is a source gap). Status unchanged (Provisional)." + R]}},
    {"id": "benzylpenicillin_wound_prophylaxis_adult", "append": {"field_notes": [
        "Drafter round 21 (set c1): confirm_condition added, keywords and required words copied from "
        "metronidazole_wound_prophylaxis_adult (question adapted: penicillin treatment pointer). A call must name a "
        "wound or injury, or the entry id. Closes the round 20b merger's open item." + R]}},
    {"id": "benzylpenicillin_wound_prophylaxis_child", "append": {"field_notes": [
        "Drafter round 21 (set c2): confirm_condition added, keywords and required words copied from "
        "metronidazole_wound_prophylaxis_child (question adapted: no child penicillin treatment line in the table). A "
        "call must name a wound or injury, or the entry id. Closes the round 20b merger's open item." + R]}},
    {"id": "levonorgestrel_emergency_contraception", "append": {"field_notes": [
        "Drafter round 21 (set d1): main use widened so re-dose and double-dose calls match (vetter B round 20a L9; "
        "merger 20a ruling 12). Old indication, kept here: '" + LNG_OLD + "'. The added words come from this entry's "
        "own sourced lines (vomiting re-dose, double dose with enzyme-inducing drugs and the MSF list); no number "
        "added. The reply still gives the 1.5 mg main dose first: the re-dose text is in fixed_dose and the 3 mg double "
        "dose is the first alternative (applies to all ages the entry covers)." + R]}},
]

PATCH = {"round": "21", "date": D, "base_sha256": EXPECTED_BASE_SHA256, "base_calc_sha256": EXPECTED_CALC_SHA256,
         "web": "none", "sets": SETS, "appends": APPENDS,
         "code": {"file": "homestead_tools/calc_safety.py", "staged": "data/staging/round21_calc_safety.py",
                  "diff": "data/staging/round21_calc_safety.diff", "item": "e", "why": "bool weight refused",
                  "quotes": [{"file": f, "item": i, "quote": q} for f, i, q in Q_E]}}

# ------------------------------------------------------------------ (e) calc_safety change (text patch)
CALC_ANCHOR = "    if weight is not None and weight_kg is not None and weight is not weight_kg:\n"
CALC_INSERT = (
    "    # round 21 (drafter 2026-12-24; vetter A round 19 O2): True/False is not a weight. Python reads True as 1 and\n"
    "    # False as 0, so weight=True was a 1 kg dose (the weight guard only gated it). Refused before anything else.\n"
    "    if isinstance(weight, bool) or isinstance(weight_kg, bool):\n"
    "        return {\"error\": \"WEIGHT IS NOT A NUMBER - NO DOSE GIVEN. The weight was given as true/false (%r), not as \"\n"
    "                         \"the number on the scale. Call again with weight set to the number exactly as weighed \"\n"
    "                         \"and weight_unit. %s\" % (weight if isinstance(weight, bool) else weight_kg, _UNIT_HELP),\n"
    "                \"weight_unit_options\": list(WEIGHT_UNITS)}\n")


def build_calc(src):
    assert src.count(CALC_ANCHOR) == 1, "calc_safety.py anchor not found once (rebase round 21)"
    return src.replace(CALC_ANCHOR, CALC_INSERT + CALC_ANCHOR)


def calc_diff(src, new):
    return "".join(difflib.unified_diff(src.splitlines(True), new.splitlines(True),
                                        "a/tools/homestead_tools/calc_safety.py", "b/tools/homestead_tools/calc_safety.py"))


# ------------------------------------------------------------------ apply / check
def _get(obj, path):
    for p in path:
        if isinstance(p, int):
            obj = obj[p]
        else:
            if p not in obj:
                return ABSENT
            obj = obj[p]
    return obj


def _put(obj, path, value):
    for p in path[:-1]:
        obj = obj[p]
    obj[path[-1]] = value


def apply_patch(base_t, patch):
    """Return (tmp table, errors). Never mutates base_t."""
    tmp = copy.deepcopy(base_t)
    T = {e["id"]: e for e in tmp["entries"]}
    errs = []
    for s in patch["sets"]:
        e = T.get(s["id"])
        if e is None:
            errs.append("%s: no entry %s" % (s["sid"], s["id"]))
            continue
        cur = _get(e, s["path"])
        if cur != s["before"]:
            errs.append("%s: %s %s is %r, not the listed before value %r" % (s["sid"], s["id"], s["path"], cur, s["before"]))
            continue
        _put(e, s["path"], copy.deepcopy(s["after"]))
    for a in patch["appends"]:
        e = T.get(a["id"])
        if e is None:
            errs.append("append: no entry %s" % a["id"])
            continue
        for k, items in a["append"].items():
            if not isinstance(e.get(k), list) or not isinstance(items, list) or not items:
                errs.append("append: %s.%s is not a list (or nothing to append)" % (a["id"], k))
                continue
            e[k].extend(copy.deepcopy(items))
    return (None if errs else tmp), errs


_NUM = re.compile(r"(?<![a-z_])\d+(?:\.\d+)?")


def _nums(x):
    return set(_NUM.findall(json.dumps(x, ensure_ascii=False).lower()))


def changes(a, b):
    """Every difference between two tables, as (id, key, kind). kind 'appended' = old list is a prefix of the new."""
    A = {e["id"]: e for e in a["entries"]}
    B = {e["id"]: e for e in b["entries"]}
    out = [(i, None, "entry removed") for i in A if i not in B] + [(i, None, "entry added") for i in B if i not in A]
    for i in A:
        if i in B and A[i] != B[i]:
            for k in sorted(set(A[i]) | set(B[i])):
                ov, nv = A[i].get(k, ABSENT), B[i].get(k, ABSENT)
                if ov == nv:
                    continue
                if isinstance(ov, list) and isinstance(nv, list) and nv[:len(ov)] == ov:
                    out.append((i, k, "appended +%d" % (len(nv) - len(ov))))
                else:
                    out.append((i, k, "value changed"))
    if {k: v for k, v in a.items() if k != "entries"} != {k: v for k, v in b.items() if k != "entries"}:
        out.append((None, None, "top-level keys changed"))
    return out


def check(base_t, patch, base_path=LIVE_PATH):
    errs = []
    if sha(base_path) != patch["base_sha256"]:
        errs.append("base table sha256 %s is not the expected %s (rebase round 21)" % (sha(base_path)[:16],
                                                                                       patch["base_sha256"][:16]))
    BE = {e["id"]: e for e in base_t["entries"]}
    sids = set()
    for s in patch["sets"]:
        if s["sid"] in sids:
            errs.append("duplicate set id %s" % s["sid"])
        sids.add(s["sid"])
        if not s["quotes"] or not all(q["quote"] for q in s["quotes"]):
            errs.append("%s: no justification quote" % s["sid"])
        for q in s["quotes"]:
            fp = os.path.join(HERE, q["file"])
            if not os.path.exists(fp) or q["quote"] not in open(fp, encoding="utf-8").read():
                errs.append("%s: quote not found word for word in %s" % (s["sid"], q["file"]))
        # no new numbers: every number in the after value is on the entry already or on a copied-from value
        known = _nums(BE.get(s["id"]))
        for cid, cpath in s["copied_from"]:
            v = _get(BE[cid], cpath)
            known |= _nums(v)
            if s["path"][-1] in ("min_age_years", "max_age_years") and v != s["after"]:
                errs.append("%s: copied-from %s %s is %r, not %r" % (s["sid"], cid, cpath, v, s["after"]))
        new = _nums(s["after"]) - known
        if new:
            errs.append("%s: numbers not on the entry or a copied-from value: %s" % (s["sid"], sorted(new)))
    for a in patch["appends"]:
        new = _nums(a["append"]) - _nums(BE.get(a["id"])) - {"21", "2026", "12", "24", "0.499", "20", "10"}
        # 21/2026-12-24 = round and date labels; 0.499/12 = the set values; 20/10 = zinc mg already on the entry
        if new:
            errs.append("append %s: numbers not on the entry: %s" % (a["id"], sorted(new)))
    tmp, aerrs = apply_patch(base_t, patch)
    errs += aerrs
    if tmp is not None:
        allowed = {(s["id"], s["path"][0]) for s in patch["sets"]}
        for i, k, kind in changes(base_t, tmp):
            if kind.startswith("appended"):
                if not any(a["id"] == i and k in a["append"] for a in patch["appends"]):
                    errs.append("unlisted append %s.%s" % (i, k))
            elif (i, k) not in allowed:
                errs.append("unlisted change %s.%s: %s" % (i, k, kind))
        for i in {s["id"] for s in patch["sets"]}:
            if {e["id"]: e for e in tmp["entries"]}[i]["status"] != BE[i]["status"]:
                errs.append("%s: status changed" % i)
        if len(tmp["entries"]) != len(base_t["entries"]):
            errs.append("entry count changed")
        # the patched table must pass the calculator's own table check, if it has one
        sys.path.insert(0, TOOLS)
        from homestead_tools import calc_safety as cs
        if hasattr(cs, "check_table"):
            errs += ["check_table: %s" % m for m in cs.check_table(tmp)]
    return errs, tmp


def stored_equal_build():
    errs = []
    if sha(CALC_PATH) != PATCH["base_calc_sha256"]:
        errs.append("base calc_safety.py sha256 %s is not the expected %s" % (sha(CALC_PATH)[:16], PATCH["base_calc_sha256"][:16]))
    src = open(CALC_PATH, encoding="utf-8").read()
    new = build_calc(src)
    for path, want in ((PATCH_PATH, json.dumps(PATCH, indent=2, ensure_ascii=False) + "\n"),
                       (CALC_OUT, new), (CALC_DIFF, calc_diff(src, new))):
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != want:
            errs.append("%s differs from the build" % os.path.basename(path))
    return errs


def main():
    validate_only = "--validate-only" in sys.argv
    if not validate_only:
        src = open(CALC_PATH, encoding="utf-8").read()
        new = build_calc(src)
        open(PATCH_PATH, "w", encoding="utf-8").write(json.dumps(PATCH, indent=2, ensure_ascii=False) + "\n")
        open(CALC_OUT, "w", encoding="utf-8").write(new)
        open(CALC_DIFF, "w", encoding="utf-8").write(calc_diff(src, new))
    h0 = sha(LIVE_REAL)
    stored = json.load(open(PATCH_PATH, encoding="utf-8"))
    errs, tmp = check(BASE, stored)
    errs += stored_equal_build()
    assert sha(LIVE_REAL) == h0, "live table changed during the build"
    print("round 21: %d sets, %d appends; base %s; check: %s" % (
        len(stored["sets"]), sum(len(v) for a in stored["appends"] for v in a["append"].values()),
        sha(LIVE_PATH)[:16], "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    if tmp is not None:
        for s in stored["sets"]:
            print("  set %s %s %s: %s -> %s" % (s["sid"], s["id"], "/".join(map(str, s["path"])),
                                                json.dumps(s["before"])[:70], json.dumps(s["after"])[:70]))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
