"""Round 8b drafter build script (2026-12-23). Writes tools/data/staging/round8b.json (20 entries). Not merged."""
import json, os, copy
D = "2026-12-23"
EX = " [fetch-tool excerpt; fetch tool returns a model summary, not raw page text]"
PA = " [fetch-tool PARAPHRASE of the page, not verbatim; vetters re-open]"
HERE = os.path.dirname(os.path.abspath(__file__))
def src(name, url, quote, tier=1): return {"source": name, "url": url, "quote": quote, "tier": tier, "date": D}
U = {
 "unmc": "https://www.unmc.edu/intmed/_documents/id/asp/surgical-antibiotic-prophylaxis-in-open-fractures-guideline.pdf",
 "uthortho": "https://med.uth.edu/ortho/education-training/orthopedic-trauma-guideline-repository/orthopedic-trauma-open-fracture-antibiotic-guidelines",
 "cdcchl": "https://www.cdc.gov/std/treatment-guidelines/chlamydia.htm",
 "nhslac": "https://www.nhs.uk/medicines/lactulose/how-and-when-to-take-lactulose/",
 "spclac": "https://www.medicines.org.uk/emc/medicine/25597/spc",
 "nhssen": "https://www.nhs.uk/medicines/senna/how-and-when-to-take-senna/",
 "nhssen2": "https://www.nhs.uk/medicines/senna/who-can-and-cannot-take-senna/",
 "pilsen": "https://www.medicines.org.uk/emc/product/15907/pil",
 "onc21": "https://medicalguidelines.msf.org/en/viewport/ONC/english/2-1-abortion-51416075.html",
 "whoabo": "https://cdn.who.int/media/docs/default-source/reproductive-health/abortion/abortion-care-guideline-executive-summary.pdf?sfvrsn=bad3adac_3",
 "nhstxa": "https://www.nhs.uk/medicines/tranexamic-acid/how-and-when-to-take-tranexamic-acid",
 "piltxa": "https://medicines.org.uk/emc/product/15636/pil",
 "nhsflx": "https://www.nhs.uk/medicines/fluoxetine-prozac/how-and-when-to-take-fluoxetine",
 "spcflx": "https://www.medicines.org.uk/emc/product/100982/smpc",
 "mhgap": "https://www.afro.who.int/sites/default/files/2017-06/9789241549790-eng.pdf",
 "dbth": "https://www.dbth.nhs.uk/wp-content/uploads/2025/12/Prescribing_Guidelines_for_Tobacco_Dependency_v1.pdf",
 "hland": "https://rightdecisions.scot.nhs.uk/tam-treatments-and-medicines-nhs-highland/formularies/highland-formulary/central-nervous-system/drugs-used-in-substance-dependence/nicotine-dependence-formulary",
}
S = {
"unmc": src("UNMC / Nebraska Medicine, Antibiotic Prophylaxis in Open Fractures (no date on page)", U["unmc"],
  "Types I and II: 'Preferred: Cefazolin 2 g (3 g if > 120 kg) IV q8h'; 'Severe cephalosporin allergy: Clindamycin 900 mg IV q8h'; 'Known MRSA colonization: Add vancomycin 15 mg/kg IV q12h'; 'Duration of prophylaxis: 24 hours'. Type III no gross contamination: 'Preferred: Ceftriaxone 2g IV q24h'; 'Severe cephalosporin allergy: levofloxacin 500 mg IV q24h'. Soil/fecal: 'Ceftriaxone 2 g IV q24h + metronidazole 500 mg IV q8h'. Standing water: 'Piperacillin/tazobactam 4.5 g IV q8h over 4 hours'; 'Penicillin allergy: Levofloxacin 500 mg IV q24h + metronidazole 500 mg IV q8h'. Clindamycin trigger is only severe cephalosporin allergy. No re-dosing, timing or pregnancy statements on the page." + EX, 2),
"uthortho": src("UTHealth Houston McGovern Medical School, Department of Orthopedic Surgery, Orthopedic Trauma Open Fracture Antibiotic Guidelines (no date on page; footer 2026)", U["uthortho"],
  "Gustilo I and II: 'Cefazolin 2g IV immediately and q8 hours x 3 total doses.' 'If penicillin allergic: clindamycin 900mg IV immediately and q8 hours x 3 total doses.' 'Doses and regimens are adjusted based on patient weight and allergies when indicated.' Gustilo III: 'Ceftriaxone 2g IV immediately x 1 total dose.' 'Vancomycin 1g IV immediately and q12 hours x 2 total doses.' Fecal/barnyard: 'high dose penicillin' (no dose); freshwater: fluoroquinolone; saltwater: doxycycline (no doses). No weight step for cefazolin." + EX, 2),
"cdcchl": src("CDC Sexually Transmitted Infections Treatment Guidelines 2021, Chlamydial Infections (last reviewed 22 Jul 2021, updated 25 Jan 2022)", U["cdcchl"],
  "Pregnancy: recommended 'Azithromycin 1 g orally in a single dose'; alternative 'Amoxicillin 500 mg orally 3 times/day for 7 days'. Test of cure 'at approximately 4 weeks after therapy completion during pregnancy'. Infants and children <45 kg: erythromycin base or ethylsuccinate '50 mg/kg body weight/day orally divided into 4 doses daily for 14 days'; 'Data are limited regarding the effectiveness and optimal dose of azithromycin for treating chlamydial infection'; test of cure 'approximately 4 weeks after treatment is completed'. 'An association between oral erythromycin and azithromycin and infantile hypertrophic pyloric stenosis (IHPS)' reported; 'Infants treated with either of these antimicrobials should be followed for IHPS signs and symptoms.' Adults: 'Erythromycin is no longer recommended because of the frequency of gastrointestinal side effects.' Adult alternatives: azithromycin 1 g single dose or 'Levofloxacin 500 mg orally once daily for 7 days'." + EX),
"nhslac": src("NHS, How and when to take lactulose (last reviewed 8 Sep 2026)", U["nhslac"],
  "No doses printed (follow doctor/pharmacist and leaflet). 'It can take 2 to 3 days to start working.' 'See a doctor for advice if you've taken lactulose for more than 3 days and your symptoms have not improved or have got worse.' 'It's important to drink plenty of fluid when taking lactulose to avoid dehydration.' 'You can take lactulose if you're pregnant, but it's best to speak to a pharmacist or doctor first.' 'You can take lactulose while breastfeeding.'" + EX),
"spclac": src("Lactulose 10 g/15 ml oral solution sachets, Summary of Product Characteristics (Esteve Pharmaceuticals; revision 05/2022), via emc medicines.org.uk", U["spclac"],
  "'One sachet (15 ml) contains 10 g lactulose'. Constipation: adults and adolescents over 14 starting dose '15-45 ml daily', maintenance '15-30 ml daily'; children aged 7-14 starting and maintenance '15 ml daily'; up to 6 years: 'For a precise dosing for infants, toddlers and children up to 6 years, lactulose is available in bottles' (no ml dose on this SmPC). Contraindications: hypersensitivity; 'Use in patients with galactosaemia'; acute inflammatory bowel disease, gastrointestinal obstruction or subocclusive syndromes, digestive perforation or risk of it, painful abdominal syndromes of undetermined cause. Pregnancy: 'may be considered during pregnancy if necessary'; breastfeeding: 'can be used during breastfeeding'." + EX, 2),
"nhssen": src("NHS, How and when to take senna + Who can and cannot take senna (both last reviewed 24 Sep 2026)", U["nhssen"],
  "No doses printed (leaflet/emc/pharmacist). Once a day, usually in the evening before bed; works in around 8 to 12 hours; start with the lowest dose. 'Do not take senna for more than 7 days unless a doctor or pharmacist has advised you to.' See a doctor after 3 days without improvement. 'Most adults and children aged 12 years and over can take senna.' 'Children younger than 12 years can only have senna if it's prescribed by a doctor.' Not suitable: past allergic reaction or serious side effect from senna or another laxative; 'a bowel condition such as irritable bowel syndrome, diverticular disease or Crohn's disease'; 'a blockage in your bowel that is not from constipation'; 'kidney or heart problems'. 'You can usually take senna if you're pregnant, but it's best to speak to a pharmacist or doctor.' 'You can take senna while breastfeeding, if your baby is aged 1 month or older.' (Second page: " + U["nhssen2"] + ")" + EX),
"pilsen": src("Boots Senna 7.5mg Tablets 12 Years Plus, patient information leaflet (revised Feb 2024), via emc medicines.org.uk", U["pilsen"],
  "Each tablet 'corresponding to 7.5 mg hydroxyanthracene glycosides, calculated as Sennoside B'. Adults: 'Take two tablets at bedtime when required.' 'Children over 12 years: One tablet at bedtime when required.' 'This medicine should not be used in children under 12 years old.' 'Not to be used for more than one week.' 'Usually it is sufficient to take this medicine up to two to three times a week.' Do not take if allergic, under 12, or 'If you have appendicitis'. 'Do not take Boots Senna 7.5mg Tablets 12 Years Plus if you are pregnant or breast-feeding'." + EX, 2),
"onc21": src("MSF Essential obstetric and newborn care, 2.1 Abortion (2.1.3 Management; no update date on page)", U["onc21"],
  "Missed abortion before 13 weeks LMP: misoprostol '600 micrograms sublingually or 800 micrograms vaginally (in the posterior fornix)'; if expulsion has not started by 3 hours repeat every 3 hours, maximum '3 doses in total'; or manual vacuum aspiration. Missed abortion 13 to 22 weeks: mifepristone '200 mg single dose', then 1 to 2 days later misoprostol '400 micrograms sublingually or intravaginally' every 4 to 6 hours until labour starts, repeated the next day if needed; or misoprostol alone on the same schedule; 2 or more previous uterine scars, grand multiparity or uterine overdistention: prefer the combined regimen, misoprostol '200 micrograms every 6 hours', monitor for impending rupture. Incomplete abortion before 13 weeks: misoprostol '400 micrograms sublingually or 600 micrograms PO single dose' (aspiration under local anaesthesia preferred). 13 to 22 weeks: misoprostol '400 micrograms sublingually every 3 hours until expulsion'; no expulsion after 3 additional doses: consider instrumental evacuation. Septic abortion: amoxicillin/clavulanic acid IV '1 g every 8 hours' + gentamicin IM '5 mg/kg once daily', or ampicillin IV '2 g every 8 hours' + metronidazole IV '500 mg every 8 hours' + gentamicin; evacuate 'as soon as possible, irrespective of gestational age'. No misoprostol contraindications listed on the page." + EX),
"whoabo": src("WHO, Abortion care guideline, second edition: executive summary (year not printed on the page read)", U["whoabo"],
  "Rec. 36a incomplete abortion (<14 weeks uterine size): '600 μg misoprostol administered orally or 400 μg misoprostol administered sublingually'. Rec. 36b (>=14 weeks): 'repeat doses of 400 μg misoprostol administered sublingually, vaginally or buccally every 3 hours'; providers 'should use caution and clinical judgement' on maximum doses. Rec. 31 missed abortion <14 weeks: '200 mg mifepristone administered orally, followed by 800 μg misoprostol'; alternative '800 μg misoprostol administered by any route (buccal, vaginal or sublingual)'; 'The minimum recommended interval between use of mifepristone and misoprostol is 24 hours.' Rec. 32 intrauterine fetal demise >=14 to <=28 weeks: '200 mg mifepristone administered orally, followed 1–2 days later by repeat doses of 400 μg misoprostol' 'administered sublingually or vaginally every 4–6 hours'; alternative misoprostol alone same. Prior uterine incision: providers 'decide the maximum number of doses of misoprostol'. Rec. 8: '<12 weeks: Recommend against anti-D immunoglobulin administration'; 'Standard of care applies for anti-D administration at gestational ages >= 12 weeks.'" + EX),
"nhstxa": src("NHS, How and when to take tranexamic acid (last reviewed 9 Mar 2023; next review was due 9 Mar 2026)", U["nhstxa"],
  "'Tranexamic acid comes as 500mg tablets.' '2 or 3 tablets, taken 3 times a day'; 'You'll usually take this medicine for 4 days for heavy periods.' 'If this is not working well enough to control your bleeding, your doctor may tell you to take 2 tablets 4 times day.' Children: 'the doctor will use your child's weight or age to work out the right dose.' (Fetch summary says the page does not tie the 2-3 tablet dose to heavy periods in the same sentence.)" + EX),
"piltxa": src("Evana Heavy Period Relief 500 mg tablets (tranexamic acid), patient information leaflet (revised Apr 2026), via emc medicines.org.uk", U["piltxa"],
  "'The recommended dose is two tablets taken 3 times a day' for 'up to 4 days'; if bleeding is not reduced 'an extra 2 tablets at night'; 'Do not take more than 8 tablets per day.' 'Do not give to children and adolescents under 18 years of age.' 'not for use in the elderly'; over 45 talk to a pharmacist or doctor first. See a doctor if 'your bleeding has not been reduced ... after using it for 3 periods in a row' or 'if you do not feel better or if you feel worse after 4 days'. Do not take if: 'you have or have ever had a blood clot, for example in your leg or lungs'; family history of blood clots; 'you have kidney problems'; 'you have fits or seizures'; 'you are taking oral contraceptives (\"the pill\")'; 'your periods are irregular'; pregnant. 'Do not take Evana Heavy Period Relief if you are pregnant as it may cause problems for your unborn baby.' Breastfeeding: ask a pharmacist or doctor." + EX, 2),
"nhsflx": src("NHS, How and when to take fluoxetine (last reviewed 1 Jun 2026)", U["nhsflx"],
  "No doses printed. 'You usually take fluoxetine once a day.' Doctor 'may prescribe a lower dose to start with and then increase it after 3 or 4 weeks.' 'It can take a few weeks before your symptoms start to improve.' Depression: 'you'll probably need to keep taking it for several months, or longer.' 'But do not suddenly stop taking it because it may cause withdrawal symptoms.' Doctor 'will gradually reduce your dose over several weeks or months.'" + EX),
"spcflx": src("Fluoxetine 20mg Capsules, hard, Summary of Product Characteristics (Morningside Healthcare; revision 23/07/2024), via emc medicines.org.uk", U["spcflx"],
  "Adults, major depressive episodes: start 20 mg daily; review within 3 to 4 weeks; if insufficient, increase gradually to a maximum of 60 mg; treat at least 6 months. Children and adolescents 8 years and over (moderate to severe depression): start 10 mg under specialist supervision; after 1 to 2 weeks may go to 20 mg/day; experience above 20 mg/day minimal. Elderly: daily dose should generally not exceed 40 mg; maximum 60 mg/day. Hepatic impairment: lower or less frequent dose, e.g. 20 mg every second day. Stopping: avoid abrupt stopping; taper over at least 1 to 2 weeks. Contraindications: irreversible non-selective MAOIs (e.g. iproniazid); metoprolol used in cardiac failure. Tamoxifen: co-administration should whenever possible be avoided. Suicidality risk under 25; serotonin syndrome; seizures; bleeding with anticoagulants, aspirin, NSAIDs; hyponatraemia (4.5/4.8). Pregnancy: first-trimester cardiovascular defects about 2 in 100 vs 1 in 100; late pregnancy PPHN about 5 per 1,000 vs 1 to 2 per 1,000; use only if needed. Breastfeeding: passes into milk; consider stopping breastfeeding or lowest effective dose." + PA, 2),
"mhgap": src("WHO mhGAP Intervention Guide version 2.0 (2016), Depression module, Table 1 p. 29 and pp. 28, 31 (WHO Regional Office for Africa copy on afro.who.int)", U["mhgap"],
  "Fluoxetine: 'Start 10 mg daily for one week then 20 mg daily. If no response in 6 weeks, increase to 40 mg (maximum 80 mg).' Elderly/medically ill: 'Start 10 mg daily, then increase to 20 mg (maximum 40 mg).' 'preferred choice'. Adolescents: 'Start 10 mg daily. Increase to 20 mg daily if no response in 6 weeks (maximum 40 mg).' Side effects: 'Sedation, insomnia, headache, dizziness, gastrointestinal disturbances, changes in appetite, and sexual dysfunction'; serious: 'bleeding abnormalities in those who use aspirin or other non-steroidal anti-inflammatory drugs, low sodium levels'. Caution 'persons with history of seizure'; 'Avoid combination with warfarin (may increase bleeding risk)'. p. 28: 'If the woman is breastfeeding, avoid long acting antidepressant medication such as fluoxetine'; pregnancy: avoid antidepressants if possible, if no response to psychosocial interventions consider the lowest effective dose; adolescents return weekly for the first 4 weeks to monitor suicidal thoughts. Continue 'at least 9-12 months after the resolution of symptoms'. p. 31: 'Taper the dose of medication gradually, over a minimum of 4 weeks.'" + EX),
"dbth": src("Doncaster and Bassetlaw Teaching Hospitals NHS FT (DBTH), Prescribing Guidelines for Tobacco Dependency v1 (approved D&TC Nov 2025, review Nov 2028)", U["dbth"],
  "Adult patches (>=18 years): moderate/heavy (>10 cigarettes/day) 'TTS 30 21mg/24h for 6-8 weeks', then '14mg/24h for 2 weeks', then '7mg/24h for 2 weeks'; light (<10/day) '14mg/24h for 6-8 weeks', then '7mg/24h for 2-4 weeks'. Pregnancy, postnatal, breastfeeding (16-hour patches): moderate/heavy 'Nicorette Invisi 25mg/16h for 8 weeks', then '15mg/16h for 2 weeks', then '10mg/16h for 2 weeks'; light '15mg/16h for 8 weeks', then '10mg/16h for 4 weeks'; 'no more than 16 hours in any 24-hour period', removed at bedtime; varenicline and bupropion 'should not be offered to pregnant or breastfeeding women'. Patches '+/- lozenges first-line'. Lozenge 2mg (<20 cigarettes/day) or 4mg (>20/day or failed low strength): one every 1-2 hours when urged, max 15/day. Inhalator 15mg cartridge: max 6 per day. Mouth spray 1mg/spray: 1-2 sprays per episode, max 2 per episode, up to 4/hour, max 64/day. Gum, nasal spray, under 18s, cardiovascular disease not addressed." + EX),
"hland": src("NHS Highland formulary F105, Nicotine dependence (Right Decisions, NHS Scotland; latest update 09/12/24)", U["hland"],
  "Patch 24-hour '7mg/24 hours, 14mg/24 hours, 21mg/24 hours'; 16-hour (Nicorette Invisipatch) '10mg/16 hours, 15mg/16 hours, 25mg/16 hours'; lozenge 1mg, 2mg; mini lozenge 2mg, 4mg; gum 2mg, 4mg; inhalator '15mg/cartridge'; mouth spray '1mg/metered dose'; nasal spray '500 micrograms/metered spray'. 'Nicorette Invisipatch® is recommended for pregnant women and those who suffer sleep disturbance with the 24-hour patch.' 'Sprays are fast-acting and may be particularly targeted for heavy smokers.' No doses or durations printed (points to BNF)." + EX),
}
BASE = dict(alternative_names=[], dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None,
 min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None, newborn_ok=False, adult_dose_mg=None, adult_dose=None, fixed_dose=None,
 duration=None, strengths=[], contraindications=[], warnings=[], seek_help=[], sources=[], disagreements=[], status="Provisional", alternative_doses=[], field_notes=[])
NAMES = {"Cefazolin": ["cefazoline", "Ancef"], "Clindamycin": ["Cleocin", "Dalacin"], "Erythromycin": ["Erythrocin", "Ery-Tab"],
 "Amoxicillin": ["amoxycillin", "Amoxil"], "Lactulose": ["Duphalac", "Lactugal"], "Senna": ["sennosides", "Senokot"],
 "Misoprostol": ["Cytotec"], "Mifepristone": ["Mifeprex", "RU-486"], "Tranexamic acid": ["Cyklokapron", "Evana", "TXA"],
 "Fluoxetine": ["Prozac"], "Nicotine": ["nicotine replacement therapy", "NRT", "nicotine patch", "nicotine lozenge", "nicotine mouth spray", "Nicotinell", "NiQuitin", "Nicorette"]}
LIVE = {e["id"]: e for e in json.load(open(os.path.join(HERE, "..", "drug_doses.json")))["entries"]}
for e in LIVE.values():  # keep alternative_names identical to live entries of the same medicine, where they exist
    if e["name"] in NAMES and e.get("alternative_names") and e["name"] not in ("Nicotine",):
        NAMES[e["name"]] = list(e["alternative_names"])
OUT = []
def E(id, name, route, ind, srcs, **kw):
    assert id not in LIVE, id
    e = copy.deepcopy(BASE); e.update(id=id, name=name, route=route, indication=ind, sources=[S[s] for s in srcs])
    e["alternative_names"] = list(NAMES.get(name, []))
    for k in ("strengths", "contraindications", "warnings", "seek_help", "disagreements", "alternative_doses", "field_notes"): e[k] = list(kw.pop(k, []))
    e.update(kw)
    e["field_notes"].append("Drafter round 8b 2026-12-23: alternative_names are writer knowledge (copied from live entries of the same medicine where they exist), not read on a page.")
    OUT.append(e); return e
def ALT(label, when, url, quote, **kw):
    a = dict(label=label, when=when, dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None, duration=None,
             fixed_dose=None, source_url=url, quote=quote, min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None, covers_outside_main=False)
    a.update(kw); return a

# ---------------- 1. Cefazolin adult over 120 kg (held from 8a; re-checked from scratch against UNMC and UTH ortho)
held = json.load(open(os.path.join(HERE, "round8a_held.json")))[0]
assert held["id"] == "cefazolin_open_fracture_adult_over120kg"
h = copy.deepcopy(held)
h["sources"] = [S["unmc"], S["uthortho"]]
h["contraindications"] = ["Severe cephalosporin allergy: clindamycin 900 mg IV every 8 hours instead (UNMC; UTH orthopaedics uses it for 'penicillin allergic') - see clindamycin_open_fracture_adult."]
h["warnings"] = [w for w in h["warnings"] if "not drafted as an entry yet" not in w and not w.startswith("Severe cephalosporin allergy: clindamycin")] + [
    "Severe allergy: clindamycin 900 mg IV every 8 hours (UNMC 'Severe cephalosporin allergy'; UTH orthopaedics 'If penicillin allergic'), entry clindamycin_open_fracture_adult. Known MRSA colonisation: add vancomycin 15 mg/kg IV every 12 hours (UNMC; not drafted).",
    "UTH orthopaedics: 'Doses and regimens are adjusted based on patient weight and allergies when indicated' - it prints no weight step itself."]
h["disagreements"] = ["UNMC (open fracture types I-II) prints 3 g every 8 hours over 120 kg; UTH orthopaedics (open fracture Gustilo I-II) prints 2 g 'immediately and q8 hours x 3 total doses' with no weight step, only 'adjusted based on patient weight ... when indicated'. Same use; both kept. UTH paediatric consensus (closed fractures, different use) prints 3 g over 100 kg (live cefazolin entries)."]
h["field_notes"] = held["field_notes"] + [
    "Drafter round 8b 2026-12-23: re-checked from scratch. UNMC re-opened today: 'Preferred: Cefazolin 2 g (3 g if > 120 kg) IV q8h', 'Duration of prophylaxis: 24 hours' - match. UTH orthopaedics re-opened: no weight step; added as a source for the regimen and as a disagreement. 3 g figure still single-source (UNMC) -> Provisional. Needs both round 8b vets."]
h["sources"][0] = dict(S["unmc"])
OUT.append(h)

FW = ["Open fracture = broken bone with a wound over it. These are PROPHYLAXIS courses given alongside surgical washing-out (debridement) and wound care; antibiotics do not replace cleaning the wound (writer adaptation). Without surgery the infection risk is much higher - get skilled help.",
      "Check tetanus (live entries tetanus_vaccine_wound_*, tetanus_immune_globulin_wound)."]
FH = ["Open fracture: splint, cover the wound, give the first antibiotic dose as soon as possible and get surgical help (writer adaptation).",
      "Spreading redness, pus, fever or foul smell from the wound: infection, not prophylaxis - get help (writer adaptation)."]

# ---------------- 2. Clindamycin adult open fracture, severe allergy
E("clindamycin_open_fracture_adult", "Clindamycin", "IV", "open fracture antibiotic prophylaxis with severe penicillin or cephalosporin allergy: adult",
  ["unmc", "uthortho"], fixed_dose="Adult: 900 mg IV every 8 hours for 24 hours (UNMC 'Clindamycin 900 mg IV q8h', 'Duration of prophylaxis: 24 hours'; UTH orthopaedics '900mg IV immediately and q8 hours x 3 total doses').",
  frequency="every 8 hours", min_age_years=18, adult_dose_mg=900, max_single_dose_mg=900,
  duration="24 hours (UNMC); first dose immediately then every 8 hours, 3 doses in total (UTH orthopaedics)",
  warnings=FW + ["Which allergy: UNMC gives clindamycin for 'Severe cephalosporin allergy'; UTH orthopaedics for 'penicillin allergic'. Both kept (see disagreements).",
   "This is for types I-II (UNMC; UTH Gustilo I and II). Type III with severe cephalosporin allergy: UNMC uses levofloxacin 500 mg IV every 24 hours (+ metronidazole 500 mg IV every 8 hours if soil/faecal contamination) - not drafted.",
   "Known MRSA colonisation: add vancomycin 15 mg/kg IV every 12 hours (UNMC; not drafted).",
   "No pregnancy statement on either opened page (GAP)."],
  seek_help=FH + ["First line without severe allergy: cefazolin (cefazolin_open_fracture_adult, cefazolin_open_fracture_adult_over120kg); type III: ceftriaxone_open_fracture_type3_adult."],
  disagreements=["Trigger differs: UNMC 'Severe cephalosporin allergy'; UTH orthopaedics 'If penicillin allergic'. Same dose (900 mg IV every 8 hours); duration UNMC 24 hours, UTH 3 total doses (first immediately). Both shown, not ranked."],
  confirm_condition={"keywords": ["allerg"], "question": "Does the person have a SEVERE penicillin or cephalosporin allergy (anaphylaxis, or a severe reaction such as hives with breathing trouble)? This entry is the allergy option only; first line is cefazolin (types I-II) or ceftriaxone (type III)."},
  status="Verified",
  field_notes=["Dose 900 mg every 8 hours read on two Tier 2 pages from different publishers (UNMC, UTH orthopaedics) -> Verified for the dose; the allergy trigger and duration wording differ and both are kept.",
   "confirm_condition copied from clindamycin_open_fracture_child (same gate)."])

# ---------------- 3. Erythromycin chlamydia child under 45 kg
E("erythromycin_chlamydia_child_under45kg", "Erythromycin", "oral", "chlamydia (cervicitis; urethritis): infant or child under 45 kg",
  ["cdcchl"], dose_mg_per_kg=[12.5, 12.5], frequency="4 times a day", doses_per_day=[4, 4], max_daily_mg_per_kg=50,
  min_age_years=0.083, max_age_years=17.99, max_weight_kg=45, duration="14 days (CDC)",
  strengths=["erythromycin base or ethylsuccinate (CDC names both; strengths not printed)"],
  warnings=["CDC 2021: '50 mg/kg body weight/day orally divided into 4 doses daily for 14 days' (erythromycin base or ethylsuccinate). 12.5 mg/kg per dose is writer arithmetic (50 / 4).",
   "No maximum single or daily dose in mg is printed on the opened page (GAP). Over about 40 kg the arithmetic dose (e.g. 44 kg x 12.5 = 550 mg 4 times a day) is above common adult tablet doses - check with a clinician (writer note).",
   "Infants: 'An association between oral erythromycin and azithromycin and infantile hypertrophic pyloric stenosis (IHPS)' (CDC); 'Infants treated with either of these antimicrobials should be followed for IHPS signs and symptoms' (forceful vomiting after feeds).",
   "Test of cure: 'approximately 4 weeks after treatment is completed' (CDC).",
   "CDC child rows also print azithromycin 1 g single dose for '>=45 kg and <8 years' and for '>=8 years' (see azithromycin_chlamydia_adult alternatives; 8 years and over also doxycycline). 'Data are limited regarding the effectiveness and optimal dose of azithromycin' for children under 45 kg (CDC).",
   "Chlamydia in a child may mean sexual abuse - protect the child (writer adaptation; see card guidance on abuse).",
   "Newborns (under 1 month) are not covered by this entry: CDC has a separate neonatal section that was not opened (GAP)."],
  seek_help=["Newborn with sticky eyes or cough and fast breathing in the first weeks: different (neonatal) section - get help (writer adaptation).",
   "Vomiting after every feed in a baby on erythromycin: pyloric stenosis risk - get help (CDC IHPS warning)."],
  disagreements=["CDC prints two child rows that overlap: under 45 kg = erythromycin; 8 years and over = azithromycin (no weight) or doxycycline. A child 8+ under 45 kg fits both; both kept (Vetter B 8a noted the same)."],
  field_notes=["Single source (CDC; AAFP restates CDC and its opened quote did not include this row) -> Provisional.", "min_age 1 month is a writer choice (neonatal section not opened); max_weight 45 from CDC '<45 kg'; max_age 17.99 writer choice."])

# ---------------- 4. Amoxicillin chlamydia in pregnancy
E("amoxicillin_chlamydia_pregnancy", "Amoxicillin", "oral", "chlamydia in pregnancy (alternative when azithromycin cannot be used)",
  ["cdcchl"], fixed_dose="Pregnant: 500 mg by mouth 3 times a day for 7 days (CDC 2021 alternative regimen in pregnancy).",
  frequency="3 times a day", adult_dose_mg=500, duration="7 days (CDC)", pregnancy_only=True, strengths=["500 mg capsule (strength as in the regimen)"],
  contraindications=["Penicillin allergy (writer adaptation: standard class rule)."],
  warnings=["CDC recommended regimen in pregnancy is azithromycin 1 g by mouth single dose (azithromycin_chlamydia_adult); amoxicillin is the CDC alternative.",
   "CDC lists amoxicillin as an alternative 'Because of concerns regarding chlamydia persistence after exposure to penicillin-class antibiotics' (fetch-summary wording; vetters re-read the exact sentence).",
   "Test of cure 'at approximately 4 weeks after therapy completion during pregnancy' (CDC).",
   "MSF CG pregnancy options (live azithromycin/doxycycline entries): azithromycin 1 g single dose, or erythromycin 1 g 2 times daily or 500 mg 4 times daily for 7 days. Doxycycline is not used in pregnancy.",
   "Partner: treat the partner too (MSF CG wording in live chlamydia entries)."],
  seek_help=["Lower belly pain with fever, or bleeding in pregnancy: get help (writer adaptation)."],
  field_notes=["Single source (CDC) -> Provisional.", "CDC prints no age band for the pregnancy row; min_age null and pregnancy_only gate the entry (writer choice)."])

# ---------------- 5-6. Lactulose
LW = ["NHS: 'It can take 2 to 3 days to start working.' 'It's important to drink plenty of fluid when taking lactulose to avoid dehydration.'",
      "Pregnancy: 'may be considered during pregnancy if necessary' (SmPC); 'You can take lactulose if you're pregnant, but it's best to speak to a pharmacist or doctor first' (NHS). Breastfeeding: can be used (SmPC, NHS).",
      "Doses are in ml of lactulose solution with 10 g per 15 ml (SmPC sachet strength). Other bottle strengths: check the label (writer note)."]
LC = ["Galactosaemia (SmPC).", "Gut blockage (obstruction or subocclusive syndrome), perforation or risk of it, acute inflammatory bowel disease, or belly pain of unknown cause (SmPC)."]
LS = ["See a doctor if taken for more than 3 days with no improvement or getting worse (NHS).", "Severe belly pain, swollen hard belly, vomiting, or no wind passed: possible blockage - do not give a laxative, get help (writer adaptation from SmPC contraindications)."]
E("lactulose_constipation_adult", "Lactulose", "oral", "constipation: adult and adolescent 15 and over",
  ["spclac", "nhslac"], fixed_dose="Start 15-45 ml daily, then 15-30 ml daily to keep going (lactulose 10 g/15 ml; SmPC: adults and adolescents over 14).",
  frequency="daily", min_age_years=15, duration="As needed; see a doctor after more than 3 days without improvement (NHS).",
  strengths=["10 g/15 ml oral solution (sachet 15 ml)"], contraindications=LC, warnings=LW, seek_help=LS,
  field_notes=["Dose read only on the SmPC (NHS prints no dose) -> Provisional.", "SmPC says 'over 14' for the adult dose and '7-14' for the child dose; a 14-year-old fits both, so this entry starts at 15 and 14-year-olds get the lower child dose (writer boundary choice, stricter)."])
E("lactulose_constipation_child_7to14", "Lactulose", "oral", "constipation: child 7 to 14 years",
  ["spclac", "nhslac"], fixed_dose="Child 7-14 years: 15 ml daily, start and maintenance (lactulose 10 g/15 ml; SmPC).",
  frequency="daily", min_age_years=7, max_age_years=14.99, duration="As needed; see a doctor after more than 3 days without improvement (NHS).",
  strengths=["10 g/15 ml oral solution (sachet 15 ml)"], contraindications=LC, warnings=LW + ["Under 7 years: the opened SmPC prints no ml dose ('lactulose is available in bottles' for precise dosing up to 6 years) - GAP."], seek_help=LS,
  field_notes=["Single source for the dose -> Provisional.", "max_age 14.99 so 14-year-olds stay on the child dose (writer boundary choice)."])

# ---------------- 7-8. Senna
SC = ["Under 12: Boots PIL 'should not be used in children under 12 years old'; NHS 'only ... if it's prescribed by a doctor'.",
      "Appendicitis (PIL); a blockage in the bowel that is not from constipation; bowel conditions such as IBS, diverticular disease or Crohn's disease; kidney or heart problems (NHS).",
      "Pregnancy: 'Do not take Boots Senna 7.5mg Tablets 12 Years Plus if you are pregnant or breast-feeding' (PIL). NHS: 'You can usually take senna if you're pregnant, but it's best to speak to a pharmacist or doctor.' Sources disagree - both shown."]
SW = ["Not for more than 7 days unless advised (NHS); 'Not to be used for more than one week' (PIL). 'Usually it is sufficient to take this medicine up to two to three times a week' (PIL).",
      "Works in around 8 to 12 hours; take in the evening before bed; start with the lowest dose (NHS).",
      "Breastfeeding: NHS 'You can take senna while breastfeeding, if your baby is aged 1 month or older'; PIL says do not take while breast-feeding. Both shown.",
      "Tablet strength: 7.5 mg hydroxyanthracene glycosides calculated as sennoside B (Boots PIL). Other products: check the label (writer note)."]
SH = ["See a doctor after 3 days without improvement (NHS).", "Severe belly pain, vomiting, or a swollen hard belly: possible blockage or appendicitis - no laxative, get help (writer adaptation)."]
SD = ["Pregnancy and breastfeeding: Boots PIL says do not take; NHS says usually can (pregnancy, speak to a pharmacist/doctor first) and can while breastfeeding a baby 1 month or older. Different publishers, same use; both kept, PIL is the stricter."]
E("senna_constipation_adult", "Senna", "oral", "constipation: adult",
  ["pilsen", "nhssen"], fixed_dose="Adult: two 7.5 mg tablets at bedtime when required (Boots PIL).", frequency="once a day at bedtime when required",
  min_age_years=18, duration="Not more than 7 days (NHS) / one week (PIL) unless advised.", avoid_in_pregnancy=True,
  strengths=["7.5 mg tablet (sennoside B equivalent)"], contraindications=SC, warnings=SW, seek_help=SH, disagreements=SD,
  field_notes=["Dose read only on the Boots PIL (NHS prints no dose) -> Provisional.", "avoid_in_pregnancy set because the PIL says do not take in pregnancy; NHS disagrees (both kept)."])
E("senna_constipation_child_12to17", "Senna", "oral", "constipation: child 12 to 17 years",
  ["pilsen", "nhssen"], fixed_dose="Child 12 years and over: one 7.5 mg tablet at bedtime when required (Boots PIL 'Children over 12 years').", frequency="once a day at bedtime when required",
  min_age_years=12, max_age_years=17.99, duration="Not more than 7 days (NHS) / one week (PIL) unless advised.", avoid_in_pregnancy=True,
  strengths=["7.5 mg tablet (sennoside B equivalent)"], contraindications=SC, warnings=SW + ["Under 12: no dose; NHS says only if prescribed by a doctor (GAP)."], seek_help=SH, disagreements=SD,
  field_notes=["Single source for the dose -> Provisional.", "PIL says 'over 12' for the dose and 'under 12' must not; 12-year-olds are included (writer boundary choice; NHS '12 years and over')."])

# ---------------- 9-13. Misoprostol / mifepristone, abortion care (pregnancy_only)
MW = ["Incomplete abortion = miscarriage (or abortion) with tissue still in the womb; missed abortion = the pregnancy has stopped but has not come out (writer definitions).",
      "Before giving: check for heavy bleeding and infection. Septic abortion (fever, foul discharge): MSF gives antibiotics and evacuation 'as soon as possible, irrespective of gestational age' - amoxicillin/clavulanic acid IV 1 g every 8 hours + gentamicin IM 5 mg/kg once daily, or ampicillin IV 2 g every 8 hours + metronidazole IV 500 mg every 8 hours + gentamicin (MSF ONC 2.1; live amoxicillin_clavulanate_iv_obstetric_infection).",
      "Anti-D (Rh-negative women): WHO 'Recommend against' under 12 weeks; 'Standard of care applies' at 12 weeks or more (no dose on the page read).",
      "Ectopic pregnancy (pregnancy outside the womb) is a different diagnosis - pain on one side, fainting, shoulder-tip pain: misoprostol does not treat it; get help (writer adaptation; MSF lists ectopic in the differential diagnosis).",
      "MSF ONC 2.1 lists no misoprostol contraindications. Prior uterine incision (caesarean): WHO says providers 'decide the maximum number of doses of misoprostol'.",
      "Live misoprostol_pph (bleeding after birth) is a different use with different doses."]
MH = ["Very heavy bleeding (soaking pads), fever, foul discharge, severe pain, or fainting: get skilled help - evacuation (aspiration) may be needed (MSF ONC 2.1; writer adaptation).",
      "No expulsion after the doses listed: MSF says consider instrumental evacuation."]
E("misoprostol_incomplete_abortion_before13wk", "Misoprostol", "sublingual or oral", "incomplete abortion before 13 weeks (tissue left in the womb)",
  ["onc21", "whoabo"], fixed_dose="Single dose: 400 micrograms under the tongue (sublingual) OR 600 micrograms by mouth (MSF ONC: before 13 weeks LMP; WHO Rec. 36a: uterine size under 14 weeks, '600 μg ... orally or 400 μg ... sublingually').",
  frequency="once", pregnancy_only=True, duration="Single dose (MSF; WHO prints no repeat for this regimen)", strengths=["200 microgram tablet (writer note: common strength, as in misoprostol_pph)"],
  warnings=MW + ["MSF: aspiration under local anaesthesia is preferred for incomplete abortion before 13 weeks; misoprostol is the medicine option."],
  seek_help=MH,
  disagreements=["Gestation cut-off: MSF 'before 13 weeks LMP'; WHO 'uterine size' under 14 weeks. Same dose. Both kept."],
  status="Verified", field_notes=["Same dose and routes read on MSF ONC 2.1 and WHO Abortion care guideline executive summary (different publishers, both Tier 1) -> Verified.", "Doses are micrograms; adult_dose_mg left null on purpose so no mg figure is shown."])
E("misoprostol_incomplete_abortion_13to22wk", "Misoprostol", "sublingual", "incomplete abortion at 13 to 22 weeks",
  ["onc21", "whoabo"], fixed_dose="400 micrograms under the tongue every 3 hours until expulsion (MSF ONC 13-22 weeks; WHO Rec. 36b at 14 weeks or more: 400 μg sublingually, vaginally or buccally every 3 hours).",
  frequency="every 3 hours", pregnancy_only=True, duration="Until expulsion. MSF: no expulsion after 3 additional doses - consider instrumental evacuation. WHO: use 'caution and clinical judgement' on maximum doses.",
  strengths=["200 microgram tablet (writer note)"], warnings=MW + ["WHO also allows vaginal or buccal (inside the cheek) routes at the same dose and interval."], seek_help=MH,
  disagreements=["Gestation: MSF 13 to 22 weeks; WHO 14 weeks or more (uterine size), no upper limit on the page read. Dose limit: MSF 'consider instrumental evacuation' after 3 additional doses; WHO leaves the maximum to clinical judgement. Same dose and interval; both kept."],
  status="Verified", field_notes=["400 micrograms every 3 hours read on MSF and WHO -> Verified (dose). Limits differ and are shown."])
E("misoprostol_missed_abortion_before13wk", "Misoprostol", "sublingual or vaginal", "missed abortion before 13 weeks (pregnancy stopped but not expelled)",
  ["onc21", "whoabo"], fixed_dose="MSF (before 13 weeks LMP): 600 micrograms under the tongue OR 800 micrograms in the vagina (posterior fornix); if expulsion has not started by 3 hours, repeat every 3 hours, maximum 3 doses in total. WHO (under 14 weeks): mifepristone 200 mg by mouth, then at least 24 hours later misoprostol 800 micrograms; or misoprostol 800 micrograms alone by any route (buccal, vaginal or sublingual).",
  frequency="every 3 hours (MSF, up to 3 doses)", pregnancy_only=True, duration="MSF: up to 3 doses in total. WHO repeat schedule not read (GAP).",
  strengths=["200 microgram tablet (writer note)"], warnings=MW + ["MSF: 'no urgency' for evacuation without signs of infection or heavy bleeding; manual vacuum aspiration is the alternative. Bleeding and cramping expected within 3 hours (MSF)."],
  seek_help=MH,
  disagreements=["Sublingual dose differs for the same use: MSF 600 micrograms; WHO 800 micrograms (any route). Vaginal 800 micrograms agrees. WHO prefers mifepristone first (mifepristone_missed_abortion); MSF before 13 weeks uses misoprostol alone. All kept; MSF 600 micrograms is the lower sublingual figure. Gestation: MSF before 13 weeks LMP, WHO under 14 weeks."],
  alternative_doses=[ALT("WHO Rec. 31 (under 14 weeks)", "missed abortion under 14 weeks uterine size", U["whoabo"],
    "'200 mg mifepristone administered orally, followed by 800 μg misoprostol'; alternative '800 μg misoprostol administered by any route (buccal, vaginal or sublingual)'; 'minimum recommended interval ... is 24 hours'.",
    fixed_dose="800 micrograms misoprostol (buccal, vaginal or sublingual), alone or at least 24 hours after mifepristone 200 mg by mouth (WHO).", frequency="once (repeat not read)")],
  field_notes=["Sources disagree on the sublingual dose (600 vs 800) -> Provisional; 800 vaginal agreed by both."])
E("misoprostol_missed_abortion_13to22wk", "Misoprostol", "sublingual or vaginal", "missed abortion or fetal death at 13 to 22 weeks",
  ["onc21", "whoabo"], fixed_dose="400 micrograms under the tongue or in the vagina every 4 to 6 hours until labour starts (repeat the next day if needed), starting 1 to 2 days after mifepristone 200 mg by mouth if available, or misoprostol alone on the same schedule (MSF ONC 13-22 weeks; WHO Rec. 32, 14 to 28 weeks). MSF: 2 or more previous uterine scars, grand multiparity or overdistended uterus - prefer the combined regimen and reduce misoprostol to 200 micrograms every 6 hours.",
  frequency="every 4 to 6 hours", pregnancy_only=True, duration="Until labour starts; repeat the next day if needed (MSF).",
  strengths=["200 microgram tablet (writer note)"],
  warnings=MW + ["Uterine scars (MSF): watch closely for impending uterine rupture (constant severe pain, bleeding, baby parts felt under the skin - writer adaptation)."], seek_help=MH,
  disagreements=["Gestation: MSF 13 to 22 weeks; WHO intrauterine fetal demise 14 to 28 weeks. Same dose and interval. Reduced 200 micrograms every 6 hours with uterine scars is MSF only; WHO leaves the number of doses with prior uterine incision to the provider. All kept."],
  alternative_doses=[ALT("MSF: 2 or more uterine scars, grand multiparity or overdistended uterus", "missed abortion 13-22 weeks with 2+ uterine scars", U["onc21"],
    "prefer the combined regimen, reduce misoprostol to '200 micrograms every 6 hours,' and monitor closely for impending rupture",
    fixed_dose="200 micrograms every 6 hours, after mifepristone 200 mg (MSF).", frequency="every 6 hours")],
  status="Verified", field_notes=["400 micrograms every 4-6 hours read on MSF and WHO -> Verified (dose). Scar reduction single-source (MSF), shown as an alternative."])
E("mifepristone_missed_abortion", "Mifepristone", "oral", "missed abortion or fetal death in the womb: before misoprostol",
  ["onc21", "whoabo"], fixed_dose="200 mg by mouth, single dose, then misoprostol: under 14 weeks at least 24 hours later (WHO Rec. 31); 13/14 weeks and over 1 to 2 days later (MSF 13-22 weeks; WHO Rec. 32, 14-28 weeks).",
  frequency="once", adult_dose_mg=200, pregnancy_only=True, duration="Single dose",
  warnings=MW + ["Misoprostol after mifepristone: misoprostol_missed_abortion_before13wk (WHO alternative 800 micrograms) or misoprostol_missed_abortion_13to22wk (400 micrograms every 4-6 hours)."],
  seek_help=MH, disagreements=["MSF uses mifepristone only from 13 weeks (before 13 weeks MSF gives misoprostol alone); WHO recommends it before 14 weeks as well. Both kept."],
  status="Verified", field_notes=["200 mg single dose read on MSF and WHO -> Verified.", "Mifepristone is not a controlled substance (writer knowledge; check EXCLUDED_TOPICS policy with owner if in doubt)."])

# ---------------- 14. Tranexamic acid heavy periods
E("tranexamic_acid_heavy_periods", "Tranexamic acid", "oral", "heavy periods (heavy menstrual bleeding): women 18 and over",
  ["piltxa", "nhstxa"], fixed_dose="Adult women: 1 g (two 500 mg tablets) 3 times a day for up to 4 days, starting with the period; if bleeding is not reduced an extra 1 g (2 tablets) at night; no more than 8 tablets (4 g) a day (Evana PIL). NHS: 2 or 3 tablets (1 g to 1.5 g) 3 times a day, usually for 4 days for heavy periods; doctor may advise 2 tablets 4 times a day.",
  frequency="3 times a day", adult_dose_mg=1000, max_daily_mg=4000, min_age_years=18, duration="Up to 4 days per period (PIL; NHS 'usually ... for 4 days')", avoid_in_pregnancy=True,
  strengths=["500 mg tablet"],
  contraindications=["Pregnancy: 'Do not take Evana Heavy Period Relief if you are pregnant as it may cause problems for your unborn baby' (PIL).",
   "Past or family history of blood clots (leg or lungs); kidney problems; fits or seizures; taking the contraceptive pill; irregular periods (PIL)."],
  warnings=["Not for children and adolescents under 18 (PIL, over-the-counter product); NHS: for children 'the doctor will use your child's weight or age to work out the right dose' (no dose printed - GAP for heavy periods in girls under 18).",
   "PIL: 'not for use in the elderly'; over 45 talk to a pharmacist or doctor first. Breastfeeding: ask a pharmacist or doctor (PIL).",
   "Live tranexamic acid entries (IV, bleeding after birth and trauma) are different uses.",
   "'start with the period' is a writer adaptation (not on the opened pages)."],
  seek_help=["Bleeding not reduced after 3 periods in a row, or no better or worse after 4 days (PIL).", "Bleeding between periods, after sex or after the menopause, or soaking a pad every hour: get checked (writer adaptation)."],
  disagreements=["Dose: Evana PIL 1 g 3 times a day (+ 1 g at night if needed, max 4 g/day); NHS 1 g to 1.5 g 3 times a day, doctor may advise 1 g 4 times a day. Same use; PIL is the stricter (lower) starting dose. Both shown."],
  field_notes=["1 g 3 times a day appears in both, but the NHS fetch summary says its dose sentence is not tied to heavy periods; NHS page review date has passed (due 9 Mar 2026) -> Provisional.",
   "max_daily_mg 4000 and 1 g / 1.5 g are writer arithmetic from '8 tablets', '2 or 3 tablets' x 500 mg.", "min_age 18 from the PIL (over-the-counter limit)."])

# ---------------- 15-16. Fluoxetine depression
FC = ["Taking an irreversible MAOI antidepressant (e.g. iproniazid) (SmPC).", "Metoprolol used for heart failure (SmPC).",
      "Pregnancy: mhGAP - avoid antidepressants in pregnancy if possible; if no response to psychosocial help, consider the lowest effective dose. SmPC: first-trimester heart defects about 2 in 100 vs 1 in 100; late pregnancy lung problem in the newborn (PPHN) about 5 per 1,000 vs 1 to 2 per 1,000; use only if needed."]
FWn = ["Suicidal thoughts can increase early in treatment, especially under 25 (SmPC); check often in the first weeks and after dose changes. mhGAP: adolescents return weekly for the first 4 weeks.",
       "Do not stop suddenly (NHS). Taper: over at least 1 to 2 weeks (SmPC); over a minimum of 4 weeks (mhGAP) - both shown; the longer taper is the cautious one.",
       "Bleeding risk with aspirin, NSAIDs (ibuprofen) or warfarin (mhGAP 'Avoid combination with warfarin'; SmPC). Low sodium (confusion, fits) can occur, more with diuretics (SmPC, mhGAP).",
       "Seizures: caution with a history of seizures; avoid in unstable epilepsy (SmPC, mhGAP). Serotonin syndrome (agitation, fever, stiffness, shaking) with other serotonergic medicines: stop and get help (SmPC).",
       "Breastfeeding: mhGAP 'avoid long acting antidepressant medication such as fluoxetine'; SmPC: consider stopping breastfeeding or use the lowest effective dose.",
       "Tamoxifen: avoid taking together whenever possible (SmPC).",
       "Takes a few weeks to work (NHS). Live amitriptyline_depression is another medicine for the same illness."]
FH2 = ["Thoughts of suicide or self-harm, or a plan: urgent help; do not leave the person alone (writer adaptation; see mental health cards).", "Agitation, fever, rigidity or shaking after starting or raising the dose: possible serotonin syndrome - stop and get help (SmPC)."]
E("fluoxetine_depression_adult", "Fluoxetine", "oral", "depression (moderate to severe): adult",
  ["spcflx", "mhgap", "nhsflx"], fixed_dose="Adult: 20 mg once a day. SmPC: start 20 mg daily, review at 3-4 weeks, increase gradually if needed to a maximum of 60 mg a day. mhGAP: start 10 mg daily for one week then 20 mg daily; if no response in 6 weeks increase to 40 mg (maximum 80 mg). Older or medically ill adults: mhGAP start 10 mg then 20 mg (maximum 40 mg); SmPC generally not over 40 mg (maximum 60 mg).",
  frequency="once a day", adult_dose_mg=20, max_daily_mg=60, min_age_years=18, avoid_in_pregnancy=True,
  duration="At least 6 months (SmPC); at least 9-12 months after symptoms resolve (mhGAP); 'several months, or longer' (NHS).",
  strengths=["20 mg capsule", "20 mg dispersible tablet"], contraindications=FC,
  warnings=FWn + ["Liver disease: lower or less frequent dose, e.g. 20 mg every second day (SmPC)."], seek_help=FH2,
  disagreements=["Start: SmPC 20 mg; mhGAP 10 mg for one week then 20 mg. Maximum: SmPC 60 mg/day; mhGAP 80 mg. Same use; the SmPC 60 mg is the stricter maximum and is used as max_daily_mg; mhGAP 80 mg kept as an alternative.",
   "Older adults: mhGAP maximum 40 mg; SmPC generally not over 40 mg but maximum 60 mg. Both shown (the calculator has no older-adult band)."],
  alternative_doses=[ALT("WHO mhGAP schedule", "adult depression (mhGAP, non-specialist care)", U["mhgap"],
    "'Start 10 mg daily for one week then 20 mg daily. If no response in 6 weeks, increase to 40 mg (maximum 80 mg).'",
    fixed_dose="10 mg daily for one week, then 20 mg daily; 40 mg if no response in 6 weeks; maximum 80 mg (mhGAP).", frequency="once a day", max_daily_mg=80, min_age_years=18)],
  field_notes=["20 mg daily is in both SmPC and mhGAP, but start and maximum differ -> Provisional.", "SmPC read was a fetch-tool paraphrase; vetters re-open.", "avoid_in_pregnancy set because mhGAP says avoid antidepressants in pregnancy if possible."])
E("fluoxetine_depression_adolescent", "Fluoxetine", "oral", "depression (moderate to severe): child 8 to 17 years, specialist-led",
  ["spcflx", "mhgap", "nhsflx"], fixed_dose="Child or adolescent: start 10 mg once a day. SmPC (8 years and over, under specialist supervision): after 1 to 2 weeks may increase to 20 mg a day; experience above 20 mg a day is minimal. mhGAP (adolescents): start 10 mg daily, increase to 20 mg daily if no response in 6 weeks (maximum 40 mg).",
  frequency="once a day", max_daily_mg=20, min_age_years=8, max_age_years=17.99, avoid_in_pregnancy=True,
  duration="At least 6 months (SmPC, adult wording); at least 9-12 months after symptoms resolve (mhGAP).",
  strengths=["20 mg capsule", "20 mg dispersible tablet (can give 10 mg as half a dispersible tablet - writer note, not read)"], contraindications=FC,
  warnings=FWn + ["SmPC: children and adolescents only for moderate to severe depression and under specialist supervision; mhGAP: consider fluoxetine in adolescents if symptoms persist or worsen after psychosocial help."], seek_help=FH2,
  disagreements=["Step-up: SmPC after 1-2 weeks to 20 mg (no printed child maximum; experience above 20 mg minimal); mhGAP after 6 weeks without response, maximum 40 mg. Same use; SmPC 20 mg used as max_daily_mg (stricter), mhGAP 40 mg kept as an alternative."],
  alternative_doses=[ALT("WHO mhGAP adolescent schedule", "adolescent depression (mhGAP); mhGAP age band not read, 12-17 is a writer choice", U["mhgap"],
    "Adolescents: 'Start 10 mg daily. Increase to 20 mg daily if no response in 6 weeks (maximum 40 mg).'",
    fixed_dose="10 mg daily; 20 mg daily if no response in 6 weeks; maximum 40 mg (mhGAP).", frequency="once a day", max_daily_mg=40, min_age_years=12, max_age_years=17.99)],
  field_notes=["Start 10 mg agreed; step-up and maximum differ -> Provisional.", "min_age 8 from SmPC; mhGAP alternative 12-17 is a writer age band (the guide's 'adolescent' definition was not read)."])

# ---------------- 17-20. Nicotine replacement
NW = ["Patches '+/- lozenges first-line' (DBTH): a patch plus a short-acting product when urges come is the usual plan.",
      "Under 18s, heart disease and gum/nasal spray are not addressed on the opened DBTH guideline (GAP).",
      "NHS Highland: 'Nicorette Invisipatch is recommended for pregnant women and those who suffer sleep disturbance with the 24-hour patch.'",
      "Varenicline and bupropion 'should not be offered to pregnant or breastfeeding women' (DBTH); not in this table."]
NS = ["Chest pain, fast or irregular heartbeat, or severe nausea and dizziness on NRT: stop and get help (writer adaptation)."]
E("nicotine_patch_24h_adult", "Nicotine", "transdermal patch", "stopping smoking (24-hour patch): adult",
  ["dbth", "hland"], fixed_dose="Adult: more than 10 cigarettes a day - 21 mg/24 h patch for 6-8 weeks, then 14 mg/24 h for 2 weeks, then 7 mg/24 h for 2 weeks. Fewer than 10 a day - 14 mg/24 h for 6-8 weeks, then 7 mg/24 h for 2-4 weeks (DBTH). One patch a day.",
  frequency="once a day (one patch per 24 hours)", min_age_years=18, duration="10-12 weeks (more than 10/day) or 8-12 weeks (fewer than 10/day), by the DBTH step-down (writer arithmetic)",
  strengths=["7 mg/24 h, 14 mg/24 h, 21 mg/24 h patch (NHS Highland)"], warnings=NW + ["Exactly 10 cigarettes a day falls between the DBTH rows ('>10' and '<10') - GAP."], seek_help=NS,
  field_notes=["Doses from DBTH only (NHS Highland prints strengths, no doses) -> Provisional.", "Total-duration ranges are writer arithmetic from the DBTH step-down weeks."])
E("nicotine_patch_16h_pregnancy", "Nicotine", "transdermal patch", "stopping smoking in pregnancy, after birth or while breastfeeding (16-hour patch)",
  ["dbth", "hland"], fixed_dose="Pregnant, postnatal or breastfeeding: more than 10 cigarettes a day - 25 mg/16 h patch for 8 weeks, then 15 mg/16 h for 2 weeks, then 10 mg/16 h for 2 weeks. Fewer than 10 a day - 15 mg/16 h for 8 weeks, then 10 mg/16 h for 4 weeks. Wear 'no more than 16 hours in any 24-hour period'; take it off at bedtime (DBTH).",
  frequency="once a day (16 hours on, off at bedtime)", min_age_years=18, duration="12 weeks (DBTH step-down; writer arithmetic)",
  strengths=["10 mg/16 h, 15 mg/16 h, 25 mg/16 h patch (Nicorette Invisipatch; NHS Highland)"], warnings=NW, seek_help=NS,
  field_notes=["Doses from DBTH only -> Provisional. NHS Highland agrees the 16-hour patch is the one for pregnancy (no dose).",
   "Not pregnancy_only: DBTH also uses it after birth and while breastfeeding (writer choice). min_age 18 because DBTH is adult-scoped (writer choice)."])
E("nicotine_lozenge_adult", "Nicotine", "oral lozenge", "stopping smoking (lozenge, for urges): adult",
  ["dbth", "hland"], fixed_dose="Adult: 2 mg lozenge (fewer than 20 cigarettes a day) or 4 mg (more than 20 a day, or the low strength failed): one every 1-2 hours when urges come, maximum 15 a day (DBTH). Usually with a patch.",
  frequency="one every 1-2 hours when needed", min_age_years=18, duration="Alongside the patch course (DBTH; total length not printed - GAP)",
  strengths=["1 mg, 2 mg lozenge; 2 mg, 4 mg mini lozenge (NHS Highland)"], warnings=NW + ["Pregnancy: DBTH pregnancy section read only for patches (GAP for lozenges in pregnancy)."], seek_help=NS,
  field_notes=["Single source for the dose (DBTH) -> Provisional."])
E("nicotine_mouth_spray_adult", "Nicotine", "mouth spray", "stopping smoking (mouth spray, for urges): adult",
  ["dbth", "hland"], fixed_dose="Adult: 1 mg per spray; 1-2 sprays when an urge comes (maximum 2 per episode), up to 4 sprays an hour, maximum 64 sprays a day (DBTH).",
  frequency="when needed, up to 4 sprays an hour", min_age_years=18, max_daily_mg=64, duration="Alongside the patch course (total length not printed - GAP)",
  strengths=["1 mg/metered dose (NHS Highland)"], warnings=NW + ["DBTH: short-acting products other than lozenges need specialist (TobTA) advice or patient preference.", "'Sprays are fast-acting and may be particularly targeted for heavy smokers' (NHS Highland)."], seek_help=NS,
  field_notes=["Single source for the dose (DBTH) -> Provisional.", "max_daily_mg 64 is writer arithmetic (64 sprays x 1 mg)."])

assert len(OUT) == 20, len(OUT)
json.dump(OUT, open(os.path.join(HERE, "round8b.json"), "w"), indent=1, ensure_ascii=False)
print(len(OUT), "entries")
