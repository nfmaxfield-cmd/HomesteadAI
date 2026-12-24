# round 19 merge (2026-12-24): drug_dose calls on the live module name weight_unit='kg' (round19_migrate_tests.py)
"""Round 20a medicine DRAFTER build script (2026-12-24). STAGING ONLY - NOT merged, NOT vetted.

Brief: the "2026-12-24 dose items moved off cards" items in tools/data/MEDICINE_NEEDS.md for cards H472 (sexual
violence care), H464 (anaphylaxis / steroid emergency) and H084 (pneumonia). See MED_DRAFT_20a.md for every quote.

 1. APPEND-ONLY patches (only 'id' + 'append'; 0 live values change):
    - levonorgestrel_emergency_contraception: WHO/UNFPA/UNHCR CMR 2020 and MSF 2014 sexual-violence protocol as
      new sources for the 2-hour vomiting re-dose and the double dose with enzyme inducers (both already live).
    - tetanus_vaccine_wound_7plus: CMR 2020 (dose 2 at 4 weeks, dose 3 at 6 months to 1 year; table 3.2 wound rule;
      vaccinate at once whatever the delay) and MSF 2014 (TV1-TV5); disagreement with the live MSF Clinical
      guideline TV4/TV5 intervals.
    - amoxicillin_severe (child): course lengths; MSF 'Pneumonia in children under 5' (content updated April 2026)
      now prints a different outpatient dose - added as a TEXT-ONLY alternative + disagreement (lead decides).
    - amoxicillin_severe_adult: course-length warning from the live MSF quote (no new number).
 2. NEW entries (Provisional):
    - tenofovir_lamivudine_hiv_pep: TDF/3TC 300/300 mg once daily for 28 days, over 10 years and over 30 kg
      (WHO CMR 2020 Annex 9 + MSF 2014 agree); CDC HIV Nexus for the 72 h window / 28 days / pregnancy.
    - dolutegravir_hiv_pep: 50 mg once daily from 20 kg (CMR Annex 9 only).
    - hepatitis_b_vaccine_under20 / hepatitis_b_vaccine_20plus: Engerix-B label volumes and schedule; CMR and
      MSF 2014 schedules shown as disagreements.
    - prednisolone_sick_day_under10mg: UHS NHS steroid leaflet (Oct 2025) row for a usual dose under 10 mg and the
      30-minute vomiting re-dose. Other rows were only paraphrased by the fetch tool -> not drafted (GAP).
 Not patched: epinephrine_im_anaphylaxis_* (repeat timing already live: MSF 5 min, FDA 5-10 min, DBL 10 min;
 their field_notes are strings, so an append is not possible without a 'set').

  python3 round20a_build.py                  # write round20a_draft.json + round20a_final_patch.json, validate
  python3 round20a_build.py --validate-only  # check the stored draft equals the build
  python3 round20a_build.py --calc-run       # apply to a temp copy and write round20a_calc_run.txt
ROUND20A_BASE=<path> picks the base table (default live). NEVER writes the live table; asserts its hash unchanged.
"""
import json, os, sys, copy, tempfile, subprocess, hashlib

D = "2026-12-24"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
LIVE_REAL = os.path.join(HERE, "..", "drug_doses.json")
LIVE_PATH = os.environ.get("ROUND20A_BASE") or LIVE_REAL
OUT_PATH = os.path.join(HERE, "round20a_draft.json")
FINAL_PATH = os.path.join(HERE, "round20a_final_patch.json")
CALC_PATH = os.path.join(HERE, "round20a_calc_run.txt")
W = " (drafter round 20a, 2026-12-24)"
FT = (" [fetch-tool output: the drafter asked for short exact quotes; the fetch tool returns a model answer, not raw "
      "page text - vetters re-open]")

LIVE = json.load(open(LIVE_PATH, encoding="utf-8"))
E = {e["id"]: e for e in LIVE["entries"]}

# ------------------------------------------------------------------ sources read this round (MED_DRAFT_20a.md)
UCMR = "https://emergency.unhcr.org/sites/default/files/2024-01/CMR-IPV-protocols%20(humanitarian).pdf"
UMSF14 = ("https://anesthesiologist.msf.org/sites/default/files/imce/GAS/Gynecologue/"
          "164211%20En_Med%20Protocol%20Sex%20Violence_2014.pdf")
UCDC = "https://www.cdc.gov/hivnexus/hcp/pep/index.html"
UENG = "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2ec65f7e-4aa2-4b41-b578-885ea59d6e9d"
UUHS = ("https://www.uhs.nhs.uk/Media/UHS-website-2019/Patientinformation/Medicinestherapiesandanaesthetics/"
        "Your-steroid-medication-and-emergency-card-3997-PIL.pdf")
UMSFP = "https://medicalguidelines.msf.org/viewport/CG/english/pneumonia-in-children-under-5-years-of-age-16689531.html"

CMR_NAME = ("WHO/UNFPA/UNHCR, 'Clinical management of rape and intimate partner violence survivors: developing "
            "protocols for use in humanitarian settings' (2020), copy hosted by UNHCR Emergency Handbook (credited to "
            "WHO under the owner's document-library rule, 2026-12-24); search returned cms.emergency.unhcr.org, which "
            "redirected (302, same domain) to this URL. Read in 4 fetches")
MSF14_NAME = ("MSF (Medecins Sans Frontieres), 'Medical protocol for sexual violence care' (2014), English, hosted on "
              "anesthesiologist.msf.org (MSF's own site). Read in 1 fetch")
CDC_NAME = "CDC HIV Nexus, 'Clinical Guidance for PEP' (cdc.gov). Read in 1 fetch; prints no mg doses"
ENG_NAME = ("DailyMed (US NLM), ENGERIX-B hepatitis B vaccine (recombinant) label, GlaxoSmithKline, 'Revised: 5/2026'. "
            "Read in 1 fetch")
UHS_NAME = ("University Hospital Southampton NHS FT, 'Your steroid medication and emergency card' (leaflet 3997, "
            "'Version 1. Published October 2025. Due for review October 2028.'). Read in 2 fetches")
MSFP_NAME = ("MSF Clinical guidelines, 'Pneumonia in children under 5 years of age' ('Content updated: April 2026', "
             "'Published: December 2026'). Read in 1 fetch")


def src(name, url, quote, tier=1):
    return {"source": name, "url": url, "quote": quote + FT, "tier": tier, "date": D}


# verbatim strings (as returned by the fetch tool)
Q_CMR_EC = ("Part 3, Step 5, 'Instructions for taking emergency contraception pills': \"If she vomits within 2 hours "
            "after taking EC pills, she should return for another dose as soon as possible.\" \"If the patient had been "
            "taking one of these medications before the rape, she will need to take a double dose of EC pills.\" (the "
            "same bullet names \"enzyme-inducing medications (e.g. rifampicin or efavirenz)\"; full sentence over the "
            "tool's quote limit). Annex: \"Single-dose 1.5 mg LNG (or 2 x 0.75 mg LNG tablets)\", \"within 120 hours "
            "after the incident\".")
Q_MSF14_EC = ("\"if the woman vomits within 2 hours after taking ECP, she should take another dose\"; \"A double dose "
              "of EC is recommended (3 mg levonorgestrel)\" with \"ARVs like efavirenz (EFZ) or rifampicin\".")
Q_CMR_TET = ("Part 3, Step 5 'Prevent tetanus': \"second dose at 4 weeks, third dose at 6 months to 1 year\". \"If she "
             "has not been fully vaccinated, vaccinate immediately, no matter how long it has been since the "
             "incident.\" \"Tetanus usually has an incubation period of 3-21 days, but it can be many months.\" Table "
             "3.2 (cells as extracted): \"3 or more doses No, unless last dose > 10 years ago\" (clean/minor wound); "
             "\"No, unless last dose > 5 years ago\" (all other wounds); footnote \"For persons 7 years and older, Td is "
             "preferred to tetanus toxoid alone.\" (Uncertain or fewer than 3 doses: TT yes; TIG for all other wounds - "
             "the tool reconstructed these rows from garbled cells, not verbatim.)")
Q_MSF14_TET = "\"TV1 Day 0\", \"TV2 4 weeks after TV1\", \"TV3 6 months after TV2\", \"TV4 1 year after TV3\", \"TV5 1 year after TV4\"."
Q_CMR_PEP = ("Part 3, Step 5: \"should be started as soon as possible and up to 72 hours after possible exposure to "
             "HIV\"; \"The medication needs to be taken for 28 days, either once or twice daily depending on the "
             "regimen used.\" Annex 9: \"PEP for adults and adolescents over 10 years (over 30 kg)\"; table cells "
             "\"300 mg/300 mg 1 tablet once daily 28 days\" (the fetch tool named this row lamivudine plus tenofovir - "
             "name association is fetch-tool summary; MSF 2014 prints 'TDF*/3TC' with the same strength); \"Pregnancy "
             "is not a contraindication to PEP.\"; \"Dolutegravir 50 mg can be used once daily from 20 kg.\"; \"Duration "
             "for PEP for children: 28 days\". Child weight-band rows (zidovudine/lamivudine with lopinavir/ritonavir "
             "or dolutegravir) were NOT returned verbatim -> not drafted.")
Q_MSF14_PEP = ("\"PEP should be started at the earliest opportunity within the first 72 hours\"; \"PEP for 28 days\"; "
               "\"TDF*/3TC\", \"300 mg/300 mg 1 tablet x 1/day\", \"atazanavir/ritonavir\", \"300 mg/100 mg 1 tablet x "
               "1/day\"; \"patients should ideally be re-tested after 3 months\". PEP in pregnancy: not printed in the "
               "part read.")
Q_CDC_PEP = ("\"Start PEP as soon as possible, ideally within 24 hours and no later than 72 hours after exposure.\" "
             "\"Prescribe a 28-day course of a three-drug antiretroviral regimen for all people starting PEP.\" Preferred: "
             "\"bictegravir (BIC)/emtricitabine (FTC)/tenofovir alafenamide (TAF)\"; \"dolutegravir (DTG)\" (mg doses "
             "NOT printed). \"The preferred PEP regimens remain the same during pregnancy.\" \"facilitates follow-up HIV "
             "testing at 4-6 weeks and 12 weeks.\"")
Q_CMR_HBV = ("Part 3, Step 5 'Prevent hepatitis B' and Table 3.3: \"Give the vaccine intramuscularly in the deltoid "
             "region of the arm.\" \"A vaccine without hepatitis B immunoglobulin (HBIG) can be used.\" \"1st dose of "
             "vaccine: at first visit\"; \"2nd dose: 1-2 months after the first dose (or at the 3-month follow-up visit* "
             "if not done earlier)\"; \"3rd dose: 4-6 months after the first dose\"; started but incomplete: \"Complete "
             "the series as scheduled\"; \"Yes, completed series of hepatitis B vaccinations\" -> \"No need to "
             "re-vaccinate\". Dose volume: not printed.")
Q_MSF14_HBV = ("\"HBs1 Day 0\", \"HBs2 7 days after HBs1\", \"HBs3 4 weeks after HBs2\", \"HBs4 12 months after "
               "HBs3\"; \"IM injection\" into the deltoid (adults and older children - tool paraphrase). Volume: not "
               "printed.")
Q_ENG = ("Birth through 19 years: \"A series of 3 doses (0.5 mL each) on a 0-, 1-, 6-month schedule.\" \"0.5 mL (10 "
         "mcg) prefilled TIP-LOK syringes\". Adults 20 and older: \"A series of 3 doses (1 mL each) on a 0-, 1-, "
         "6-month schedule.\" \"1 mL (20 mcg) single-dose vials and prefilled TIP-LOK syringes\". Alternate schedules "
         "printed: \"0, 1, 2, 12 months\"; \"0, 12, 24 months\" (age groups not quoted verbatim); \"an additional dose "
         "at 12 months is recommended for prolonged maintenance of protective titers.\" \"Administer ENGERIX-B "
         "intramuscularly.\" \"ENGERIX-B should not be administered in the gluteal region.\" Contraindication: "
         "\"Severe allergic reaction (e.g., anaphylaxis)\" after \"a previous dose of any hepatitis B-containing "
         "vaccine,\" or to \"any component of ENGERIX-B, including yeast.\" Pregnancy: \"There are no adequate and "
         "well-controlled studies of ENGERIX-B in pregnant women in the U.S.\" \"Available data do not suggest an "
         "increased risk of major birth defects and miscarriage.\" \"Store refrigerated between 2 and 8 C (36 and 46 "
         "F).\" \"Do not freeze; discard if product has been frozen.\" No 0-7-21-day schedule on the page.")
Q_UHS = ("\"Increase your steroid dose as per the steroid dosage guidance in the table below until you feel better.\" "
         "Table row (prednisolone, usual dose under 10mg - row label as given by the tool): \"Take 5mg twice daily "
         "(morning and evening).\" \"If you vomit or have diarrhoea within 30 minutes of taking your steroid "
         "medication\" ... \"You will need to take another dose of your steroids straight away.\" \"If you continue to "
         "experience mild vomiting or diarrhoea, you should seek medical advice from NHS 111.\" \"If the vomiting or "
         "diarrhoea is severe, you should call 999 or go to your nearest emergency department.\" \"You can return to "
         "your usual steroid dose once you have recovered from your illness\". Dental: \"take an additional 5mg "
         "prednisolone or 20mg hydrocortisone one hour before your procedure.\" Crisis signs: \"dizziness or "
         "light-headedness\", \"confusion or drowsiness\", \"low blood pressure\"; crisis \"usually treated with steroid "
         "injections (usually hydrocortisone).\" Card threshold for regular steroids: \"40mg prednisolone or more\" "
         "(also \"120mg hydrocortisone or more\", \"4mg dexamethasone or more\"). Other table rows (prednisolone 10 mg or "
         "more, hydrocortisone, dexamethasone) and the illness list for the table were returned ONLY as paraphrase -> "
         "not used.")
Q_MSFP = ("\"amoxicillin PO: 40 to 45 mg/kg (max. 1 g) 2 times daily for 5 days\" (outpatient, \"Treat as outpatient, "
          "unless there is an indication to admit for inpatient care\"); severe: \"ampicillin slow IV: 50 mg/kg (max. 1 "
          "g) every 8 hours\", \"switch to amoxicillin/clavulanic acid (co-amoxiclav) PO\", \"complete a total of 5 to 7 "
          "days of treatment\"; \"Reassess all children if there is no clinical improvement after 48-72 hours of "
          "treatment\". Age groups printed: \"Neonates under 1 month\", \"Infants 1 to < 6 months\", \"Children 6 months "
          "to 15 years\" (the fetch did not tie the outpatient line to one group). 'Under 2 months / 2 months to 5 "
          "years' wording: not printed in this version.")

S_CMR_EC = src(CMR_NAME, UCMR, Q_CMR_EC)
S_MSF14_EC = src(MSF14_NAME, UMSF14, Q_MSF14_EC)
S_CMR_TET = src(CMR_NAME, UCMR, Q_CMR_TET)
S_MSF14_TET = src(MSF14_NAME, UMSF14, Q_MSF14_TET)
S_CMR_PEP = src(CMR_NAME, UCMR, Q_CMR_PEP)
S_MSF14_PEP = src(MSF14_NAME, UMSF14, Q_MSF14_PEP)
S_CDC_PEP = src(CDC_NAME + " (supports window, 28-day course, three drugs, pregnancy and testing only; no mg)", UCDC, Q_CDC_PEP)
S_CMR_HBV = src(CMR_NAME + " (schedule only; no volume)", UCMR, Q_CMR_HBV)
S_MSF14_HBV = src(MSF14_NAME + " (schedule only; no volume)", UMSF14, Q_MSF14_HBV)
S_ENG = src(ENG_NAME, UENG, Q_ENG)
S_UHS = src(UHS_NAME, UUHS, Q_UHS)
S_MSFP = src(MSFP_NAME, UMSFP, Q_MSFP)

PATCHES = []


def patch(eid, **append):
    assert eid in E, eid
    PATCHES.append({"id": eid, "append": append})


# ------------------------------------------------------------------ 1. patches
patch("levonorgestrel_emergency_contraception",
      sources=[S_CMR_EC, S_MSF14_EC],
      strengths=["0.75 mg tablet: 2 x 0.75 mg tablets = one 1.5 mg dose (WHO CMR 2020 Annex: 'Single-dose 1.5 mg LNG "
                 "(or 2 x 0.75 mg LNG tablets)')" + W],
      warnings=["After rape (WHO CMR 2020; MSF 2014 sexual-violence protocol): vomited within 2 hours -> another dose as "
                "soon as possible; enzyme-inducing medicines (e.g. rifampicin, efavirenz) taken before the rape -> double "
                "dose (MSF 2014: 3 mg levonorgestrel). Same rules as the live MSF Essential Drugs line." + W],
      field_notes=["[drafter round 20a 2026-12-24] Card H472 items 'EC vomiting re-dose' and 'enzyme-inducer double "
                   "dose' moved here. Two more publishers' documents opened (WHO/UNFPA/UNHCR CMR 2020; MSF 2014 "
                   "protocol): both print the 2-hour re-dose and the double dose, agreeing with the live MSF ED and WHO "
                   "SmPC doubling. CMR 'within 120 hours' agrees with MSF. No live value changed; status stays "
                   "Provisional (the chosen lower age 10 is unchanged)."])

patch("tetanus_vaccine_wound_7plus",
      sources=[S_CMR_TET, S_MSF14_TET],
      warnings=["After rape or sexual violence (WHO CMR 2020): any break in skin or mucosa - if not fully vaccinated, "
                "vaccinate immediately, no matter how long it has been since the incident; second dose at 4 weeks, "
                "third dose at 6 months to 1 year. Table 3.2 uses the same 10-year (clean/minor) and 5-year (other "
                "wounds) rule as CDC/MSF; for 7 years and older Td is preferred to tetanus toxoid alone." + W],
      disagreements=["Tetanus series intervals, same use (unvaccinated adult/adolescent): MSF Clinical guidelines (live) "
                     "TV2 4 weeks after TV1, TV3 6 months-1 year after TV2, TV4 1-5 years after, TV5 1-10 years after; "
                     "MSF 2014 sexual-violence protocol TV3 '6 months after TV2', TV4 '1 year after TV3', TV5 '1 year "
                     "after TV4'; WHO CMR 2020 dose 2 at 4 weeks, dose 3 at 6 months to 1 year; WHO PQ Boostrix 1 and 6 "
                     "months; CDC 3 doses. All agree on dose 2 at about 4 weeks; later intervals differ. All shown, not "
                     "ranked (MSF 2014 is the older MSF document)." + W],
      field_notes=["[drafter round 20a 2026-12-24] Card H472 tetanus schedule moved here. Added WHO CMR 2020 and MSF 2014 "
                   "as sources. Live status (Verified) is not touched by this append-only patch; the new sources add a "
                   "schedule disagreement only, no new dose amount."])

MSF_NEW_ALT = {
    "label": "MSF 'Pneumonia in children under 5' (content updated April 2026): outpatient amoxicillin - TEXT ONLY",
    "when": ("pneumonia treated as outpatient (no indication to admit). Age group: the page lists 'Neonates under 1 "
             "month', 'Infants 1 to < 6 months', 'Children 6 months to 15 years'; the fetch did not tie this line to one "
             "group - re-open before use. Text only (no calculated amount): drafter choice, because the age group is "
             "not confirmed."),
    "dose_mg_per_kg": None, "frequency": "2 times daily", "max_single_dose_mg": None, "max_daily_mg": None,
    "max_daily_mg_per_kg": None, "duration": "5 days (MSF)",
    "fixed_dose": "amoxicillin PO: 40 to 45 mg/kg (max. 1 g) 2 times daily for 5 days (MSF, April 2026 text)",
    "source_url": UMSFP,
    "quote": "\"amoxicillin PO: 40 to 45 mg/kg (max. 1 g) 2 times daily for 5 days\"" + FT,
    "min_age_years": None, "max_age_years": None, "min_weight_kg": None, "max_weight_kg": None,
    "covers_outside_main": False, "doses_per_day": [2, 2]}

patch("amoxicillin_severe",
      sources=[S_MSFP],
      alternative_doses=[MSF_NEW_ALT],
      warnings=["Course length (not a dose amount): MSF under-5 page (April 2026) outpatient 5 days; severe pneumonia "
                "started on IV ampicillin, then co-amoxiclav by mouth: 'complete a total of 5 to 7 days of treatment'; "
                "reassess if no improvement after 48-72 hours (then MSF adds azithromycin). Live alternatives: MSF 5 "
                "days (2026-12-17 read), Solomon Islands STM 7 days; US label prints no length. WHO pocket book 3 vs 5 "
                "days (non-HIV vs HIV settings) and MedlinePlus adult 3-5 days were NOT re-opened this round (GAP)." + W],
      disagreements=["MSF child pneumonia dose changed between reads: live alternative (vetter B 2026-12-17) 'amoxicillin "
                     "PO: 30 mg/kg 3 times daily for 5 days' (MSF 'high dosage'); MSF under-5 page re-opened 2026-12-24 "
                     "('Content updated: April 2026', 'Published: December 2026') prints '40 to 45 mg/kg (max. 1 g) 2 "
                     "times daily for 5 days'. Both kept (owner rule: never drop a sourced figure); the newer page text "
                     "is a text-only alternative. Lead/vetters: re-open both MSF pages and decide whether the 2026-12-17 "
                     "line is superseded." + W],
      field_notes=["[drafter round 20a 2026-12-24] Card H084 'course-length' and 'course-length-msf' items moved here. "
                   "The entry 'duration' field is null and cannot be set in an append-only round; the lead may set it at "
                   "merge (suggested text: the warning above). Main dose unchanged (owner decision 2026-12-17)."])

patch("amoxicillin_severe_adult",
      warnings=["Course length (not a dose amount): MSF adult pneumonia 5 days (live MSF alternative quote 'Adults: 1 g 3 "
                "times daily for 5 days'); US label and Medsafe quotes print no length. MedlinePlus adult 'usually 3 to "
                "5 days' (card H084) was NOT re-opened this round (GAP)." + W],
      field_notes=["[drafter round 20a 2026-12-24] Card H084 course-length item: only the live MSF quote supports a "
                   "length here; no new page opened for adults (fetch budget). 'duration' is null; the lead may set it "
                   "at merge."])

# ------------------------------------------------------------------ 2. new entries
NEW = []

BASE_ENTRY = {"dose_mg_per_kg": None, "max_single_dose_mg": None, "max_daily_mg": None, "max_daily_mg_per_kg": None,
              "min_age_years": None, "max_age_years": None, "min_weight_kg": None, "max_weight_kg": None,
              "newborn_ok": False, "adult_dose_mg": None, "adult_dose": None, "contraindications": [],
              "warnings": [], "seek_help": [], "disagreements": [], "alternative_doses": [], "field_notes": [],
              "status": "Provisional", "avoid_in_pregnancy": False}


def new(**kw):
    e = copy.deepcopy(BASE_ENTRY)
    e.update(kw)
    NEW.append(e)
    return e


PEP_CC_Q = ("This is HIV POST-EXPOSURE PROPHYLAXIS (PEP) only. WHO CMR 2020: 'should be started as soon as possible "
            "and up to 72 hours after possible exposure to HIV'; MSF 2014: 'within the first 72 hours'; CDC: 'ideally "
            "within 24 hours and no later than 72 hours after exposure'. Was the exposure less than 72 hours ago? If "
            "yes, call again with 'HIV PEP, within 72 hours' in the indication (or the entry id). If it is more than 72 "
            "hours, or the person already has HIV, this is NOT the dose: get help (treatment is a different plan).")
PEP_CC = {"keywords": ["within 72 hours", "less than 72 hours", "under 72 hours", "within 72 h", "within 3 days"],
          "question": PEP_CC_Q,
          "requires_any_word": ["pep", "prophylaxis", "post-exposure", "postexposure", "exposure", "exposed", "rape",
                                "assault"],
          "excluded_if_any_word": ["treatment", "treat", "treating", "positive", "prep"]}
PEP_WARN = [
    "PEP is three drugs for 28 days (CDC: 'a 28-day course of a three-drug antiretroviral regimen'; WHO CMR and MSF "
    "2014: 28 days). WHO CMR 2020 third drug: dolutegravir 50 mg once daily (see dolutegravir_hiv_pep). MSF 2014 third "
    "drug: atazanavir/ritonavir '300 mg/100 mg 1 tablet x 1/day' (no separate table entry drafted). CDC preferred "
    "regimens are different products (bictegravir/emtricitabine/tenofovir alafenamide, or dolutegravir with a "
    "backbone; mg not printed on the page read).",
    "Pregnancy: WHO CMR 2020 'Pregnancy is not a contraindication to PEP.'; CDC 'The preferred PEP regimens remain the "
    "same during pregnancy.'",
    "HIV testing: CDC follow-up HIV testing at 4-6 weeks and 12 weeks; MSF 2014 re-test after 3 months (card H472 also "
    "carries the WHO 6-month test).",
]
PEP_SEEK = ["Exposure more than 72 hours ago, or the person may already have HIV: not PEP - get help.",
            "Child under 10 years or under 30 kg: WHO CMR Annex 9 uses weight-band child regimens (zidovudine/lamivudine "
            "with lopinavir/ritonavir or dolutegravir) - not drafted (not read verbatim): GAP, get help."]

new(id="tenofovir_lamivudine_hiv_pep", name="tenofovir disoproxil fumarate/lamivudine",
    alternative_names=["TDF/3TC", "tenofovir/lamivudine", "tenofovir-lamivudine", "tenofovir lamivudine",
                       "lamivudine/tenofovir"],
    route="oral",
    indication=("HIV post-exposure prophylaxis (HIV PEP after rape or sexual assault or other exposure; only within 72 "
                "hours of exposure): adults and adolescents over 10 years and over 30 kg, with a third drug"),
    frequency="once daily", doses_per_day=[1, 1],
    min_age_years=10, min_weight_kg=30,
    fixed_dose=("One tablet of tenofovir disoproxil fumarate 300 mg/lamivudine 300 mg once daily for 28 days, together "
                "with a third drug (WHO CMR 2020 Annex 9: '300 mg/300 mg 1 tablet once daily 28 days'; MSF 2014: "
                "'TDF*/3TC', '300 mg/300 mg 1 tablet x 1/day', 'PEP for 28 days')."),
    duration="28 days (WHO CMR 2020; MSF 2014; CDC 28-day course)",
    strengths=["tenofovir disoproxil fumarate 300 mg/lamivudine 300 mg tablet (WHO CMR; MSF 2014)"],
    warnings=PEP_WARN,
    seek_help=PEP_SEEK,
    sources=[S_CMR_PEP, S_MSF14_PEP, S_CDC_PEP],
    disagreements=["Third drug differs by document, same use: WHO CMR 2020 dolutegravir 50 mg once daily; MSF 2014 "
                   "atazanavir/ritonavir 300/100 mg once daily; CDC preferred bictegravir/emtricitabine/tenofovir "
                   "alafenamide or dolutegravir-based (no mg on the page read). The TDF/3TC 300/300 mg once daily "
                   "backbone and 28 days agree in WHO CMR and MSF 2014. Age/weight cut-off 'over 10 years (over 30 kg)' "
                   "is WHO CMR only. All shown."],
    field_notes=["[drafter round 20a 2026-12-24] NEW from card H472 'HIV prevention (PEP)' / 'PEP check'. Provisional: "
                 "backbone dose agrees in two publishers' documents (WHO CMR 2020, MSF 2014) but the CMR row's drug "
                 "names come from the fetch-tool summary, the MSF document is from 2014, and the age/weight band is "
                 "single-source. min_age 10 / min_weight 30 = CMR 'over 10 years (over 30 kg)' (the calculator treats "
                 "the limits as 'from'; the 'over' boundary is not resolved - vetters decide).",
                 "Confirm gate: 72-hour window (three sources agree). Negated or doubted answers are refused by the "
                 "calculator's negation guard."],
    confirm_condition=copy.deepcopy(PEP_CC))

new(id="dolutegravir_hiv_pep", name="dolutegravir",
    alternative_names=["DTG", "Tivicay"],
    route="oral",
    indication=("HIV post-exposure prophylaxis (HIV PEP after rape or sexual assault or other exposure; only within 72 "
                "hours of exposure): third drug with a two-drug backbone, 20 kg and over"),
    frequency="once daily", doses_per_day=[1, 1],
    min_weight_kg=20,
    fixed_dose=("Dolutegravir 50 mg once daily for 28 days, with the two-drug backbone (WHO CMR 2020 Annex 9: "
                "'Dolutegravir 50 mg can be used once daily from 20 kg.'; 28 days)."),
    duration="28 days (WHO CMR 2020; CDC 28-day course)",
    strengths=["dolutegravir 50 mg tablet (WHO CMR)"],
    warnings=PEP_WARN[1:] + [
        "Backbone: adults/adolescents over 10 years and over 30 kg - tenofovir disoproxil fumarate/lamivudine 300/300 mg "
        "(see tenofovir_lamivudine_hiv_pep). 20 to 30 kg: WHO CMR child backbone (zidovudine/lamivudine by weight band) "
        "not drafted - GAP, get help."],
    seek_help=PEP_SEEK,
    sources=[S_CMR_PEP, S_CDC_PEP],
    disagreements=["MSF 2014 uses atazanavir/ritonavir as the third drug instead (300/100 mg once daily); CDC lists "
                   "dolutegravir among preferred regimens (no mg on the page read). Shown, not ranked."],
    field_notes=["[drafter round 20a 2026-12-24] NEW from card H472. Single source for the 50 mg dose and the 20 kg "
                 "limit (WHO CMR 2020 Annex 9) -> Provisional. CDC supports dolutegravir as a PEP drug, not the dose."],
    confirm_condition=copy.deepcopy(PEP_CC))

HBV_WARN = [
    "Schedules differ (all shown): Engerix-B label 0, 1, 6 months (alternates '0, 1, 2, 12 months' and '0, 12, 24 "
    "months' for some age groups - read the label); WHO CMR 2020 1st dose at first visit, 2nd 1-2 months later (or at "
    "the 3-month visit), 3rd 4-6 months after the first; MSF 2014 accelerated: day 0, 7 days later, 4 weeks after dose "
    "2, then 12 months after dose 3.",
    "Started but incomplete: complete the series as scheduled; completed series: no need to re-vaccinate (WHO CMR 2020).",
    "After sexual assault: 'A vaccine without hepatitis B immunoglobulin (HBIG) can be used.' (WHO CMR 2020). Card H472: "
    "CDC adds HBIG when the assailant is known HBsAg positive (not re-opened this round).",
    "Give IM in the deltoid (WHO CMR; MSF 2014); not in the buttock/gluteal region (Engerix-B label).",
    "Pregnancy (Engerix-B label): no adequate well-controlled US studies; available data do not suggest an increased "
    "risk of major birth defects and miscarriage.",
    "Storage: 2-8 C; do not freeze; discard if frozen (Engerix-B label).",
    "Volumes are for ENGERIX-B (10 mcg/0.5 mL, 20 mcg/1 mL). Other brands have different volumes - read that label.",
]
HBV_CONTRA = ["Severe allergic reaction (e.g. anaphylaxis) after a previous dose of any hepatitis B-containing vaccine, "
              "or to any vaccine component, including yeast (Engerix-B label)."]
HBV_DIS = ["Same use, different schedules: label 0-1-6 months; WHO CMR 0 / 1-2 months / 4-6 months after the first; MSF "
           "2014 day 0 / day 7 / 4 weeks after dose 2 / 12 months after dose 3. Neither ranked: the label is the "
           "standard schedule; the MSF accelerated schedule gives the doses sooner and adds a fourth dose."]
HBV_SRC = [S_ENG, S_CMR_HBV, S_MSF14_HBV]

new(id="hepatitis_b_vaccine_under20", name="hepatitis B vaccine",
    alternative_names=["Engerix-B", "HepB vaccine", "hep B vaccine", "HBV vaccine"],
    route="IM (deltoid; not gluteal)",
    indication=("hepatitis B vaccination (never vaccinated or incomplete series; e.g. after sexual assault or blood "
                "exposure): under 20 years, Engerix-B"),
    frequency="one dose per visit on the schedule", doses_per_day=[1, 1],
    max_age_years=19.99,
    fixed_dose=("Engerix-B 0.5 mL (10 mcg) IM per dose; 3 doses on a 0-, 1-, 6-month schedule (label, birth through 19 "
                "years). WHO CMR and MSF 2014 schedules: see warnings."),
    duration="3-dose series (label); MSF 2014 4 doses (accelerated)",
    strengths=["Engerix-B 10 mcg/0.5 mL prefilled syringe (label)"],
    contraindications=HBV_CONTRA, warnings=HBV_WARN,
    seek_help=["Newborn (under 1 month): not covered here (drafter choice) - a baby of a mother with hepatitis B needs a "
               "birth plan this entry does not hold: get help."],
    sources=HBV_SRC, disagreements=HBV_DIS,
    field_notes=["[drafter round 20a 2026-12-24] NEW from card H472 'hepatitis B' / 'hep B check' / 'hep B schedules "
                 "differ'. Volume single source (Engerix-B label) -> Provisional. newborn_ok false although the label "
                 "covers 'birth': drafter choice for this exposure entry (no birth-dose plan or HBIG source opened); "
                 "lead decides. max_age 19.99 = label 'birth through 19 years'."])

new(id="hepatitis_b_vaccine_20plus", name="hepatitis B vaccine",
    alternative_names=["Engerix-B", "HepB vaccine", "hep B vaccine", "HBV vaccine"],
    route="IM (deltoid; not gluteal)",
    indication=("hepatitis B vaccination (never vaccinated or incomplete series; e.g. after sexual assault or blood "
                "exposure): 20 years and over, Engerix-B"),
    frequency="one dose per visit on the schedule", doses_per_day=[1, 1],
    min_age_years=20,
    fixed_dose=("Engerix-B 1 mL (20 mcg) IM per dose; 3 doses on a 0-, 1-, 6-month schedule (label, adults 20 and "
                "older). WHO CMR and MSF 2014 schedules: see warnings."),
    duration="3-dose series (label); MSF 2014 4 doses (accelerated)",
    strengths=["Engerix-B 20 mcg/1 mL vial or prefilled syringe (label)"],
    contraindications=HBV_CONTRA, warnings=HBV_WARN,
    sources=HBV_SRC, disagreements=HBV_DIS,
    field_notes=["[drafter round 20a 2026-12-24] NEW from card H472. Volume single source (Engerix-B label) -> "
                 "Provisional. min_age 20 = label 'Adults 20 and older'."])

SICK_Q = ("STEROID SICK-DAY RULE for someone on REGULAR daily prednisolone who is unwell. UHS NHS leaflet (Oct 2025): "
          "'Increase your steroid dose as per the steroid dosage guidance in the table below until you feel better.' "
          "This entry holds ONLY the table row for a usual dose UNDER 10 mg a day. Rows for 10 mg or more, hydrocortisone "
          "and dexamethasone were not read verbatim: GAP - use the person's own steroid plan or get help. Is the usual "
          "daily prednisolone dose under 10 mg? If yes, call again with 'steroid sick day, usual dose under 10 mg' in "
          "the indication (or the entry id). An existing steroid management plan from the person's doctor comes first.")

new(id="prednisolone_sick_day_under10mg", name="prednisolone",
    alternative_names=["prednisolone sick day", "steroid sick day rules"],
    route="oral",
    indication=("steroid sick-day rules (unwell while on regular daily prednisolone; usual daily dose under 10 mg; e.g. "
                "steroid emergency card): adult"),
    frequency="twice daily (morning and evening)", doses_per_day=[2, 2],
    min_age_years=18,
    fixed_dose=("Usual prednisolone dose under 10 mg a day: 'Take 5mg twice daily (morning and evening).' until better, "
                "then back to the usual dose (UHS NHS leaflet). Vomited or diarrhoea within 30 minutes of a dose: take "
                "another dose straight away."),
    duration="until recovered from the illness, then the usual dose (UHS NHS)",
    strengths=["prednisolone 5 mg tablet (implied by '5mg'; drafter note - strength list not read)"],
    warnings=["Vomiting or diarrhoea within 30 minutes of a dose: 'You will need to take another dose of your steroids "
              "straight away.' (UHS NHS).",
              "Minor dental procedure: 'take an additional 5mg prednisolone or 20mg hydrocortisone one hour before your "
              "procedure.' (UHS NHS).",
              "Steroid emergency card for regular oral steroids at '40mg prednisolone or more' (also '120mg hydrocortisone "
              "or more', '4mg dexamethasone or more') (UHS NHS).",
              "Adrenal crisis signs: dizziness or light-headedness, confusion or drowsiness, low blood pressure; usually "
              "treated with steroid injections (usually hydrocortisone) (UHS NHS). Injection dose: see "
              "hydrocortisone_severe_allergic_adult only if a clinician directs - the leaflet prints no injection dose.",
              "Usual dose 10 mg or more, hydrocortisone or dexamethasone users: rows not read verbatim - GAP."],
    seek_help=["Continuing mild vomiting or diarrhoea: seek medical advice (UHS: NHS 111).",
               "Severe vomiting or diarrhoea: emergency care (UHS: call 999 or go to the emergency department).",
               "Signs of adrenal crisis (dizziness, confusion or drowsiness, low blood pressure): emergency."],
    sources=[S_UHS],
    field_notes=["[drafter round 20a 2026-12-24] NEW from card H464 'steroid sick days' (vomiting re-dose; fever/injury "
                 "increases were a GAP). Single source -> Provisional. min_age 18 is CHOSEN (the leaflet is an adult "
                 "hospital leaflet and prints no age; child sick-day rules differ by source, none opened) - owner/lead "
                 "decide. The row label 'under 10mg' was given by the fetch tool beside the verbatim cell; vetters must "
                 "re-open and read the table, and add the other rows if verbatim."],
    confirm_condition={"keywords": ["under 10 mg", "under 10mg", "less than 10 mg", "below 10 mg"],
                       "question": SICK_Q,
                       "requires_any_word": ["sick", "unwell", "ill", "illness", "fever", "vomiting", "diarrhoea",
                                             "diarrhea", "injury", "infection"],
                       "excluded_if_any_word": ["hydrocortisone", "dexamethasone", "asthma", "croup"]})

DRAFT = {
    "title": ("Round 20a medicine draft (2026-12-24): append-only patches on 4 live entries + 5 new entries (HIV PEP x2, "
              "hepatitis B vaccine x2, prednisolone sick day). NOT applied. Apply only after two independent vets."),
    "how_to_apply": ("'patches': find each live entry by id; 'append': add each list item to the named list field (no "
                     "'set', nothing removed). 'new_entries': add each complete entry to 'entries'."),
    "patches": PATCHES,
    "new_entries": NEW,
}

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
            errs.append("%s: round 20a is append-only; keys not allowed: %s" % (p["id"], bad))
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
            errs.append("%s: new entries must be Provisional" % n["id"])
        if str(n.get("fixed_dose", "")).lower().startswith("adult"):
            errs.append("%s: fixed_dose must not start with 'adult'" % n["id"])
        cc = n.get("confirm_condition")
        if cc is not None:
            for k in ("keywords", "requires_any_word", "excluded_if_any_word", "question"):
                if not cc.get(k):
                    errs.append("%s: confirm_condition.%s missing" % (n["id"], k))
        if n["id"].endswith("_hiv_pep") or n["id"].startswith("prednisolone_sick_day"):
            if cc is None:
                errs.append("%s: must carry a confirm_condition" % n["id"])
        urls = {s["url"] for s in n["sources"]}
        for a in n.get("alternative_doses", []):
            if a["source_url"] not in urls:
                errs.append("%s: alternative source_url not among sources" % n["id"])
        for s in n["sources"]:
            if s["date"] != D:
                errs.append("%s: source date not %s" % (n["id"], D))
    hb = sorted((n for n in draft.get("new_entries", []) if n["id"].startswith("hepatitis_b_vaccine")),
                key=lambda n: n["min_age_years"] or 0)
    if len(hb) == 2 and not (hb[0]["max_age_years"] == 19.99 and hb[1]["min_age_years"] == 20):
        errs.append("hepatitis B vaccine age bands not contiguous at 20")
    if len(tmp["entries"]) != len(live_t["entries"]) + len(draft.get("new_entries", [])):
        errs.append("entry count wrong")
    ch = live_changes(live_t, tmp)
    errs += ["live value changed: %s %s (%s)" % c for c in ch]
    return errs, tmp


# ------------------------------------------------------------------ calculator runs on a temp copy
CALC = [  # (medicine, age, weight, indication, pregnant)
    ("TDF/3TC", 25, 60, "HIV PEP after rape", None),
    ("TDF/3TC", 25, 60, "HIV PEP after rape, within 72 hours", None),
    ("TDF/3TC", 25, 60, "HIV PEP after rape, not within 72 hours", None),
    ("TDF/3TC", 25, 60, "HIV treatment, within 72 hours", None),
    ("TDF/3TC", 25, 60, "HIV PEP, within 72 hours", True),
    ("TDF/3TC", 9, 28, "HIV PEP, within 72 hours", None),
    ("TDF/3TC", 12, 29, "HIV PEP, within 72 hours", None),
    ("tenofovir/lamivudine", 14, 45, "tenofovir_lamivudine_hiv_pep", None),
    ("dolutegravir", 25, 60, "HIV PEP, within 72 hours", None),
    ("dolutegravir", 8, 19, "HIV PEP, within 72 hours", None),
    ("dolutegravir", 8, 22, "HIV PEP, within 72 hours", None),
    ("Engerix-B", 15, 50, "hepatitis B vaccination", None),
    ("hepatitis B vaccine", 19.99, 60, "hepatitis B vaccination", None),
    ("hepatitis B vaccine", 20, 60, "hepatitis B vaccination", None),
    ("hepatitis B vaccine", 30, 60, "hepatitis B vaccination", True),
    ("hepatitis B vaccine", 0.02, 3.5, "hepatitis B vaccination", None),
    ("prednisolone", 50, 70, "steroid sick day", None),
    ("prednisolone", 50, 70, "steroid sick day, usual dose under 10 mg", None),
    ("prednisolone", 50, 70, "steroid sick day, usual dose not under 10 mg", None),
    ("prednisolone", 50, 70, None, None),
    ("prednisolone", 12, 40, "steroid sick day, usual dose under 10 mg", None),
    ("levonorgestrel", 25, 60, "emergency contraception after unprotected sex", None),
    ("tetanus vaccine", 25, 60, "wound", None),
    ("amoxicillin", 3, 14, "pneumonia", None),
    ("amoxicillin", 40, 70, "pneumonia", None),
    ("epinephrine", 30, 70, "anaphylaxis", None),
]


def calc_run(tmp):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "for m,a,w,i,p in json.loads(sys.argv[1]):\n"
                "    r = drug_dose(m, a, w, indication=i, pregnant=p, weight_unit='kg')\n"
                "    keep = {k: r.get(k) for k in ('id','error','fixed_dose','dose_text','main_dose_withheld','pregnancy_warning') if r.get(k) is not None}\n"
                "    if r.get('confirm'): keep['confirm'] = [c['id'] for c in r['confirm']]\n"
                "    if r.get('choose'): keep['choose'] = [c['use'][:60] for c in r['choose']]\n"
                "    for k in ('dose_mg','daily_mg','arithmetic','not_for_this_person','frequency','duration'):\n"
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
            pre.append("stored round20a_draft.json differs from the DRAFT this script builds")
    else:
        draft = DRAFT
        if "--calc-run" not in sys.argv:
            dump(DRAFT, OUT_PATH)
            dump(DRAFT, FINAL_PATH)  # pre-vet: final = draft; the merger rewrites it after both vets
            print("wrote", OUT_PATH, "and", FINAL_PATH)
    errs, tmp = check(LIVE, draft)
    errs = pre + errs
    print("%d patches, %d new entries; validate() on base+round20a temp copy (base %s): %s" % (
        len(draft["patches"]), len(draft.get("new_entries", [])), os.path.basename(LIVE_PATH),
        "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    na = sum(len(v) for p in draft["patches"] for v in p["append"].values())
    print("appended list items on live entries: %d; live values changed: 0 required" % na)
    if tmp is not None and "--calc-run" in sys.argv:
        out = calc_run(tmp)
        hdr = ("# round20a_calc_run.txt - calculator (calc_safety.drug_dose) on a TEMP copy: base %s + round20a_draft.json "
               "(%d patches, %d new entries). Live table not written. %s\n\n" % (
                   os.path.basename(LIVE_PATH), len(draft["patches"]), len(draft["new_entries"]), D))
        open(CALC_PATH, "w", encoding="utf-8").write(hdr + out)
        print("wrote", CALC_PATH)
    assert hashlib.sha256(open(LIVE_REAL, "rb").read()).hexdigest() == h0, "live table changed!"
    print("live drug_doses.json NOT written (sha256 %s unchanged)." % h0[:16])
    sys.exit(1 if errs else 0)
