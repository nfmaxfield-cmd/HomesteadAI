"""Round 21 medicine build script. Drafted 2026-12-24 by the round-21 drafter; rewritten 2026-12-24 by the round-21
MERGER to apply the lead's rulings on MED_VET_21_A.md and MED_VET_21_B.md (see MED_MERGE_21.md). No web was used.

First round allowed to make small `set` edits to LIVE entries. Every set lists its before and after value, is
justified by a quote already in a vet or merge file, and drops nothing (a note is appended).

Merged scope (lead rulings, round 21 merge):
 (c1/c2) benzylpenicillin_wound_prophylaxis_adult / _child: confirm_condition copied from the metronidazole
         prophylaxis entries (drafter, unchanged).
 (d1)    levonorgestrel_emergency_contraception: main use widened (prefix kept) so re-dose and double-dose calls
         match; the merger added "or threw up" (merger adaptation) and "or enzyme inducers" (vetter B O4).
 (x*)    max_age_exclusive (new optional key, lead ruling 3): printed "under X" limits read as printed. Zinc WHO
         line (0.5 kept), zinc MSF line, vitamin_a_measles_under6m, vitamin_a_routine_under6m (0.499 -> 0.5) and
         vitamin_d_rickets_under3m (MSF "<3 months", 0.2499 -> 0.25).
 (l1)    lead_if_any_word (new optional key, lead ruling 5) on the levonorgestrel double-dose alternative.
 (code)  calc_safety: bool age/weight/strength refused; max_age_exclusive; ages under 1 y shown to 4 significant
         figures; "no wound" negation for requires_any_word; lead_if_any_word. server: SDK path passes raw values
         and copies the built-in schema.
DROPPED (lead ruling 2 and 3; kept in the patch as "dropped" for the record): a1 (zinc WHO line 0.499), b1/b2
(oxytocin PPH min age 12).

  python3 round21_build.py                  # write round21_patch.json, round21_calc_safety.py, round21_server.py
                                            # and both .diff files, then validate
  python3 round21_build.py --validate-only  # stored files must equal the build; base sha256 checks; writes nothing
ROUND21_BASE=<path> picks the base table (default: drug_doses.before_21merge.json if it exists, else live).
ROUND21_BASE_CALC / ROUND21_BASE_SERVER pick the base modules (default: the .before_21merge.py backup if it exists).
Never writes the live table or the live modules.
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
SERVER_REAL = os.path.join(TOOLS, "homestead_tools", "server.py")
SERVER_BACKUP = os.path.join(TOOLS, "homestead_tools", "server.before_21merge.py")
SERVER_PATH = os.environ.get("ROUND21_BASE_SERVER") or (SERVER_BACKUP if os.path.exists(SERVER_BACKUP) else SERVER_REAL)
PATCH_PATH = os.path.join(HERE, "round21_patch.json")
CALC_OUT = os.path.join(HERE, "round21_calc_safety.py")
CALC_DIFF = os.path.join(HERE, "round21_calc_safety.diff")
SERVER_OUT = os.path.join(HERE, "round21_server.py")
SERVER_DIFF = os.path.join(HERE, "round21_server.diff")

# live table after the round 20b merge + round 19 merge (0e60ea9); live modules after the round 19 merge
EXPECTED_BASE_SHA256 = "486ebb95473667fc5d84e2b3af5b86d09657aeede701a874d21576517b57ccb9"
EXPECTED_CALC_SHA256 = "88c3136f156d7a212eb4f3a3699e2f60a2029d228cda68dd68e34e912e02c327"
EXPECTED_SERVER_SHA256 = "439dd9eb647a2616d70536ddb1832db2c7ae84df405ab93ae974253f19c6d0cd"
ABSENT = "<absent>"
R = " (drafter round 21, 2026-12-24)"
RM = " (merger round 21, 2026-12-24)"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


BASE = json.load(open(LIVE_PATH, encoding="utf-8"))
E = {e["id"]: e for e in BASE["entries"]}

# ------------------------------------------------------------------ facts the sets rely on (asserted)
ZN = E["zinc_oral_diarrhoea_child"]
assert ZN["alternative_doses"][0]["label"] == "Infant under 6 months" and ZN["alternative_doses"][0]["max_age_years"] == 0.5
assert "under six months" in ZN["alternative_doses"][0]["quote"]
assert ZN["alternative_doses"][3]["label"].startswith("MSF Acute diarrhoea: under 6 months")
assert "under 6 months" in ZN["alternative_doses"][3]["quote"]
assert ZN["alternative_doses"][3]["max_age_years"] == 0.499 and ZN["min_age_years"] == 0.5
assert ZN["alternative_doses"][2]["min_age_years"] == 0.5
assert isinstance(ZN["field_notes"], str)  # notes go to disagreements, as in round 20b
VAM, VAR, VDR = E["vitamin_a_measles_under6m"], E["vitamin_a_routine_under6m"], E["vitamin_d_rickets_under3m"]
assert VAM["max_age_years"] == 0.499 and E["vitamin_a_measles_6to11m"]["min_age_years"] == 0.5
assert "under 6 months" in VAM["sources"][0]["quote"] and "< 6 months" in VAM["sources"][3]["quote"]
assert VAR["max_age_years"] == 0.499 and E["vitamin_a_routine_6to11m"]["min_age_years"] == 0.5
assert "Child under 6 months" in VAR["sources"][0]["quote"]
assert VDR["max_age_years"] == 0.2499 and E["vitamin_d_rickets_3to11m"]["min_age_years"] == 0.25
assert "Treatment: <3 months" in VDR["sources"][0]["quote"] and "3 to <12 months" in VDR["sources"][0]["quote"]
for k in ("oxytocin_pph_prevention", "oxytocin_pph_treatment"):
    assert E[k]["min_age_years"] is None and E[k]["pregnancy_only"] is True
MET_A, MET_C = E["metronidazole_wound_prophylaxis_adult"], E["metronidazole_wound_prophylaxis_child"]
assert MET_A["confirm_condition"] == MET_C["confirm_condition"]
for k in ("benzylpenicillin_wound_prophylaxis_adult", "benzylpenicillin_wound_prophylaxis_child"):
    assert "confirm_condition" not in E[k] and E[k]["indication"].replace("Benzylpenicillin", "") == \
        E[k.replace("benzylpenicillin", "metronidazole")]["indication"]
LNG = E["levonorgestrel_emergency_contraception"]
LNG_OLD = "emergency contraception after unprotected sex: woman 16 and over"
assert LNG["indication"] == LNG_OLD
LNG_ALT = LNG["alternative_doses"][0]
assert LNG_ALT["label"] == "Taking enzyme-inducing medicines: double dose" and "lead_if_any_word" not in LNG_ALT
assert "Vomited: MSF within 2 hours re-administer" in LNG["fixed_dose"]  # the entry holds a vomiting re-dose
assert any("enzyme inducers" in w for w in LNG["warnings"]) and any("rifampin" in w for w in LNG["warnings"])

MET_Q_TAIL = " If already infected: metronidazole_wound_infection_adult / _child."
assert MET_A["confirm_condition"]["question"].endswith(MET_Q_TAIL)
PEN_Q = (MET_A["confirm_condition"]["question"][:-len(MET_Q_TAIL)] +
         " If already infected: benzylpenicillin_wound_infection_adult (adults; the WHO child penicillin G treatment "
         "line is not in this table - GAP) with metronidazole_wound_infection_adult / _child.")
PEN_CC = {"keywords": list(MET_A["confirm_condition"]["keywords"]),
          "requires_any_word": list(MET_A["confirm_condition"]["requires_any_word"]),
          "question": PEN_Q}

# (d1) new main use: the old main use is kept as the prefix; added words are the routing vocabulary of the entry's
# own sourced lines (vomits / another dose / re-administer / double the dose / enzyme-inducing drugs / the MSF list
# in the double-dose alternative), plus "for a woman 16 and over" so the OLD full indication still matches by words
# (its ':' tail is no longer a substring). No new digit (16 is the entry's own min age). Before the first ':' and
# with no ',' so all of it is main use. Merger (lead ruling 5): "or threw up" (merger adaptation: a plain word for
# the sourced vomiting re-dose), "or enzyme inducers" (the WHO SmPC word in the entry's warnings; vetter B O4) and
# "or rifampin" (the US name, from the entry's Plan B warning line), so every lead word also routes to this entry.
LNG_NEW = ("emergency contraception after unprotected sex or rape for a woman 16 and over (including a repeat or another dose if she vomits "
           "or vomited or is vomiting or threw up within hours of the tablet and a double dose if she is taking enzyme-inducing "
           "drugs or enzyme inducers or medicines or medication such as rifampicin or rifampin rifabutin efavirenz nevirapine lopinavir ritonavir "
           "phenobarbital phenytoin carbamazepine griseofulvin): woman 16 and over")
# (l1) words that make the double-dose alternative lead the reply: the MSF list (in the alternative's own `when`),
# "rifampin" (the Plan B line in the entry's warnings) and the inducer words named by the lead. Mechanics choice.
LNG_LEAD = ["inducer", "inducers", "inducing", "rifampicin", "rifampin", "rifabutin", "efavirenz", "nevirapine",
            "lopinavir", "ritonavir", "phenobarbital", "phenytoin", "carbamazepine", "griseofulvin"]
for w in LNG_LEAD:
    assert w in json.dumps(LNG).lower(), w

# ------------------------------------------------------------------ justification quotes (copied from files)
Q_C = [("MED_MERGE_20b.md", "Open (lead)", "Benzylpenicillin wound prophylaxis is not gated; only metronidazole is, as ruled."),
       ("MED_MERGE_20b.md", "WHO wound", "The metronidazole prophylaxis entries now have a `confirm_condition` (a wound or "
        "injury word, or the id)."),
       ("MED_VET_20b_B.md", "O5", "\"metronidazole\" + \"prophylaxis\" with no wound named returns the wound 1500 mg IV entry "
        "for an adult. The risk is low because the indication names the wound; lead decides whether to require \"wound\"."),
       ("MED_VET_21_A.md", "4", "c1/c2 can merge as drafted.")]
Q_D = [("MED_VET_20a_B.md", "L9", "Calls: `levonorgestrel, 25, 60, \"emergency contraception, vomited within 2 hours\"` and "
        "\"after rape, on efavirenz\" → \"No vetted entry\", because the words are not in the base use."),
       ("MED_MERGE_20a.md", "ruling 12", "The keywords can only be fixed by changing the live entry's main use, which "
        "needs a `set`, and round 20a is append-only (the build guard refuses `set`)."),
       ("MED_VET_21_B.md", "O4", "Add \"or enzyme inducers\" to the d1 indication. \"inducers\" is already in the entry's "
        "WHO SmPC warning line, and it adds no digit."),
       ("MED_VET_21_A.md", "O4", "\"threw up\" and \"sick\" still miss the re-dose route. Adding synonyms is a mechanics "
        "choice and would be labelled a writer adaptation.")]
Q_X = [("MED_VET_21_B.md", "O1", "Tested table edits: zinc WHO line 0.5 + flag (set a1 dropped), zinc MSF under-6-months "
        "line 0.499→0.5 + flag, vitamin_a_measles_under6m 0.499→0.5 + flag."),
       ("MED_VET_21_A.md", "O3", "Zinc MSF alt3, vitamin_a_measles_under6m, vitamin_a_routine_under6m, "
        "vitamin_d_prevention_infant and levothyroxine_3to6m go 0.499→0.5 + flag."),
       ("MED_VET_21_A.md", "O3", "levothyroxine_0to3m and vitamin_d_rickets_under3m go to 0.25 + flag.")]
Q_L = [("MED_VET_21_A.md", "R4", "(b) Code, later: an alternative field `lead_if_any_word` (the MSF list words plus "
        "\"enzyme\"), which puts that alternative first as `lead_dose` when the indication names one of them."),
       ("MED_VET_21_A.md", "3", "For that situation, two Tier 1/2 sources give 3 mg and **no source gives 1.5 mg**")]
Q_E = [("MED_VET_19_A.md", "O2", "`weight=True` is read as 1 kg. Refuse bool weights (this was already so in round 18)."),
       ("MED_MERGE_19.md", "Weak spots", "`weight=True` is still read as 1 (vetter A O2, not in the rulings; the guard gates it)."),
       ("MED_VET_21_B.md", "R1", "Refuse `age_years`, `strength_mg` and `strength_per_ml` given as True/False, next to the "
        "weight guard (appendix diff A)."),
       ("MED_VET_21_B.md", "R2", "Pass the number and true/false arguments to calc_safety raw (`typing.Any`), as the "
        "built-in path does, and copy the whole property schema (type, enum, description) from the built-in schema in "
        "`sdk_schema_patch`, so the advertised types stay number/boolean (diff B).")]


def SET(sid, eid, path, before, after, why, quotes, copied_from=None, chosen=None):
    return {"sid": sid, "id": eid, "path": path, "before": before, "after": after, "why": why,
            "quotes": [{"file": f, "item": i, "quote": q} for f, i, q in quotes],
            "copied_from": copied_from or [], "chosen": chosen}


XW = ("printed 'under X' limit read as printed (max_age_exclusive): age X and over is not covered, and the next band "
      "starts at X (no gap, no overlap)")
SETS = [
    SET("c1", "benzylpenicillin_wound_prophylaxis_adult", ["confirm_condition"], ABSENT, PEN_CC,
        "gate like metronidazole_wound_prophylaxis_adult: a wound or injury word, or the entry id", Q_C,
        copied_from=[["metronidazole_wound_prophylaxis_adult", ["confirm_condition"]]]),
    SET("c2", "benzylpenicillin_wound_prophylaxis_child", ["confirm_condition"], ABSENT, PEN_CC,
        "gate like metronidazole_wound_prophylaxis_child: a wound or injury word, or the entry id", Q_C,
        copied_from=[["metronidazole_wound_prophylaxis_child", ["confirm_condition"]]]),
    SET("d1", "levonorgestrel_emergency_contraception", ["indication"], LNG_OLD, LNG_NEW,
        "main use (before the ':') carries the re-dose and double-dose words so those calls match this entry; the old "
        "main use is kept as the prefix (old calls still match by substring). Merger: + 'or threw up' (merger "
        "adaptation), 'or enzyme inducers' (vetter B O4) and 'or rifampin' (Plan B line)", Q_D),
    SET("l1", "levonorgestrel_emergency_contraception", ["alternative_doses", 0, "lead_if_any_word"], ABSENT, LNG_LEAD,
        "the 3 mg double dose leads the reply when the call names an enzyme inducer (lead ruling 5); words from the "
        "alternative's own MSF list, 'rifampin' from the entry's Plan B line, and the inducer words", Q_L),
    SET("x1", "zinc_oral_diarrhoea_child", ["alternative_doses", 0, "max_age_exclusive"], ABSENT, True,
        "WHO/UNICEF 'infants under six months': " + XW + "; max stays 0.5", Q_X),
    SET("x2", "zinc_oral_diarrhoea_child", ["alternative_doses", 3, "max_age_years"], 0.499, 0.5,
        "MSF 'under 6 months': 0.499 was the old encoding; 0.5 with the flag (x3)", Q_X,
        copied_from=[["zinc_oral_diarrhoea_child", ["alternative_doses", 2, "min_age_years"]]]),
    SET("x3", "zinc_oral_diarrhoea_child", ["alternative_doses", 3, "max_age_exclusive"], ABSENT, True, XW, Q_X),
    SET("x4", "vitamin_a_measles_under6m", ["max_age_years"], 0.499, 0.5,
        "MSF 'under 6 months' / '< 6 months': 0.499 was the old encoding; 0.5 with the flag (x5)", Q_X,
        copied_from=[["vitamin_a_measles_6to11m", ["min_age_years"]]]),
    SET("x5", "vitamin_a_measles_under6m", ["max_age_exclusive"], ABSENT, True, XW, Q_X),
    SET("x6", "vitamin_a_routine_under6m", ["max_age_years"], 0.499, 0.5,
        "MSF 'Child under 6 months': 0.499 was the old encoding; 0.5 with the flag (x7)", Q_X,
        copied_from=[["vitamin_a_routine_6to11m", ["min_age_years"]]]),
    SET("x7", "vitamin_a_routine_under6m", ["max_age_exclusive"], ABSENT, True, XW, Q_X),
    SET("x8", "vitamin_d_rickets_under3m", ["max_age_years"], 0.2499, 0.25,
        "MSF 'Treatment: <3 months' (next band '3 to <12 months'): 0.2499 was the old encoding; 0.25 with the flag (x9)",
        Q_X, copied_from=[["vitamin_d_rickets_3to11m", ["min_age_years"]]]),
    SET("x9", "vitamin_d_rickets_under3m", ["max_age_exclusive"], ABSENT, True, XW, Q_X),
]

# not merged (lead rulings 2 and 3); kept for the record, never applied
DROPPED = [
    {"sid": "a1", "id": "zinc_oral_diarrhoea_child", "path": ["alternative_doses", 0, "max_age_years"], "before": 0.5,
     "after": 0.499, "ruling": "lead ruling 3 (vetter A R2, vetter B R3): it moved the overlap at 0.5 into a refusal "
     "gap from 0.499 to 0.5; replaced by max_age_exclusive (x1)"},
    {"sid": "b1", "id": "oxytocin_pph_prevention", "path": ["min_age_years"], "before": None, "after": 12,
     "ruling": "lead ruling 2 (vetter A R1): no hard refusal of a life-saving drug on a chosen age alone"},
    {"sid": "b2", "id": "oxytocin_pph_treatment", "path": ["min_age_years"], "before": None, "after": 12,
     "ruling": "lead ruling 2 (vetter A R1): no hard refusal of a life-saving drug on a chosen age alone"},
]

OXY_NOTE = ("Merger round 21 (lead ruling 2): min_age_years stays null. The round 21 draft's chosen minimum age (sets "
            "b1/b2) was NOT merged: no hard refusal of a life-saving drug on a chosen age alone. Vetter A round 21 R1: "
            "it refused this first-line drug for a pregnant girl while misoprostol and carbetocin, which have no "
            "minimum age, still gave a dose; a wrong pregnant=True is already guarded by the birth named in this "
            "use and by the newborn rule (inference, vetter A). Open for a later set round: a non-blocking AGE CHECK "
            "line for pregnancy-only entries (vetter A O1)." + RM)
XN = ("Merger round 21 (lead ruling 3): max_age_exclusive true = the printed 'under' limit is read as printed: age "
      "%s years and over is not covered by this %s, and %s starts at %s (no gap, no overlap). %s No dose changed.")
APPENDS = [
    {"id": "zinc_oral_diarrhoea_child", "append": {"disagreements": [
        XN % ("0.5", "line", "the 20 mg main dose and the MSF 20 mg line", "0.5",
              "WHO/UNICEF line ('infants under six months'): max stays 0.5 + flag; before, it also applied at exactly "
              "0.5 next to the 20 mg doses. MSF line ('under 6 months'): 0.499 -> 0.5 + flag; before, ages from 0.499 "
              "to 0.5 got no MSF line. The draft's set a1 (WHO line to 0.499) was not merged: it would have left no "
              "dose at all between 0.499 and 0.5.") + RM]}},
    {"id": "vitamin_a_measles_under6m", "append": {"field_notes": [
        XN % ("0.5", "entry", "vitamin_a_measles_6to11m", "0.5", "max_age_years 0.499 -> 0.5 + flag; before, ages from "
              "0.499 to 0.5 got no vitamin A entry.") + RM]}},
    {"id": "vitamin_a_routine_under6m", "append": {"field_notes": [
        XN % ("0.5", "entry", "vitamin_a_routine_6to11m", "0.5", "max_age_years 0.499 -> 0.5 + flag; before, ages from "
              "0.499 to 0.5 got no routine vitamin A entry.") + RM]}},
    {"id": "vitamin_d_rickets_under3m", "append": {"field_notes": [
        XN % ("0.25", "entry", "vitamin_d_rickets_3to11m", "0.25", "MSF prints '<3 months'. max_age_years 0.2499 -> "
              "0.25 + flag; before, ages from 0.2499 to 0.25 got no rickets entry.") + RM]}},
    {"id": "oxytocin_pph_prevention", "append": {"field_notes": [OXY_NOTE]}},
    {"id": "oxytocin_pph_treatment", "append": {"field_notes": [OXY_NOTE]}},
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
        "added." + R,
        "Merger round 21 (lead ruling 5): main use also carries 'or threw up' (merger adaptation: a plain word for the "
        "sourced vomiting re-dose), 'or enzyme inducers' (the WHO SmPC word; vetter B O4) and 'or rifampin' (the US "
        "name, from the Plan B line). The double-dose "
        "alternative has lead_if_any_word: when the call names an enzyme inducer (the MSF list, 'rifampin' from the "
        "Plan B line, 'inducer', 'inducers', 'inducing'), the reply leads with that double dose (lead_dose and a first "
        "warning); with a negation or doubt word in the call, only the first warning points to it. Basis: for women on "
        "enzyme inducers MSF and the WHO SmPC give the double dose and no source gives the single tablet; Plan B gives "
        "a referral (vetter A round 21 section 3). Inference (vetter A): MSF's list ends 'etc.', so an inducer not on "
        "the list does not trigger the lead; the warnings still name the rule. Vomiting calls still lead with the main "
        "dose (the re-dose is the same tablet)." + RM]}},
]

TOP = {"field_notes_add": {
    "max_age_exclusive": ("Optional, entries and alternatives (added 2026-12-24, round 21 merge): true means "
                          "max_age_years is a printed 'under X' limit, read as printed: age X and over is not covered, "
                          "and an entry or line starting at min_age_years X takes over exactly there (no gap, no "
                          "overlap). Only ever true, and only where max_age_years is set. Without it, the older rules "
                          "in max_age_years apply."),
    "lead_if_any_word": ("Optional, alternatives only (added 2026-12-24, round 21 merge): if the call's indication "
                         "names one of these whole words (after the entry's own use text is removed) and the "
                         "alternative applies, the reply leads with it as lead_dose plus a first warning; with a "
                         "negation or doubt word in the indication, only the first warning points to it. The main "
                         "dose and every other dose are still shown.")},
    "merge_log_append": [{"date": D, "by": "lead", "change": (
        "merged round 21 (first round with set edits to live entries) via staging/round21_merge.py after med vet A and "
        "B (MED_VET_21_A.md, MED_VET_21_B.md); see MED_MERGE_21.md. Sets: c1/c2 benzylpenicillin wound prophylaxis "
        "gated like metronidazole; d1 levonorgestrel main use widened; l1 lead_if_any_word on the double-dose line; "
        "x1-x9 max_age_exclusive on zinc (both under-6-month lines), vitamin A measles and routine under 6 months, "
        "vitamin D rickets under 3 months. Dropped: a1 (zinc 0.499) and b1/b2 (oxytocin PPH min age). Code: bool "
        "age/weight/strength refused, SDK raw arguments with the built-in schema, ages under 1 y to 4 significant "
        "figures, 'no wound' negation. No dose number changed; no status changed; entry count unchanged.")}]}

PATCH = {"round": "21", "date": D, "base_sha256": EXPECTED_BASE_SHA256, "base_calc_sha256": EXPECTED_CALC_SHA256,
         "base_server_sha256": EXPECTED_SERVER_SHA256, "web": "none", "sets": SETS, "dropped": DROPPED,
         "appends": APPENDS, "top": TOP,
         "code": [{"file": "homestead_tools/calc_safety.py", "staged": "data/staging/round21_calc_safety.py",
                   "diff": "data/staging/round21_calc_safety.diff",
                   "why": "bool age/weight/strength refused; max_age_exclusive; age display; 'no wound'; lead_if_any_word",
                   "quotes": [{"file": f, "item": i, "quote": q} for f, i, q in Q_E[:3] + Q_X[:1] + Q_L[:1]]},
                  {"file": "homestead_tools/server.py", "staged": "data/staging/round21_server.py",
                   "diff": "data/staging/round21_server.diff", "why": "SDK path: raw arguments, built-in schema copied",
                   "quotes": [{"file": f, "item": i, "quote": q} for f, i, q in Q_E[3:]]}]}

# ------------------------------------------------------------------ calc_safety change (text edits, each anchor once)
CALC_EDITS = [
    # (1) max_age_exclusive + age display (vetter B O1/O2, vetter A O3/R3; lead ruling 3)
    ("# ---------------------------------------------------------------- limits\n"
     "def _over_max(age, mx):\n"
     "    \"\"\"True if age is above the maximum age mx.\n"
     "\n"
     "    A maximum with a fractional part >= .98 (e.g. 5.99) means 'under the next\n"
     "    whole year': age >= ceil(mx) is over, so 5.995 is still covered.\n"
     "    \"\"\"\n"
     "    if mx is None or age is None:\n"
     "        return False\n",
     "def _fmt_age(x, limit=None):\n"
     "    \"\"\"Ages in refusal and limit texts (round 21 merge, lead ruling 3; vetter A R3, vetter B O2): under 1 year,\n"
     "    4 significant figures (0.0218 shows as 0.0218, not 0.02; 0.4995 as 0.4995, not 0.5); otherwise as _fmt. If the\n"
     "    age would still look equal to the limit it is refused against (11.999 under 12), up to 6 significant figures.\n"
     "    Display only: no limit is changed.\"\"\"\n"
     "    if x is None:\n"
     "        return \"None\"\n"
     "    v = float(x)\n"
     "    s = (\"%.4g\" % v) if 0 < abs(v) < 1 else _fmt(v)\n"
     "    if limit is not None and v != float(limit) and s == _fmt_age(limit):\n"
     "        s = \"%.6g\" % v\n"
     "    return s\n"
     "\n"
     "\n"
     "# ---------------------------------------------------------------- limits\n"
     "def _over_max(age, mx, exclusive=False):\n"
     "    \"\"\"True if age is above the maximum age mx.\n"
     "\n"
     "    A maximum with a fractional part >= .98 (e.g. 5.99) means 'under the next\n"
     "    whole year': age >= ceil(mx) is over, so 5.995 is still covered.\n"
     "    exclusive=True (the spec's max_age_exclusive; round 21 merge, vetter B O1 / vetter A O3): mx is a printed\n"
     "    'under X' limit, so age >= mx is over, with the same 1e-9 tolerance as the min_age check: an entry or line\n"
     "    starting at min_age_years == mx picks up exactly where this one stops (no gap, no overlap).\n"
     "    \"\"\"\n"
     "    if mx is None or age is None:\n"
     "        return False\n"
     "    if exclusive:\n"
     "        return age >= mx - 1e-9\n"),
    ("        return \"Not covered under age %s years (person is %s).\" % (_fmt(mn), _fmt(age))\n"
     "    mx = spec.get(\"max_age_years\")\n"
     "    if _over_max(age, mx):\n"
     "        return \"Not covered above age %s years (person is %s).\" % (_fmt(mx), _fmt(age))\n",
     "        return \"Not covered under age %s years (person is %s).\" % (_fmt_age(mn), _fmt_age(age, mn))\n"
     "    mx = spec.get(\"max_age_years\")\n"
     "    if _over_max(age, mx, spec.get(\"max_age_exclusive\") is True):\n"
     "        if spec.get(\"max_age_exclusive\") is True:\n"
     "            return \"Only covers age under %s years (person is %s).\" % (_fmt_age(mx), _fmt_age(age, mx))\n"
     "        return \"Not covered above age %s years (person is %s).\" % (_fmt_age(mx), _fmt_age(age, mx))\n"),
    ("        return \"This is an adult-only fixed dose; the source gives no dose under 18 (person is %s).\" % _fmt(age)\n",
     "        return \"This is an adult-only fixed dose; the source gives no dose under 18 (person is %s).\" % _fmt_age(age, ADULT_YEARS)\n"),
    ("    if mn is not None and mx is not None:\n"
     "        parts.append(\"age %s to %s years\" % (_fmt(mn), _fmt(mx)))\n"
     "    elif mn is not None:\n"
     "        parts.append(\"age %s years and over\" % _fmt(mn))\n"
     "    elif mx is not None:\n"
     "        parts.append(\"age up to %s years\" % _fmt(mx))\n",
     "    under = \"under \" if e.get(\"max_age_exclusive\") is True else \"\"\n"
     "    if mn is not None and mx is not None:\n"
     "        parts.append(\"age %s to %s%s years\" % (_fmt_age(mn), under, _fmt_age(mx)))\n"
     "    elif mn is not None:\n"
     "        parts.append(\"age %s years and over\" % _fmt_age(mn))\n"
     "    elif mx is not None:\n"
     "        parts.append(\"age %s%s years\" % (under or \"up to \", _fmt_age(mx)))\n"),
    ("    if mx is not None and _over_max(age, mx):\n"
     "        d = max(d, (age - mx) / max(age, 1e-3))\n",
     "    if mx is not None and _over_max(age, mx, e.get(\"max_age_exclusive\") is True):\n"
     "        d = max(d, (age - mx) / max(age, 1e-3) + (1e-6 if e.get(\"max_age_exclusive\") is True else 0.0))\n"),
    # (2) 'no wound' (vetter B O3; lead ruling 6)
    ("def _excluded_by_words(e, q):\n",
     "_REQ_NEG_WORDS = {\"no\", \"without\", \"non\"}\n"
     "\n"
     "\n"
     "def _negated_words(q):\n"
     "    \"\"\"Whole words of q that have 'no', 'without' or 'non' among the two words before them in the same clause\n"
     "    (round 21 merge, lead ruling 6; vetter B O3): 'no wound', 'without a wound', 'no open wound' -> 'wound'.\n"
     "    Used for requires_any_word only: a required word named this way vetoes the confirmation.\"\"\"\n"
     "    out = set()\n"
     "    for clause in re.split(r\"[,;.:!?()\\n]\", str(q or \"\").lower()):\n"
     "        ws = _words(clause)\n"
     "        for i, w in enumerate(ws):\n"
     "            if _REQ_NEG_WORDS & set(ws[max(0, i - 2):i]):\n"
     "                out.add(w)\n"
     "    return out\n"
     "\n"
     "\n"
     "def _excluded_by_words(e, q):\n"),
    ("            if _negated(q) or not any(k.lower() in _strip_own_use(e, q) for k in cc.get(\"keywords\", [])):\n"
     "                return False\n"
     "            need = {w.lower() for w in cc.get(\"requires_any_word\") or []}\n"
     "            return not need or bool(need & set(_words(q)))\n",
     "            if _negated(q) or not any(k.lower() in _strip_own_use(e, q) for k in cc.get(\"keywords\", [])):\n"
     "                return False\n"
     "            need = {w.lower() for w in cc.get(\"requires_any_word\") or []}\n"
     "            # round 21 merge (lead ruling 6, vetter B O3): a required word right after no/without/non ('no wound')\n"
     "            # vetoes the confirmation, even if the entry's own use text names it elsewhere in the call\n"
     "            return not need or (bool(need & set(_words(q))) and not (need & _negated_words(q)))\n"),
    # (3) bool guard (drafter e; vetter B R1; lead ruling 4)
    ("    if weight is not None and weight_kg is not None and weight is not weight_kg:\n",
     "    # round 21 (drafter 2026-12-24; vetter A round 19 O2): True/False is not a weight. Python reads True as 1 and\n"
     "    # False as 0, so weight=True was a 1 kg dose (the weight guard only gated it). Refused before anything else.\n"
     "    if isinstance(weight, bool) or isinstance(weight_kg, bool):\n"
     "        return {\"error\": \"WEIGHT IS NOT A NUMBER - NO DOSE GIVEN. The weight was given as true/false (%r), not as \"\n"
     "                         \"the number on the scale. Call again with weight set to the number exactly as weighed \"\n"
     "                         \"and weight_unit. %s\" % (weight if isinstance(weight, bool) else weight_kg, _UNIT_HELP),\n"
     "                \"weight_unit_options\": list(WEIGHT_UNITS)}\n"
     "    # vetter B round 21 (R1; lead ruling 4): the same for age and the strength numbers. age_years=True was read as\n"
     "    # 1 year (a dose for a 1-year-old), False as a newborn; strength_mg=True as a 1 mg tablet (tablet count off).\n"
     "    for _nm, _v in ((\"age_years\", age_years), (\"strength_mg\", strength_mg), (\"strength_per_ml\", strength_per_ml)):\n"
     "        if isinstance(_v, bool):\n"
     "            return {\"error\": \"%s IS NOT A NUMBER - NO DOSE GIVEN. %s was given as true/false (%r), not as a \"\n"
     "                             \"number. Call again with %s set to the number.\" % (_nm.upper(), _nm, _v, _nm)}\n"
     "    if weight is not None and weight_kg is not None and weight is not weight_kg:\n"),
    # (4) lead_if_any_word (lead ruling 5; vetter A R4b, vetter B O4)
    ("        res[\"other_doses_note\"] = (\"Other sources give these doses. They are shown alongside the main \"\n"
     "                                   \"dose; see disagreements for how they differ.\")\n"
     "    return res\n",
     "        res[\"other_doses_note\"] = (\"Other sources give these doses. They are shown alongside the main \"\n"
     "                                   \"dose; see disagreements for how they differ.\")\n"
     "    # round 21 merge (lead ruling 5; vetter A R4): an alternative with lead_if_any_word leads the reply when the\n"
     "    # call names one of its words. The entry's own use text is removed first, so a copied use never triggers it.\n"
     "    # With a negation or doubt word in the call, only a first warning points to it. Nothing is removed.\n"
     "    rest = _strip_own_use(e, q)\n"
     "    for a, b in zip(alts, res[\"other_doses\"]):\n"
     "        hit = sorted({str(w).lower() for w in a.get(\"lead_if_any_word\") or []} & set(_words(rest)))\n"
     "        if not hit or not b.get(\"applies\"):\n"
     "            continue\n"
     "        if _negated(rest):\n"
     "            res[\"warnings\"].insert(0, \"CHECK: the call names %s but also a negation or doubt word. If that \"\n"
     "                                       \"applies to this person, the dose is the other dose '%s' (in other_doses), \"\n"
     "                                       \"not the main dose.\" % (\", \".join(hit), b.get(\"label\")))\n"
     "        else:\n"
     "            res[\"warnings\"].insert(0, \"LEAD DOSE: the call names %s, so the dose for this person is '%s' \"\n"
     "                                       \"(lead_dose, also in other_doses), not the main dose. The main dose and \"\n"
     "                                       \"every other dose are still shown.\" % (\", \".join(hit), b.get(\"label\")))\n"
     "            res = dict([(\"lead_dose\", b), (\"lead_reason\", \"The call names %s.\" % \", \".join(hit))]\n"
     "                       + list(res.items()))\n"
     "        break\n"
     "    return res\n"),
]

SERVER_EDITS = [
    ("import sys\n\nHERE = os.path.dirname(os.path.abspath(__file__))\n",
     "import sys\nfrom typing import Any\n\nHERE = os.path.dirname(os.path.abspath(__file__))\n"),
    ("        for k, v in built[\"properties\"].items():   # same field descriptions as the built-in schema\n"
     "            if k in params[\"properties\"] and v.get(\"description\"):\n"
     "                params[\"properties\"][k][\"description\"] = v[\"description\"]\n",
     "        for k, v in built[\"properties\"].items():   # same field schema (type, enum, description) as built-in\n"
     "            if k in params[\"properties\"]:\n"
     "                params[\"properties\"][k] = json.loads(json.dumps(v))   # vetter B round 21 R2: Any has no type\n"),
    ("    def _drug_dose(medicine: str, age_years: float, weight: float | None = None,\n"
     "                   weight_unit: str | None = None, indication: str | None = None,\n"
     "                   route: str | None = None, strength_mg: float | None = None,\n"
     "                   strength_per_ml: float | None = None, pregnant: bool | None = None,\n"
     "                   weight_confirmed: bool | None = None, weight_kg: float | None = None) -> str:\n",
     "    # vetter B round 21 (R2; lead ruling 4): the number and true/false arguments are passed through RAW (Any), as\n"
     "    # on the built-in path. With float/bool annotations pydantic (lax mode) turned JSON true into 1.0 (a 1 kg weight\n"
     "    # or a 1-year age) and \"yes\"/\"true\"/1 into pregnant=True or weight_confirmed=True before calc_safety could see\n"
     "    # them. calc_safety does all the type checks itself (bool refusal, \"must be numbers\", pregnant must be exactly\n"
     "    # True). The advertised schema is copied from the built-in one by sdk_schema_patch (number/boolean types).\n"
     "    def _drug_dose(medicine: str, age_years: Any, weight: Any = None,\n"
     "                   weight_unit: str | None = None, indication: str | None = None,\n"
     "                   route: str | None = None, strength_mg: Any = None,\n"
     "                   strength_per_ml: Any = None, pregnant: Any = None,\n"
     "                   weight_confirmed: Any = None, weight_kg: Any = None) -> str:\n"),
]


# ------------------------------------------------------------------ post-merge check 21 fixes (POSTCHECK_21.md, 2026-12-24)
# Found by the independent post-merge check, applied as two more anchored edits on the round 21 build (so the staged
# module stays the build of the base and live stays equal to it). Tests: test_postcheck21.py.
CALC_EDITS += [
    # (P1) "no rifampin" / "no enzyme inducers" led with the 3 mg double dose: _negated() only counts "no" as an answer
    # ("no" at a clause start or alone), so a lead word right after no/without/non now gives the CHECK warning too.
    ("        if _negated(rest):\n"
     "            res[\"warnings\"].insert(0, \"CHECK: the call names %s but also a negation or doubt word. If that \"\n",
     "        # post-check 21 (P1): a lead word right after no/without/non ('no rifampin', 'no enzyme inducers') is a\n"
     "        # negation too; before, it gave LEAD DOSE (3 mg) for a woman who is not on an enzyme inducer.\n"
     "        if _negated(rest) or (set(hit) & _negated_words(rest)):\n"
     "            res[\"warnings\"].insert(0, \"CHECK: the call names %s but also a negation or doubt word. If that \"\n"),
    # (P2) strength_mg / strength_per_ml: a negative strength gave negative tablet or ml counts ("-54 tablets"), a
    # text strength ("250") or NaN/inf crashed the tool, and 0 was silently ignored. Now: a number or numeric text
    # above 0 is used (as a number); anything else is refused before any dose is worked out.
    ("    if weight is not None and weight_kg is not None and weight is not weight_kg:\n"
     "        same = False\n",
     "    # post-check 21 (P2): a strength must be a finite number above 0. Before, strength_mg=-5 gave '-54 tablets',\n"
     "    # strength_mg='250' or NaN crashed the tool, and 0 was ignored without a word. Numeric text is read as a\n"
     "    # number, as age and weight are.\n"
     "    _strength = {}\n"
     "    for _nm, _v in ((\"strength_mg\", strength_mg), (\"strength_per_ml\", strength_per_ml)):\n"
     "        if _v is None:\n"
     "            continue\n"
     "        try:\n"
     "            _f = float(_v)\n"
     "        except (TypeError, ValueError):\n"
     "            _f = None\n"
     "        if _f is None or not math.isfinite(_f) or _f <= 0:\n"
     "            return {\"error\": \"%s IS NOT A USABLE NUMBER - NO DOSE GIVEN. %s was given as %r; it must be the \"\n"
     "                             \"strength printed on the pack, a number above 0. Call again with %s set to that \"\n"
     "                             \"number, or leave it out to get the dose in mg only.\" % (_nm.upper(), _nm, _v, _nm)}\n"
     "        _strength[_nm] = _f\n"
     "    strength_mg, strength_per_ml = _strength.get(\"strength_mg\"), _strength.get(\"strength_per_ml\")\n"
     "    if weight is not None and weight_kg is not None and weight is not weight_kg:\n"
     "        same = False\n"),
]

# ------------------------------------------------------------------ review of post-check 21 (REVIEW_POSTCHECK_21.md, 2026-12-24)
# (R1) P1's 2-word window missed "no medicines such as rifampin", "no drugs such as rifampin", "no medication or
# rifampin": these route (the main use text carries "medicines or medication such as") and still gave LEAD DOSE.
# The lead check now counts no/without/non anywhere earlier in the same clause. Tests: test_review_postcheck21.py.
CALC_EDITS += [
    ("def _excluded_by_words(e, q):\n",
     "def _clause_negated_words(q):\n"
     "    \"\"\"Whole words of q that come anywhere after 'no', 'without' or 'non' in the same clause (review of\n"
     "    post-check 21, 2026-12-24). Used for lead_if_any_word only: 'no medicines such as rifampin' and 'no drugs\n"
     "    such as rifampin' put the lead word 3+ words after 'no', past _negated_words' 2-word window, and gave\n"
     "    LEAD DOSE. A comma, semicolon etc. ends the clause, so 'no vomiting, on carbamazepine' still leads.\"\"\"\n"
     "    out = set()\n"
     "    for clause in re.split(r\"[,;.:!?()\\n]\", str(q or \"\").lower()):\n"
     "        ws = _words(clause)\n"
     "        for i, w in enumerate(ws):\n"
     "            if _REQ_NEG_WORDS & set(ws[:i]):\n"
     "                out.add(w)\n"
     "    return out\n"
     "\n"
     "\n"
     "def _excluded_by_words(e, q):\n"),
    ("        if _negated(rest) or (set(hit) & _negated_words(rest)):\n",
     "        # review of post-check 21: the whole clause before the lead word counts ('no drugs such as rifampin').\n"
     "        if _negated(rest) or (set(hit) & _clause_negated_words(rest)):\n"),
]

def _apply_edits(src, edits, what):
    for old, new in edits:
        assert src.count(old) == 1, "%s anchor not found once (rebase round 21): %r" % (what, old[:80])
        src = src.replace(old, new)
    return src


def build_calc(src):
    return _apply_edits(src, CALC_EDITS, "calc_safety.py")


def build_server(src):
    return _apply_edits(src, SERVER_EDITS, "server.py")


def _diff(src, new, name):
    return "".join(difflib.unified_diff(src.splitlines(True), new.splitlines(True),
                                        "a/tools/homestead_tools/" + name, "b/tools/homestead_tools/" + name))


def calc_diff(src, new):
    return _diff(src, new, "calc_safety.py")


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
    top = patch.get("top") or {}
    for k, v in (top.get("field_notes_add") or {}).items():
        if k in tmp["field_notes"]:
            errs.append("top: field_notes already documents %s (add only)" % k)
        tmp["field_notes"][k] = v
    if top.get("merge_log_append"):
        tmp["merge_log"].extend(copy.deepcopy(top["merge_log_append"]))
    return (None if errs else tmp), errs


_NUM = re.compile(r"(?<![a-z_])\d+(?:\.\d+)?")


def _nums(x):
    return set(_NUM.findall(json.dumps(x, ensure_ascii=False).lower()))


_LABEL_RE = re.compile(r"\b(?:ruling|rulings|round|rounds|section)\s+\d+[a-z]?\b")


def _note_nums(x):
    """Numbers in an appended note, leaving out labels ('lead ruling 3', 'round 20b', 'section 3')."""
    return set(_NUM.findall(_LABEL_RE.sub(" ", json.dumps(x, ensure_ascii=False).lower())))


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
    for k in sorted((set(a) | set(b)) - {"entries"}):
        ov, nv = a.get(k, ABSENT), b.get(k, ABSENT)
        if ov == nv:
            continue
        if isinstance(ov, list) and isinstance(nv, list) and nv[:len(ov)] == ov:
            out.append((None, k, "top appended +%d" % (len(nv) - len(ov))))
        elif isinstance(ov, dict) and isinstance(nv, dict) and all(nv.get(x) == y for x, y in ov.items()):
            out.append((None, k, "top keys added: %s" % ", ".join(sorted(set(nv) - set(ov)))))
        else:
            out.append((None, k, "top value changed"))
    return out


LABEL_NUMS = {"21", "2026", "12", "24"}   # round and date labels


def check(base_t, patch, base_path=LIVE_PATH):
    errs = []
    if sha(base_path) != patch["base_sha256"]:
        errs.append("base table sha256 %s is not the expected %s (rebase round 21)" % (sha(base_path)[:16],
                                                                                       patch["base_sha256"][:16]))
    BE = {e["id"]: e for e in base_t["entries"]}
    sids = set()
    set_nums = {}
    for s in patch["sets"]:
        if s["sid"] in sids:
            errs.append("duplicate set id %s" % s["sid"])
        sids.add(s["sid"])
        if s["sid"] in {d["sid"] for d in patch.get("dropped", [])}:
            errs.append("%s: a dropped set is in the sets" % s["sid"])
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
        if s["path"][-1] == "max_age_exclusive" and s["after"] is not True:
            errs.append("%s: max_age_exclusive may only be true" % s["sid"])
        set_nums.setdefault(s["id"], set()).update(_nums(s["before"]) | _nums(s["after"]))
    for code in patch.get("code", []):
        for q in code["quotes"]:
            fp = os.path.join(HERE, q["file"])
            if not os.path.exists(fp) or q["quote"] not in open(fp, encoding="utf-8").read():
                errs.append("code %s: quote not found word for word in %s" % (code["file"], q["file"]))
    for a in patch["appends"]:
        new = _note_nums(a["append"]) - _nums(BE.get(a["id"])) - LABEL_NUMS - set_nums.get(a["id"], set())
        if new:
            errs.append("append %s: numbers not on the entry: %s" % (a["id"], sorted(new)))
    top = patch.get("top") or {}
    tn = _note_nums(top) - LABEL_NUMS - {"1", "4"}   # merge log: 'under 1 y', '4 significant figures' (display rule)
    tn -= {n for v in set_nums.values() for n in v} | {n for i in set_nums for n in _nums(BE.get(i))}
    if tn:
        errs.append("top: numbers not in the sets or labels: %s" % sorted(tn))
    tmp, aerrs = apply_patch(base_t, patch)
    errs += aerrs
    if tmp is not None:
        allowed = {(s["id"], s["path"][0]) for s in patch["sets"]}
        for i, k, kind in changes(base_t, tmp):
            if i is None:
                ok = ((k == "field_notes" and kind.startswith("top keys added")) or
                      (k == "merge_log" and kind == "top appended +%d" % len(top.get("merge_log_append") or [])))
                if not ok:
                    errs.append("unlisted top-level change %s: %s" % (k, kind))
            elif kind.startswith("appended"):
                if not any(a["id"] == i and k in a["append"] for a in patch["appends"]):
                    errs.append("unlisted append %s.%s" % (i, k))
            elif (i, k) not in allowed:
                errs.append("unlisted change %s.%s: %s" % (i, k, kind))
        TT = {e["id"]: e for e in tmp["entries"]}
        for i in TT:
            if TT[i]["status"] != BE[i]["status"]:
                errs.append("%s: status changed" % i)
        if len(tmp["entries"]) != len(base_t["entries"]):
            errs.append("entry count changed")
        # max_age_exclusive only true and only with max_age_years
        for e in tmp["entries"]:
            for sp in [e] + list(e.get("alternative_doses") or []):
                if "max_age_exclusive" in sp and (sp["max_age_exclusive"] is not True or sp.get("max_age_years") is None):
                    errs.append("%s: max_age_exclusive must be true and need max_age_years" % e["id"])
        # the patched table must pass the calculator's own table check, if it has one
        sys.path.insert(0, TOOLS)
        from homestead_tools import calc_safety as cs
        if hasattr(cs, "check_table"):
            errs += ["check_table: %s" % m for m in cs.check_table(tmp)]
    return errs, tmp


def _expected_files():
    csrc = open(CALC_PATH, encoding="utf-8").read()
    ssrc = open(SERVER_PATH, encoding="utf-8").read()
    cnew, snew = build_calc(csrc), build_server(ssrc)
    return [(PATCH_PATH, json.dumps(PATCH, indent=2, ensure_ascii=False) + "\n"), (CALC_OUT, cnew),
            (CALC_DIFF, _diff(csrc, cnew, "calc_safety.py")), (SERVER_OUT, snew),
            (SERVER_DIFF, _diff(ssrc, snew, "server.py"))]


def stored_equal_build():
    errs = []
    if sha(CALC_PATH) != PATCH["base_calc_sha256"]:
        errs.append("base calc_safety.py sha256 %s is not the expected %s" % (sha(CALC_PATH)[:16], PATCH["base_calc_sha256"][:16]))
    if sha(SERVER_PATH) != PATCH["base_server_sha256"]:
        errs.append("base server.py sha256 %s is not the expected %s" % (sha(SERVER_PATH)[:16], PATCH["base_server_sha256"][:16]))
    for path, want in _expected_files():
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != want:
            errs.append("%s differs from the build" % os.path.basename(path))
    return errs


def main():
    validate_only = "--validate-only" in sys.argv
    if not validate_only:
        for path, want in _expected_files():
            open(path, "w", encoding="utf-8").write(want)
    h0 = sha(LIVE_REAL)
    stored = json.load(open(PATCH_PATH, encoding="utf-8"))
    errs, tmp = check(BASE, stored)
    errs += stored_equal_build()
    assert sha(LIVE_REAL) == h0, "live table changed during the build"
    print("round 21: %d sets (%d dropped), %d appends; base %s; check: %s" % (
        len(stored["sets"]), len(stored.get("dropped", [])),
        sum(len(v) for a in stored["appends"] for v in a["append"].values()),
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
