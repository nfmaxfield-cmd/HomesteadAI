# round 19 merge (2026-12-24): drug_dose calls on the live module name weight_unit='kg' (round19_migrate_tests.py)
"""Round 20b medicine DRAFTER build script (2026-12-24). STAGING ONLY - NOT merged, NOT vetted.

Scope (lead brief round 20b): 2026-12-24 dose items moved off cards (MEDICINE_NEEDS.md) for H261 (prednisolone
thresholds only; benzodiazepine taper items EXCLUDED: controlled), H063 (burn fluid adjustments, povidone iodine
dilution), H536 (zinc course), plus today's dose GAPs on H061 (WHO wound antibiotics), H467 (pyelonephritis course in
pregnancy, suppressive therapy, chickenpox immune globulin), H474 (oxytocin for the second twin).

Items:
 PATCHES (append-only, round-14 guards):
  P1 prednisolone_allergic_inflammatory  NHS stopping thresholds, blue/red steroid cards (H261)
  P2 zinc_oral_diarrhoea_child           MSF Acute diarrhoea: 10 days (vs WHO/UNICEF 10-14, STM 14) (H536)
  P3 ringer_lactate_burns                field note: the H063 fluid-adjustment items are already carried here (H063)
  P4-P6 ceftriaxone/amoxicillin_clavulanate/cefixime pyelonephritis: Merck 14-day total course in pregnancy (H467)
  P7-P8 oxytocin_pph_prevention / oxytocin_pph_treatment: MSF 'Verify that there is no second twin.' (H474)
 NEW ENTRIES (all single publisher -> Provisional):
  povidone_iodine_burn_cleaning, silver_sulfadiazine_burn (MSF Burns; H063)
  oxytocin_labour_second_twin (MSF ONC 7.4; H474)
  cefalexin_pyelonephritis_suppression_pregnancy, nitrofurantoin_pyelonephritis_suppression_pregnancy (Merck; H467)
  varicella_zoster_immune_globulin_pregnancy (CDC MMWR 2013; H467)
  benzylpenicillin_wound_prophylaxis_child/_adult, metronidazole_wound_prophylaxis_child/_adult,
  benzylpenicillin_wound_infection_adult, metronidazole_wound_infection_child/_adult (WHO wound manual; H061)

Every figure was read through the fetch tool asking for exact short quotes (MED_DRAFT_20b.md).

  python3 round20b_build.py                  # write round20b_draft.json + round20b_final_patch.json, validate
  python3 round20b_build.py --validate-only  # stored draft must equal the build
  python3 round20b_build.py --calc-run       # apply to a temp copy and write round20b_calc_run.txt
ROUND20B_BASE=<path> picks the base table (default live; after a merge, the pre-merge backup). Never writes live.
"""
import json, os, sys, copy, tempfile, subprocess, hashlib
from urllib.parse import urlparse

D = "2026-12-24"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
LIVE_REAL = os.path.join(HERE, "..", "drug_doses.json")
LIVE_PATH = os.environ.get("ROUND20B_BASE") or LIVE_REAL
OUT_PATH = os.path.join(HERE, "round20b_draft.json")
FINAL_PATH = os.path.join(HERE, "round20b_final_patch.json")
CALC_PATH = os.path.join(HERE, "round20b_calc_run.txt")
W = " (drafter round 20b, 2026-12-24)"
FT = (" [fetch-tool output: the drafter asked for exact short quotes; the fetch tool returns a model answer, not raw "
      "page text - vetters re-open]")

# ------------------------------------------------------------------ sources read this round
U_NHS_HOW = "https://www.nhs.uk/medicines/prednisolone/how-and-when-to-take-prednisolone-tablets-and-liquid"
U_NHS_CQ = "https://www.nhs.uk/medicines/prednisolone/common-questions-about-prednisolone-tablets-and-liquid"
U_MSF_DIAR = "https://medicalguidelines.msf.org/en/viewport/CG/english/acute-diarrhoea-16689593.html"
U_MSF_BURN = "https://medicalguidelines.msf.org/viewport/CG/english/burns-18482397.html"
U_MSF_OXY = "https://medicalguidelines.msf.org/en/viewport/ONC/english/7-4-the-use-of-oxytocin-during-labour-51417519.html"
U_MERCK = ("https://www.merckmanuals.com/professional/gynecology-and-obstetrics/approach-to-the-pregnant-woman-and-"
           "prenatal-care/urinary-tract-infection-in-pregnancy")
U_CDC_VZIG = "https://www.cdc.gov/mmwr/preview/mmwrhtml/mm6228a4.htm"
U_WHO_WOUND = "https://www.who.int/docs/default-source/documents/publications/prevention-and-management-of-wound-infection.pdf"


def S(source, url, quote, tier=1):
    return {"source": source, "url": url, "quote": quote + FT, "tier": tier, "date": D}


Q_NHS_HOW = ("'Stopping prednisolone' section: withdrawal side effects are most likely if you have 'taken prednisolone for "
             "more than a few weeks' or 'you take more than 40mg daily'; the doctor will 'reduce your dose gradually over "
             "several weeks'; withdrawal side effects: 'severe tiredness,' 'weakness,' 'body aches,' 'joint pain'. Page "
             "last reviewed 24 February 2022 (next review due 24 February 2025 - overdue at reading). 3 fetches; the first "
             "two returned paraphrase only, the third gave these fragments")
Q_NHS_CQ = ("Blue card: 'taking prednisolone for longer than 3 weeks' or 'a high dose of more than 40mg daily' - 'your "
            "doctor or pharmacist will give you a blue steroid treatment card'. Red card: 'may recommend that you carry an "
            "emergency steroid card (red card)'. 'your adrenal glands may not make as much of some of the hormones' 'This "
            "is known as adrenal insufficiency.' 'Page last reviewed: 24 February 2022' (next review due 24 February 2025)")
S_NHS_HOW = S("NHS (nhs.uk), 'How and when to take prednisolone tablets and liquid' (page last reviewed 24 February 2022). "
              "Read by drafter round 20b", U_NHS_HOW, Q_NHS_HOW)
S_NHS_CQ = S("NHS (nhs.uk), 'Common questions about prednisolone tablets and liquid' (page last reviewed 24 February "
             "2022). Same publisher as the other NHS page. Read by drafter round 20b", U_NHS_CQ, Q_NHS_CQ)

Q_MSF_DIAR = ("'Children under 6 months: 10 mg (½ tablet) once daily for 10 days'; 'Children from 6 months to 5 years: "
              "20 mg (1 tablet) once daily for 10 days'. (Purpose sentence returned as paraphrase only: given with ORS to "
              "shorten and reduce the diarrhoea and help prevent new episodes for 2 to 3 months - not quoted.) No 'last "
              "updated' date shown")
S_MSF_DIAR = S("MSF (Médecins Sans Frontières) Clinical guidelines, 'Acute diarrhoea', zinc sulfate lines. No 'last "
               "updated' date shown. Read by drafter round 20b (1 fetch). New publisher for this entry", U_MSF_DIAR,
               Q_MSF_DIAR)

Q_MSF_BURN = ("'1 volume of 7.5% povidone iodine + 4 volumes of 0.9% sodium chloride or sterile water'; silver "
              "sulfadiazine 'in a uniform layer of 3-5 mm to all burned areas (except eyelids and lips)'; 'Routinely: "
              "every 48 hours.' 'Daily in the event of superinfection or in certain areas (e.g. perineum).'; 'to children "
              "2 months and over and adults' (dressing technique); 'Not to be applied to children under 2 months.' (local "
              "infection section). The page does not mention pregnancy or other contraindications for silver sulfadiazine "
              "(asked directly). 'Last updated: August 2022'")
S_MSF_BURN = S("MSF Clinical guidelines, 'Burns' (Last updated: August 2022), dressing / local treatment. Read by drafter "
               "round 20b (1 fetch)", U_MSF_BURN, Q_MSF_BURN)

Q_MSF_OXY = ("Dilution: 'Dilute 5 IU in 500 ml or 10 IU in 1 litre of Ringer lactate or 0.9% sodium chloride' ('a solution "
             "of 10 milliunits per ml'). Labour induction: 'Start at 5 drops/minute, then increase by 5 drops/minute every "
             "30 minutes.'; 'On average, 20 drops/minute results in satisfactory uterine contractions.'; 'Do not exceed 60 "
             "drops/minute.' 7.4.4 (high-risk women): 'maximum infusion rate of 30 drops/minute for 5 IU in 500 ml (i.e. 15 "
             "milli-units per minute)'. Twin row - Indication: 'No contractions 15 minutes after the birth of first twin'; "
             "Before administration: 'Verify that presentation is vertical (not transverse).'; Technique: 'Start or resume "
             "oxytocin infusion.As for labour induction, but increase more rapidly: by 5 drops every 5 minutes.'; "
             "Monitoring: 'Resumption or augmentation of contractions, uterine relaxation.Foetal heart rate.' This row has "
             "no maximum rate (asked directly). Stop: 'uterine hyperkinesia (more than 5 contractions in 10 minutes)' "
             "(rest of the stop sentence paraphrase: stop for foetal distress, hyperkinesia or hypertony). Drop factor of "
             "the infusion set: not printed (asked directly). Contraindications: 'Obvious foeto-pelvic disproportion, "
             "including malpresentation (brow, transverse, etc.).' 'Complete placenta praevia.' 'Spontaneous uterine "
             "hypertony.' 'Foetal distress.' 'Two or more prior caesarean sections.' 'Prior classical caesarean section "
             "(vertical uterine incision).' 'Absence of indication.' PPH prevention row: 'Verify that there is no second "
             "twin.' No 'last updated' date (footer © 2026)")
S_MSF_OXY = S("MSF Essential obstetric and newborn care, '7.4 The use of oxytocin during labour' (no 'last updated' date; "
              "footer © Médecins Sans Frontières 2026). Read by drafter round 20b in 2 fetches with different prompts; the "
              "dilution, start, twin-row and contraindication wording matched", U_MSF_OXY, Q_MSF_OXY)

Q_MERCK = ("Pyelonephritis: 'treated initially with intravenous antibiotics'; 'With clinical improvement, patients may be "
           "discharged and given oral antibiotics' 'to complete a 14-day course'. Suppressive therapy: 'cephalexin (250 to "
           "500 mg orally) or nitrofurantoin (100 mg orally) daily' 'for the remainder of pregnancy and continuing until 4 "
           "to 6 weeks postpartum'. Nitrofurantoin: 'contraindicated in pregnant patients at term' 'when the onset of labor "
           "is imminent because hemolytic anemia in the neonate is possible'. 'Full Review: Jul 2024' 'Last updated: Jul "
           "2026'; author Jessian L. Muñoz, MD, PhD, MPH, Baylor College of Medicine")
S_MERCK = S("Merck Manual Professional Version, 'Urinary Tract Infection in Pregnancy' (Full Review Jul 2024, last updated "
            "Jul 2026). Read by drafter round 20b (1 fetch). Tier 1 as used on card H467", U_MERCK, Q_MERCK)

Q_CDC = ("'The recommended dose is 125 IU/10 kg of body weight, up to a maximum of 625 IU (five vials).' 'The minimum dose "
         "is 62.5 IU (0.5 vial) for patients weighing ≤2.0 kg.' 'should be administered intramuscularly as directed by the "
         "manufacturer.' 'as soon as possible after exposure to varicella-zoster virus and within 10 days.' Eligible "
         "groups include 'Pregnant women without evidence of immunity.' Title: 'Updated Recommendations for Use of VariZIG "
         "— United States, 2013.' (MMWR Vol. 62, No. 28, p. 574; 2013-07-19)")
S_CDC = S("CDC MMWR, 'Updated Recommendations for Use of VariZIG — United States, 2013' (MMWR 62(28):574, 19 July 2013). "
          "Read by drafter round 20b (1 fetch)", U_CDC_VZIG, Q_CDC)

Q_WHO = ("Protocol 3, p. 3. 'Antibiotic prophylaxis is indicated in situations or wounds at high risk to become infected "
         "such as:' (list returned as paraphrase: contaminated wounds, penetrating wounds, abdominal trauma, compound "
         "fractures, lacerations greater than 5 cm, wounds with devitalized tissue, high-risk sites such as hand or foot). "
         "Prophylaxis: Penicillin G adult 'IV 8-12 million IU once.'; child 'IV 200,000 IU/kg once.'; metronidazole adult "
         "'IV 1,500 mg once (infused over 30 min).'; child 'IV 20 mg/kg once.'; 'given once (more than once if the "
         "surgical procedure is > 6 hours)'. Treatment: 'administer antibiotics via intravenous and not intramuscular "
         "route.'; 'Penicillin G and metronidazole for 5-7 days provide good coverage.'; '• Penicillin G ADULT: IV 1 - 5 "
         "MIU every 6 hours.'; 'CHILD: IV 100mg/kg daily divided doses (with higher doses in severe infections),'; 'After "
         "2 days it is possible to use oral Penicillin: Penicillin V 2 tablets every 6 hours.'; metronidazole adult 'IV "
         "500 mg every 8 hours (infused over 20 minutes).'; child 'CHILD: IV 7.5 mg/kg every 8 hours.'; 'In case of known "
         "allergy to penicillin use erythromycin.' (no erythromycin dose printed). Undated document")
S_WHO = S("WHO (Department of Violence and Injury Prevention and Disability / Essential Health Technologies), 'Prevention "
          "and management of wound infection', Protocol 3 (antibiotic prophylaxis and treatment), p. 3; undated. Read by "
          "drafter round 20b in 2 fetches; treatment lines matched in both; prophylaxis lines read in 1", U_WHO_WOUND, Q_WHO)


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

# live facts the patch text relies on (asserted: a changed live table stops the build)
PRED = E["prednisolone_allergic_inflammatory"]
assert PRED["status"] == "Provisional" and PRED["duration"].startswith("as short as possible; if longer than 3 weeks")
ZN = E["zinc_oral_diarrhoea_child"]
assert ZN["duration"] == "10-14 days" and ZN["max_single_dose_mg"] == 20 and ZN["min_age_years"] == 0.5
RLB = E["ringer_lactate_burns"]
assert "increase replacement volumes by 50%" in RLB["fixed_dose"] and "limit the calculation to 50% BSA" in RLB["fixed_dose"]
assert RLB["warnings"][0].startswith("Adjust to urine output (MSF)")
PYE = {"ceftriaxone_pyelonephritis_adult": "single dose (outpatient) or at least 3 days (admitted)",
       "amoxicillin_clavulanate_pyelonephritis_40kg": "children: to complete 10 days; adults: 10 to 14 days",
       "cefixime_pyelonephritis_adult": "10 to 14 days"}
for k, v in PYE.items():
    assert E[k]["duration"] == v, k
for k in ("oxytocin_pph_prevention", "oxytocin_pph_treatment"):
    assert E[k]["pregnancy_only"] is True and E[k]["name"] == "oxytocin"
BP = E["benzylpenicillin_leptospirosis"]
assert BP["name"] == "Benzylpenicillin" and BP["min_age_years"] == 0.083 and BP["max_age_years"] == 17.99
CHILD_MIN, CHILD_MAX, ADULT_MIN = 0.083, 17.99, 18  # copied from benzylpenicillin_leptospirosis(_adult) - drafter choice
assert E["benzylpenicillin_leptospirosis_adult"]["min_age_years"] == ADULT_MIN
MET_NAME = E["metronidazole_anaerobic"]["name"]
assert MET_NAME == "Metronidazole"
CEF = E["cefalexin_cystitis_pregnancy"]
assert CEF["name"] == "Cefalexin" and CEF["min_age_years"] == 12 and CEF["contraindications"]
NIT = E["nitrofurantoin_cystitis_adult"]
assert NIT["name"] == "Nitrofurantoin"
for n in ("povidone iodine", "silver sulfadiazine", "varicella zoster immune globulin"):
    assert not any(e["name"].lower() == n for e in LIVE["entries"]), n

PATCHES = []

# ------------------------------------------------------------------ P1 prednisolone (H261 steroid thresholds)
PATCHES.append({"id": "prednisolone_allergic_inflammatory", "append": {
    "sources": [copy.deepcopy(S_NHS_HOW), copy.deepcopy(S_NHS_CQ)],
    "warnings": [
        "Stopping (NHS): do not stop suddenly after a longer course. Withdrawal side effects - 'severe tiredness,' "
        "'weakness,' 'body aches,' 'joint pain' - and a flare of the condition are most likely if the person has 'taken "
        "prednisolone for more than a few weeks' or takes 'more than 40mg daily'; the doctor will 'reduce your dose "
        "gradually over several weeks'. No taper steps are printed (GAP)." + W,
        "Steroid cards (NHS): a 'blue steroid treatment card' for 'taking prednisolone for longer than 3 weeks' or 'a high "
        "dose of more than 40mg daily'; the doctor 'may recommend that you carry an emergency steroid card (red card)'. "
        "Long use can mean the adrenal glands 'may not make as much of some of the hormones' ('adrenal insufficiency'): "
        "show the card to any doctor, dentist or helper." + W],
    "disagreements": [
        "Same use, different wording of the threshold (drafter round 20b): MSF - reduce gradually if longer than 3 weeks "
        "(adrenal suppression) and reduce a high dose quickly after 10 days; NHS - withdrawal most likely after 'more than "
        "a few weeks' or 'more than 40mg daily', blue card after 'longer than 3 weeks' or 'more than 40mg daily'. The 3-week "
        "figure agrees (MSF taper, NHS card); NHS adds the 40 mg daily threshold (NHS only). All kept."],
    "field_notes": [
        "Drafter round 20b 2026-12-24: NHS prednisolone pages (2 pages, one publisher, reviewed Feb 2022, review overdue) "
        "read for the H261 steroid-threshold items moved off the card (MEDICINE_NEEDS 2026-12-24). The 3-week threshold "
        "now has two publishers (MSF, NHS); the 40 mg daily threshold is NHS only. Status unchanged (Provisional). Card "
        "H261 may point here with a TOOL record. Benzodiazepine taper items from the same list are excluded (controlled)."]}})

# ------------------------------------------------------------------ P2 zinc (H536)
PATCHES.append({"id": "zinc_oral_diarrhoea_child", "append": {
    "sources": [copy.deepcopy(S_MSF_DIAR)],
    "alternative_doses": [
        ALT("MSF Acute diarrhoea: 20 mg once daily for 10 days (6 months to 5 years)",
            "same use; MSF course length (10 days) - shorter end of the WHO/UNICEF 10-14 days",
            U_MSF_DIAR, "'Children from 6 months to 5 years: 20 mg (1 tablet) once daily for 10 days'" + FT,
            frequency="once daily", doses_per_day=[1, 1], max_single_dose_mg=20, max_daily_mg=20, duration="10 days",
            fixed_dose="20 mg (1 tablet) once daily for 10 days (MSF), age 6 months to 5 years",
            min_age_years=0.5, max_age_years=5),
        ALT("MSF Acute diarrhoea: under 6 months 10 mg once daily for 10 days",
            "same use; infant under 6 months; MSF course length (10 days)",
            U_MSF_DIAR, "'Children under 6 months: 10 mg (½ tablet) once daily for 10 days'" + FT,
            frequency="once daily", doses_per_day=[1, 1], max_single_dose_mg=10, max_daily_mg=10, duration="10 days",
            fixed_dose="10 mg (half a 20 mg tablet) once daily for 10 days (MSF), under 6 months",
            max_age_years=0.5, covers_outside_main=True)],
    "disagreements": [
        "Course length, same use and same daily amount (drafter round 20b, include-all): WHO/UNICEF 10-14 days (main); "
        "Solomon Is. STM 14 days; MSF Acute diarrhoea 10 days. The mg amounts agree in all three (20 mg from 6 months, 10 "
        "mg under 6 months). MSF's 10 days is the shortest printed course and lies at the lower end of the WHO range; all "
        "kept, neither ranked.",
        # live field_notes on this entry is a STRING (not a list), so the drafter note goes here (append-only)
        "Drafter note (field_notes is a string on this entry, so the note is here): answers the H536 GAP 'zinc course length' (MEDICINE_NEEDS R13 line and 2026-12-24 "
        "move): the duration field keeps WHO/UNICEF '10-14 days'; MSF's 10 days is added as alternatives with its own "
        "quotes. MSF is a third publisher for the mg amounts (agreeing). The WHO 2024 fact sheet the card cites was not "
        "re-opened (search did not return its URL); WHO's 10-14 days is already sourced here from the WHO/UNICEF joint "
        "statement. 'half a 20 mg tablet' in the under-6-month text reads MSF's '(½ tablet)' beside its '20 mg (1 "
        "tablet)' line."]}})

# ------------------------------------------------------------------ P3 Ringer lactate burns (H063)
PATCHES.append({"id": "ringer_lactate_burns", "append": {
    "field_notes": [
        "Drafter round 20b 2026-12-24: the H063 items moved to MEDICINE_NEEDS (urine output targets by age, 50% more fluid "
        "for inhalation or electrical burns, formula capped at 50% BSA) are ALREADY in this entry (fixed_dose and "
        "warnings, MSF Burns). No new reading of those figures this round (MSF Burns page was re-opened only for the "
        "dressing items, see povidone_iodine_burn_cleaning and silver_sulfadiazine_burn). Card H063's GAP 'Ringer lactate "
        "... no dose-table entry yet' is stale: lead may replace it with a TOOL pointer to this id."]}})

# ------------------------------------------------------------------ P4-P6 pyelonephritis course in pregnancy (H467)
PYE_DIS = ("Pregnancy (different population, drafter round 20b): Merck Professional 'Urinary Tract Infection in "
           "Pregnancy' - pyelonephritis 'treated initially with intravenous antibiotics'; 'With clinical improvement, "
           "patients may be discharged and given oral antibiotics' 'to complete a 14-day course'. This entry's MSF course "
           "is for adults in general (%s). Both kept. After a kidney infection in pregnancy Merck adds suppressive therapy "
           "for the rest of pregnancy: see cefalexin_pyelonephritis_suppression_pregnancy and "
           "nitrofurantoin_pyelonephritis_suppression_pregnancy.")
for k, v in PYE.items():
    PATCHES.append({"id": k, "append": {
        "sources": [copy.deepcopy(S_MERCK)],
        "disagreements": [PYE_DIS % v],
        "field_notes": ["Drafter round 20b 2026-12-24: Merck read for card H467 (MEDICINE_NEEDS 2026-12-24 'pyelonephritis "
                        "in pregnancy: total course length'). Merck prints no drug names for the IV/oral course on the "
                        "quoted lines; the 14 days is a total course length, not a dose."]}})

# ------------------------------------------------------------------ P7-P8 oxytocin PPH: second twin check (H474)
for k in ("oxytocin_pph_prevention", "oxytocin_pph_treatment"):
    PATCHES.append({"id": k, "append": {
        "sources": [copy.deepcopy(S_MSF_OXY)],
        "warnings": ["TWINS: before oxytocin after a birth, MSF 7.4 (PPH prevention row): 'Verify that there is no second "
                     "twin.' If a second twin is still inside and contractions have stopped, that is a different use: "
                     "see oxytocin_labour_second_twin." + W],
        "field_notes": ["Drafter round 20b 2026-12-24: MSF ONC 7.4 read for card H474; only the 'Verify that there is no "
                        "second twin.' line is added here (no dose change)."]}})

# ================================================================== NEW ENTRIES
BASE = dict(alternative_names=[], dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None,
            max_daily_mg_per_kg=None, min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None,
            newborn_ok=False, adult_dose_mg=None, adult_dose=None, fixed_dose=None, duration=None, strengths=[],
            contraindications=[], warnings=[], seek_help=[], sources=[], disagreements=[], status="Provisional",
            alternative_doses=[], field_notes=[])
SINGLE = "Single publisher -> Provisional (drafter round 20b 2026-12-24)."
NEW = []


def new(**kw):
    e = copy.deepcopy(BASE)
    e.update(kw)
    assert e["id"] not in E, e["id"]
    NEW.append(e)
    return e


# ---- H063: povidone iodine dilution for burn cleaning
new(id="povidone_iodine_burn_cleaning", name="povidone iodine", alternative_names=["povidone-iodine"],
    route="topical (burn cleaning)",
    indication="burn dressing change: cleaning the burn in clinical care (MSF), with silver sulfadiazine dressings",
    fixed_dose=("Mix '1 volume of 7.5% povidone iodine + 4 volumes of 0.9% sodium chloride or sterile water' and clean "
                "the burn with it at each dressing change (MSF Burns). Dressing change: 'Routinely: every 48 hours.' 'Daily "
                "in the event of superinfection or in certain areas (e.g. perineum).'"),
    frequency="at each dressing change (every 48 hours routinely; daily if superinfection or perineum - MSF)",
    duration="for as long as burn dressings are needed (not printed as a number)",
    strengths=["7.5% povidone iodine (scrub), diluted 1 + 4 before use (MSF)"],
    warnings=["Volume ratio, not a medicine weight dose: 1 part 7.5% povidone iodine to 4 parts 0.9% saline or sterile "
              "water (MSF)." + W,
              "Clinical (ongoing) burn care. First aid for a fresh burn is different (cool with water): see card H063." + W],
    seek_help=["Severe burn criteria (see ringer_lactate_burns warnings, MSF): specialist care."],
    sources=[copy.deepcopy(S_MSF_BURN)],
    field_notes=[SINGLE, "No age limit, pregnancy rule or contraindication for povidone iodine is printed on the burns "
                 "page (GAP). newborn_ok false is a drafter choice (nothing printed for newborns); lead/vetters decide. "
                 "alternative_names: 'povidone-iodine' is a spelling variant (drafter). The H091 gap-fill line (MSF 8.4, "
                 "povidone-iodine 10% perineal swab) is a different use and was not read this round."])

# ---- H063: silver sulfadiazine dressing
new(id="silver_sulfadiazine_burn", name="silver sulfadiazine", alternative_names=["silver sulphadiazine", "SSD"],
    route="topical (skin)",
    indication="burns: dressing in clinical care (MSF), children 2 months and over and adults",
    fixed_dose=("After cleaning (see povidone_iodine_burn_cleaning), apply silver sulfadiazine 'in a uniform layer of 3-5 "
                "mm to all burned areas (except eyelids and lips)', then the dressing. Change: 'Routinely: every 48 "
                "hours.' 'Daily in the event of superinfection or in certain areas (e.g. perineum).' (MSF Burns)"),
    frequency="every 48 hours routinely; daily if superinfection or perineum (MSF)",
    duration="for as long as burn dressings are needed (not printed as a number)",
    min_age_years=0.167,
    contraindications=["'Not to be applied to children under 2 months.' (MSF Burns, local infection section)",
                       "Not on eyelids or lips (MSF: 'except eyelids and lips')."],
    warnings=["Layer thickness, not a weight dose: a uniform 3-5 mm layer (MSF clinical care)." + W,
              "Pregnancy and other contraindications: not printed on the MSF burns page (asked directly; GAP)." + W],
    seek_help=["Severe burn criteria (see ringer_lactate_burns warnings, MSF): specialist care."],
    sources=[copy.deepcopy(S_MSF_BURN)],
    field_notes=[SINGLE,
                 "min_age_years 0.167 = 2 months written as years (drafter arithmetic of the printed '2 months'). Not a "
                 "chosen number; a design of experiment would not help.",
                 "Lead for vetters, NOT re-opened in round 20b: card H063 records that the IFRC 2020 first-aid guideline "
                 "says silver sulfadiazine should not be used (first-aid context) and that Hesperian (home care) uses a "
                 "thin layer. Different uses; vetters re-open IFRC/Hesperian before adding either here.",
                 "alternative_names: spelling variant and abbreviation (drafter; 'SSD' is how card H063 names it)."])

# ---- H474: oxytocin infusion for the second twin
new(id="oxytocin_labour_second_twin", name="oxytocin", alternative_names=["Pitocin", "Syntocinon", "oxytocin injection"],
    route="IV infusion",
    indication="second twin: no contractions 15 minutes after the birth of the first twin (MSF), labour",
    fixed_dose=("Dilution (MSF 7.4): 'Dilute 5 IU in 500 ml or 10 IU in 1 litre of Ringer lactate or 0.9% sodium "
                "chloride' ('a solution of 10 milliunits per ml'). Twin row: 'Start or resume oxytocin infusion.As for "
                "labour induction, but increase more rapidly: by 5 drops every 5 minutes.' Labour induction starts 'at 5 "
                "drops/minute' (and there increases 'by 5 drops/minute every 30 minutes'). 'On average, 20 drops/minute "
                "results in satisfactory uterine contractions.' MAXIMUM: the twin row prints none; labour-induction row "
                "'Do not exceed 60 drops/minute.'; 7.4.4 (high-risk women) 'maximum infusion rate of 30 drops/minute for 5 "
                "IU in 500 ml (i.e. 15 milli-units per minute)'. Drop size of the giving set is NOT printed (GAP): do not "
                "convert drops to ml."),
    frequency="continuous IV infusion, rate raised by 5 drops every 5 minutes (MSF twin row)",
    duration=("not printed as a time; monitor 'Resumption or augmentation of contractions, uterine relaxation.Foetal "
              "heart rate.' (MSF twin row)"),
    pregnancy_only=True,
    contraindications=["MSF 7.4 contraindications: 'Obvious foeto-pelvic disproportion, including malpresentation (brow, "
                       "transverse, etc.).' 'Complete placenta praevia.' 'Spontaneous uterine hypertony.' 'Foetal "
                       "distress.' 'Two or more prior caesarean sections.' 'Prior classical caesarean section (vertical "
                       "uterine incision).' 'Absence of indication.'",
                       "Before giving: 'Verify that presentation is vertical (not transverse).' (MSF twin row)",
                       "Only for a woman in labour with a second twin still to be born (writer note: MSF gives no age or "
                       "use outside labour). The calculator refuses this entry unless pregnant=True."],
    warnings=["Units are IU (and milliunits), not mg.",
              "STOP the infusion for foetal distress, 'uterine hyperkinesia (more than 5 contractions in 10 minutes)' or "
              "uterine hypertony (MSF 7.4; the stop sentence was returned partly as paraphrase - vetters re-open)." + W,
              "Two different printed maxima (different uses, neither is the twin row's): 60 drops/minute (labour "
              "induction) and 30 drops/minute for 5 IU in 500 ml (high-risk women, 7.4.4). Which women MSF counts as "
              "high-risk was not read (GAP)." + W,
              "Different use from oxytocin_pph_prevention / oxytocin_pph_treatment (bleeding after birth). MSF PPH "
              "prevention row: 'Verify that there is no second twin.'" + W],
    seek_help=["A second twin that does not come is an emergency for a skilled birth attendant (writer note; MSF ONC is "
               "written for skilled staff). See card H474."],
    sources=[copy.deepcopy(S_MSF_OXY)],
    disagreements=["Maximum rate (different uses): MSF 7.4 labour induction 'Do not exceed 60 drops/minute'; MSF 7.4.4 "
                   "high-risk women 30 drops/minute for 5 IU in 500 ml (15 milli-units per minute); the twin row prints "
                   "no maximum. All kept; the 30 drops/minute figure is the lower (stricter) one but is printed for a "
                   "different group, so it is not ranked as main."],
    field_notes=[SINGLE, "MSF ONC 7.4 read in 2 fetches (different prompts); wording matched. No drop factor printed: "
                 "the drops/minute figures assume the giving set MSF uses (not printed; GAP) - drafter warning only.",
                 "newborn_ok false and pregnancy_only true as on the live oxytocin entries. No 'last updated' date."])

# ---- H467: suppressive therapy after pyelonephritis in pregnancy
SUPP_IND = "after kidney infection (pyelonephritis) in pregnancy: suppressive therapy to 4-6 weeks after birth (Merck)"
SUPP_FD = ("'cephalexin (250 to 500 mg orally) or nitrofurantoin (100 mg orally) daily' 'for the remainder of pregnancy and "
           "continuing until 4 to 6 weeks postpartum' (Merck Professional).")
SUPP_W = ["Merck prints 'daily' only: how many doses a day is NOT printed (GAP); this entry gives no per-dose split." + W,
          "Starts after the pyelonephritis course (Merck: 'to complete a 14-day course'; see the pyelonephritis entries)."
          + W,
          "Continues AFTER the birth (to 4-6 weeks postpartum): this entry is not pregnancy_only, so the calculator still "
          "answers after the birth; it is for this use only (drafter choice, lead decides)." + W]
new(id="cefalexin_pyelonephritis_suppression_pregnancy", name="Cefalexin", alternative_names=list(CEF["alternative_names"]),
    route="oral", indication=SUPP_IND + ", cefalexin",
    fixed_dose="Cefalexin 250 to 500 mg by mouth daily. " + SUPP_FD,
    frequency="daily (as printed; number of doses a day not printed)",
    duration="remainder of pregnancy and until 4 to 6 weeks postpartum (Merck)",
    min_age_years=12,
    contraindications=[CEF["contraindications"][0] + " [copied from live cefalexin_cystitis_pregnancy - drafter round 20b]"],
    warnings=list(SUPP_W) + ["inference (drafter round 20b, from Merck's two facts: nitrofurantoin is 'contraindicated in "
                             "pregnant patients at term' and the suppression continues to 4-6 weeks postpartum): near term "
                             "and around the birth, cefalexin is the printed choice that remains. No new number."],
    sources=[copy.deepcopy(S_MERCK)],
    field_notes=[SINGLE, "min_age_years 12 copied from live cefalexin_cystitis_pregnancy (library convention for pregnancy "
                 "entries; Merck prints no age) - drafter choice, not a sourced number. alternative_names and the "
                 "allergy line copied from cefalexin_cystitis_pregnancy. Text only: no mg/kg; max fields null because "
                 "the number of doses a day is not printed."])
new(id="nitrofurantoin_pyelonephritis_suppression_pregnancy", name="Nitrofurantoin",
    alternative_names=list(NIT["alternative_names"]),
    route="oral", indication=SUPP_IND + ", nitrofurantoin",
    fixed_dose="Nitrofurantoin 100 mg by mouth daily. " + SUPP_FD,
    frequency="daily (as printed; number of doses a day not printed)",
    duration="remainder of pregnancy and until 4 to 6 weeks postpartum (Merck), but NOT at term (see contraindications)",
    min_age_years=12,
    contraindications=["Merck: nitrofurantoin is 'contraindicated in pregnant patients at term' 'when the onset of labor is "
                       "imminent because hemolytic anemia in the neonate is possible'."],
    warnings=list(SUPP_W) + ["inference (drafter round 20b, from the two Merck facts above): switch to the cefalexin option "
                             "before term. No new number."],
    sources=[copy.deepcopy(S_MERCK)],
    field_notes=[SINGLE, "min_age_years 12: drafter choice copied from the cefalexin pregnancy entry (Merck prints no age). "
                 "Breastfeeding after the birth: not read (GAP). alternative_names copied from "
                 "nitrofurantoin_cystitis_adult."])

# ---- H467: VariZIG after chickenpox exposure in pregnancy
new(id="varicella_zoster_immune_globulin_pregnancy", name="varicella zoster immune globulin",
    alternative_names=["VariZIG", "VZIG", "chickenpox immune globulin"],
    route="IM",
    indication="chickenpox exposure in a pregnant woman without evidence of immunity: post-exposure prevention (CDC)",
    fixed_dose=("'The recommended dose is 125 IU/10 kg of body weight, up to a maximum of 625 IU (five vials).' Give "
                "intramuscularly 'as directed by the manufacturer', 'as soon as possible after exposure to "
                "varicella-zoster virus and within 10 days.' (CDC MMWR 2013). Text only: the calculator does not work out "
                "the IU for a weight."),
    frequency="once (as printed: 'The recommended dose')",
    duration="single dose",
    pregnancy_only=True,
    contraindications=["For a pregnant woman 'without evidence of immunity' (CDC); evidence of immunity is not defined on "
                       "the quoted lines (GAP)."],
    warnings=["Units are IU, not mg. Maximum 625 IU (five vials) (CDC)." + W,
              "Time window: 'as soon as possible' and 'within 10 days' of exposure (CDC)." + W,
              "CDC's minimum dose line ('62.5 IU (0.5 vial) for patients weighing ≤2.0 kg') is for small infants, not "
              "for pregnant women; kept here as printed." + W],
    seek_help=["Chickenpox contact in pregnancy without known immunity: get the product from a clinic as soon as possible; "
               "it is not a home-stock medicine (writer note)."],
    sources=[copy.deepcopy(S_CDC)],
    field_notes=[SINGLE, "CDC MMWR 2013 (older guidance). Mayo Clinic FAQ on card H467 gives a time window (not re-opened "
                 "this round). alternative_names: 'VariZIG' is printed by CDC; 'VZIG' and 'chickenpox immune globulin' "
                 "are drafter knowledge.", "Other CDC-eligible groups (immunocompromised people, certain newborns and "
                 "premature infants) are not covered by this entry (different uses)."])

# ---- H061: WHO wound antibiotics (prophylaxis and treatment), IV
WP_IND = "wound at high risk of infection, antibiotic prophylaxis IV once (WHO Protocol 3)"
WT_IND = "wound infection, antibiotic treatment IV (WHO Protocol 3)"
WP_HIGH = ("WHO: 'Antibiotic prophylaxis is indicated in situations or wounds at high risk to become infected such as:' "
           "contaminated or penetrating wounds, abdominal trauma, compound fractures, lacerations over 5 cm, devitalized "
           "tissue, hand or foot (list returned as paraphrase - vetters re-open).")
AGE_NOTE = ("Age bands: WHO prints only 'ADULT' and 'CHILD' with no ages. Child 1 month to 17 years and adult 18 and over "
            "are copied from the live benzylpenicillin_leptospirosis entries (drafter choice, not a sourced number; a "
            "design of experiment would not help - lead/vetters decide). Newborns refused (WHO names none).")
PEN_ALLERGY = ("Penicillin allergy: WHO 'In case of known allergy to penicillin use erythromycin.' - no erythromycin dose "
               "printed (GAP).")
PEN_NAMES = list(BP["alternative_names"])
new(id="benzylpenicillin_wound_prophylaxis_adult", name="Benzylpenicillin", alternative_names=list(PEN_NAMES),
    route="IV", indication=WP_IND + ": adult",
    fixed_dose=("WHO 'ADULT' (18 and over here): Penicillin G 'IV 8-12 million IU once.', with metronidazole "
                "(metronidazole_wound_prophylaxis_adult); 'given once (more than once if the surgical procedure is > 6 "
                "hours)'."),
    frequency="once", doses_per_day=[1, 1], duration="single dose (more than once if the surgical procedure is over 6 hours)",
    min_age_years=ADULT_MIN,
    contraindications=[PEN_ALLERGY],
    warnings=["Units are IU (million IU), not mg." + W, WP_HIGH + W],
    seek_help=["Wound already infected (pus, spreading redness, fever): treatment, not prophylaxis - see "
               "benzylpenicillin_wound_infection_adult and card H061."],
    sources=[copy.deepcopy(S_WHO)], field_notes=[SINGLE, AGE_NOTE])
new(id="benzylpenicillin_wound_prophylaxis_child", name="Benzylpenicillin", alternative_names=list(PEN_NAMES),
    route="IV", indication=WP_IND + ": child",
    fixed_dose=("WHO 'CHILD' (1 month to 17 years here): Penicillin G 'IV 200,000 IU/kg once.', with metronidazole "
                "(metronidazole_wound_prophylaxis_child); 'given once (more than once if the surgical procedure is > 6 "
                "hours)'. WHO prints no child maximum; the adult figure is 8-12 million IU. Text only: the calculator does "
                "not work out IU."),
    frequency="once", doses_per_day=[1, 1], duration="single dose (more than once if the surgical procedure is over 6 hours)",
    min_age_years=CHILD_MIN, max_age_years=CHILD_MAX,
    contraindications=[PEN_ALLERGY],
    warnings=["Units are IU per kg, not mg." + W, WP_HIGH + W,
              "No child maximum is printed; for a heavy older child the per-kg figure can come to more than the adult "
              "8-12 million IU (comparison only, no number written) - get help." + W],
    seek_help=["Wound already infected: treatment, not prophylaxis - the WHO child penicillin treatment line is NOT in this "
               "table (unit unclear on the page, see field notes of benzylpenicillin_wound_infection_adult)."],
    sources=[copy.deepcopy(S_WHO)], field_notes=[SINGLE, AGE_NOTE])
new(id="metronidazole_wound_prophylaxis_adult", name=MET_NAME, alternative_names=["Flagyl"],
    route="IV", indication=WP_IND + ": adult",
    fixed_dose=("WHO 'ADULT' (18 and over here): metronidazole 'IV 1,500 mg once (infused over 30 min).', with penicillin G "
                "(benzylpenicillin_wound_prophylaxis_adult)."),
    adult_dose_mg=1500, max_single_dose_mg=1500,
    frequency="once", doses_per_day=[1, 1], duration="single dose (more than once if the surgical procedure is over 6 hours)",
    min_age_years=ADULT_MIN,
    warnings=["Infuse over 30 minutes (WHO)." + W, WP_HIGH + W],
    sources=[copy.deepcopy(S_WHO)], field_notes=[SINGLE, AGE_NOTE, "alternative_names copied from metronidazole_anaerobic."])
new(id="metronidazole_wound_prophylaxis_child", name=MET_NAME, alternative_names=["Flagyl"],
    route="IV", indication=WP_IND + ": child",
    dose_mg_per_kg=[20, 20], max_single_dose_mg=1500,
    frequency="once", doses_per_day=[1, 1], duration="single dose (more than once if the surgical procedure is over 6 hours)",
    min_age_years=CHILD_MIN, max_age_years=CHILD_MAX,
    warnings=["WHO 'CHILD': 'IV 20 mg/kg once.', with penicillin G (benzylpenicillin_wound_prophylaxis_child)." + W,
              WP_HIGH + W],
    sources=[copy.deepcopy(S_WHO)],
    field_notes=[SINGLE, AGE_NOTE,
                 "max_single_dose_mg 1500 = WHO's printed ADULT prophylaxis dose used as a cap for children (drafter "
                 "choice, not printed as a child maximum; lead/vetters decide)."])
new(id="benzylpenicillin_wound_infection_adult", name="Benzylpenicillin", alternative_names=list(PEN_NAMES),
    route="IV", indication=WT_IND + ": adult",
    fixed_dose=("WHO 'ADULT' (18 and over here): 'Penicillin G ADULT: IV 1 - 5 MIU every 6 hours.' with metronidazole "
                "(metronidazole_wound_infection_adult); 'Penicillin G and metronidazole for 5-7 days provide good "
                "coverage.' 'After 2 days it is possible to use oral Penicillin: Penicillin V 2 tablets every 6 hours.' "
                "(tablet strength NOT printed - GAP)."),
    frequency="every 6 hours", doses_per_day=[4, 4], duration="5-7 days (with metronidazole) (WHO)",
    min_age_years=ADULT_MIN,
    contraindications=[PEN_ALLERGY],
    warnings=["Units are MIU (million IU), not mg." + W,
              "WHO: 'administer antibiotics via intravenous and not intramuscular route.'" + W,
              "Oral switch after 2 days: 'Penicillin V 2 tablets every 6 hours' - the tablet strength is not printed, so no "
              "mg is written here (GAP)." + W],
    seek_help=["Spreading infection, fever, or a wound that smells or turns black: see card H061 and get help."],
    sources=[copy.deepcopy(S_WHO)],
    field_notes=[SINGLE, AGE_NOTE,
                 "DROPPED (not drafted): WHO child penicillin G treatment 'CHILD: IV 100mg/kg daily divided doses (with "
                 "higher doses in severe infections),' - the page prints mg/kg for penicillin G while its other penicillin "
                 "lines are in IU, and does not say how many divided doses; asked directly, the page does not explain "
                 "the unit. Kept out of the table (GAP) until a second source settles it."])
new(id="metronidazole_wound_infection_adult", name=MET_NAME, alternative_names=["Flagyl"],
    route="IV", indication=WT_IND + ": adult",
    fixed_dose=("WHO 'ADULT' (18 and over here): metronidazole 'IV 500 mg every 8 hours (infused over 20 minutes).' with "
                "penicillin G; 'Penicillin G and metronidazole for 5-7 days provide good coverage.'"),
    adult_dose_mg=500, max_single_dose_mg=500,
    frequency="every 8 hours", doses_per_day=[3, 3], duration="5-7 days (with penicillin G) (WHO)",
    min_age_years=ADULT_MIN,
    warnings=["Infuse over 20 minutes (WHO)." + W,
              "WHO: 'administer antibiotics via intravenous and not intramuscular route.'" + W],
    sources=[copy.deepcopy(S_WHO)], field_notes=[SINGLE, AGE_NOTE, "alternative_names copied from metronidazole_anaerobic."])
new(id="metronidazole_wound_infection_child", name=MET_NAME, alternative_names=["Flagyl"],
    route="IV", indication=WT_IND + ": child",
    dose_mg_per_kg=[7.5, 7.5], max_single_dose_mg=500,
    frequency="every 8 hours", doses_per_day=[3, 3], duration="5-7 days (with penicillin G) (WHO)",
    min_age_years=CHILD_MIN, max_age_years=CHILD_MAX,
    warnings=["WHO: 'CHILD: IV 7.5 mg/kg every 8 hours.'" + W,
              "The WHO child penicillin G treatment line is NOT in this table (unit unclear on the page; GAP): get help for "
              "the penicillin part." + W],
    sources=[copy.deepcopy(S_WHO)],
    disagreements=["Same mg/kg as live metronidazole_anaerobic (Medsafe 7.5 mg/kg every 8 h, oral, anaerobic infections): "
                   "different route and use; not merged."],
    field_notes=[SINGLE, AGE_NOTE,
                 "max_single_dose_mg 500 = WHO's printed ADULT treatment dose used as a child cap (drafter choice; "
                 "lead/vetters decide)."])

DRAFT = {
    "title": ("Round 20b medicine draft (2026-12-24): append-only patches on %d live entries + %d new entries. NOT applied. "
              "Apply only after two independent vets." % (len(PATCHES), len(NEW))),
    "how_to_apply": ("'patches': find each live entry by id; 'append': add each list item to the named list field (no "
                     "'set', nothing removed). 'new_entries': add each complete entry to 'entries'."),
    "excluded": ("H261 benzodiazepine taper items (25%/2 wk, 12.5% end steps, 5-10% over 2-4 wk, 25% cap, relapse hold, "
                 "3-month reassess, stretch-stock example): excluded: controlled (library rule)."),
    "patches": PATCHES,
    "new_entries": NEW,
}

# ================================================================== VET FIXES (merger round 20b, 2026-12-24)
# FINAL = DRAFT + the lead's rulings on vetter A (R1-R8, O1-O5, O9) and vetter B (B1-B6, O1-O3, O5).
# Every quote below is copied from MED_VET_20b_A.md / MED_VET_20b_B.md (vetters re-opened the pages
# 2026-12-24) or from the draft. No number is added that is not in those files, except 0.499 (see zinc).
M = " (merger round 20b, 2026-12-24, lead ruling)"
VA = " [vetter A round 20b re-opened the page 2026-12-24; quote as returned verbatim by the fetch tool]"
VB = " [vetter B round 20b re-opened the page 2026-12-24; quote as returned verbatim by the fetch tool]"
UNVER = " [unverified: not on page re-read 2026-12-24]"
U_MSF_TWIN = "https://medicalguidelines.msf.org/viewport/ONC/english/6-2-twin-pregnancy-51417219.html"
EXPECTED_BASE_SHA256 = "39035e3a2a287820dbba8d49ab84b49fd43d3100fa3cdf2c70572bc939d59463"  # live table after the round 20a merge (8eb67db); rebased by the merger round 20b

Q_MERCK_IV = ("'treated initially with intravenous antibiotics, including one of the following: ampicillin and "
              "gentamicin; ceftriaxone; cefepime; or aztreonam (for patients with beta-lactam allergy).'")
Q_MERCK_TRIG = ("'Women who have pyelonephritis or have had more than one UTI may require suppressive therapy, usually "
                "with cephalexin (250 to 500 mg orally) or nitrofurantoin (100 mg orally) daily for the remainder of "
                "pregnancy and continuing until 4 to 6 weeks postpartum.'")
Q_MERCK_NIT = ("'contraindicated in pregnant patients at term, during labor and delivery, or when the onset of labor is "
               "imminent because hemolytic anemia in the neonate is possible.'")
Q_MERCK_G6PD = ("'Pregnant women with G6PD (glucose-6-phosphate dehydrogenase) deficiency should not take "
                "nitrofurantoin.'")
Q_MERCK_JAUN = ("'Incidence of neonatal jaundice is increased when pregnant women take nitrofurantoin during the last 30 "
                "days of pregnancy.'")
Q_MERCK_FIX = ("Pyelonephritis: " + Q_MERCK_IV + " (vetter A, verbatim); 'With clinical improvement, patients may be "
               "discharged and given oral antibiotics' 'to complete a 14-day course'. Suppressive therapy (full sentence, "
               "vetter A): " + Q_MERCK_TRIG + " Nitrofurantoin (full sentence, vetters A and B): " + Q_MERCK_NIT + " "
               + Q_MERCK_G6PD + " " + Q_MERCK_JAUN + " (vetter B). 'Full Review: Jul 2024' 'Last updated: Jul 2026'; "
               "author Jessian L. Muñoz, MD, PhD, MPH, Baylor College of Medicine. Quotes corrected by the merger round "
               "20b from the two vet files (the draft quote stitched fragments and dropped 'during labor and delivery')")

Q_STOP = ("'In the event of foetal distress, uterine hyperkinesia (more than 5 contractions in 10 minutes) or uterine "
          "hypertony (absence of uterine relaxation): stop the oxytocin.'")
Q_HIGHRISK = ("7.4.4 high-risk women: 'Prior single low transverse caesarean section.' 'Grand multiparity (5 deliveries "
              "or more).' 'Overdistended uterus.' 'These factors increase the risk of uterine rupture.'")
Q_EQUIV = "'maximum infusion rate of 30 drops/minute for 5 IU in 500 ml (i.e. 15 milli-units per minute)'"
Q_INDUCT = ("'Start at 5 drops/minute, then increase by 5 drops/minute every 30 minutes, until contractions are effective "
            "(3 to 4 contractions of more than 40 seconds in 10 minutes).'")
Q_TWIN62 = ("'If contractions have not resumed after 15 to 30 minutes, administer an escalating-dose oxytocin infusion'; "
            "'Usually 15 minutes; should not exceed 30 minutes.'; 'Never administer oxytocin for active management of the "
            "third stage of labour before the second twin is delivered.'; 'the now too large uterus'")
S_MSF_TWIN = {"source": ("MSF Essential obstetric and newborn care, '6.2 Twin pregnancy'. Same publisher as MSF ONC 7.4. "
                         "Re-opened by vetter A round 20b (2026-12-24); added by the merger round 20b"),
              "url": U_MSF_TWIN, "quote": Q_TWIN62 + VA, "tier": 1, "date": D}
NEVER_62 = ("MSF 6.2: 'Never administer oxytocin for active management of the third stage of labour before the second twin "
            "is delivered.'")

WHO_LIST = ("WHO: 'Antibiotic prophylaxis is indicated in situations or wounds at high risk to become infected such as:' "
            "'contaminated wounds, penetrating wounds, abdominal trauma, compound fractures, lacerations greater than 5 "
            "cm, wounds with devitalized tissue, high risk anatomical sites such as hand or foot. etc.'" + VA)
WHO_IV = "WHO: 'If infection is present or likely, administer antibiotics via intravenous and not intramuscular route.'"

VZ_MIN = ("CDC: 'The minimum dose is 62.5 IU (0.5 vial) for patients weighing ≤2.0 kg and 125 IU (one vial) for patients "
          "weighing 2.1–10.0 kg.' - for small patients (a different use, not pregnant women); kept as printed. Text only.")
VZ_VIAL = ("'VariZIG is supplied in 125-IU vials and should be administered intramuscularly as directed by the "
           "manufacturer.'")
VZ_TIME = ("'CDC recommends administration of VariZIG as soon as possible after exposure to the varicella-zoster virus "
           "and within 10 days.'")
VZ_IMM = ("'Evidence of immunity to varicella includes 1) documentation of age-appropriate vaccination with varicella "
          "vaccine.' (footnote opening only; the rest came back as paraphrase - GAP)")
VZ_AV = "'Antiviral therapy should be instituted immediately if signs or symptoms of varicella occur.' (no dose: GAP)"

NHS_NEW_Q = ("'Depending on your condition and how long you need to take prednisolone for, you may be given a card to "
             "carry with you.'; serious side effects: 'They're more likely if you're taking a high dose or you've been "
             "taking it for more than 2 weeks.'; 'Page last reviewed: 14 October 2026' / 'Next review due: 14 October "
             "2029'. No blue or red card, no '3 weeks' and no '40mg' on this page as re-opened (2 fetches)")
S_NHS_CQ2 = {"source": ("NHS (nhs.uk), 'Common questions about prednisolone tablets and liquid' (Page last reviewed: 14 "
                        "October 2026). Re-opened by vetter B round 20b 2026-12-24; added by the merger round 20b"),
             "url": U_NHS_CQ, "quote": NHS_NEW_Q + VB, "tier": 1, "date": D}

MIN12_NOTE = ("min_age_years 12: CHOSEN (lead ruling round 20b), copied from the existing pregnancy entries "
              "(cefalexin_cystitis_pregnancy and others); the source prints no age. Not a sourced number; a design of "
              "experiment would not help.")


def _rep(s, old, new):
    assert old in s, (old[:60], s[:120])
    return s.replace(old, new)


def _find(lst, start):
    hits = [i for i, x in enumerate(lst) if x.startswith(start)]
    assert len(hits) == 1, (start, hits)
    return hits[0]


def build_final(draft):
    f = copy.deepcopy(draft)
    f["title"] = f["title"].replace("NOT applied. Apply only after two independent vets.",
                                    "Vetted (MED_VET_20b_A/B) with the lead's rulings applied by the merger.")
    f["vet_fixes"] = ("merger round 20b 2026-12-24: A R1-R8, O1-O5, O9; B B1-B6, O1-O3, O5 (see MED_MERGE_20b.md). "
                      "Built by round20b_build.build_final(DRAFT).")
    P = {p["id"]: p["append"] for p in f["patches"]}
    N = {n["id"]: n for n in f["new_entries"]}

    # ---- NHS prednisolone (B3)
    a = P["prednisolone_allergic_inflammatory"]
    a["sources"][1]["quote"] += UNVER + " (vetter B: page now 'Page last reviewed: 14 October 2026')"
    a["sources"].append(copy.deepcopy(S_NHS_CQ2))
    i = _find(a["warnings"], "Steroid cards (NHS)")
    a["warnings"][i] = a["warnings"][i] + UNVER
    a["warnings"].append(
        "Steroid card (NHS, page reviewed 14 October 2026): 'Depending on your condition and how long you need to take "
        "prednisolone for, you may be given a card to carry with you.' Serious side effects: 'They're more likely if "
        "you're taking a high dose or you've been taking it for more than 2 weeks.'" + M)
    a["disagreements"][0] = _rep(_rep(
        a["disagreements"][0],
        "blue card after 'longer than 3 weeks' or 'more than 40mg daily'.",
        "blue card after 'longer than 3 weeks' or 'more than 40mg daily'" + UNVER + "."),
        "The 3-week figure agrees (MSF taper, NHS card); NHS adds the 40 mg daily threshold (NHS only). All kept.",
        "The NHS 3-week (blue card) line is unverified (merger round 20b), so the 3-week figure rests on MSF for now; NHS "
        "adds the 40 mg daily threshold (NHS 'how and when' page). All kept.")
    a["disagreements"].append(
        "Three thresholds for three different uses, neither ranked (merger round 20b, from vetter B): NHS 'more than 2 "
        "weeks' (serious side effects more likely; NHS page reviewed 14 October 2026); MSF longer than 3 weeks (reduce "
        "gradually); NHS 'more than a few weeks' or 'more than 40mg daily' (withdrawal side effects; NHS 'how and when' "
        "page). Different uses, so all kept.")
    i = _find(a["field_notes"], "Drafter round 20b 2026-12-24: NHS prednisolone pages")
    a["field_notes"][i] = _rep(
        a["field_notes"][i],
        "The 3-week threshold now has two publishers (MSF, NHS); the 40 mg daily threshold is NHS only.",
        "[merger round 20b: reworded] The 3-week threshold is printed by MSF; the NHS 3-week (blue card) quote was not on "
        "the common-questions page as re-opened 2026-12-24 (reviewed 14 October 2026), and the NHS 'how and when' page "
        "says 'more than a few weeks', not 3 weeks - so the 3-week figure has one confirmed publisher (MSF). The 40 mg "
        "daily threshold is NHS only.")
    a["field_notes"].append(
        "Merger round 20b 2026-12-24 (vetter B B3): the NHS 'how and when' quotes were confirmed word for word, but the "
        "fetch served a stored copy retrieved 2026-10-21 (reviewed 24 Feb 2022), so that page may also have changed. "
        "Common-questions quotes tagged unverified, not deleted (owner rule: never drop a sourced line).")

    # ---- zinc (B O2/O3): non-overlapping 6-month edge
    a = P["zinc_oral_diarrhoea_child"]
    alt = a["alternative_doses"][1]
    assert alt["label"].startswith("MSF Acute diarrhoea: under 6 months") and alt["max_age_years"] == 0.5
    alt["max_age_years"] = 0.499
    alt["when"] += ("; max age 0.499 = 'under 6 months' (merger arithmetic encoding, library convention as "
                    "vitamin_a_measles_under6m); 6 months = 0.5 years starts the 20 mg line, so the two MSF lines do "
                    "not overlap")
    a["disagreements"][0] = _rep(a["disagreements"][0], "WHO/UNICEF 10-14 days (main);",
                                 "WHO/UNICEF 10-14 days (in the duration field);")
    a["disagreements"][0] = _rep(a["disagreements"][0], "all kept, neither ranked.",
                                 "all kept, neither ranked (the duration field is not a ranking).")
    a["disagreements"].append(
        "Merger round 20b: the MSF under-6-month line now ends at 0.499 years (under 6 months, arithmetic encoding) and "
        "the MSF 20 mg line starts at 0.5 years (the printed 6 months in years), so at exactly 6 months only the 20 mg "
        "line applies. The live WHO under-6-month alternative still ends at 0.5 (live value; append-only round, not "
        "changed - open item for the lead).")

    # ---- Merck pyelonephritis patches (R2, R3, B5)
    for k in ("ceftriaxone_pyelonephritis_adult", "amoxicillin_clavulanate_pyelonephritis_40kg",
              "cefixime_pyelonephritis_adult"):
        a = P[k]
        a["sources"][0]["quote"] = Q_MERCK_FIX + FT
        a["field_notes"][0] = _rep(
            a["field_notes"][0],
            "Merck prints no drug names for the IV/oral course on the quoted lines;",
            "[merger round 20b, reworded per vetter B B5] Merck names IV options for the first treatment (ampicillin with "
            "gentamicin, ceftriaxone, cefepime, or aztreonam for beta-lactam allergy - paraphrase here; no doses on "
            "these lines, none added);")

    # ---- oxytocin PPH patches (C5, O1): twin warning tagged, MSF 6.2 added
    for k in ("oxytocin_pph_prevention", "oxytocin_pph_treatment"):
        a = P[k]
        a["warnings"][0] = a["warnings"][0] + " " + NEVER_62 + " [single publisher (MSF), not part of the Verified basis]"
        a["sources"].append(copy.deepcopy(S_MSF_TWIN))
        a["field_notes"].append(
            "Merger round 20b 2026-12-24 (vetter A C5/O1): the second-twin warning is single publisher (MSF ONC 7.4 and "
            "6.2); WHO-PPH has no such sentence (checked by vetter A). It narrows when to give the drug and adds no dose "
            "or limit, so the status is unchanged; it is not part of the Verified basis.")

    for e in N.values():
        if e["sources"][0]["url"] == U_MERCK:
            e["sources"][0]["quote"] = Q_MERCK_FIX + FT

    # ---- suppression entries (R1-R3, B1, B4, C3)
    supp_q = ("This entry is SUPPRESSIVE therapy only, given AFTER the full kidney-infection (pyelonephritis) course in "
              "pregnancy is finished, to stop it coming back - NOT treatment of an active infection. Merck: acute "
              "pyelonephritis in pregnancy is " + Q_MERCK_IV + " then oral antibiotics 'to complete a 14-day course'. "
              "Has the full course been finished, and is this to prevent a return? If yes, call again with indication "
              "set to this entry id. If the infection is active, see the pyelonephritis entries and get help.")
    supp_ind = "suppression after kidney infection (pyelonephritis) in pregnancy: suppressive therapy to 4-6 weeks after birth (Merck)"
    for k, drug in (("cefalexin_pyelonephritis_suppression_pregnancy", "cefalexin"),
                    ("nitrofurantoin_pyelonephritis_suppression_pregnancy", "nitrofurantoin")):
        e = N[k]
        e["indication"] = supp_ind + ", " + drug
        e["pregnancy_only"] = True
        e["confirm_condition"] = {"keywords": ["suppress", "prevent"], "question": supp_q,
                                  "excluded_if_any_word": ["treatment", "treat", "treating"]}
        e["fixed_dose"] = _rep(e["fixed_dose"], SUPP_FD,
                               "Merck: " + Q_MERCK_TRIG + " ('may require', 'usually': not every woman needs it.)")
        e["warnings"] = ["NOT treatment of an active kidney infection." + M] + e["warnings"]
        i = _find(e["warnings"], "Continues AFTER the birth")
        e["warnings"][i] = ("[merger round 20b: replaces the drafter's 'not pregnancy_only' line] Continues after the birth "
                            "(to 4-6 weeks postpartum, Merck). pregnancy_only is true (lead ruling, vetter A C3 / B1): "
                            "the calculator answers only with pregnant=True, and its refusal text covers pregnancy, "
                            "labour and just after giving birth - so for the postpartum weeks call with pregnant=True.")
        e["warnings"].append(
            "Different trigger on the same Merck line (a different use, labelled): 'or have had more than one UTI' - "
            "suppression after repeated bladder infections in pregnancy, not only after pyelonephritis." + M)
        e["field_notes"][1] = MIN12_NOTE + " " + e["field_notes"][1]
        e["field_notes"].append(
            "Merger round 20b 2026-12-24: confirm_condition added and pregnancy_only set true (vetter A R1/C3, vetter B "
            "B1): before this, 'pyelonephritis' or 'kidney infection' returned this low-dose suppression regimen as if it "
            "were the treatment, including for non-pregnant people. Main use renamed to start with 'suppression' (vetter "
            "A optional) so 'pyelonephritis suppression' matches. 'daily' is quoted as printed; vetter B's fetch "
            "paraphrased 'once daily' (not word for word) - doses a day stay a GAP.")
    n = N["nitrofurantoin_pyelonephritis_suppression_pregnancy"]
    n["contraindications"] = ["Merck: nitrofurantoin is " + Q_MERCK_NIT,
                              "Merck: " + Q_MERCK_G6PD,
                              "Merck: " + Q_MERCK_JAUN]
    i = _find(n["warnings"], "inference (drafter round 20b")
    n["warnings"][i] = _rep(n["warnings"][i], "switch to the cefalexin option before term.",
                            "switch to the cefalexin option before term (and so before labour and delivery).")

    # ---- oxytocin second twin (B2, R4, R5, R6, B6, O1, O2, O3)
    e = N["oxytocin_labour_second_twin"]
    e["min_age_years"] = 12
    # main use now names the condition, so "<main use>, contractions stopped" matches and confirms (library pattern)
    e["indication"] = _rep(e["indication"], "second twin: no contractions",
                           "second twin with contractions stopped: no contractions")
    e["confirm_condition"] = {
        "keywords": ["contractions stopped", "contractions have stopped", "no contractions"],
        "requires_any_word": ["twin"],
        "excluded_if_any_word": ["induction", "augmentation", "bleeding", "haemorrhage", "hemorrhage", "pph", "placenta"],
        "question": ("MSF twin row: 'No contractions 15 minutes after the birth of first twin' (MSF 6.2: 'If contractions "
                     "have not resumed after 15 to 30 minutes'). Before giving: 'Verify that presentation is vertical (not "
                     "transverse).' Is the FIRST twin born, is a SECOND twin still inside in a vertical (head or breech) "
                     "position, and have contractions not come back? If yes, call again with indication set to this "
                     "entry id. Bleeding after birth is a different use (oxytocin_pph_treatment).")}
    e["fixed_dose"] = _rep(e["fixed_dose"], "MAXIMUM: the twin row prints none;",
                           "MAXIMUM: the twin row prints none of its own; inference: it says 'As for labour induction', "
                           "so the induction ceiling applies;")
    e["fixed_dose"] = _rep(e["fixed_dose"],
                           "(and there increases 'by 5 drops/minute every 30 minutes')",
                           "(induction row in full: " + Q_INDUCT + ")")
    i = _find(e["warnings"], "STOP the infusion")
    e["warnings"][i] = "STOP (MSF 7.4, full sentence): " + Q_STOP + VA
    i = _find(e["warnings"], "Two different printed maxima")
    e["warnings"][i] = _rep(e["warnings"][i], " Which women MSF counts as high-risk was not read (GAP).",
                            " " + Q_HIGHRISK + VA + " [gap closed, merger round 20b]")
    e["warnings"].insert(i, "inference (merger round 20b, vetter A R5; no new number): the twin row says 'As for labour "
                            "induction', and the induction row says 'Do not exceed 60 drops/minute.', so the 60 "
                            "drops/minute induction ceiling applies to the second-twin infusion. The 30 drops/minute "
                            "figure is for high-risk women (7.4.4), a different group.")
    e["warnings"].append(NEVER_62 + M)
    e["warnings"].append("Drops and milliunits: the only printed link is " + Q_EQUIV + " (MSF 7.4.4). Text only: no "
                         "drops-per-ml figure is derived (it would be a new number); drop factor not printed (GAP)." + M)
    e["warnings"].append(
        "GAP (not inferred): MSF 7.4.4 lists 'Overdistended uterus.' as high-risk (30 drops/minute), and MSF 6.2 speaks "
        "of 'the now too large uterus' after the first twin. Whether a twin uterus counts under 7.4.4 is NOT printed: "
        "both lines are carried side by side, no rate is concluded (vetters A O3 / B B6).")
    e["sources"].append(copy.deepcopy(S_MSF_TWIN))
    e["sources"][0]["quote"] = _rep(
        e["sources"][0]["quote"],
        "Stop: 'uterine hyperkinesia (more than 5 contractions in 10 minutes)' (rest of the stop sentence paraphrase: "
        "stop for foetal distress, hyperkinesia or hypertony).",
        "Stop (full sentence, vetters A and B): " + Q_STOP + " " + Q_HIGHRISK + ". Induction row in full: " + Q_INDUCT)
    e["disagreements"][0] = _rep(e["disagreements"][0], "the twin row prints no maximum.",
                                 "the twin row prints no maximum of its own but says 'As for labour induction' (inference: "
                                 "the 60 drops/minute ceiling applies).")
    e["disagreements"].append(
        "Wait before starting, same use and same quantity, one publisher (MSF), neither ranked (lead ruling): MSF 7.4 "
        "twin row 'No contractions 15 minutes after the birth of first twin'; MSF 6.2 'If contractions have not resumed "
        "after 15 to 30 minutes' and 'Usually 15 minutes; should not exceed 30 minutes.' Note: 15 minutes is in both "
        "(7.4 uses it as the trigger, 6.2 as the usual time), and 6.2 sets 30 minutes as the outer limit.")
    e["field_notes"].append(MIN12_NOTE)
    e["field_notes"].append(
        "Merger round 20b 2026-12-24: confirm_condition (vetter B B2): before this, 'labour' or 'no second twin' "
        "returned this rising-rate infusion. Status stays Provisional (one publisher, MSF ONC 7.4 and 6.2). Sources now "
        "2 MSF pages (same publisher).")

    # ---- VZIG (R8, O4, B O1)
    e = N["varicella_zoster_immune_globulin_pregnancy"]
    e["min_age_years"] = 12
    i = _find(e["warnings"], "CDC's minimum dose line")
    e["warnings"][i] = VZ_MIN + VA
    e["warnings"] += ["CDC: " + VZ_VIAL + VA, "CDC: " + VZ_TIME + VA, "CDC: " + VZ_AV + VA]
    e["contraindications"][0] = _rep(e["contraindications"][0],
                                     "evidence of immunity is not defined on the quoted lines (GAP).",
                                     "evidence of immunity: CDC footnote " + VZ_IMM + VA)
    e["sources"][0]["quote"] += (" Merger round 20b, from vetter A: " + VZ_MIN.split(" - ")[0] + " " + VZ_VIAL + " "
                                 + VZ_TIME + " " + VZ_IMM + " " + VZ_AV + VA)
    e["field_notes"].append(MIN12_NOTE)

    # ---- WHO wound (R7, O5)
    for k in ("benzylpenicillin_wound_prophylaxis_adult", "benzylpenicillin_wound_prophylaxis_child",
              "metronidazole_wound_prophylaxis_adult", "metronidazole_wound_prophylaxis_child"):
        e = N[k]
        i = _find(e["warnings"], "WHO: 'Antibiotic prophylaxis is indicated")
        e["warnings"][i] = WHO_LIST + M
    for e in N.values():
        if e["sources"][0]["url"] == U_WHO_WOUND:
            e["sources"][0]["quote"] = _rep(
                e["sources"][0]["quote"],
                "(list returned as paraphrase: contaminated wounds, penetrating wounds, abdominal trauma, compound "
                "fractures, lacerations greater than 5 cm, wounds with devitalized tissue, high-risk sites such as hand or "
                "foot).",
                "'contaminated wounds, penetrating wounds, abdominal trauma, compound fractures, lacerations greater than "
                "5 cm, wounds with devitalized tissue, high risk anatomical sites such as hand or foot. etc.' (verbatim, "
                "vetter A round 20b).")
            e["sources"][0]["quote"] = _rep(e["sources"][0]["quote"],
                                            "'administer antibiotics via intravenous and not intramuscular route.'",
                                            WHO_IV[5:] + " (full line, vetter A)")
    for k in ("benzylpenicillin_wound_infection_adult", "metronidazole_wound_infection_adult"):
        e = N[k]
        i = _find(e["warnings"], "WHO: 'administer antibiotics via")
        e["warnings"][i] = WHO_IV + VA
    wq = ("This is ONE dose of IV prophylaxis for a wound at HIGH risk of infection (WHO Protocol 3), not treatment and "
          "not prophylaxis for anything else. " + WHO_LIST + " Is there such a wound or injury, not yet infected? If "
          "yes, call again with indication set to this entry id. If already infected: "
          "metronidazole_wound_infection_adult / _child.")
    for k in ("metronidazole_wound_prophylaxis_adult", "metronidazole_wound_prophylaxis_child"):
        e = N[k]
        e["confirm_condition"] = {"keywords": ["wound", "injur", "laceration", "fracture", "trauma"],
                                  "requires_any_word": ["wound", "wounds", "injury", "injuries", "injured", "laceration",
                                                        "lacerations", "fracture", "fractures", "trauma"],
                                  "question": wq}
        e["field_notes"].append(
            "Merger round 20b 2026-12-24 (vetter B O5, lead ruling): confirm_condition added so 'metronidazole' + "
            "'prophylaxis' with no wound named no longer returns this IV dose; a wound or injury word (or the entry id) "
            "is needed.")
    return f


FINAL = build_final(DRAFT)


# ================================================================== apply + validate (never writes the live table)
ALLOWED_PATCH_KEYS = {"id", "append"}


def shape_errors(draft):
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
            errs.append("%s: round 20b is append-only; keys not allowed: %s" % (p["id"], bad))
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
            cur = e.get(k)
            if cur is None and k not in e:
                e[k] = []
            elif not isinstance(cur, list):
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
    out = []
    T = {e["id"]: e for e in tmp["entries"]}
    for old in live_t["entries"]:
        new_e = T.get(old["id"])
        if new_e is None:
            out.append((old["id"], "<entry>", "MISSING")); continue
        for k in set(old) | set(new_e):
            ov, nv = old.get(k, "<absent>"), new_e.get(k, "<absent>")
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
        if str(n.get("fixed_dose") or "").lower().startswith("adult"):
            errs.append("%s: fixed_dose must not start with 'adult'" % n["id"])
        urls = {s["url"] for s in n["sources"]}
        for a in n.get("alternative_doses", []):
            if a["source_url"] not in urls:
                errs.append("%s: alternative source_url not among sources" % n["id"])
        # single publisher = one host (merger round 20b: the twin entry carries two MSF pages)
        if len({urlparse(u).netloc for u in urls}) != 1:
            errs.append("%s: expected exactly one publisher (single host)" % n["id"])
    if len(tmp["entries"]) != len(live_t["entries"]) + len(draft.get("new_entries", [])):
        errs.append("entry count wrong")
    errs += ["live value changed: %s %s (%s)" % c for c in live_changes(live_t, tmp)]
    return errs, tmp


# ------------------------------------------------------------------ calculator runs on a temp copy
CALC = [  # (medicine, age, weight, indication, pregnant)
    ("prednisolone", 30, 70, "prednisolone_allergic_inflammatory", None),
    ("zinc", 2, 12, "diarrhoea", None),
    ("zinc", 0.3, 6, "diarrhoea", None),
    ("povidone iodine", 30, 70, "burn dressing change", None),
    ("povidone iodine", 0.02, 3.2, "burn dressing change", None),
    ("silver sulfadiazine", 0.1, 4.5, "burns", None),
    ("silver sulfadiazine", 0.3, 6, "burns", None),
    ("silver sulfadiazine", 30, 70, "burns", None),
    ("oxytocin", 28, 70, "second twin", True),
    ("oxytocin", 28, 70, "second twin", None),
    ("oxytocin", 28, 70, "heavy bleeding after birth", True),
    ("oxytocin", 28, 70, None, True),
    ("cefalexin", 28, 70, "cefalexin_pyelonephritis_suppression_pregnancy", True),
    ("cefalexin", 28, 70, "cefalexin_pyelonephritis_suppression_pregnancy", False),
    ("nitrofurantoin", 28, 70, "nitrofurantoin_pyelonephritis_suppression_pregnancy", True),
    ("cefalexin", 28, 70, "bladder infection", True),
    ("VariZIG", 28, 70, "chickenpox exposure", True),
    ("VariZIG", 28, 70, "chickenpox exposure", None),
    ("Benzylpenicillin", 30, 70, "wound at high risk of infection", None),
    ("Benzylpenicillin", 8, 25, "wound at high risk of infection", None),
    ("Benzylpenicillin", 0.02, 3.5, "wound at high risk of infection", None),
    ("Benzylpenicillin", 30, 70, "wound infection", None),
    ("Benzylpenicillin", 8, 25, "wound infection", None),
    ("Benzylpenicillin", 30, 70, "leptospirosis", None),
    ("metronidazole", 30, 70, "wound at high risk of infection", None),
    ("metronidazole", 8, 25, "wound at high risk of infection", None),
    ("metronidazole", 16, 90, "wound at high risk of infection", None),
    ("metronidazole", 30, 70, "wound infection", None),
    ("metronidazole", 8, 25, "wound infection", None),
    ("metronidazole", 16, 80, "wound infection", None),
    ("metronidazole", 8, 25, "anaerobic infections", None),
    ("ceftriaxone", 28, 70, "ceftriaxone_pyelonephritis_adult", True),
]


def calc_results(tmp, calls):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "out=[]\nfor m,a,w,i,p in json.loads(sys.argv[1]):\n"
                "    out.append(drug_dose(m, a, w, indication=i, pregnant=p, weight_unit='kg'))\n"
                "print(json.dumps(out, ensure_ascii=False, default=str))\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(calls)], env=env, capture_output=True, text=True)
        if p.returncode != 0:
            raise RuntimeError(p.stderr)
        return json.loads(p.stdout.strip().splitlines()[-1])


def calc_run(tmp):
    lines = []
    for (m, a, w, i, p), r in zip(CALC, calc_results(tmp, CALC)):
        keep = {k: r.get(k) for k in ("id", "error", "fixed_dose", "dose_text", "pregnancy_warning") if r.get(k) is not None}
        if r.get("confirm"):
            keep["confirm"] = [c["id"] for c in r["confirm"]]
        if r.get("choose"):
            keep["choose"] = [c["use"][:70] for c in r["choose"]]
        for k in ("dose_mg", "daily_mg", "arithmetic", "not_for_this_person"):
            if r.get(k) is not None:
                keep[k] = r[k]
        alts = [(b.get("label", "")[:70], b.get("applies")) for b in (r.get("other_doses") or [])]
        lines.append("%s | age %s | %s kg | %r | preg=%s" % (m, a, w, i, p))
        lines.append("   -> " + json.dumps(keep, ensure_ascii=False)[:600])
        lines.append("   alts: %s" % alts)
    return "\n".join(lines) + "\n"


def dump(obj, path):
    json.dump(obj, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    h0 = hashlib.sha256(open(LIVE_REAL, "rb").read()).hexdigest()
    pre = []
    hb = hashlib.sha256(open(LIVE_PATH, "rb").read()).hexdigest()
    if hb != EXPECTED_BASE_SHA256:
        pre.append("base table sha256 %s is not the expected %s (rebase the patch)" % (hb[:16], EXPECTED_BASE_SHA256[:16]))
    _norm = lambda o: json.dumps(json.loads(json.dumps(o, ensure_ascii=False)), sort_keys=True)
    if "--validate-only" in sys.argv:
        draft = json.load(open(FINAL_PATH, encoding="utf-8"))
        if _norm(json.load(open(OUT_PATH, encoding="utf-8"))) != _norm(DRAFT):
            pre.append("stored round20b_draft.json differs from the DRAFT this script builds")
        if _norm(draft) != _norm(FINAL):
            pre.append("stored round20b_final_patch.json differs from build_final(DRAFT)")
    else:
        draft = FINAL
        if "--calc-run" not in sys.argv:
            dump(DRAFT, OUT_PATH)
            dump(FINAL, FINAL_PATH)  # merger round 20b: final = DRAFT + vet fixes (build_final)
            print("wrote", OUT_PATH, "and", FINAL_PATH)
    errs, tmp = check(LIVE, draft)
    errs = pre + errs
    print("%d patches, %d new entries; validate() on base+round20b temp copy (base %s): %s" % (
        len(draft["patches"]), len(draft.get("new_entries", [])), os.path.basename(LIVE_PATH),
        "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    na = sum(len(v) for p in draft["patches"] for v in p["append"].values())
    print("appended list items on live entries: %d; live values changed: 0 required" % na)
    if tmp is not None and "--calc-run" in sys.argv:
        out = calc_run(tmp)
        hdr = ("# round20b_calc_run.txt - calculator (calc_safety.drug_dose) on a TEMP copy: base %s + round20b_draft.json "
               "(%d patches, %d new entries). Live table not written. %s\n\n" % (
                   os.path.basename(LIVE_PATH), len(draft["patches"]), len(draft["new_entries"]), D))
        open(CALC_PATH, "w", encoding="utf-8").write(hdr + out)
        print("wrote", CALC_PATH)
    assert hashlib.sha256(open(LIVE_REAL, "rb").read()).hexdigest() == h0, "live table changed!"
    print("live drug_doses.json NOT written (sha256 %s unchanged)." % h0[:16])
    sys.exit(1 if errs else 0)
