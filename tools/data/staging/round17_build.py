"""Round 17 medicine DRAFTER build script (2026-12-24). STAGING ONLY - NOT merged, NOT vetted.

Items (brief from the lead, prompted by MED_VET_17_TBindep.md):
 1. APPEND-ONLY patches on the 4 live 3HR entries (hr_fdc_tb_prevention_3hr_*): MSF Tuberculosis guideline
    16.3.2 '3HR regimen' Table 16.2 (medicalguidelines.msf.org/en/node/1183) as a new-publisher source where its
    HR 75/150 tablet counts match (25 to 29.9: 2; 30 to 34.9: 3; >= 35: 4). On the 65 kg+ entry, MSF's '>= 35' row
    (no upper weight printed) is added as a PRINTED tablet count (4 tablets) beside the live CDC/Canada mg main dose
    and the WHO-PQ 5-tablet alternative; all shown, the difference noted.
 2. APPEND-ONLY patch on isoniazid_tb_child_under30kg: WHO 2009 interim child dosing (stoptb.org copy, credited to
    WHO under the 2026-12-24 document-library owner rule) 'isoniazid: 10 mg/kg/d (10 to 15 mg/kg/d)' as a labelled
    alternative (text only, see note). Stays Provisional.
 3. NEW entries (complete): child 3HR TB prevention under 25 kg from MSF Table 16.2, HR 50/75 dispersible:
    < 4 kg (2 ml/kg of the 10 ml solution; printed), 4 to 7.9, 8 to 11.9, 12 to 15.9, 16 to 24.9 kg. Single source
    -> Provisional. Same gates as the adult 3HR entries. Renal schedules NOT included (brief).

Every figure was read through the fetch tool asking for exact cell strings / short exact quotes (MED_DRAFT_17.md).

  python3 round17_build.py                  # write round17_draft.json + round17_final_patch.json, validate, smoke
  python3 round17_build.py --validate-only  # validate the stored round17_draft.json (must equal the build) only
  python3 round17_build.py --calc-run       # apply to a temp copy and write round17_calc_run.txt

ROUND17_BASE=<path> picks the table the draft applies to (default: live tools/data/drug_doses.json; after a merge,
point it at the pre-merge backup). NEVER writes the live table; asserts its hash is unchanged.
Guards copied from round 14 (B1-B8): patch items hold only 'id' and 'append'; 0 live fields may change.
"""
import json, os, sys, copy, tempfile, subprocess, hashlib

D = "2026-12-24"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
LIVE_REAL = os.path.join(HERE, "..", "drug_doses.json")
LIVE_PATH = os.environ.get("ROUND17_BASE") or LIVE_REAL
OUT_PATH = os.path.join(HERE, "round17_draft.json")
FINAL_PATH = os.path.join(HERE, "round17_final_patch.json")
CALC_PATH = os.path.join(HERE, "round17_calc_run.txt")
W17 = " (drafter round 17, 2026-12-24)"
FT = (" [fetch-tool output: the drafter asked for exact cell strings / exact short quotes; the fetch tool returns a "
      "model answer, not raw page text - vetters re-open]")

# ------------------------------------------------------------------ sources read this round
UMSF = "https://medicalguidelines.msf.org/en/node/1183"
USTB = ("https://www.stoptb.org/sites/default/files/2024-10/"
        "Interim%20Paediatric%20FDCs%20dosing%20instructions_Sept%202009.pdf")

MSF_ROWS = ("Table 16.2 column headers: 'Weight (kg)' | 'HR 50/75 mg disp. tablet' | 'HR 75/150 mg tablet'. Rows: "
            "'< 4' | '2 ml per kg' | '−'; '4 to 7.9' | '1 tab' | '−'; '8 to 11.9' | '2 tab' | '−'; '12 to 15.9' | "
            "'3 tab' | '−'; '16 to 24.9' | '4 tab' | '−'; '25 to 29.9' | '−' | '2 tab'; '30 to 34.9' | '−' | '3 tab'; "
            "'≥ 35' | '−' | '4 tab'")
MSF_FOOT = ("Footnote (a): 'Isoniazid/rifampicin (HR) dispersible tablets should be dispersed in 10 ml of water' 'to obtain "
            "a solution containing 5 mg of isoniazid and 7.5 mg of rifampicin per ml.' 'In neonates and infants weighing "
            "< 4 kg, administer 10 mg/kg of isoniazid and 15 mg/kg of rifampicin (i.e. 2 ml/kg).' 'For example, for a "
            "neonate weighing 2.5 kg, administer 5 ml of this solution.' The number of tablets dispersed in the 10 ml is "
            "NOT printed (asked directly). No upper weight is printed for the '≥ 35' row (asked directly).")
MSF_TEXT = ("'This regimen is the combination of isoniazid and rifampicin once daily for 3 months.' 'It can be used "
            "regardless of HIV status in children, adolescents and adults, including pregnant or breastfeeding women.' "
            "'People who are at risk of peripheral neuropathy should receive pyridoxine (vitamin B6)' (for the whole "
            "treatment; doses in Appendix 17 - not read). This page does not print a rule on excluding active TB "
            "before LTBI treatment (asked directly).")
S_MSF = {"source": ("MSF (Médecins Sans Frontières) Tuberculosis guideline, 'Chapter 16: Treatment of latent tuberculosis "
                    "infection', '16.3 Latent tuberculosis infection treatment regimens', '16.3.2 WHO-approved treatment "
                    "regimens', '3HR regimen', Table 16.2 and footnote (a). Read by drafter round 17 in 4 fetches with "
                    "different prompts; the table rows were asked for in 3 of them and were identical each time. No "
                    "'last updated' date shown on the page (footer copyright 2026). Publisher MSF: the same publisher as "
                    "the live MSF/PIH guide (guideline-1063), a NEW publisher for the 3HR entries (WHO-PQ, WHO, CDC, "
                    "Canada, NICE)"),
         "url": UMSF,
         "quote": "%s. %s %s%s" % (MSF_ROWS, MSF_FOOT, MSF_TEXT, FT),
         "tier": 1, "date": D}
S_STB = {"source": ("World Health Organization, interim 'Dosing instructions for the use of currently available fixed-dose "
                    "combination TB medicines for children' (September 2009), Document 1, 'Introduction'. Copy hosted on "
                    "stoptb.org (Stop TB Partnership), credited to WHO under the owner's document-library rule "
                    "(2026-12-24). Read by drafter round 17 in 3 fetches"),
         "url": USTB,
         "quote": ("'the WHO recommendations for these medicines have been revised to be as follows' ... 'isoniazid: 10 "
                   "mg/kg/d (10 to 15 mg/kg/d)' (a targeted re-read gave '(10 to 15 mg/kg/d)'; one earlier read gave "
                   "'(10 to 15 mg/kg/day)' - same numbers); 'rifampicin: 15 mg/kg/d (10 to 20 mg/kg/day)'; "
                   "'pyrazinamide: 35 mg/kg/d (30 to 40 mg/kg/day)'. Maximum daily isoniazid dose in mg: none printed "
                   "(asked directly). Children over 30 kg 'should be treated according to the current adult treatment "
                   "guidelines.' Use: treatment - 'ALL children being treated for TB should be weighed at least once "
                   "every month.'" + FT),
         "tier": 1, "date": D}


def ALT(label, when, url, quote, **kw):
    a = dict(label=label, when=when, dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None,
             max_daily_mg_per_kg=None, duration=None, fixed_dose=None, source_url=url, quote=quote, min_age_years=None,
             max_age_years=None, min_weight_kg=None, max_weight_kg=None, covers_outside_main=False)
    a.update(kw)
    return a


def live():
    return json.load(open(LIVE_PATH, encoding="utf-8"))


LIVE = live()
E = {e["id"]: e for e in LIVE["entries"]}

ADULT = [  # (id, lo, hi, live WHO-PQ count, MSF row, MSF count)
    ("hr_fdc_tb_prevention_3hr_25to29kg", 25, 30, 2, "'25 to 29.9' | '−' | '2 tab'", 2),
    ("hr_fdc_tb_prevention_3hr_30to34kg", 30, 35, 3, "'30 to 34.9' | '−' | '3 tab'", 3),
    ("hr_fdc_tb_prevention_3hr_35to64kg", 35, 65, 4, "'≥ 35' | '−' | '4 tab'", 4),
    ("hr_fdc_tb_prevention_3hr_65kg", 65, None, None, "'≥ 35' | '−' | '4 tab'", 4),
]
# Live facts the patch text relies on (asserted, so a changed live table stops the build)
for eid, lo, hi, n, _, _ in ADULT:
    e = E[eid]
    assert e["status"] == "Provisional" and e["min_weight_kg"] == lo and e["max_weight_kg"] == hi, eid
    assert e["seek_help"][0].startswith("UNDER 25 kg: 'An alternative formulation"), eid
    if n is not None:
        assert e["fixed_dose"].startswith("%d to under %d kg: %d tablets of isoniazid 75 mg/rifampicin 150 mg" % (lo, hi, n)), eid
assert E["hr_fdc_tb_prevention_3hr_65kg"]["fixed_dose"].startswith("65 kg and over: STRICTER figure (CDC/NTCA 2020")
assert "No HR 75/150 tablet count is printed for this figure" in E["hr_fdc_tb_prevention_3hr_65kg"]["fixed_dose"]
assert E["hr_fdc_tb_prevention_3hr_65kg"]["alternative_doses"][0]["label"].startswith("WHO-PQ TB068/TB085 4.2: 5 HR 75/150")
ISO = E["isoniazid_tb_child_under30kg"]
assert ISO["status"] == "Provisional" and ISO["dose_mg_per_kg"] == [7, 15] and ISO["max_daily_mg"] == 300
assert ISO["max_weight_kg"] == 30

CHILD_IDS = ["hr_fdc_tb_prevention_3hr_child_under4kg", "hr_fdc_tb_prevention_3hr_child_4to7_9kg",
             "hr_fdc_tb_prevention_3hr_child_8to11_9kg", "hr_fdc_tb_prevention_3hr_child_12to15_9kg",
             "hr_fdc_tb_prevention_3hr_child_16to24_9kg"]
SUPERSEDE_U25 = (
    "UNDER 25 kg (supersedes the line above that says 'No 3HR child-tablet dose was read (GAP) - this table has no "
    "TB-prevention dose under 25 kg'; old text kept as is): MSF Tuberculosis guideline Table 16.2 prints 3HR doses "
    "under 25 kg with the HR 50/75 dispersible tablet - see entries %s (Provisional, one publisher)." % ", ".join(CHILD_IDS)
    + W17)

# ------------------------------------------------------------------ item 1: live 3HR entries (append only)
PATCHES = []
for eid, lo, hi, n, row, m in ADULT:
    ap = {"sources": [copy.deepcopy(S_MSF)], "seek_help": [SUPERSEDE_U25], "disagreements": [], "warnings": [],
          "field_notes": [], "alternative_doses": []}
    if n is not None:
        edge = (" Band edges: MSF prints '%s' (one decimal), WHO-PQ '%d to less than %d kg'; the live band (%d to under "
                "%d kg) holds both." % (row.split(" | ")[0].strip("'"), lo, hi, lo, hi)) if hi != 65 else (
                " Band edges: MSF prints '≥ 35' with no upper weight; this entry's band (35 to under 65 kg) lies inside it.")
        ap["field_notes"].append(
            "Drafter round 17 2026-12-24: MSF Tuberculosis guideline Table 16.2 row %s for HR 75/150 AGREES with the "
            "live WHO-PQ count (%d tablets once daily for 3 months; MSF 'once daily for 3 months'). MSF is a new "
            "publisher for this entry, so the tablet count now has two agreeing Tier 1 publishers (WHO-PQ, MSF), both "
            "opened. Candidate for Verified - status NOT changed here (append-only round); lead/vetters decide whether "
            "any other critical fact still rests on one publisher.%s" % (row, n, edge))
    else:
        ap["alternative_doses"].append(ALT(
            "MSF Tuberculosis guideline Table 16.2 ('≥ 35' kg row, no upper weight printed): 4 HR 75/150 tablets",
            ("3HR TB prevention, MSF Table 16.2 row '≥ 35' kg (children, adolescents and adults); printed tablet count "
             "for the band that contains 65 kg and over"),
            UMSF,
            "MSF Table 16.2: 'Weight (kg)' | 'HR 50/75 mg disp. tablet' | 'HR 75/150 mg tablet'; '≥ 35' | '−' | '4 tab'. "
            "'This regimen is the combination of isoniazid and rifampicin once daily for 3 months.' No upper weight "
            "printed for this row." + FT,
            fixed_dose=("35 kg and over (MSF band, no upper weight printed): 4 tablets of isoniazid 75 mg/rifampicin 150 "
                        "mg once daily for 3 months (MSF Table 16.2, printed count). Drafter arithmetic, not printed by "
                        "MSF: 4 x 75 mg/150 mg = isoniazid 300 mg/rifampicin 600 mg a day, the same daily quantity as "
                        "the CDC/Canada main figure above."),
            frequency="once daily", duration="3 months: 'once daily for 3 months' (MSF 16.3.2).",
            min_weight_kg=35, max_weight_kg=None, covers_outside_main=False))
        ap["disagreements"].append(
            "65 kg and over, three printed figures for the same use (include-all, drafter round 17): (1) main - CDC 2020 "
            "and Canada 2022 adult mg/kg with maxima 'Isoniazid: 5 mg/kg; 300 mg maximum', 'Rifampin: 10 mg/kg; 600 mg "
            "maximum' (no tablet count); (2) MSF Table 16.2 '≥ 35' row (no upper weight): 4 HR 75/150 tablets - a "
            "printed tablet count; by drafter arithmetic the same daily quantity as (1); (3) WHO-PQ TB068/TB085 '65 kg "
            "and over' 5 tablets (375 mg/750 mg), above both maxima. (1) and (2) agree; (3) is higher. All kept; (1)/(2) "
            "remain the stricter figure.")
        ap["warnings"].append(
            "Tablet count for the main figure (supersedes the sentence 'No HR 75/150 tablet count is printed for this "
            "figure and none is written here' in the main dose; old text kept as is): MSF Tuberculosis guideline Table "
            "16.2 prints 4 HR 75/150 tablets once daily for its '≥ 35' kg band, which has no upper weight - see "
            "alternative doses. This is a printed count, not arithmetic; it answers the round-16 owner-policy question "
            "on a tablet equivalent from a source (lead to close)." + W17)
        ap["field_notes"].append(
            "Drafter round 17 2026-12-24: MSF Table 16.2 read in 3 fetches; the '≥ 35' | '−' | '4 tab' row and 'no upper "
            "weight printed' (asked directly) were the same each time. Main dose text not edited (append-only); the "
            "lead may add the MSF count to the main text at merge.")
    ap["disagreements"].append(
        "Pregnancy (same use): MSF Tuberculosis guideline 16.3.2 - 3HR 'can be used regardless of HIV status in children, "
        "adolescents and adults, including pregnant or breastfeeding women' - agrees with WHO-PQ/WHO and differs from "
        "Canada 2022 (isoniazid-based regimens avoided until 3 months postpartum). All kept (drafter round 17).")
    ap["field_notes"].append(
        "Drafter round 17: adult use is now PRINTED by MSF ('in children, adolescents and adults'; Table 16.2 bands "
        "from 25 kg up use HR 75/150), so the adult-use inference in warnings has a direct source. Inference text kept.")
    PATCHES.append({"id": eid, "append": {k: v for k, v in ap.items() if v}})

# ------------------------------------------------------------------ item 2: isoniazid child (append only)
ISO_ALT = ALT(
    "WHO 2009 interim child dosing (stoptb.org copy): isoniazid 10 mg/kg/d (10 to 15 mg/kg/d), no maximum printed",
    ("child first-line TB treatment, WHO interim dosing instructions September 2009 (older guidance, kept for "
     "completeness); children over 30 kg 'should be treated according to the current adult treatment guidelines'"),
    USTB,
    "WHO 2009 Document 1 Introduction: 'the WHO recommendations for these medicines have been revised to be as "
    "follows' ... 'isoniazid: 10 mg/kg/d (10 to 15 mg/kg/d)'. No maximum daily mg printed." + FT,
    fixed_dose=("Child under 30 kg (WHO 2009 interim): isoniazid 10 mg/kg a day (range 10 to 15 mg/kg a day). WHO 2009 "
                "prints no maximum daily dose in mg; the only printed maximum in this entry is the MSF/PIH 300 mg daily "
                "(main dose). Text only: not computed by the calculator (drafter choice, see field notes)."),
    frequency="daily ('mg/kg/d')", max_weight_kg=30, covers_outside_main=False)
PATCHES.append({"id": "isoniazid_tb_child_under30kg", "append": {
    "sources": [copy.deepcopy(S_STB)],
    "alternative_doses": [ISO_ALT],
    "disagreements": [
        "Child isoniazid range (same use: child first-line TB treatment, same quantity: mg/kg/day): MSF/PIH '10 mg/kg (7 "
        "to 15 mg/kg) once daily', maximum 300 mg daily (main); WHO 2009 interim 'isoniazid: 10 mg/kg/d (10 to 15 "
        "mg/kg/d)', no maximum printed. Target dose 10 mg/kg agrees; the lower bound differs (MSF 7, WHO 2009 10). WHO "
        "2009 is the older guidance. Both kept (drafter round 17)."],
    "warnings": [
        "WHO 2009 (alternative) prints no maximum daily dose. MSF/PIH: maximum 300 mg daily (main dose) - the only "
        "printed maximum in this entry." + W17],
    "field_notes": [
        "Drafter round 17 2026-12-24: WHO 2009 interim child dosing read in 3 fetches on stoptb.org (WHO document; "
        "document-library owner rule 2026-12-24). WHO is a publisher independent of MSF; the range disagrees on its lower "
        "bound, and the 300 mg maximum is still single-publisher (MSF) -> status stays Provisional.",
        "Drafter round 17 choice: the WHO 2009 alternative is text only (dose_mg_per_kg null). Reason: WHO 2009 prints "
        "no maximum, so a computed alternative would show mg amounts above the MSF 300 mg maximum for heavier children "
        "with nothing beside it to cap them. Lead may switch it to dose_mg_per_kg [10, 15] if the owner wants it "
        "computed. Not a number choice - a design of experiment would not help."]}})

# ------------------------------------------------------------------ item 3: NEW child 3HR entries
TPL = E["hr_fdc_tb_prevention_3hr_25to29kg"]
BASE_USE = TPL["indication"].split(": ")[0]
assert BASE_USE.startswith("TB prevention (tuberculosis preventive therapy 3HR"), BASE_USE
CONF = copy.deepcopy(TPL["confirm_condition"])
OLD_TAIL = ("use the TB treatment entries (4 medicines first, e.g. hrze_fdc_tb_intensive_* and hr_fdc_tb_continuation_*) "
            "and get help.")
assert CONF["question"].endswith(OLD_TAIL)
CONF["question"] = CONF["question"][:-len(OLD_TAIL)] + (
    "use the child TB treatment entries (hrz_fdc_tb_child_*) and get help. MSF Tuberculosis guideline 16.3 prints no "
    "active-TB exclusion rule; the rule above is from WHO, CDC, Canada and NICE.")
for k in ("keywords", "requires_any_word", "excluded_if_any_word"):
    assert CONF[k] == TPL["confirm_condition"][k]

KEEP_W = [w for w in TPL["warnings"] if not w.startswith("inference (adult use")]
assert len(KEEP_W) == len(TPL["warnings"]) - 1
COPY_NOTE = (" [copied from live hr_fdc_tb_prevention_3hr_25to29kg (same medicines, same use); the WHO-PQ quotes are "
             "from the HR 75/150 tablet sheets for 25 kg and over - drafter round 17]")
CHILD_W = [w + COPY_NOTE for w in KEEP_W] + [
    "MSF Tuberculosis guideline 16.3.2: 3HR 'can be used regardless of HIV status in children, adolescents and adults, "
    "including pregnant or breastfeeding women'; 'People who are at risk of peripheral neuropathy should receive "
    "pyridoxine (vitamin B6)' for the whole treatment (MSF Appendix 17 doses not read; live entry "
    "pyridoxine_isoniazid_prevention)." + W17,
    "Under 25 kg use the HR 50/75 DISPERSIBLE tablet (MSF Table 16.2 'HR 50/75 mg disp. tablet'); from 25 kg the HR "
    "75/150 tablet (entries hr_fdc_tb_prevention_3hr_25to29kg and up)." + W17,
]
CHILD_CI = [c + COPY_NOTE for c in TPL["contraindications"]]
CHILD_H = [h + COPY_NOTE for h in TPL["seek_help"][1:]]
CHILD_SRC = [copy.deepcopy(S_MSF)] + [dict(copy.deepcopy(s), source=s["source"] + " [copied with the warnings from live "
                                           "hr_fdc_tb_prevention_3hr_25to29kg; supports the copied warnings only, NOT the "
                                           "child tablet count]") for s in TPL["sources"]]
assert TPL["alternative_doses"][0]["label"].startswith("CDC/NTCA 2020")
CDC_ALT = copy.deepcopy(TPL["alternative_doses"][0])  # CDC child mg/kg row (text only)
NAMES = list(TPL["alternative_names"])

BASE = dict(alternative_names=[], dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None,
            max_daily_mg_per_kg=None, min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None,
            newborn_ok=False, adult_dose_mg=None, adult_dose=None, fixed_dose=None, duration=None, strengths=[],
            contraindications=[], warnings=[], seek_help=[], sources=[], disagreements=[], status="Provisional",
            alternative_doses=[], field_notes=[])

TREAT_SAME = {  # live child TB TREATMENT entries with the same printed HR 50/75 count (different use)
    "hr_fdc_tb_prevention_3hr_child_4to7_9kg": "hrz_fdc_tb_child_4to7_9kg",
    "hr_fdc_tb_prevention_3hr_child_8to11_9kg": "hrz_fdc_tb_child_8to11_9kg",
    "hr_fdc_tb_prevention_3hr_child_12to15_9kg": "hrz_fdc_tb_child_12to15_9kg",
    "hr_fdc_tb_prevention_3hr_child_16to24_9kg": "hrz_fdc_tb_child_16to24_9kg",
}
for v in TREAT_SAME.values():
    assert v in E, v

NEW = []


def child(eid, lo, hi, row, n):
    assert eid not in E, eid
    bt = ("%s to under %s kg" % (lo, hi)) if lo is not None else "under %s kg" % hi
    e = copy.deepcopy(BASE)
    if n is not None:
        fd = ("Child %s: %d dispersible tablet%s of isoniazid 50 mg/rifampicin 75 mg (HR 50/75) once daily for 3 months "
              "(MSF Tuberculosis guideline Table 16.2 row %s)." % (bt, n, "" if n == 1 else "s", row))
    else:
        fd = ("Neonates and infants under 4 kg: isoniazid 10 mg/kg + rifampicin 15 mg/kg once daily for 3 months, i.e. 2 "
              "ml per kg of a solution made by dispersing HR 50/75 dispersible tablets in 10 ml of water (5 mg isoniazid "
              "and 7.5 mg rifampicin per ml). MSF's printed example: a 2.5 kg neonate takes 5 ml (MSF Table 16.2 row %s "
              "and footnote (a)). HOW MANY TABLETS go into the 10 ml is NOT printed (GAP) - do not guess; get help."
              % row)
    e.update(id=eid, name="HR fixed-dose combination", route="oral", indication="%s: child %s" % (BASE_USE, bt),
             alternative_names=list(NAMES), fixed_dose=fd, frequency="once daily", doses_per_day=[1, 1],
             min_weight_kg=lo, max_weight_kg=hi, newborn_ok=(n is None),
             duration="3 months: 'This regimen is the combination of isoniazid and rifampicin once daily for 3 months.' "
                      "(MSF Tuberculosis guideline 16.3.2)",
             strengths=["isoniazid 50 mg/rifampicin 75 mg dispersible tablet (MSF Table 16.2 column 'HR 50/75 mg disp. "
                        "tablet')"],
             contraindications=list(CHILD_CI), warnings=list(CHILD_W), seek_help=list(CHILD_H),
             confirm_condition=copy.deepcopy(CONF), avoid_in_pregnancy=True,
             sources=copy.deepcopy(CHILD_SRC), alternative_doses=[copy.deepcopy(CDC_ALT)], status="Provisional")
    e["disagreements"] = [
        "Dose form (same use, 3HR, children): MSF Table 16.2 gives HR 50/75 dispersible tablet counts by weight (and 2 "
        "ml/kg under 4 kg); CDC 2020 gives children isoniazid 10–20 mg/kg (AAP 10–15 mg/kg daily) and rifampin 15–20 mg/kg "
        "with maxima (300 mg, 600 mg), ages not defined, no tablet counts (alternative). WHO-PQ HR 75/150 sheets: under "
        "25 kg 'An alternative formulation should be used'. All kept, neither ranked (drafter round 17).",
    ]
    if n is None:
        e["disagreements"].append(
            "Under 4 kg (same use, mg/kg): MSF 'administer 10 mg/kg of isoniazid and 15 mg/kg of rifampicin'; CDC 2020 "
            "children 'Isoniazid*: 10–20 mg/kg' and 'Rifampin¶: 15–20 mg/kg' (ages not defined). MSF's figures sit at "
            "the lower end of the CDC ranges (comparison of printed numbers only). Both kept.")
    e["field_notes"] = [
        "Drafter round 17 2026-12-24: MSF Tuberculosis guideline Table 16.2 read in 4 fetches; row %s identical in the 3 "
        "reads that asked for the table. Single publisher -> Provisional. Band edges as printed with one decimal "
        "(calculator: min inclusive, max exclusive), as on the live hrz_fdc_tb_child_* entries; no drafter number choice, "
        "a design of experiment would not help." % row,
        "No age limits printed (weight only); min/max age null as on the live child TB entries. Same confirm gate as the "
        "adult 3HR entries (keywords, requires_any_word, excluded_if_any_word, negation guard); only the question's last "
        "sentence names the child treatment entries. avoid_in_pregnancy true, copied from the adult 3HR entries (Canada "
        "2022 caution; MSF itself allows pregnancy).",
        "Warnings, contraindications, seek_help and their sources are copied from live hr_fdc_tb_prevention_3hr_25to29kg "
        "(same medicines, same use), each marked as copied; only MSF supports the child count. The 'UNDER 25 kg' seek_help "
        "line was not copied (it is about the adult tablet). Name and alternative_names copied from the adult 3HR "
        "entries, so 'HR fixed-dose combination' + a prevention indication reaches these bands by weight.",
    ]
    if n is None:
        e["field_notes"] += [
            "newborn_ok TRUE (drafter choice, differs from the live child TB treatment entries, which refuse newborns as "
            "a writer choice): MSF prints this band for 'neonates and infants weighing < 4 kg' with a neonate example; "
            "with newborn_ok false the entry could not reach the neonates it is printed for. Lead/vetters decide.",
            "No lower weight printed for '< 4' (min_weight_kg null). GAP: the number of HR 50/75 tablets dispersed in "
            "the 10 ml is not printed (asked directly); no tablet count is written here (no number not read). The 5 mg "
            "isoniazid + 7.5 mg rifampicin per ml concentration and 2 ml/kg are printed.",
        ]
    else:
        e["field_notes"].append(
            "newborn_ok false, as on the live hrz_fdc_tb_child_* entries (writer choice there; MSF prints weight only). "
            "Different use, same count: live TREATMENT entry %s prints the same HR 50/75 count for this band (Trials 2018, "
            "WHO-based); prevention and treatment are different uses and are not merged." % TREAT_SAME[eid])
    NEW.append(e)
    return e


child(CHILD_IDS[0], None, 4, "'< 4' | '2 ml per kg' | '−'", None)
child(CHILD_IDS[1], 4, 8, "'4 to 7.9' | '1 tab' | '−'", 1)
child(CHILD_IDS[2], 8, 12, "'8 to 11.9' | '2 tab' | '−'", 2)
child(CHILD_IDS[3], 12, 16, "'12 to 15.9' | '3 tab' | '−'", 3)
child(CHILD_IDS[4], 16, 25, "'16 to 24.9' | '4 tab' | '−'", 4)

DRAFT = {
    "title": ("Round 17 medicine draft (2026-12-24): append-only patches on 5 live entries + 5 new child 3HR entries. NOT "
              "applied. Apply only after two independent vets."),
    "how_to_apply": ("'patches': find each live entry by id; 'append': add each list item to the named list field (no "
                     "'set', no 'set_items', nothing removed). 'new_entries': add each complete entry to 'entries'."),
    "patches": PATCHES,
    "new_entries": NEW,
}


# ================================================================== apply + validate (never writes the live table)
ALLOWED_PATCH_KEYS = {"id", "append"}


def shape_errors(draft):
    """Round-14 guards B6/B7: a patch item holds only 'id' and a non-empty dict-of-lists 'append'."""
    errs = []
    if not isinstance(draft, dict) or not isinstance(draft.get("patches"), list):
        return ["draft has no 'patches' list"]
    if not isinstance(draft.get("new_entries"), list):
        errs.append("draft has no 'new_entries' list")
    for i, p in enumerate(draft["patches"]):
        if not isinstance(p, dict) or not isinstance(p.get("id"), str):
            errs.append("patch %d: not a dict with a string id" % i); continue
        bad = sorted(set(p) - ALLOWED_PATCH_KEYS)
        if bad:
            errs.append("%s: round 17 is append-only; keys not allowed: %s" % (p["id"], bad))
        ap = p.get("append")
        if not isinstance(ap, dict) or not ap or any(not isinstance(v, list) or not v for v in ap.values()):
            errs.append("%s: 'append' must be a non-empty dict of non-empty lists" % p["id"])
    return errs


def apply_draft(live_t, draft):
    tmp = copy.deepcopy(live_t)
    ids = {e["id"]: e for e in tmp["entries"]}
    errs = []
    for p in draft["patches"]:
        if p["id"] not in ids:
            errs.append("patch id not live: %s" % p["id"]); continue
        e = ids[p["id"]]
        for k, v in p["append"].items():
            if not isinstance(e.setdefault(k, []), list):
                errs.append("%s: append to non-list %s" % (p["id"], k)); continue
            e[k] += copy.deepcopy(v)
    for n in draft.get("new_entries", []):
        if n.get("id") in ids:
            errs.append("new entry id already live: %s" % n.get("id")); continue
        tmp["entries"].append(copy.deepcopy(n))
    if errs:
        return None, errs
    return tmp, errs


def live_changes(live_t, tmp):
    """Every live value that changed other than items appended at the end of a list."""
    out = []
    T = {e["id"]: e for e in tmp["entries"]}
    for old in live_t["entries"]:
        new = T.get(old["id"])
        if new is None:
            out.append((old["id"], "<entry>", "MISSING")); continue
        for k in set(old) | set(new):
            ov, nv = old.get(k, "<absent>"), new.get(k, "<absent>")
            if isinstance(nv, list) and (ov == "<absent>" or isinstance(ov, list)):
                ol = [] if ov == "<absent>" else ov
                if nv[:len(ol)] != ol:
                    out.append((old["id"], k, "existing list items changed"))
            elif json.dumps(ov, sort_keys=True) != json.dumps(nv, sort_keys=True):
                out.append((old["id"], k, "value changed"))
    return out


def check(live_t, draft):
    sys.path.insert(0, TOOLS)
    from homestead_tools.test_structure import validate
    errs = shape_errors(draft)
    if errs:
        return errs, None
    tmp, errs = apply_draft(live_t, draft)
    if tmp is None:
        return errs, None
    errs += validate(tmp, allow_test=False)
    pids = [p["id"] for p in draft["patches"]]
    errs += ["duplicate patch id %s" % i for i in sorted(set(pids)) if pids.count(i) > 1]
    L = {e["id"]: e for e in live_t["entries"]}
    for p in draft["patches"]:
        if L[p["id"]]["status"] != "Provisional":
            errs.append("%s: live status not Provisional" % p["id"])
        urls = {s["url"] for s in p["append"].get("sources", [])} | {s["url"] for s in L[p["id"]]["sources"]}
        for a in p["append"].get("alternative_doses", []):
            if a["source_url"] not in urls:
                errs.append("%s: alternative source_url not among the entry's sources" % p["id"])
        for s in p["append"].get("sources", []):
            if s["date"] != D:
                errs.append("%s: new source date not %s" % (p["id"], D))
    for n in draft.get("new_entries", []):
        if n.get("status") != "Provisional":
            errs.append("%s: new entries must be Provisional (single publisher)" % n["id"])
        if str(n.get("fixed_dose", "")).lower().startswith("adult"):
            errs.append("%s: fixed_dose must not start with 'adult'" % n["id"])
        cc = n.get("confirm_condition") or {}
        for k in ("keywords", "requires_any_word", "excluded_if_any_word"):
            if not cc.get(k):
                errs.append("%s: confirm_condition.%s missing" % (n["id"], k))
        urls = {s["url"] for s in n["sources"]}
        for a in n.get("alternative_doses", []):
            if a["source_url"] not in urls:
                errs.append("%s: alternative source_url not among sources" % n["id"])
    bs = sorted(((n["min_weight_kg"] or 0), n["max_weight_kg"]) for n in draft.get("new_entries", []))
    for (a, b), (c, d) in zip(bs, bs[1:]):
        if b != c:
            errs.append("child band gap/overlap at %s/%s" % (b, c))
    if bs and (bs[0][0] != 0 or bs[-1][1] != 25):
        errs.append("child bands must run from no lower limit to 25 kg")
    if len(tmp["entries"]) != len(live_t["entries"]) + len(draft.get("new_entries", [])):
        errs.append("entry count wrong")
    ch = live_changes(live_t, tmp)
    errs += ["live value changed: %s %s (%s)" % c for c in ch]
    return errs, tmp


# ------------------------------------------------------------------ calculator runs on a temp copy
CALC = [  # (medicine, age, weight, indication, pregnant)
    ("HR fixed-dose combination", 0.02, 2.5, "TB prevention", None),
    ("HR fixed-dose combination", 0.02, 2.5, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 0.2, 3.99, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 0.02, 4.2, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 0.5, 4, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 0.8, 7.99, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 1, 8, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 2, 11.99, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 3, 12, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 4, 15.99, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 5, 16, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 7, 24.99, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 8, 25, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 9, 29.99, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 12, 30, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 40, 35, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 40, 64.99, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 40, 65, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 40, 80, "TB prevention, active TB ruled out", None),
    ("HR fixed-dose combination", 30, 60, "TB prevention, active TB ruled out", True),
    ("HR fixed-dose combination", 3, 12, "TB prevention, active TB not ruled out", None),
    ("HR fixed-dose combination", 3, 12, "TB prevention treatment, active TB ruled out", None),
    ("HR fixed-dose combination", 3, 12, "tuberculosis", None),
    ("HR fixed-dose combination", 3, 12, "tuberculosis treatment", None),
    ("HR fixed-dose combination", 3, 12, None, None),
    ("HRZ child fixed-dose combination", 3, 12, "tuberculosis", None),
    ("RH", 3, 12, "latent TB infection, active TB excluded", None),
    ("HR fixed-dose combination", 3, 12, "hr_fdc_tb_prevention_3hr_child_12to15_9kg", None),
    ("Isoniazid", 3, 12, "tuberculosis (drug-susceptible) treatment: child under 30 kg", None),
    ("Isoniazid", 9, 29, "tuberculosis (drug-susceptible) treatment: child under 30 kg", None),
    ("Isoniazid", 12, 31, "tuberculosis (drug-susceptible) treatment: child under 30 kg", None),
]


def calc_run(tmp):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "for m,a,w,i,p in json.loads(sys.argv[1]):\n"
                "    r = drug_dose(m, a, w, indication=i, pregnant=p)\n"
                "    keep = {k: r.get(k) for k in ('id','error','fixed_dose','dose_text','main_dose_withheld','pregnancy_warning') if r.get(k) is not None}\n"
                "    if r.get('confirm'): keep['confirm'] = [c['id'] for c in r['confirm']]\n"
                "    if r.get('choose'): keep['choose'] = [c['use'][:60] for c in r['choose']]\n"
                "    if r.get('mg_per_day') is not None: keep['mg_per_day'] = r['mg_per_day']\n"
                "    for k in ('dose_mg','daily_mg','arithmetic','not_for_this_person'):\n"
                "        if r.get(k) is not None: keep[k] = r[k]\n"
                "    alts = [(b.get('label','')[:70], b.get('applies')) for b in (r.get('other_doses') or [])]\n"
                "    print('%%s | age %%s | %%s kg | %%r | preg=%%s' %% (m, a, w, i, p))\n"
                "    print('   ->', json.dumps(keep, ensure_ascii=False)[:700])\n"
                "    print('   alts:', alts)\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(CALC)], env=env, capture_output=True, text=True)
        return p.stdout + p.stderr


def dump(obj, path):
    json.dump(obj, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    h0 = hashlib.sha256(open(LIVE_REAL, "rb").read()).hexdigest()
    pre = []
    if "--validate-only" in sys.argv:
        draft = json.load(open(OUT_PATH, encoding="utf-8"))
        if json.dumps(draft, sort_keys=True) != json.dumps(json.loads(json.dumps(DRAFT, ensure_ascii=False)), sort_keys=True):
            pre.append("stored round17_draft.json differs from the DRAFT this script builds")
    else:
        draft = DRAFT
        if "--calc-run" not in sys.argv:
            dump(DRAFT, OUT_PATH)
            dump(DRAFT, FINAL_PATH)  # pre-vet: final = draft; the merger rewrites it after both vets
            print("wrote", OUT_PATH, "and", FINAL_PATH)
    errs, tmp = check(LIVE, draft)
    errs = pre + errs
    print("%d patches, %d new entries; validate() on base+round17 temp copy (base %s): %s" % (
        len(draft["patches"]), len(draft.get("new_entries", [])), os.path.basename(LIVE_PATH),
        "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    na = sum(len(v) for p in draft["patches"] for v in p["append"].values())
    print("appended list items on live entries: %d; live values changed: 0 required" % na)
    if tmp is not None and "--calc-run" in sys.argv:
        out = calc_run(tmp)
        hdr = ("# round17_calc_run.txt - calculator (calc_safety.drug_dose) on a TEMP copy: base %s + round17_draft.json "
               "(%d patches, %d new entries). Live table not written. %s\n\n" % (
                   os.path.basename(LIVE_PATH), len(draft["patches"]), len(draft["new_entries"]), D))
        open(CALC_PATH, "w", encoding="utf-8").write(hdr + out)
        print("wrote", CALC_PATH)
    assert hashlib.sha256(open(LIVE_REAL, "rb").read()).hexdigest() == h0, "live table changed!"
    print("live drug_doses.json NOT written (sha256 %s unchanged)." % h0[:16])
    sys.exit(1 if errs else 0)
