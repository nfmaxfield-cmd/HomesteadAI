"""Round 16 medicine DRAFTER build script (2026-12-24). STAGING ONLY - NOT merged, NOT vetted.

Item: NEW entries for TB preventive treatment with the isoniazid/rifampicin (HR) 75/150 tablet, 3 months daily
("3HR"), from WHO Prequalification WHOPAR TB068 part 4 v2 (Lupin, July 2025) and TB085 part 4 'WHO-recomm'
(September 2025), section 4.2: 'For prevention of tuberculosis in persons considered at risk, [trade name] is taken
alone once daily for 3 months.' 'Doses are the same as those for treatment, above.' One entry per printed band:
25 to <30 kg: 2; 30 to <35 kg: 3; 35 to <65 kg: 4; 65 kg and over: 5 tablets. Under 25 kg: 'An alternative
formulation should be used to supply the appropriate dose' (refused; no entry covers it).
Second publisher: CDC/NTCA 2020 MMWR RR 69(1) Table 4 gives 3HR as mg/kg with maxima (no tablet counts) - kept as a
text alternative and in disagreements. WHO TPT operational handbook (tbksp node 1271) supplies the 'TB disease
should be excluded' wording for the confirm question (same publisher as WHO-PQ).

  python3 round16_build.py                  # write round16.json, then validate + smoke checks
  python3 round16_build.py --validate-only  # validate the existing round16.json only (writes nothing)

Validates on a TEMPORARY copy (live table + round 16 entries). NEVER writes tools/data/drug_doses.json and asserts
the live file's hash is unchanged. Two independent vetters must check round 16 before any merge (CLAUDE.md).
"""
import json, os, sys, copy, tempfile, subprocess, hashlib

D = "2026-12-24"
EX = " [fetch-tool excerpt; the fetch tool returns a model summary, not raw page text]"
PA = " [fetch-tool PARAPHRASE of the page, not verbatim; vetters re-open]"
W16 = " (drafter round 16, 2026-12-24)"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
LIVE_PATH = os.path.join(HERE, "..", "drug_doses.json")
OUT_PATH = os.path.join(HERE, "round16.json")
H0 = hashlib.sha256(open(LIVE_PATH, "rb").read()).hexdigest()

U68 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB068part4v2_1.pdf"
U85 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB085part4_WHO-recomm.pdf"
UCDC = "https://www.cdc.gov/mmwr/volumes/69/rr/rr6901a1.htm"
UTPT = "https://tbksp.who.int/en/node/1271"
U70 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB070part4.pdf"
U90 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB090part4v1.pdf"

ROWS = ("'Less than 25 kg' | 'An alternative formulation should be used to supply the appropriate dose'; "
        "'25 to less than 30 kg' | '150 mg/300 mg' | '2'; '30 to less than 35 kg' | '225 mg/450 mg' | '3'; "
        "'35 to less than 65 kg' | '300 mg/600 mg' | '4'; '65 kg and over' | '375 mg/750 mg' | '5'")
PREV = ("'For prevention of tuberculosis in persons considered at risk, [TB068 trade name] is taken alone once daily "
        "for 3 months.' 'Doses are the same as those for treatment, above.'")

S68 = {"source": ("WHO Prequalification (WHO-PQ), WHOPAR TB068 part 4 v2, isoniazid/rifampicin 75 mg/150 mg tablets (Lupin "
                  "Ltd., Mumbai), date of revision July 2025, sections 4.1-4.6 (read twice by drafter round 16, two fetches, "
                  "different prompts; the reads agree); fetch tool served a stored copy dated 2026-12-24"),
       "url": U68,
       "quote": ("4.1: 'indicated in patients weighing 25 kg or over for the treatment of tuberculosis due to Mycobacterium "
                 "tuberculosis'; also indicated for prevention of TB in persons at risk (paraphrase). 4.2: %s '[TB068 trade "
                 "name] is taken once daily in the following doses.' Table (weight | isoniazid/rifampicin | tablets): %s. "
                 "The prevention text does not restate the <25 kg row; the same table covers both (fetch tool). Active TB "
                 "exclusion: not printed. 4.3: 'Hypersensitivity to the active substances or to any of the excipients.'; "
                 "(paraphrase) acute liver disease, icterus or severe liver impairment; past drug-induced hepatic disease or "
                 "severe isoniazid reactions (drug fever, chills, arthritis); co-administration with voriconazole, HIV "
                 "protease inhibitors, nevirapine, rilpivirine, doravirine, etravirine, hepatitis C direct-acting antivirals "
                 "or lurasidone. 4.4: 'Rifampicin and isoniazid may both cause hepatotoxicity.' 'Patients should be "
                 "strongly advised to restrict intake of alcoholic beverages while being treated with' ...; 'Pyridoxine "
                 "(vitamin B6) considerably reduces the risk of developing peripheral neuropathy.' 4.5 (ethinylestradiol, "
                 "norethindrone): 'Co-adminstration with [TB068 trade name] may be associated with decreased contraceptive "
                 "efficacy.' 4.6: 'Isoniazid and rifampicin cross the placenta but are not considered to pose any additional "
                 "risks to the patient or fetus.' 'Rifampicin and isoniazid pass into the breast milk of breast-feeding "
                 "mothers in low concentrations.' 'breast-feeding should not be discouraged.'%s" % (PREV, ROWS, EX)),
       "tier": 1, "date": D}
S85 = {"source": ("WHO Prequalification (WHO-PQ), WHOPAR TB085 part 4 'WHO-recomm' (WHO-recommended text for the health "
                  "care provider; product name a bracketed placeholder; manufacturer not named), isoniazid/rifampicin tablet "
                  "75mg/150mg, date of revision September 2025, sections 4.1-4.6 (read twice by drafter round 16; the reads "
                  "agree); fetch tool served a stored copy dated 2026-12-23"),
       "url": U85,
       "quote": ("4.1: 'is indicated in patients weighing 25 kg or over for the treatment of tuberculosis due to "
                 "Mycobacterium tuberculosis.' 'It is also indicated for the prevention of tuberculosis in persons at risk.' "
                 "4.2: prevention, persons considered at risk: 'is taken alone once daily for 3 months.' 'Doses are the same "
                 "as those for treatment, above.' Table: %s. Active TB exclusion: not printed. 4.3 (paraphrase): "
                 "hypersensitivity; acute liver disease, icterus or severe liver impairment; history of drug-induced hepatic "
                 "disease or prior severe isoniazid reactions (drug fever, chills, arthritis); co-administration with "
                 "voriconazole, HIV protease inhibitors, nevirapine, rilpivirine, doravirine, etravirine, hepatitis C "
                 "direct-acting antivirals or lurasidone. 4.4: 'the use of isoniazid/rifampicin should be avoided in patients "
                 "with existing hepatic impairment' (where possible); 'Patients should be strongly advised to restrict intake "
                 "of alcoholic beverages.'; 'Pyridoxine (vitamin B6) considerably reduces the risk of developing peripheral "
                 "neuropathy.'; hormonal contraceptives 'may not provide adequate protection against conception'. 4.5: "
                 "'Co-adminstration with [Isoniazid/Rifampicin tablet 75mg/150mg] may be associated with decreased "
                 "contraceptive efficacy.' 4.6: 'This medicine may be used during pregnancy, including for prophylaxis.' "
                 "'breast-feeding should not be discouraged.'; infants monitored for vitamin B6 deficiency and 'pyridoxine "
                 "supplementation should be given to both the mother and infant.'%s" % (ROWS, EX)),
       "tier": 1, "date": D}
SCDC = {"source": ("CDC/National Tuberculosis Controllers Association, Guidelines for the Treatment of Latent Tuberculosis "
                   "Infection, MMWR Recomm Rep 2020;69(No. RR-1):1-11 (February 14, 2020), Tables 3 and 4 (read twice by "
                   "drafter round 16; the reads agree); fetch tool served a stored copy dated 2026-12-22"),
        "url": UCDC,
        "quote": ("Table 4, 3HR row 'Isoniazid* and rifampin¶': '3 mos' 'Daily' '90' doses. Adults: 'Isoniazid*: 5 mg/kg; "
                  "300 mg maximum'; 'Rifampin¶: 10 mg/kg; 600 mg maximum'. Children: 'Isoniazid*: 10–20 mg/kg††; 300 mg "
                  "maximum'; 'Rifampin¶: 15–20 mg/kg; 600 mg maximum'. Footnotes (paraphrase): * isoniazid 100 mg and 300 mg "
                  "tablets; ¶ rifampin 150 mg and 300 mg capsules; †† American Academy of Pediatrics recommends 10–15 mg/kg "
                  "for the daily regimen. No age definition of 'children' for the 3HR row. Table 3: '3 mos isoniazid plus "
                  "rifampin given daily' listed as Preferred ('Conditional'; 'Very low (HIV negative)'); 'for HIV-positive "
                  "persons as drug interactions allow'. Text: 'acquired drug resistance if TB disease is not adequately "
                  "excluded also are important considerations'; 'Potential drug interactions with rifampin'; 'hepatotoxicity "
                  "risk might be greater with the two drugs given together than with either drug given alone'. No pregnancy "
                  "statement.%s" % EX),
        "tier": 1, "date": D}
STPT = {"source": ("WHO TB Knowledge Sharing Platform, Operational handbook on tuberculosis, Module 1: prevention - TB "
                   "preventive treatment, section 5.1 Recommended TPT regimens (read in two fetches, characters 0-157173); "
                   "fetch tool served a stored copy dated 2026-11-02. Same publisher (WHO) as WHO-PQ"),
        "url": UTPT,
        "quote": ("'TB disease should be excluded with all available tools before TPT is initiated.' 'once TB disease has been "
                  "reliably ruled out according to a national protocol'. 3HR: 'national programmes could consider 3HR as an "
                  "option for TB prevention among children of all ages'; adults: '3HP may be the preferred option' because "
                  "'the risk of hepatotoxicity with use of 3HR is expected to be as high as with 6H or 9H'. 'Those weighing < "
                  "25 kg (including children < 2 years) may receive the RH formulation... (R/H, 75/50 mg)'. Table 3 footnote "
                  "'R-150 mg/H-75 mg FDC'. 3HR dosing table is an image - no mg/kg or tablet counts in the text. 'Rifampicin "
                  "is generally considered safe for use during pregnancy, and no dose adjustment is necessary.' 'Vitamin K is "
                  "recommended for both mother and infant postpartum if rifampicin is used in the last few weeks of "
                  "pregnancy.' 'The dose of dolutegravir should be increased to 50 mg twice daily when given with "
                  "rifampicin.' 'No dose adjustment is required when rifapentine or rifampicin is co-administered with "
                  "efavirenz.' 'Rifampicin or rifapentine TPT regimens should not be co-administered with protease inhibitors "
                  "or nevirapine.' 'Rifampicin and rifapentine interact with oral and hormonal contraceptive medications.' "
                  "'people taking 3HP, 3HR or 4R with opiate substitution therapy should be closely monitored.'%s" % EX),
        "tier": 1, "date": D}
S70 = {"source": ("WHO-PQ WHOPAR TB070 part 4 (Lupin Limited), HRZE 275/75/400/150 tablets, July 2022, section 4.2 - NOT "
                  "re-opened this round: quote copied from the live hr_fdc_tb_continuation_* entries (read by drafter and "
                  "vetter A round 15). Cited ONLY as fact (2) of the adult-use inference; no count comes from it"),
       "url": U70,
       "quote": ("4.2: 'Typical recommended doses for initial (intensive phase) treatment in adults and children weighing more "
                 "than 25 kg:' '25–29.9 kg' '2 tablets once daily'; '30–34.9 kg' '3 tablets once daily'; '35–64.9 kg' '4 "
                 "tablets once daily'; '65 kg and over' '5 tablets once daily'. [copied from live round-15 source; " +
                 "fetch-tool excerpt]"),
       "tier": 1, "date": D}

NAMES = None  # filled from the live HR entries


def live():
    return json.load(open(LIVE_PATH, encoding="utf-8"))


LIVEDATA = live()
LIVE = {e["id"]: e for e in LIVEDATA["entries"]}
HR_LIVE = [e for e in LIVEDATA["entries"] if e["name"] == "HR fixed-dose combination"]
assert len(HR_LIVE) == 4, "expected the 4 live HR continuation entries"
NAMES = sorted({a for e in HR_LIVE for a in (e.get("alternative_names") or [])})
for _need in ("pyridoxine_isoniazid_prevention", "vitamin_k_rifampicin_late_pregnancy", "hr_fdc_tb_continuation_25to29kg"):
    assert _need in LIVE, _need  # pointers below name these ids

BASE = dict(alternative_names=[], dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None,
            max_daily_mg_per_kg=None, min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None,
            newborn_ok=False, adult_dose_mg=None, adult_dose=None, fixed_dose=None, duration=None, strengths=[],
            contraindications=[], warnings=[], seek_help=[], sources=[], disagreements=[], status="Provisional",
            alternative_doses=[], field_notes=[])

USE = "TB prevention (tuberculosis preventive therapy 3HR; latent TB infection; only once active TB ruled out)"

CONF = {"keywords": ["active tb ruled out", "active tb excluded", "tb disease ruled out", "tb disease excluded"],
        "question": ("This entry is TB PREVENTION only (3HR: isoniazid + rifampicin for 3 months). WHO TPT handbook: 'TB "
                     "disease should be excluded with all available tools before TPT is initiated' and TPT is started "
                     "'once TB disease has been reliably ruled out according to a national protocol'. CDC 2020: 'acquired "
                     "drug resistance if TB disease is not adequately excluded'. (The WHO-PQ product sheets TB068/TB085 do "
                     "not print this.) Has active TB disease been ruled out? If yes, call again with 'active TB ruled out' "
                     "in the indication. If active TB is possible, this is NOT the dose: use the TB treatment entries "
                     "(4 medicines first, e.g. hrze_fdc_tb_intensive_* and hr_fdc_tb_continuation_*) and get help.")}

CI = [
    "Allergy: 'Hypersensitivity to the active substances or to any of the excipients' (WHO-PQ TB068/TB085 4.3).",
    "Acute liver disease, jaundice (icterus) or severe liver impairment (WHO-PQ TB068/TB085 4.3, paraphrase).",
    "Past drug-induced liver disease, or past severe isoniazid reactions such as drug fever, chills or arthritis (WHO-PQ 4.3, paraphrase).",
    "Taking voriconazole, HIV protease inhibitors, nevirapine, rilpivirine, doravirine, etravirine, hepatitis C direct-acting antivirals or lurasidone (WHO-PQ 4.3, paraphrase). WHO TPT handbook: 'Rifampicin or rifapentine TPT regimens should not be co-administered with protease inhibitors or nevirapine.'",
    "Active TB disease not ruled out: this is not a treatment for active TB (confirm question; WHO TPT handbook 'TB disease should be excluded with all available tools before TPT is initiated'; CDC 'acquired drug resistance if TB disease is not adequately excluded').",
]
W = [
    "Take alone, once daily, for 3 months (WHO-PQ TB068/TB085 4.2: 'taken alone once daily for 3 months'; CDC 2020: '3 mos', 'Daily', 90 doses).",
    "Liver: 'Rifampicin and isoniazid may both cause hepatotoxicity' (TB068 4.4); TB085 4.4: 'should be avoided in patients with existing hepatic impairment' (where possible). CDC: 'hepatotoxicity risk might be greater with the two drugs given together than with either drug given alone'.",
    "Adults (WHO TPT handbook): '3HP may be the preferred option' because 'the risk of hepatotoxicity with use of 3HR is expected to be as high as with 6H or 9H'. 3HP (rifapentine) is not in the dose table (GAP). CDC lists 3HR as Preferred ('Conditional'; 'Very low (HIV negative)' evidence). Both kept.",
    "Children (WHO TPT handbook): 'national programmes could consider 3HR as an option for TB prevention among children of all ages'.",
    "Alcohol: 'Patients should be strongly advised to restrict intake of alcoholic beverages' (WHO-PQ TB068/TB085 4.4).",
    "Nerve damage: 'Pyridoxine (vitamin B6) considerably reduces the risk of developing peripheral neuropathy' (WHO-PQ 4.4). Pyridoxine dose: live entry pyridoxine_isoniazid_prevention (MSF).",
    "Contraception: 'may be associated with decreased contraceptive efficacy' (ethinylestradiol, norethindrone; WHO-PQ 4.5); hormonal contraceptives 'may not provide adequate protection against conception' (TB085 4.4); 'Rifampicin and rifapentine interact with oral and hormonal contraceptive medications' (WHO TPT handbook).",
    "HIV medicines (WHO TPT handbook): 'The dose of dolutegravir should be increased to 50 mg twice daily when given with rifampicin.' 'No dose adjustment is required when rifapentine or rifampicin is co-administered with efavirenz.' Protease inhibitors and nevirapine: do not combine (see contraindications). CDC: 3HR 'for HIV-positive persons as drug interactions allow'.",
    "Opiate substitution therapy: 'people taking 3HP, 3HR or 4R with opiate substitution therapy should be closely monitored' (WHO TPT handbook).",
    "Pregnancy: TB068 4.6 'Isoniazid and rifampicin cross the placenta but are not considered to pose any additional risks to the patient or fetus.' TB085 4.6 'This medicine may be used during pregnancy, including for prophylaxis.' WHO TPT handbook: 'Rifampicin is generally considered safe for use during pregnancy, and no dose adjustment is necessary.' CDC 2020 prints no pregnancy statement.",
    "Late pregnancy on rifampicin: WHO TPT handbook 'Vitamin K is recommended for both mother and infant postpartum if rifampicin is used in the last few weeks of pregnancy.' MSF/PIH (live entry vitamin_k_rifampicin_late_pregnancy) gives vitamin K to the mother for 2 weeks BEFORE expected delivery - different timing, both kept (no dose added here).",
    "Breastfeeding: 'breast-feeding should not be discouraged' (TB068, TB085 4.6); isoniazid and rifampicin pass into breast milk 'in low concentrations' (TB068); infants monitored for vitamin B6 deficiency and 'pyridoxine supplementation should be given to both the mother and infant' (TB085).",
    "Other rifampicin interactions: CDC 'Potential drug interactions with rifampin' is a consideration; the full interaction table (WHO-PQ 4.5) was not read this round beyond contraceptives (GAP). Live entry artemether-lumefantrine lists rifampicin as a contraindication (MA091).",
    "inference (adult use; same as lead ruling round 15): the WHO-PQ HR 75/150 bands apply to adults. Facts it rests on: (1) TB068 and TB085 section 4.1 say 'patients weighing 25 kg or over' with no age limit, and 4.2 says prevention doses 'are the same as those for treatment, above'; (2) the same publisher's companion HRZE sheets TB070 and TB090 print 'adults and children weighing more than 25 kg' with the same band edges and counts (live round-15 reads). CDC 2020 and the WHO TPT handbook both discuss 3HR for adults, which supports the regimen for adults but prints no tablet count. Not printed on the HR sheets themselves.",
]
H = [
    "UNDER 25 kg: 'An alternative formulation should be used to supply the appropriate dose' (WHO-PQ TB068/TB085 4.2). WHO TPT handbook: 'Those weighing < 25 kg (including children < 2 years) may receive the RH formulation... (R/H, 75/50 mg)'. No 3HR child-tablet dose was read (GAP) - this table has no TB-prevention dose under 25 kg. The hrz_fdc_tb_child_* entries are TB TREATMENT, a different use.",
    "Cough for weeks, fever, night sweats, weight loss, or a child not growing: possible active TB - do not start (or stop) prevention and get help; active TB needs the treatment regimen (drafter adaptation of the WHO 'TB disease should be excluded' rule; symptom list is drafter wording, not read this round).",
    "Yellow skin or eyes, dark urine, vomiting or abdominal pain: possible liver damage ('Rifampicin and isoniazid may both cause hepatotoxicity', WHO-PQ 4.4) - stop and get help (drafter adaptation, as on the live HR entries).",
]

CDC_ALT_Q = ("Table 4, 3HR: '3 mos' 'Daily' '90'. Adults: 'Isoniazid*: 5 mg/kg; 300 mg maximum'; 'Rifampin¶: 10 mg/kg; 600 mg "
             "maximum'. Children: 'Isoniazid*: 10–20 mg/kg††; 300 mg maximum'; 'Rifampin¶: 15–20 mg/kg; 600 mg maximum'. †† "
             "(paraphrase): AAP recommends 10–15 mg/kg for the daily regimen. [fetch-tool excerpt, read twice]")
CDC_ALT_FD = ("CDC 2020 3HR (separate isoniazid and rifampin, mg/kg, no tablet count): adults isoniazid 5 mg/kg (300 mg "
              "maximum) plus rifampin 10 mg/kg (600 mg maximum); children isoniazid 10–20 mg/kg (300 mg maximum; AAP 10–15 "
              "mg/kg daily) plus rifampin 15–20 mg/kg (600 mg maximum); once daily for 3 months, 90 doses. Age of 'children' "
              "not defined for this row. Not converted into HR 75/150 tablets (drafter: no number not read).")


def cdc_alt():
    return dict(label="CDC/NTCA 2020: 3HR mg/kg doses (separate drugs)",
                when="3HR for latent TB infection, CDC U.S. guidance; adults and children (ages not defined)",
                dose_mg_per_kg=None, frequency="once daily", max_single_dose_mg=None, max_daily_mg=None,
                max_daily_mg_per_kg=None, duration="3 months, 90 doses (CDC)", fixed_dose=CDC_ALT_FD, source_url=UCDC,
                quote=CDC_ALT_Q, min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None,
                covers_outside_main=False)


DIS_FORM = ("Dose form (same use, 3HR): WHO-PQ TB068/TB085 give HR 75/150 tablet counts by weight band; CDC 2020 gives "
            "isoniazid and rifampin separately in mg/kg with maxima (isoniazid 300 mg, rifampin 600 mg), adult and child "
            "rows, no tablet counts. Both kept; CDC is shown as a text alternative. Duration agrees (3 months daily; CDC 90 "
            "doses). The WHO TPT handbook 3HR dosing table is an image and was not read (GAP).")
DIS_ADULT = ("Adults (same use): WHO TPT handbook says '3HP may be the preferred option' for adults (3HR hepatotoxicity "
             "'expected to be as high as with 6H or 9H'); CDC lists 3HR as Preferred. Both kept, neither ranked.")
OUT = []


def band(id, lo, hi, n, mg):
    assert id not in LIVE, id
    bt = ("%d to under %d kg" % (lo, hi)) if hi else ("%d kg and over" % lo)
    row = ("'%d to less than %d kg' | '%s' | '%d'" % (lo, hi, mg, n)) if hi else ("'%d kg and over' | '%s' | '%d'" % (lo, mg, n))
    e = copy.deepcopy(BASE)
    e.update(id=id, name="HR fixed-dose combination", route="oral", indication="%s: %s" % (USE, bt),
             alternative_names=list(NAMES),
             fixed_dose=("%s: %d tablets of isoniazid 75 mg/rifampicin 150 mg once daily, taken alone, for 3 months "
                         "(daily dose isoniazid/rifampicin %s) (WHO-PQ TB068/TB085 4.2: prevention doses 'are the same as "
                         "those for treatment')." % (bt, n, mg)),
             frequency="once daily", doses_per_day=[1, 1], min_weight_kg=lo, max_weight_kg=hi,
             duration=("3 months: 'taken alone once daily for 3 months' (WHO-PQ TB068 and TB085 section 4.2); CDC 2020: "
                       "'3 mos', 'Daily', 90 doses."),
             strengths=["isoniazid 75 mg/rifampicin 150 mg film-coated tablet (WHO-PQ TB068 section 2 'Each film-coated "
                        "tablet contains 150 mg rifampicin and 75 mg isoniazid', read round 15)"],
             contraindications=list(CI), warnings=list(W), seek_help=list(H), confirm_condition=copy.deepcopy(CONF),
             sources=[copy.deepcopy(s) for s in (S68, S85, SCDC, STPT, S70)],
             disagreements=[DIS_FORM, DIS_ADULT], alternative_doses=[cdc_alt()], status="Provisional")
    e["field_notes"] = [
        "Drafter round 16 2026-12-24: TB068 and TB085 section 4.1-4.2 each read twice (four fetches); all reads gave the "
        "prevention sentence ('taken alone once daily for 3 months'; 'Doses are the same as those for treatment, above') "
        "and the same five rows. This entry's row: %s. Band edges printed as 'to less than' - no drafter choice; a design of "
        "experiment would not help (printed bands)." % row,
        "Status Provisional: the tablet count rests on one publisher (WHO-PQ TB068 + TB085 = WHO; TB085 is WHO-recommended "
        "template text, so the two confirm the read, not the fact - vetter A round 15 R1). CDC 2020 (independent) agrees on "
        "3 months daily but prints mg/kg, not tablet counts.",
        "No age limits: none printed (WHO-PQ: 'patients weighing 25 kg or over'). min_age null, newborn_ok false (no "
        "newborn weighs 25 kg). fixed_dose does not start with 'Adult' so children of 25 kg and over are covered, as on the "
        "sheet. Adult use is a labelled inference (warnings).",
        "TB070 source: quote copied from the live round-15 read, not re-opened in round 16 (fetch budget); cited only for "
        "the adult-use inference.",
        "Name 'HR fixed-dose combination' and alternative_names copied from the live hr_fdc_tb_continuation_* entries, so "
        "drug_dose('HR fixed-dose combination', ..., indication='tuberculosis') now returns 'choose' (continuation vs "
        "prevention). 'treatment' is a calculator stopword, so 'tuberculosis treatment' also returns 'choose', never a "
        "prevention dose. The indication's main use contains 'only once active TB ruled out' so that a call whose "
        "indication carries the confirm keyword (e.g. 'TB prevention active TB ruled out') still matches this use "
        "(whole-word fallback); 'TB prevention' alone returns the confirm question.",
    ]
    if hi is None:
        e["disagreements"].append(
            "65 kg and over (same use, same quantity: daily mg): WHO-PQ prints '65 kg and over' | '375 mg/750 mg' | '5'; "
            "CDC 2020 maxima are isoniazid '300 mg maximum' and rifampin '600 mg maximum' (adults and children). The CDC "
            "maxima are the STRICTER figure. Main dose kept as WHO-PQ because CDC prints no tablet count and making CDC main "
            "would mix sources; the CDC figures are the alternative. Lead/vetters: decide whether the owner's stricter-as-main "
            "rule needs a main swap here (question raised by drafter round 16).")
        e["warnings"].append(
            "65 kg and over: the WHO-PQ dose here (375 mg isoniazid / 750 mg rifampicin a day) is ABOVE the CDC 2020 maxima "
            "(isoniazid 300 mg, rifampin 600 mg). Both shown; CDC is stricter. (drafter round 16)")
    elif lo == 35:
        e["warnings"].append(
            "35 to under 65 kg: the WHO-PQ daily dose (300 mg/600 mg) equals the CDC 2020 maxima (isoniazid 300 mg, "
            "rifampin 600 mg). (drafter round 16; comparison of printed numbers only)")
    OUT.append(e)
    return e


band("hr_fdc_tb_prevention_3hr_25to29kg", 25, 30, 2, "150 mg/300 mg")
band("hr_fdc_tb_prevention_3hr_30to34kg", 30, 35, 3, "225 mg/450 mg")
band("hr_fdc_tb_prevention_3hr_35to64kg", 35, 65, 4, "300 mg/600 mg")
band("hr_fdc_tb_prevention_3hr_65kg", 65, None, 5, "375 mg/750 mg")
assert len(OUT) == 4


def validate_entries(entries):
    sys.path.insert(0, TOOLS)
    from homestead_tools.test_structure import validate
    lv = live()
    ids = {e["id"] for e in lv["entries"]}
    errs = ["round 16 id already live: %s" % e["id"] for e in entries if e["id"] in ids]
    if len({e["id"] for e in entries}) != len(entries):
        errs.append("duplicate id inside round 16")
    tmp = copy.deepcopy(lv)
    tmp["entries"] = tmp["entries"] + entries
    errs += validate(tmp, allow_test=False)
    for e in entries:
        if e.get("status") != "Provisional":
            errs.append("%s: round 16 entries must be Provisional (single publisher for the count)" % e["id"])
        for s in e["sources"]:
            if s["date"] != D:
                errs.append("%s: source date not %s" % (e["id"], D))
        if str(e.get("fixed_dose", "")).lower().startswith("adult"):
            errs.append("%s: fixed_dose must not start with 'adult' (would refuse children 25 kg+)" % e["id"])
    # bands contiguous, no gap/overlap
    bs = sorted((e["min_weight_kg"], e["max_weight_kg"]) for e in entries)
    for (a, b), (c, d) in zip(bs, bs[1:]):
        if b != c:
            errs.append("band gap/overlap at %s/%s" % (b, c))
    if bs[0][0] != 25 or bs[-1][1] is not None:
        errs.append("bands must run 25 kg to open-ended")
    return errs, tmp


SMOKE = [
    # (medicine, age, weight, indication, pregnant)
    ("HR fixed-dose combination", 40, 70, "TB prevention", None),                         # -> confirm
    ("HR fixed-dose combination", 40, 70, "TB prevention active TB ruled out", None),      # 5 tablets
    ("HR fixed-dose combination", 40, 64.99, "TB prevention active TB ruled out", None),   # 4
    ("HR fixed-dose combination", 40, 35, "tuberculosis prevention active tb ruled out", None),  # 4
    ("HR fixed-dose combination", 12, 34.99, "latent TB infection, active TB ruled out", None),  # 3
    ("HR fixed-dose combination", 10, 25, "hr_fdc_tb_prevention_3hr_25to29kg", None),      # 2 (id)
    ("HR fixed-dose combination", 8, 24.99, "TB prevention active TB ruled out", None),    # refuse
    ("HR fixed-dose combination", 30, 60, "TB prevention active TB ruled out", True),      # pregnant, dose shown
    ("HR fixed-dose combination", 40, 60, "tuberculosis", None),                           # choose
    ("HR fixed-dose combination", 40, 60, "tuberculosis treatment", None),                 # must NOT be prevention
    ("HR fixed-dose combination", 40, 60, "tuberculosis continuation phase", None),        # continuation
    ("RH", 40, 60, "TB prevention active TB ruled out", None),                             # alt name
    ("HR fixed-dose combination", 40, 60, None, None),                                     # choose
]


def smoke(tmp):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "for m,a,w,i,p in json.loads(sys.argv[1]):\n"
                "    r = drug_dose(m, a, w, indication=i, pregnant=p)\n"
                "    keep = {k: r.get(k) for k in ('id','error','confirm','choose','fixed_dose','dose_text','main_dose_withheld','pregnancy_warning') if r.get(k) is not None}\n"
                "    if 'confirm' in keep: keep['confirm'] = [c['id'] for c in keep['confirm']]\n"
                "    if 'choose' in keep: keep['choose'] = [c['use'] for c in keep['choose']]\n"
                "    alts = [(b.get('label'), b.get('applies')) for b in (r.get('other_doses') or r.get('doses') or [])]\n"
                "    print(m, a, w, repr(i), 'preg=%%s' %% p, '->', json.dumps(keep, ensure_ascii=False)[:330], alts)\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(SMOKE)], env=env, capture_output=True, text=True)
        print(p.stdout + p.stderr)
        return p


if __name__ == "__main__":
    if "--validate-only" in sys.argv:
        entries = json.load(open(OUT_PATH, encoding="utf-8"))
        if entries != json.loads(json.dumps(OUT, ensure_ascii=False)):
            print("ERROR: stored round16.json differs from the entries this script builds")
            sys.exit(1)
    else:
        entries = OUT
        json.dump(OUT, open(OUT_PATH, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("wrote", OUT_PATH)
    errs, tmp = validate_entries(entries)
    print("%d round 16 entries; validate() on live+round16 temp copy: %s" % (len(entries), "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    smoke(tmp)
    h1 = hashlib.sha256(open(LIVE_PATH, "rb").read()).hexdigest()
    assert h1 == H0, "live drug_doses.json changed!"
    print("live drug_doses.json NOT written; sha256 %s unchanged." % H0[:16])
    sys.exit(1 if errs else 0)
