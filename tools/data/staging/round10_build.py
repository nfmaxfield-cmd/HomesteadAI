"""Round 10 medicine writer build script (2026-12-23). Writes tools/data/staging/round10.json (new entries),
round10_live_patch.json (proposed changes to live entries, NOT applied) and round10_archived_entries.json
(copies of the two merged newborn chlamydia entries the patch proposes to retire). Not merged."""
import json, os, copy
D = "2026-12-23"
EX = " [fetch-tool excerpt; fetch tool returns a model summary, not raw page text]"
PA = " [fetch-tool PARAPHRASE of the page, not verbatim; vetters re-open]"
VA = " (vetter A round 10, 2026-12-23)"
HERE = os.path.dirname(os.path.abspath(__file__))
def src(name, url, quote, tier=1, stored=None): return {"source": name + ("; fetch tool served a stored copy dated %s" % stored if stored else ""), "url": url, "quote": quote, "tier": tier, "date": D}
U = {
 "cdcchl": "https://www.cdc.gov/std/treatment-guidelines/chlamydia.htm",
 "msfnc": "https://medicalguidelines.msf.org/en/viewport/CG/english/neonatal-conjunctivitis-16689727.html",
 "msfdoxy": "https://medicalguidelines.msf.org/en/viewport/EssDr/english/doxycycline-oral-16683506.html",
 "spcome": "https://www.medicines.org.uk/emc/product/15127/smpc",
 "spcmet": "https://www.medicines.org.uk/emc/product/12817/smpc",
 "ggchp": "https://www.rightdecisions.scot.nhs.uk/shared-content/ggc-clinical-guidelines/paediatrics/gastroenterology/helicobacter-pylori-infection-in-children-1096/",
 "spclevo": "https://www.medicines.org.uk/emc/product/12153/smpc",
 "spclac": "https://www.medicines.org.uk/emc/product/14902/smpc",
 "nhslac": "https://www.nhs.uk/medicines/lactulose/how-and-when-to-take-lactulose/",
 "spcmov": "https://www.medicines.org.uk/emc/product/52/smpc",
 "nhsmac": "https://www.nhs.uk/medicines/macrogol/how-and-when-to-take-macrogol",
 "whotb": "https://tbksp.who.int/sites/default/files/inline-files/WHO%20OperationalHandbook_M5_Mx%20of%20TB%20in%20children%20%26%20adolescents_Jun22.pdf",
}
S = {
"cdcchl": src("CDC Sexually Transmitted Infections Treatment Guidelines 2021, Chlamydial Infections (neonates and infants; pregnancy)", U["cdcchl"],
  "Eye: 'A chlamydial etiology should be considered for all infants aged ≤30 days who experience conjunctivitis.' Recommended: 'Erythromycin base or ethylsuccinate 50 mg/kg body weight/day orally, divided into 4 doses daily for 14 days.' No alternative regimen listed for the eye. Azithromycin: 'available data demonstrate that a short therapy course might be effective' (data limited; no eye dose printed). 'Topical antibiotic therapy alone is inadequate for treating ophthalmia neonatorum caused by chlamydia.' 'the efficacy of erythromycin treatment for ophthalmia neonatorum is approximately 80%'; 'follow-up of infants is recommended to determine whether the initial treatment was effective.' IHPS association with oral erythromycin and azithromycin in infants under 6 weeks: 'Infants treated with either of these antimicrobials should be followed for IHPS signs and symptoms.' Ocular prophylaxis with erythromycin 'is ineffective against chlamydial ophthalmia neonatorum'. Pneumonia: 'Chlamydial pneumonia among infants typically occurs at age 1–3 months and is a subacute pneumonia'; 'a repetitive staccato cough with tachypnea and hyperinflation'; bilateral diffuse infiltrates, peripheral eosinophilia (≥400 cells/mm³). Recommended 'Erythromycin base or ethylsuccinate 50 mg/kg body weight/day orally divided into 4 doses daily for 14 days.' Alternative 'Azithromycin suspension 20 mg/kg body weight/day orally, 1 dose daily for 3 days.' 'a second course of therapy might be required'; follow 'to determine if the pneumonia has resolved.' Pregnancy: 'Doxycycline is contraindicated during the second and third trimesters of pregnancy because of risk for tooth discoloration.'" + EX, 1, stored="2026-12-22"),
"msfnc": src("MSF Clinical guidelines, Neonatal conjunctivitis (no update date on page)", U["msfnc"],
  "Rows '0 to 7 days' and '8 to 28 days'. 0 to 7 days: 'ceftriaxone IM: 50 mg/kg single dose (max. 125 mg)'; 'If ceftriaxone contra-indicated: cefotaxime IM: 100 mg/kg single dose'. 8 to 28 days: 'ceftriaxone IM: 50 mg/kg single dose (max. 125 mg)' plus 'azithromycin PO: 20 mg/kg once daily for 3 days'; 'If azithromycin unavailable: erythromycin PO: 12.5 mg/kg 4 times daily for 14 days'. 'If symptoms persist 48 hours after parenteral treatment alone, administer azithromycin PO (or erythromycin PO as above).' 'Azithromycin and erythromycin are associated with an increased risk of pyloric stenosis in neonates.' 'The risk is higher with erythromycin'; 'Adverse effects should be monitored.' 'Clean eyes with isotonic sterile solution (0.9% sodium chloride or Ringer lactate) 4 times daily to remove secretions.' 'When systemic treatment is not immediately available, clean both eyes and apply 1% tetracycline eye ointment every hour' 'until systemic treatment is available.'" + EX, 1, stored="2026-10-27"),
"msfdoxy": src("MSF Essential drugs, Doxycycline oral (no update date read)", U["msfdoxy"],
  "'Pregnancy: avoid during the 2nd and 3rd trimester (risk of discolouration and malformation of teeth).' 'Use only for severe infections when doxycycline is the most effective option, and the benefits outweigh the risks.' 'No contra-indication for single dose treatments.' 'Breast-feeding: avoid if possible (risk of infant teeth discolouration)' 'or do not exceed 10 days of treatment if there is no alternative.' 'Do not administer to patients with allergy to cyclines.' 'Administer with caution to patients with hepatic or renal impairment.' 'Do not give simultaneously with ferrous salts, zinc sulfate, calcium carbonate, antiacids' 'administer 2 hours apart.' 'Monitor combination with hepatic enzyme inducers: rifampicin, phenobarbital, phenytoin, carbamazepine, etc.' '(reduction of the doxycycline efficacy).' 'take tablets during meals with a glass of water in an upright position and at least 1 hour before going to bed.'" + EX),
"spcome": src("Omeprazole 20 mg Gastro-resistant Capsules, hard, Summary of Product Characteristics (Zentiva Pharma UK Ltd; text revised 29/08/2025), via emc medicines.org.uk, section 4.2 paediatric H. pylori", U["spcome"],
  "Children and adolescents over 4 years, H. pylori duodenal ulcer: 15-30 kg 'omeprazole 10 mg, amoxicillin 25 mg/kg body weight and clarithromycin 7.5 mg/kg body weight' 'are all administrated together two times daily for one week'; 31-40 kg 'omeprazole 20 mg, amoxicillin 750 mg and clarithromycin 7.5 mg/kg body weight' 'are all administrated two times daily for one week'; >40 kg 'omeprazole 20 mg, amoxicillin 1 g and clarithromycin 500 mg' 'are all administrated two times daily for one week'. 'The treatment should be supervised by a specialist.' Choice per 'official national, regional and local guidance regarding bacterial resistance.' Duration 'most commonly 7 days but sometimes up to 14 days.' Reflux indication limited to 'Children over 1 year of age and ≥ 10 kg'. 5.2: 'In children younger than 6 months, clearance of omeprazole is low.'" + EX, 2, stored="2026-11-25"),
"spcmet": src("Metronidazole 400 mg Tablets, SmPC (Milpharm Limited; revision 17/04/2025), via emc medicines.org.uk", U["spcmet"],
  "4.2 H. pylori eradication in paediatric patients: 'As a part of a combination therapy, 20 mg/kg/day not to exceed 500 mg twice daily for 7 – 14 days.' 'Official guidelines should be consulted before initiating therapy.' No age limit printed for this use. Other paediatric: 'The usual daily dose is 20-30 mg/kg/day as a single dose or divided into 7.5 mg/kg every 8 hours.' 'Children < 8 weeks of age: 15 mg/kg as a single dose daily or divided into 7.5 mg/kg every 12 hours.' Newborns <40 weeks gestation: accumulation in the first week of life. 4.4: 'Cases of severe hepatotoxicity/acute hepatic failure, including cases with a fatal outcome with very rapid onset' (Cockayne syndrome population): 'should not be used unless the benefit is considered to outweigh the risk'; liver tests before, during and after; stop if markedly elevated. 4.6: 'There is inadequate evidence of the safety of metronidazole in pregnancy but it has been in wide use' 'for many years without apparent ill consequence.' 'should not be given during pregnancy or during lactation' 'unless the physician considers it essential;' 'the short, high-dosage regimens are not recommended.'" + EX, 2, stored="2026-11-22"),
"ggchp": src("NHS Greater Glasgow and Clyde (Right Decisions, rightdecisions.scot.nhs.uk), Helicobacter pylori infection in children (1096); last reviewed 17/07/2023, next review 31/05/2026; Wands D et al., approved by RHC GI & Paediatric Departments; based on ESPGHAN/NASPGHAN 2016", U["ggchp"],
  "First line when sensitivities unknown: 'triple therapy for 14 days with: Omeprazole, HIGH DOSE amoxicillin and metronidazole'. 'Higher dose PPI improves treatment success.' 'A twice-daily dosing regimen is given to maximise compliance.' Strongly suspected peptic ulcer: '3 months of acid suppression should also be used to promote healing.' Second line: discuss with the local gastroenterology team. Previous clarithromycin and/or metronidazole: high risk for resistance. Diagnosis by stool antigen; off acid suppression at least two weeks and antibiotics four weeks before testing; eradication confirmed '4-8 weeks after treatment using stool antigen testing' ('MANDATORY'). Dose bands are in Table 2, an image not read by the fetch tool (no doses read)." + EX, 1, stored="2026-10-20"),
"spclevo": src("Levofloxacin 500mg film-coated tablet, SmPC (Ipca Laboratories UK limited; revision May/2026), via emc medicines.org.uk, section 4.2 renal impairment", U["spclevo"],
  "Creatinine clearance <=50 ml/min table. 500 mg/24 h regimen: 50-20 ml/min 'First dose: 500 mg, then 250 mg / 24 h'; 19-10 ml/min 'then 125 mg / 24 h'; <10 ml/min (including haemodialysis and CAPD) 'then 125 mg / 24 h'. 250 mg/24 h regimen: 50-20 first 250 mg then 125 mg/24 h; 19-10 then 125 mg/48 h; <10 then 125 mg/48 h. 500 mg/12 h regimen: 50-20 first 500 mg then 250 mg/12 h; 19-10 then 125 mg/12 h; <10 then 125 mg/24 h. Fetch tool: the first dose is printed only in the 50-20 row. No additional doses after haemodialysis or CAPD. Hepatic impairment: no adjustment (mainly excreted by the kidneys). Elderly: no adjustment other than for renal function; see 4.4 QT prolongation. No 750 mg regimen on this SmPC." + EX, 2, stored="2026-11-26"),
"spclac": src("Lactulose 3.335 g/5 ml oral solution, Summary of Product Characteristics (Bristol Laboratories Ltd; revision 21/01/2025), via emc medicines.org.uk", U["spclac"],
  "4.2 constipation, daily: adults and adolescents start '15-45 ml, corresponding to 10-30 g lactulose', maintenance '15-30 ml, corresponding to 10-20 g lactulose'; children (7-14 years) start '15 ml, corresponding to 10 g lactulose', maintenance '10-15 ml, corresponding to 7-10 g lactulose'; children (1-6 years) start and maintenance '5-10 ml, corresponding to 3‑7 g lactulose'; infants under 1 year start and maintenance 'up to 5 ml, corresponding to up to 3 g lactulose'. 'For a precise dosing for infants and children up to 7 years lactulose in bottles should be used.' 'Use of laxatives in children should be exceptional and under medical supervision.' 'It should be taken into account that the defecation reflex could be disturbed during the treatment.' 'After a few days the starting dosage may be adjusted to the maintenance dose based upon treatment response.' 'Several days (2-3 days) of treatment may be needed before treatment effect occurs.' 4.3: hypersensitivity; 'Galactosaemia.'; 'Gastro-intestinal obstruction, digestive perforation or risk of digestive perforation.' 4.6: 'Lactulose can be used during pregnancy when considered necessary by the physician.' 'This medicine can be used during breast-feeding.'" + EX, 2, stored="unknown date"),
"nhslac": src("NHS, How and when to take lactulose (last reviewed 8 Sep 2026, next review 8 Sep 2029)", U["nhslac"],
  "No doses by age printed; follow the doctor, pharmacist, packet or leaflet. 'Babies and children younger than 14 years can only have lactulose if it's prescribed by a doctor.' It can take 2 to 3 days to start working; use the spoon or cup that comes with the medicine; see a doctor if taken more than 3 days with no improvement or worse." + PA),
"spcmov": src("Movicol Paediatric Plain 6.9 g powder for oral solution, Summary of Product Characteristics (Norgine Pharmaceuticals Limited; revision 11/03/2025), via emc medicines.org.uk", U["spcmov"],
  "Each sachet: macrogol 3350 6.563 g (plus electrolytes; 93.4 mg sodium). 4.1: 'For the treatment of chronic constipation in children 1 to 11 years of age.' 'For the treatment of faecal impaction in children from the age of 5 years'. 4.2 chronic constipation: under 1 year not recommended; start 1 sachet daily (1 to 6 years), 2 sachets daily (7 to 11 years); adjust to regular soft stools, increases best every second day; under 2 years maximum 2 sachets daily; 2 to 11 years maximum normally 4 sachets daily; long-term use (at least 6 to 12 months) expected but safety and efficacy shown only up to 3 months; taper gradually, restart if constipation returns. Faecal impaction (5 to 11 years, course up to 7 days): day 1 4 sachets, day 2 6, day 3 8, day 4 10, days 5-7 12; daily sachets taken within 12 hours; stop once disimpaction (large stool volume); not recommended under 5 years for impaction or 12 and over; not recommended with impaired cardiovascular or renal function (no data). Each sachet dissolved in 62.5 ml of water; may be kept covered and refrigerated up to 6 hours. 4.3: intestinal perforation or obstruction, ileus, severe inflammatory bowel conditions (Crohn's, ulcerative colitis), toxic megacolon, hypersensitivity. 4.4: does not replace regular fluid intake; fluid/electrolyte shift symptoms (oedema, breathlessness, fatigue, dehydration, cardiac failure) reported in adults - stop, measure electrolytes; high-dose impaction use with caution in impaired gag reflex, reflux oesophagitis or reduced consciousness." + PA, 2, stored="2026-11-26"),
"nhsmac": src("NHS, How and when to take macrogol (last reviewed 21 Oct 2022, next review due 21 Oct 2025)", U["nhsmac"],
  "Paediatric sachets, constipation: 6 to 11 years '1 sachet, taken twice a day (up to 4 times if recommended by a doctor)'; 12 months to 5 years '1 sachet a day (up to 4 times a day if recommended by a doctor)'; 1 to 11 months 'half to 1 sachet a day'. Faecal impaction, paediatric sachets: 5 to 11 years 4 sachets on day one, then increase by 2 a day, to a maximum of 12 a day, in divided doses; 12 months to 4 years 2 sachets on day one, then 4 a day for 2 days, then 6 a day for 2 days, then 8 a day; 1 to 11 months half to 1 sachet once a day. Duration: constipation 'usually for up to 2 weeks', long-term use may run many months at 1 or 2 sachets a day; faecal impaction usually up to 3 days, a lower dose may be given a little longer. Paediatric sachets dissolve in 62.5ml of water (full- and half-strength adult sachets in 125ml). 'A doctor will tell you if you have faecal impaction and they will advise you on how much macrogol to take.' 'Only give macrogol paediatric sachets to children under 12 years old if a doctor has prescribed it.' Adults and 12+ full-strength sachets (about 13g) '1 sachet, taken 1 to 3 times a day'." + PA, 1, stored="unknown date"),
"whotb": src("WHO consolidated guidelines on tuberculosis, Module 5: management of tuberculosis in children and adolescents - Operational handbook (June 2022), via tbksp.who.int; Table 5.5 p.100, section 5.2.7.4 and Table 5.7 p.102", U["whotb"],
  "Table 5.5 'Dosing table for first-line medicines (excluding the short intensive TBM regimen)': intensive HRZ 50/75/150, E 100, continuation HR 50/75 tablets: 4-<8 kg 1/1/1; 8-<12 kg 2/2/2; 12-<16 kg 3/3/3; 16-<25 kg 4/4/4; '≥25 Adult dosages recommended.' Footnote a 'Ideally, tablets should be dissolved in 50 mL water.' Footnote b: ethambutol added in the intensive phase for extensive disease, HIV, or high HIV or isoniazid-resistance settings. 5.2.7.4 (p.102): 'For children and adolescents weighing 25 kg or over, adult guidance and dose recommendations should be followed.' Table 5.7 (p.102), adult fixed-dose combinations HRZE 75/150/400/275 mg and HR 75/150 mg: 25-<30 kg 2 tablets in both phases; footnote a 'Dosages based on expert opinion.' Table 5.7's title was NOT read (vetters confirm it is the first-line drug-susceptible table, not a TBM or other regimen table). Vetter A round 10 re-read (offset 265000, two fetch-tool summaries, not verbatim): Table 5.7 title 'Recommended dosage by weight for children and adolescents weighing over 25 kg using adult fixed-dose combinations', excluding the short intensive TB meningitis regimen; section 5.2.7.4 'Dosing of first-line medicines in older children and adolescents over 25 kg' (drug-susceptible first-line, not TBM). Rows HRZE 75/150/400/275 / HR 75/150 tablets: 25-<30 kg 2/2 (footnote a 'Dosages based on expert opinion'); 30-<35 kg 3/3; 35-<50 kg 4/4; 50-<65 kg 4/4; >=65 kg 5/5. Applies to children and adolescents under 16 weighing 25 kg or more on the 4-month 2HRZ(E)/2HR regimen and those over 25 kg on the 6-month 2HRZE/4HR regimen; adolescents 12+ on the 4-month HPZM regimen use Table 5.8. Table 5.6 = 'Dosing table: Short intensive TB meningitis regimen (6HRZEto)'." + EX + " [read at character offset 270000 of 730646; vetter A at 265000]", 1, stored="2026-11-02"),
}
BASE = dict(alternative_names=[], dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None,
 min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None, newborn_ok=False, adult_dose_mg=None, adult_dose=None, fixed_dose=None,
 duration=None, strengths=[], contraindications=[], warnings=[], seek_help=[], sources=[], disagreements=[], status="Provisional", alternative_doses=[], field_notes=[])
LIVEDATA = json.load(open(os.path.join(HERE, "..", "drug_doses.json")))
LIVE = {e["id"]: e for e in LIVEDATA["entries"]}
NAMES = {}
for e in LIVE.values():
    NAMES.setdefault(e["name"], set()).update(e.get("alternative_names") or [])
NEW_NAMES = {"Macrogol (paediatric sachet)": ["Movicol Paediatric Plain", "macrogol 3350", "polyethylene glycol 3350", "PEG 3350", "macrogol paediatric"]}
OUT = []
def E(id, name, route, ind, srcs, **kw):
    assert id not in LIVE, id
    e = copy.deepcopy(BASE); e.update(id=id, name=name, route=route, indication=ind, sources=[S[s] for s in srcs])
    e["alternative_names"] = sorted(NAMES.get(name, set())) or list(NEW_NAMES.get(name, []))
    for k in ("strengths", "contraindications", "warnings", "seek_help", "disagreements", "alternative_doses", "field_notes"): e[k] = list(kw.pop(k, []))
    e.update(kw)
    e["field_notes"].append("Writer round 10 2026-12-23: alternative_names are writer knowledge (copied from live entries of the same medicine where they exist), not read on a page.")
    OUT.append(e); return e
def ALT(label, when, url, quote, **kw):
    a = dict(label=label, when=when, dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None, duration=None,
             fixed_dose=None, source_url=url, quote=quote, min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None, covers_outside_main=False)
    a.update(kw); return a

# ---------------- 1. Newborn / infant chlamydia split (eye vs pneumonia)
NW = ["Pyloric stenosis: oral erythromycin and azithromycin are linked to pyloric stenosis in infants under 6 weeks; 'Infants treated with either of these antimicrobials should be followed for IHPS signs and symptoms' (CDC). MSF: 'The risk is higher with erythromycin'. Forceful vomiting after feeds: get help (writer adaptation).",
      "Treat the mother and her partner for chlamydia (CDC; MSF) - see azithromycin_chlamydia_adult, doxycycline_chlamydia_adult.",
      "Erythromycin is about 80% effective; 'a second course of therapy might be required'; follow up the baby to check the treatment worked (CDC).",
      "No mg maximum is printed for this use (GAP)."]
EYE = ["'Topical antibiotic therapy alone is inadequate for treating ophthalmia neonatorum caused by chlamydia' (CDC): eye ointment alone is not enough.",
       "Clean both eyes 4 times a day with sterile 0.9% sodium chloride or Ringer lactate (MSF).",
       "Gonorrhoea and chlamydia are treated as one plan in MSF: every newborn with conjunctivitis also gets ceftriaxone 50 mg/kg IM once, max 125 mg (ceftriaxone_neonatal_conjunctivitis). If injection is not available at once: 1% tetracycline eye ointment every hour until it is (MSF).",
       "Erythromycin eye prophylaxis at birth 'is ineffective against chlamydial ophthalmia neonatorum' (CDC); prevention is screening and treating the pregnant woman (CDC)."]
PNE = ["Signs (CDC): usually age 1 to 3 months, a subacute pneumonia with 'a repetitive staccato cough with tachypnea and hyperinflation'; chest X-ray infiltrates and raised eosinophils need a lab (writer note).",
       "Follow up the infant 'to determine if the pneumonia has resolved' (CDC)."]
PNS = ["Baby with fast or hard breathing, chest indrawing, poor feeding, fever or blue lips: get help - pneumonia in a young infant can be severe (writer adaptation).",
       "Under 1 month with cough or fast breathing: no chlamydia pneumonia dose covers this age (CDC prints 1-3 months); treat as possible serious newborn infection (see the newborn sepsis entries) and get help (writer adaptation)."]
E("erythromycin_chlamydia_eye_newborn", "Erythromycin", "oral", "chlamydia eye infection in a newborn (ophthalmia neonatorum or neonatal conjunctivitis): newborn up to 30 days",
  ["cdcchl", "msfnc"], dose_mg_per_kg=[12.5, 12.5], frequency="4 times a day", min_age_years=0, max_age_years=0.083, newborn_ok=True,
  duration="14 days (CDC; MSF)", strengths=["erythromycin ethylsuccinate oral suspension (strength: check the label - not read)"],
  warnings=EYE + NW + ["Which medicine first: CDC prints erythromycin as the only regimen for the eye. MSF (8 to 28 days) gives azithromycin first with ceftriaxone, erythromycin 'If azithromycin unavailable'; 0 to 7 days MSF gives ceftriaxone alone and adds azithromycin 'or erythromycin PO as above' only if symptoms persist 48 hours later. Both kept (see disagreements)."],
  seek_help=["Eye pus in the first days of life may be gonorrhoea: ceftriaxone is needed at once (MSF; ceftriaxone_neonatal_conjunctivitis). Swollen eyelids with heavy pus: urgent (writer adaptation).",
             "Eyes not better after the course, or forceful vomiting after feeds: get help (CDC follow-up; IHPS)."],
  disagreements=["Ranking (same use, same dose): CDC - erythromycin is the recommended eye regimen, no alternative listed (azithromycin data limited). MSF - azithromycin first (8-28 days, with ceftriaxone), erythromycin if azithromycin unavailable; 0-7 days ceftriaxone alone first. The erythromycin dose is the same in both (CDC 50 mg/kg/day in 4 doses = 12.5 mg/kg per dose; MSF prints 12.5 mg/kg 4 times daily). Both rankings kept, neither dropped.",
                 "Age: CDC 'all infants aged ≤30 days'; MSF rows 0-7 and 8-28 days. max_age 0.083 years (about 30 days) follows CDC (the wider reading); MSF stops at 28 days."],
  field_notes=["Split from live erythromycin_chlamydia_newborn_infant (round 9), which merged eye and pneumonia (round 9 vetters A and B listed the split as a candidate). Eye dose: two Tier 1 publishers agree (CDC 50 mg/kg/day divided into 4 doses = 12.5 mg/kg, writer arithmetic; MSF 12.5 mg/kg 4 times daily) for 14 days -> Verified.",
               "max_age 0.083 is a writer boundary for 'aged ≤30 days' (30/365.25 = 0.082; 0.083 = 1 month, the calculator newborn line). Pneumonia entry starts at 0.083."],
  status="Verified")
E("erythromycin_chlamydia_pneumonia_infant", "Erythromycin", "oral", "chlamydia pneumonia in an infant (staccato cough, fast breathing): infant 1 to 3 months",
  ["cdcchl"], dose_mg_per_kg=[12.5, 12.5], frequency="4 times a day", min_age_years=0.083, max_age_years=0.25,
  duration="14 days (CDC)", strengths=["erythromycin ethylsuccinate oral suspension (strength: check the label - not read)"],
  warnings=PNE + NW + ["CDC: erythromycin is the recommended regimen; azithromycin 20 mg/kg once daily for 3 days is the alternative (azithromycin_chlamydia_pneumonia_infant)."],
  seek_help=PNS,
  field_notes=["Split from live erythromycin_chlamydia_newborn_infant. Single source for this use (CDC 2021; MSF neonatal conjunctivitis has no pneumonia section) -> Provisional. 12.5 mg/kg per dose is writer arithmetic from CDC '50 mg/kg body weight/day ... divided into 4 doses'.",
               "Age band 0.083-0.25 years from CDC 'typically occurs at age 1–3 months' (same boundary vetters A and B set on the merged entry). 'Typically' is not a limit: an older infant with the same illness has no dose here; erythromycin_chlamydia_child_under45kg (same mg/kg, genital infection, from 1 month) is a different use (writer note)."])
E("azithromycin_chlamydia_eye_newborn", "Azithromycin", "oral", "chlamydia eye infection in a newborn (ophthalmia neonatorum or neonatal conjunctivitis): newborn up to 28 days, with ceftriaxone",
  ["msfnc", "cdcchl"], dose_mg_per_kg=[20, 20], frequency="once daily", min_age_years=0, max_age_years=0.077, newborn_ok=True,
  duration="3 days (MSF)", strengths=["200 mg/5 mL suspension (writer note from live azithromycin entries)"],
  warnings=EYE + NW + ["MSF: 8 to 28 days = ceftriaxone 50 mg/kg IM once (max 125 mg) PLUS azithromycin, first line. 0 to 7 days = ceftriaxone alone; azithromycin only 'If symptoms persist 48 hours after parenteral treatment alone'.",
                      "CDC prints no azithromycin eye dose: 'available data demonstrate that a short therapy course might be effective' (data limited). CDC's recommended eye regimen is erythromycin (erythromycin_chlamydia_eye_newborn)."],
  seek_help=["Eye pus in the first days of life may be gonorrhoea: ceftriaxone is needed at once (MSF). Swollen eyelids with heavy pus: urgent (writer adaptation)."],
  disagreements=["Ranking: MSF first line (8-28 days, with ceftriaxone); CDC lists no azithromycin eye regimen, only erythromycin, and says a short course 'might be effective'. Both kept."],
  field_notes=["Split from live azithromycin_chlamydia_newborn_infant. Single source for the eye dose (MSF 20 mg/kg once daily for 3 days) -> Provisional.",
               "max_age 0.077 years = 28 days (28/365.25 = 0.0767, rounded up; writer), MSF's last row. CDC's ≤30-day eye age is not used here because CDC prints no azithromycin eye dose."])
E("azithromycin_chlamydia_pneumonia_infant", "Azithromycin", "oral", "chlamydia pneumonia in an infant (staccato cough, fast breathing), alternative to erythromycin: infant 1 to 3 months",
  ["cdcchl"], dose_mg_per_kg=[20, 20], frequency="once daily", min_age_years=0.083, max_age_years=0.25,
  duration="3 days (CDC)", strengths=["200 mg/5 mL suspension (writer note from live azithromycin entries)"],
  warnings=PNE + NW + ["CDC: azithromycin is the ALTERNATIVE; erythromycin 12.5 mg/kg 4 times a day for 14 days is recommended (erythromycin_chlamydia_pneumonia_infant)."],
  seek_help=PNS,
  field_notes=["Split from live azithromycin_chlamydia_newborn_infant. Single source (CDC 2021 'Azithromycin suspension 20 mg/kg body weight/day orally, 1 dose daily for 3 days') -> Provisional. Age band as erythromycin_chlamydia_pneumonia_infant."])

# ---------------- 3. Child H. pylori (omeprazole SmPC bands; metronidazole SmPC)
HPQ = {"keywords": [], "question": "This child H. pylori course is for a child who has TESTED POSITIVE (stool antigen, breath or biopsy). The omeprazole SmPC says 'The treatment should be supervised by a specialist', and NHS GGC makes a stool test 4-8 weeks after treatment 'MANDATORY'. Has a test been positive? If no test is possible, starting it is a clinician decision (writer note). If positive, call again with indication set to this entry id."}
HPC = ["Which regimen (child): omeprazole SmPC (over 4 years) - omeprazole + amoxicillin + clarithromycin, all twice a day for one week (amoxicillin_h_pylori_adult and clarithromycin_h_pylori_adult carry the child bands as alternatives). NHS GGC first line when sensitivities are unknown: omeprazole + 'HIGH DOSE amoxicillin' + metronidazole for 14 days, twice a day (doses in an image not read - GAP).",
       "Duration: SmPC 'most commonly 7 days but sometimes up to 14 days'; NHS GGC 14 days. Both kept.",
       "NHS GGC: 'Higher dose PPI improves treatment success'; strongly suspected peptic ulcer: '3 months of acid suppression'. Previous clarithromycin or metronidazole = high risk of resistance. Second line: gastroenterology team.",
       "Test before: off acid suppression at least 2 weeks and antibiotics 4 weeks; confirm cure with a stool test 4-8 weeks after (NHS GGC)."]
OCW = ["Allergy to omeprazole or similar medicines; taking nelfinavir (omeprazole SmPC, live omeprazole entries).",
       "Clopidogrel, atazanavir, methotrexate interactions and long-use risks: see omeprazole_h_pylori_adult (SmPC)."]
E("omeprazole_h_pylori_child_15to30kg", "Omeprazole", "oral", "H. pylori eradication (stomach-ulcer germ), with two antibiotics: child over 4 years, 15 to 30 kg",
  ["spcome", "ggchp"], fixed_dose="Child over 4 years, 15 to 30 kg: omeprazole 10 mg twice a day for one week, with amoxicillin 25 mg/kg and clarithromycin 7.5 mg/kg twice a day; specialist-supervised (omeprazole SmPC).",
  frequency="twice a day", min_age_years=4, max_age_years=17.99, min_weight_kg=15, max_weight_kg=31,
  duration="One week (SmPC 'most commonly 7 days but sometimes up to 14 days'); NHS GGC 14 days.", strengths=["10 mg, 20 mg gastro-resistant capsules (writer note; 20 mg capsule read on the SmPC)"],
  contraindications=OCW[:1], warnings=HPC + OCW[1:], confirm_condition=HPQ,
  seek_help=["Vomiting blood, black stools, severe stomach pain: emergency (writer adaptation; SmPC alarm symptoms on omeprazole_h_pylori_adult)."],
  disagreements=["Duration: SmPC one week (most commonly 7 days, sometimes up to 14); NHS GGC 14 days first line. Same use; both kept."],
  field_notes=["Single source for the dose (omeprazole SmPC; NHS GGC names omeprazole but its dose table is an image not read) -> Provisional.",
               "Bands: SmPC prints 15-30 kg and 31-40 kg; the writer gives 30.x kg to this band (max_weight 31 exclusive), as round 9 did for the amoxicillin and clarithromycin child alternatives. 'Over 4 years' entered as min_age 4 (writer)."])
E("omeprazole_h_pylori_child_31kg", "Omeprazole", "oral", "H. pylori eradication (stomach-ulcer germ), with two antibiotics: child over 4 years, 31 kg and over",
  ["spcome", "ggchp"], fixed_dose="Child over 4 years, 31 kg and over (SmPC bands 31-40 kg and over 40 kg): omeprazole 20 mg twice a day for one week; 31-40 kg with amoxicillin 750 mg + clarithromycin 7.5 mg/kg, over 40 kg with amoxicillin 1 g + clarithromycin 500 mg, all twice a day; specialist-supervised (omeprazole SmPC).",
  frequency="twice a day", adult_dose_mg=20, min_age_years=4, max_age_years=17.99, min_weight_kg=31,
  duration="One week (SmPC 'most commonly 7 days but sometimes up to 14 days'); NHS GGC 14 days.", strengths=["20 mg gastro-resistant capsule (SmPC)"],
  contraindications=OCW[:1], warnings=HPC + OCW[1:], confirm_condition=HPQ,
  seek_help=["Vomiting blood, black stools, severe stomach pain: emergency (writer adaptation; SmPC alarm symptoms on omeprazole_h_pylori_adult)."],
  disagreements=["Duration: SmPC one week (most commonly 7 days, sometimes up to 14); NHS GGC 14 days first line. Same use; both kept."],
  field_notes=["Single source for the dose (omeprazole SmPC) -> Provisional. The 31-40 kg and over-40 kg bands both print omeprazole 20 mg, so they are one entry; the companion antibiotic doses differ by band (in fixed_dose). 18 and over: omeprazole_h_pylori_adult."])
E("metronidazole_h_pylori_child", "Metronidazole", "oral", "H. pylori eradication (stomach-ulcer germ), with omeprazole and a second antibiotic: child",
  ["spcmet", "ggchp"], dose_mg_per_kg=[10, 10], frequency="twice a day", max_single_dose_mg=500, max_daily_mg=1000, min_age_years=4, max_age_years=17.99,
  avoid_in_pregnancy=True, duration="7 to 14 days (metronidazole SmPC); NHS GGC first line 14 days.",
  strengths=["200 mg, 400 mg tablets; oral suspension (writer note; 400 mg tablet read on the SmPC)"],
  contraindications=["Allergy to nitroimidazoles or metronidazole (metronidazole SmPC 4.3).",
                     "Pregnancy and breastfeeding (teenagers): 'should not be given during pregnancy or during lactation' 'unless the physician considers it essential;' 'the short, high-dosage regimens are not recommended' (metronidazole SmPC 4.6). Live metronidazole entries carry MSF 'no contra-indication' in pregnancy; both kept."],
  warnings=HPC + ["Metronidazole SmPC: 'Official guidelines should be consulted before initiating therapy.' No age limit is printed for this use. inference from the omeprazole SmPC (its child H. pylori combination bands start over 4 years and 15 kg): below that there is no sourced partner dose for the combination, so this entry starts at 4 years (writer choice, see field_notes) - under 4, get help.",
                  "No opened source prints a complete child H. pylori regimen WITH metronidazole and all its doses: the omeprazole SmPC child regimen uses amoxicillin + clarithromycin (no metronidazole); NHS GGC uses omeprazole + high-dose amoxicillin + metronidazole (doses not read). Using this metronidazole dose with the omeprazole SmPC dose and an amoxicillin dose is an assembled regimen; amoxicillin 'HIGH DOSE' amount is a GAP."+VA,
                  "No alcohol (teenagers) during treatment and for at least 48 hours afterwards (metronidazole SmPC 4.5; see metronidazole_h_pylori_adult).",
                  "Severe liver injury, some fatal, in Cockayne syndrome: do not use unless benefit outweighs risk; liver tests before, during and after (metronidazole SmPC 4.4)."],
  confirm_condition=HPQ, seek_help=["Yellow skin or eyes, dark urine, severe tiredness or vomiting: stop and get help - liver (writer adaptation from SmPC 4.4)."],
  disagreements=["Duration: metronidazole SmPC 7-14 days; omeprazole SmPC most commonly 7 days (up to 14); NHS GGC 14 days. All kept."],
  field_notes=["Single source for the dose (metronidazole SmPC '20 mg/kg/day not to exceed 500 mg twice daily for 7 – 14 days') -> Provisional. 10 mg/kg twice a day is writer arithmetic from 20 mg/kg/day given twice daily; max 500 mg per dose and 1000 mg a day are as printed / writer arithmetic (500 x 2).",
               "min_age 4 is a WRITER CHOICE: the metronidazole SmPC prints no age for this use; 4 matches the omeprazole SmPC child H. pylori combination (over 4 years). Vetter A correction: that SmPC combination is omeprazole + amoxicillin + clarithromycin and does NOT contain metronidazole; NHS GGC's regimen contains metronidazole but its doses were not read. The age-4 floor stands on the PPI dose: every regimen needs omeprazole, and the only sourced child H. pylori omeprazole dose starts over 4 years and 15 kg (inference; sound). The metronidazole SmPC general paediatric line for babies under 8 weeks (15 mg/kg a day) is a different use. Vetters decide whether to lower it. 18 and over: metronidazole_h_pylori_adult.",
               "avoid_in_pregnancy set from SmPC 4.6, as on metronidazole_h_pylori_adult."])

# ---------------- 5. TB 25 to under 30 kg (WHO handbook Table 5.7)
L30I, L30C = LIVE["hrze_fdc_tb_intensive_30to34kg"], LIVE["hr_fdc_tb_continuation_30to34kg"]
TBW = ["WHO handbook 5.2.7.4: 'For children and adolescents weighing 25 kg or over, adult guidance and dose recommendations should be followed.' WHO Table 5.5 child dispersible tablets stop at 16-<25 kg ('≥25 Adult dosages recommended').",
       "WHO Table 5.7 footnote a: 'Dosages based on expert opinion.'",
       "Ethambutol: in the adult HRZE tablet it is included. WHO Table 5.5 footnote b (child tablets): ethambutol is added in the intensive phase for extensive disease, HIV, or high HIV or isoniazid-resistance settings; MSF/PIH: 'ethambutol is not routinely given to all children' (live TB entries). With the adult tablet the child gets ethambutol (inference from the tablet contents).",
       "Single-drug alternative at 25 to under 30 kg: isoniazid_tb_child_under30kg, rifampicin_tb_child_under30kg, pyrazinamide_tb_child_under30kg and ethambutol_tb (mg/kg, MSF/PIH).",
       "SHINE trial paper (Clin Infect Dis 2021, live source on hrz_fdc_tb_child_16to24_9kg, marked unverified copy): adult-formulation row 25.0-36.9 kg = 2 tablets in both phases - agrees with WHO; not used as a second source here."]
skip = ("UNDER 30 kg", "Under 30 kg", "CHILD UNDER 25 kg")
TBW += ["Next band up (WHO Table 5.7): 30 to under 35 kg = 3 HRZE and 3 HR tablets; MSF/PIH Appendix 13 (live hrze/hr 30-34 kg entries) prints 2 tablets at 30-34 kg. Sources disagree at 30-34.9 kg; the live 30-34 kg entries carry both (round 10 patch). Not ranked."+'%s'%VA,
        "WHO Table 5.7 applies to children and adolescents under 16 weighing 25 kg or more on the 4-month 2HRZ(E)/2HR regimen, and to those over 25 kg on the 6-month 2HRZE/4HR regimen; not the short intensive TB meningitis regimen (WHO handbook 5.2.7.4, fetch-tool summary)."+'%s'%VA]
# vetter A: copied live seek_help said 'no tablet entry' at 25-<30 kg, which this entry now is; rewritten (routing text only, no dose numbers changed)
TBS = ["UNDER 25 kg: use the child dispersible tablet entries by weight - drug_dose('HRZ child fixed-dose combination', ..., indication=<id>) with id hrz_fdc_tb_child_3to3_9kg (3 to under 4 kg), hrz_fdc_tb_child_4to7_9kg (4 to under 8 kg), hrz_fdc_tb_child_8to11_9kg (8 to under 12 kg), hrz_fdc_tb_child_12to15_9kg (12 to under 16 kg) or hrz_fdc_tb_child_16to24_9kg (16 to under 25 kg). 30 kg and over: the hrze/hr 30-34 kg and heavier entries. Single-drug alternative at 25 to under 30 kg: isoniazid_tb_child_under30kg, rifampicin_tb_child_under30kg, pyrazinamide_tb_child_under30kg, ethambutol_tb."+VA,
       "Yellow skin or eyes, dark urine, vomiting or abdominal pain on treatment (possible liver damage from isoniazid, rifampicin or pyrazinamide - MSF lists hepatotoxicity for all three): stop and get help."]
TBC = [w for w in L30I["warnings"] if not w.startswith(skip)]
E("hrze_fdc_tb_intensive_25to29kg", "HRZE fixed-dose combination", "oral", "tuberculosis intensive phase fixed-dose combination: 25 to under 30 kg",
  ["whotb"], fixed_dose="25 to under 30 kg: 2 adult HRZE tablets (isoniazid 75 mg / rifampicin 150 mg / pyrazinamide 400 mg / ethambutol 275 mg) once daily (WHO handbook 2022 Table 5.7, 'Dosages based on expert opinion').",
  frequency="once daily", min_weight_kg=25, max_weight_kg=30, duration=L30I["duration"], strengths=["HRZE 75/150/400/275 mg adult tablet (WHO Table 5.7)"],
  contraindications=list(L30I["contraindications"]), warnings=TBW + TBC,
  seek_help=TBS,
  field_notes=["Single source (WHO operational handbook 2022, Table 5.7, read by fetch-tool summary at offset 270000) -> Provisional. Table 5.7's title was not read by the writer. Vetter A round 10: title read ('Recommended dosage by weight for children and adolescents weighing over 25 kg using adult fixed-dose combinations', excluding the short intensive TBM regimen; section 5.2.7.4, first-line drug-susceptible) - confirmed.",
               "Writer: copies the live hrze_fdc_tb_intensive_30to34kg duration, contraindications and general warnings (MSF/PIH sources, not re-read this round); the source list here holds only WHO because the dose is WHO's. max_weight 30 exclusive meets the live 30-34 kg entry. Vetter A correction: the counts are NOT the same across sources at 30-34 kg - WHO Table 5.7 prints 3 tablets at 30-<35 kg, MSF/PIH 2 (see warnings and the live patch). Seek_help routing lines rewritten by vetter A (the copied live lines said there was no 25-<30 kg tablet entry)."])
TBCC = [w for w in L30C["warnings"] if not w.startswith(skip)]
E("hr_fdc_tb_continuation_25to29kg", "HR fixed-dose combination", "oral", "tuberculosis continuation phase fixed-dose combination: 25 to under 30 kg",
  ["whotb"], fixed_dose="25 to under 30 kg: 2 adult HR tablets (isoniazid 75 mg / rifampicin 150 mg) once daily (WHO handbook 2022 Table 5.7, 'Dosages based on expert opinion').",
  frequency="once daily", min_weight_kg=25, max_weight_kg=30, duration=L30C["duration"], strengths=["HR 75/150 mg adult tablet (WHO Table 5.7)"],
  contraindications=list(L30C["contraindications"]), warnings=TBW[:2] + TBW[3:] + TBCC,
  seek_help=TBS,
  field_notes=["Single source (WHO operational handbook 2022, Table 5.7) -> Provisional. Vetter A round 10: Table 5.7 title confirmed (first-line drug-susceptible, adult FDCs, children and adolescents over 25 kg, excludes TBM); seek_help routing rewritten (see hrze_fdc_tb_intensive_25to29kg).",
               "Writer: duration, contraindications and general warnings copied from live hr_fdc_tb_continuation_30to34kg (MSF/PIH, not re-read)."])

# ---------------- 6. Laxatives under 7: lactulose (Bristol SmPC) and macrogol paediatric (Movicol Paediatric SmPC, NHS)
LCX = ["Galactosaemia (lactulose SmPC).", "Gut blockage (gastro-intestinal obstruction), perforation or risk of perforation (lactulose SmPC).", "Allergy to lactulose or an ingredient (lactulose SmPC)."]
LWX = ["'Use of laxatives in children should be exceptional and under medical supervision' (lactulose SmPC). NHS: 'Babies and children younger than 14 years can only have lactulose if it's prescribed by a doctor.'",
       "Doses are in ml of lactulose solution 3.335 g per 5 ml (Bristol SmPC). Use bottles, not sachets, for young children: 'For a precise dosing for infants and children up to 7 years lactulose in bottles should be used.' Measure with the spoon or cup that comes with it (NHS). Other strengths: check the label (writer note).",
       "'Several days (2-3 days) of treatment may be needed before treatment effect occurs' (SmPC); NHS 2 to 3 days.",
       "'It should be taken into account that the defecation reflex could be disturbed during the treatment' (SmPC).",
       "Give plenty of fluid (NHS wording on live lactulose entries: 'drink plenty of fluid to stay hydrated')."]
LSX = ["No better after 3 days or getting worse: see a doctor (NHS).", "Severe belly pain, swollen hard belly, vomiting (especially green), or no wind passed: possible blockage - do not give a laxative, get help (writer adaptation from SmPC contraindications)."]
E("lactulose_constipation_child_1to6", "Lactulose", "oral", "constipation: child 1 to 6 years",
  ["spclac", "nhslac"], fixed_dose="Child 1 to 6 years: 5 to 10 ml of lactulose solution (3.335 g/5 ml) daily, start and maintenance (= 3 to 7 g lactulose; lactulose SmPC).",
  frequency="daily", min_age_years=1, max_age_years=6.99, duration="As needed; see a doctor after more than 3 days without improvement (NHS).",
  strengths=["3.335 g/5 ml oral solution (bottle)"], contraindications=LCX, warnings=LWX, seek_help=LSX,
  field_notes=["Single source for the dose (Bristol lactulose SmPC; NHS prints no doses) -> Provisional. 7 years and over: live lactulose_constipation_child_7to14 (max_age 6.99 meets its min_age 7)."])
E("lactulose_constipation_infant_under1", "Lactulose", "oral", "constipation: infant under 1 year",
  ["spclac", "nhslac"], fixed_dose="Infant under 1 year: up to 5 ml of lactulose solution (3.335 g/5 ml) daily, start and maintenance (= up to 3 g lactulose; lactulose SmPC).",
  frequency="daily", max_age_years=0.99, duration="As needed, under medical supervision (SmPC); see a doctor after more than 3 days without improvement (NHS).",
  strengths=["3.335 g/5 ml oral solution (bottle)"], contraindications=LCX, warnings=LWX + ["Infant constipation can be a sign of a blockage or other illness; this is a doctor-prescribed medicine for babies (NHS) (writer adaptation)."], seek_help=LSX,
  field_notes=["Single source for the dose (Bristol lactulose SmPC) -> Provisional.",
               "min_age left null and newborn_ok false (writer choice): the SmPC says 'infants under 1 year' without a lower age, and the calculator refuses newborns under 1 month by its own rule. Vetters decide whether 'infants' covers newborns."])
MAQ = {"keywords": [], "question": "Faecal impaction treatment is a big-dose clear-out. NHS: 'A doctor will tell you if you have faecal impaction'. Has impaction been diagnosed (hard stool mass, overflow soiling) and a blockage ruled out - no green vomiting, no swollen hard belly, no severe pain? If yes, call again with indication set to this entry id."}
MCX = ["Gut perforation or blockage, ileus, severe inflammatory bowel disease (Crohn's, ulcerative colitis), toxic megacolon, allergy (Movicol Paediatric SmPC 4.3)."]
MWX = ["Doses are in PAEDIATRIC sachets (Movicol Paediatric Plain 6.9 g; macrogol 3350 6.563 g per sachet), each dissolved in 62.5 ml of water (SmPC; NHS). Do not use these counts with adult full-strength or half-strength sachets (NHS: those dissolve in 125 ml) (writer adaptation).",
       "'Only give macrogol paediatric sachets to children under 12 years old if a doctor has prescribed it' (NHS).",
       "The drink does not replace normal fluids: keep the child drinking (SmPC 4.4). Made-up sachets may be kept covered in a fridge up to 6 hours (SmPC).",
       "Fluid or salt shifts (swelling, breathlessness, tiredness, dehydration, heart failure) reported with macrogol in adults: stop and get help (SmPC 4.4). Each sachet has 93.4 mg sodium (SmPC).",
       "Heart or kidney problems: SmPC has no data and does not recommend it for impaction (SmPC 4.2)."]
MSX = ["Severe belly pain, swollen hard belly, green vomiting or no wind: possible blockage - stop and get help (writer adaptation from SmPC 4.3).", "No better after 2 weeks of treatment (NHS 'usually for up to 2 weeks'): see a doctor (writer adaptation)."]
MSRC = ["spcmov", "nhsmac"]
E("macrogol_constipation_infant_1to11m", "Macrogol (paediatric sachet)", "oral", "constipation: infant 1 to 11 months (paediatric sachets)",
  MSRC, fixed_dose="Infant 1 to 11 months: half to 1 paediatric sachet a day (NHS). The SmPC does NOT recommend it under 1 year.",
  frequency="once a day", min_age_years=0.083, max_age_years=0.99, duration="As a doctor advises (NHS).",
  strengths=["Paediatric sachet 6.9 g (macrogol 3350 6.563 g), make up in 62.5 ml water"], contraindications=MCX, warnings=MWX, seek_help=MSX,
  disagreements=["Under 1 year: NHS prints 'half to 1 sachet a day' (constipation) and 'half to 1 sachet once a day' (faecal impaction); the Movicol Paediatric SmPC says not recommended under 1 year (4.2) and its indication starts at 1 year (4.1). Both kept; the SmPC is stricter (same use)."],
  alternative_doses=[ALT("NHS faecal impaction, 1 to 11 months", "faecal impaction diagnosed by a doctor, infant 1 to 11 months (different use)", U["nhsmac"], "Faecal impaction, paediatric sachets: 1 to 11 months half to 1 sachet once a day [paraphrase]",
     fixed_dose="Faecal impaction, infant 1 to 11 months: half to 1 paediatric sachet once a day (NHS).", frequency="once a day", min_age_years=0.083, max_age_years=0.99)],
  field_notes=["Single source for the dose (NHS; the SmPC advises against) -> Provisional. min_age 0.083 from NHS '1 to 11 months' (writer: 1 month); max_age 0.99 = under 1 year."])
E("macrogol_constipation_child_1to5", "Macrogol (paediatric sachet)", "oral", "constipation: child 1 to 5 years (paediatric sachets)",
  MSRC, fixed_dose="Child 1 to 5 years: start 1 paediatric sachet a day (SmPC 1-6 years; NHS 12 months to 5 years). Adjust to regular soft stools, increasing every second day (SmPC). Maximum: under 2 years 2 sachets a day; 2 years and over normally 4 a day (SmPC); NHS up to 4 a day if a doctor recommends.",
  frequency="once a day (more if adjusted)", min_age_years=1, max_age_years=5.99,
  duration="NHS: usually up to 2 weeks; long-term use can run many months at 1 or 2 sachets a day. SmPC: long-term use (6-12 months) expected, safety shown up to 3 months; taper gradually.",
  strengths=["Paediatric sachet 6.9 g (macrogol 3350 6.563 g), make up in 62.5 ml water"], contraindications=MCX, warnings=MWX, seek_help=MSX,
  disagreements=["Maximum under 2 years: SmPC 2 sachets a day; NHS 'up to 4 times a day if recommended by a doctor' for 12 months to 5 years (no separate under-2 limit). Same use; SmPC is stricter for 1-year-olds; both kept."],
  field_notes=["Start dose 1 sachet a day agrees (SmPC 1-6 years, NHS 12 months-5 years) -> Verified for the start dose. Daily maxima in sachets are in fixed_dose (calculator mg fields left null: doses are counted in sachets).",
               "Age 6 is a separate entry (macrogol_constipation_child_6) because the two sources put 6-year-olds in different bands.",
               "Vetter A round 10: status Verified -> Provisional. The maximum daily dose is a critical fact and the two sources disagree for 1-year-olds (SmPC 2 sachets a day under 2 years; NHS up to 4 a day if a doctor recommends, 12 months to 5 years). Start dose (agrees) and the 2-5 year maximum (SmPC normally 4; NHS up to 4) are two-source."], status="Provisional")
E("macrogol_constipation_child_6", "Macrogol (paediatric sachet)", "oral", "constipation: child aged 6 years (paediatric sachets)",
  MSRC, fixed_dose="Child aged 6: start 1 paediatric sachet a day (SmPC 1-6 years band; the stricter). NHS (6 to 11 years) gives 1 sachet twice a day. Adjust to regular soft stools, increasing every second day; maximum normally 4 sachets a day (SmPC; NHS up to 4 a day if a doctor recommends).",
  frequency="once a day (more if adjusted)", min_age_years=6, max_age_years=6.99,
  duration="NHS: usually up to 2 weeks; long-term at 1 or 2 sachets a day. SmPC: safety shown up to 3 months; taper gradually.",
  strengths=["Paediatric sachet 6.9 g (macrogol 3350 6.563 g), make up in 62.5 ml water"], contraindications=MCX, warnings=MWX, seek_help=MSX,
  disagreements=["Age 6 start dose: SmPC 1 sachet a day (1-6 years band); NHS 1 sachet twice a day (6-11 years band). Same use, same child; SmPC is stricter and is the main; NHS kept as an alternative."],
  alternative_doses=[ALT("NHS 6 to 11 years band", "constipation, child aged 6 (NHS band)", U["nhsmac"], "6 to 11 years '1 sachet, taken twice a day (up to 4 times if recommended by a doctor)' [paraphrase]",
     fixed_dose="Child 6 years (NHS): 1 paediatric sachet twice a day, up to 4 a day if a doctor recommends.", frequency="twice a day", min_age_years=6, max_age_years=6.99)],
  field_notes=["Each source prints one start dose for age 6 and they differ -> Provisional."])
E("macrogol_constipation_child_7to11", "Macrogol (paediatric sachet)", "oral", "constipation: child 7 to 11 years (paediatric sachets)",
  MSRC, fixed_dose="Child 7 to 11 years: start 2 paediatric sachets a day (SmPC 2 daily; NHS 1 sachet twice a day). Adjust to regular soft stools, increasing every second day; maximum normally 4 sachets a day (SmPC; NHS up to 4 if a doctor recommends).",
  frequency="twice a day (NHS); SmPC '2 sachets daily'", min_age_years=7, max_age_years=11.99,
  duration="NHS: usually up to 2 weeks; long-term at 1 or 2 sachets a day. SmPC: safety shown up to 3 months; taper gradually.",
  strengths=["Paediatric sachet 6.9 g (macrogol 3350 6.563 g), make up in 62.5 ml water"], contraindications=MCX, warnings=MWX + ["12 and over: adult macrogol products (NHS); no adult macrogol entry in the table yet (GAP)."], seek_help=MSX,
  field_notes=["2 sachets a day, maximum 4, agrees (SmPC 7-11, NHS 6-11) -> Verified."], status="Verified")
E("macrogol_faecal_impaction_child_5to11", "Macrogol (paediatric sachet)", "oral", "faecal impaction (stool blockage clear-out): child 5 to 11 years (paediatric sachets)",
  MSRC, fixed_dose="Child 5 to 11 years: day 1 4 paediatric sachets, then 2 more each day (day 2 6, day 3 8, day 4 10), to a maximum of 12 a day (days 5-7 12); all of a day's sachets within 12 hours; stop when a large stool is passed (SmPC; NHS same start, +2 a day, max 12).",
  frequency="daily sachets in divided doses within 12 hours", min_age_years=5, max_age_years=11.99,
  duration="Stop once cleared out. SmPC course up to 7 days; NHS usually up to 3 days.",
  strengths=["Paediatric sachet 6.9 g (macrogol 3350 6.563 g), make up in 62.5 ml water"], contraindications=MCX,
  warnings=MWX + ["Movicol Paediatric SmPC 4.4 (fetch-tool summary): faecal impaction should be confirmed by physical or radiological examination."+VA, "High doses with caution if the gag reflex is weak, with reflux oesophagitis or reduced consciousness (SmPC 4.4) - choking risk (writer adaptation).", "After clearing out, continue with the constipation dose (macrogol_constipation_child_6 / _7to11) to stop it coming back (writer adaptation)."],
  seek_help=MSX, confirm_condition=MAQ,
  disagreements=["Duration: SmPC up to 7 days; NHS usually up to 3 days (a lower dose may go on a little longer). Same use; both kept."],
  field_notes=["Day-by-day schedule and 12-sachet maximum agree (SmPC table; NHS 4 then +2 a day, max 12) -> Verified."], status="Verified")
E("macrogol_faecal_impaction_child_1to4", "Macrogol (paediatric sachet)", "oral", "faecal impaction (stool blockage clear-out): child 1 to 4 years (paediatric sachets)",
  MSRC, fixed_dose="Child 12 months to 4 years (NHS): day 1 2 paediatric sachets, then 4 a day for 2 days, then 6 a day for 2 days, then 8 a day, in divided doses. The SmPC does NOT recommend it for impaction under 5 years.",
  frequency="daily sachets in divided doses", min_age_years=1, max_age_years=4.99, duration="NHS: usually up to 3 days (a lower dose may go on a little longer). Stop once cleared out.",
  strengths=["Paediatric sachet 6.9 g (macrogol 3350 6.563 g), make up in 62.5 ml water"], contraindications=MCX,
  warnings=MWX + ["High doses with caution if the gag reflex is weak or with reduced consciousness (SmPC 4.4).", "Movicol Paediatric SmPC 4.4 (fetch-tool summary): faecal impaction should be confirmed by physical or radiological examination."+VA], seek_help=MSX, confirm_condition=MAQ,
  disagreements=["Under 5 years: NHS prints the schedule above; the Movicol Paediatric SmPC says impaction treatment is not recommended under 5 years. Same use; SmPC stricter; both kept."],
  field_notes=["Single source for the dose (NHS; the SmPC advises against) -> Provisional. NHS '12 months to 4 years' entered as min_age 1, max_age 4.99 (writer)."])


# ---------------- Vetter B round 10 changes (MED_VET_10_B.md, applied by the merger 2026-12-23; only sources, quotes and numbers B records as read)
VB = " (vetter B round 10, 2026-12-23)"
BY = {e["id"]: e for e in OUT}
# change 1: azithromycin eye 29-30 days pointer
BY["azithromycin_chlamydia_eye_newborn"]["seek_help"].append("29 to 30 days old: the MSF azithromycin eye dose stops at 28 days; CDC's erythromycin eye regimen covers infants aged ≤30 days - use erythromycin_chlamydia_eye_newborn" + VB + ".")
# change 2: second omeprazole SmPC (Losec MUPS, Neon Healthcare)
LOSEC = {"source": "Losec MUPS 10 mg gastro-resistant tablets, SmPC (Neon Healthcare Ltd), via emc medicines.org.uk, 4.2 children over 4 years H. pylori; fetch tool served a stored copy dated 2026-10-07",
         "url": "https://www.medicines.org.uk/emc/product/1493/smpc",
         "quote": "children over 4 years, H. pylori duodenal ulcer, 'should be supervised by a specialist'; 'most commonly 7 days but sometimes up to 14 days'; 15 to 30 kg 'Losec 10 mg, amoxicillin 25 mg/kg body weight and clarithromycin 7.5 mg/kg body weight'; 31 to 40 kg 'Losec 20 mg, amoxicillin 750 mg and clarithromycin 7.5 mg/kg body weight'; > 40 kg 'Losec 20 mg, amoxicillin 1 g and clarithromycin 500 mg', twice daily for one week; 4.3 hypersensitivity to substituted benzimidazoles; nelfinavir [fetch-tool excerpt]",
         "tier": 2, "date": D}
for i in ("omeprazole_h_pylori_child_15to30kg", "omeprazole_h_pylori_child_31kg"):
    BY[i]["sources"].append(copy.deepcopy(LOSEC))
BY["omeprazole_h_pylori_child_31kg"]["status"] = "Verified"
BY["omeprazole_h_pylori_child_31kg"]["field_notes"].append("Vetter B round 10: second omeprazole SmPC opened (Losec MUPS, Neon Healthcare; a different company from the Zentiva SmPC). Dose, bands, age and duration agree -> Verified. The NHS GGC 14-day course stays as a disagreement. Caveat (vetter B): generic SmPCs copy the originator and Losec is the originator, so the two are independent only by company." + VB)
BY["omeprazole_h_pylori_child_15to30kg"]["strengths"].append("Losec MUPS 10 mg gastro-resistant tablets (SmPC read)")
BY["omeprazole_h_pylori_child_15to30kg"]["field_notes"] += [
    "30 to under 31 kg is in neither SmPC band; given the lower 10 mg (writer/round 9 boundary)" + VB + ".",
    "Merger round 10: the 15-30 kg dose now has two agreeing Tier 2 SmPCs (Zentiva, Losec MUPS), but the 30 to under 31 kg edge is a writer boundary, not read on a page; per the coordinator this entry stays Provisional (only omeprazole_h_pylori_child_31kg lifted to Verified)."]
# changes 3 and 4: metronidazole child
M = BY["metronidazole_h_pylori_child"]
M["sources"].append({"source": "Metronidazole 500 mg Film-Coated Tablets, SmPC (Zentiva Pharma UK Limited), via emc medicines.org.uk; fetch tool served a stored copy, date unknown",
    "url": "https://www.medicines.org.uk/emc/product/14660/smpc",
    "quote": "H. pylori eradication, paediatric, as part of combination therapy: 20 mg/kg/day not to exceed 500 mg twice daily for 7-14 days; 'Official guidelines should be consulted before initiating therapy'; no age printed for this use [fetch-tool paraphrase]",
    "tier": 2, "date": D})
M["warnings"].append("Zentiva metronidazole SmPC (fetch-tool paraphrase): children under 10 years - 'a more suitable dosage form should be used' (liquid, not 500 mg tablets)." + VB)
M["contraindications"].append("Zentiva SmPC 4.6 (fetch-tool paraphrase): contraindicated in the first trimester; short high-dose regimens not recommended in pregnancy or lactation; breastfeeding stop until 12-24 hours after therapy ends." + VB)
M["min_weight_kg"] = 15
M["field_notes"] += [
    "Vetter B round 10: second metronidazole SmPC (Zentiva 500 mg) agrees on 20 mg/kg/day, max 500 mg twice daily, 7-14 days. Status stays Provisional: the dose now has two sources, but the age floor (4) and weight floor (15 kg) are inferences." + VB,
    "min_weight_kg 15: inference, same basis as min_age 4: the only sourced child H. pylori omeprazole dose starts at 15 kg (two omeprazole SmPCs); under 15 kg no complete regimen exists" + VB + "."]
# change 5: TB 25-29 kg MSF/PIH Appendix 13 GAP line
for i in ("hrze_fdc_tb_intensive_25to29kg", "hr_fdc_tb_continuation_25to29kg"):
    BY[i]["warnings"].append("MSF/PIH Appendix 13 (Oct 2022) uses a 23-29 kg band (intensive) and a 22-29 kg band (continuation) rather than 25-29 kg; the tablet counts in those rows could not be read reliably (garbled fetch, vetter B round 10) - GAP, re-read next round; if they differ from WHO Table 5.7, add them as a disagreement (include-all).")
# change 6: macrogol common names
for e in OUT:
    if e["name"] == "Macrogol (paediatric sachet)":
        for n in ("macrogol", "Movicol"):
            if n not in e["alternative_names"]: e["alternative_names"].append(n)
        e["field_notes"].append("Vetter B round 10: 'macrogol' and 'Movicol' added to alternative_names (writer/vetter knowledge, not read on a page) so the common names find these entries; no adult macrogol entry exists, so no clash. If an adult macrogol entry is added later it must use the same name or these child bands will not be found." + VB)
assert len(OUT) == 17, len(OUT)
json.dump(OUT, open(os.path.join(HERE, "round10.json"), "w"), indent=1, ensure_ascii=False)

# ---------------- Archive of the two merged entries the patch proposes to retire
ARCH = {"title": "Round 10 archive (2026-12-23): copies of live entries proposed for retirement by round10_live_patch.json (split into eye and pneumonia entries). Kept per owner rule: keep old designs and data as an archive.",
        "entries": [LIVE["erythromycin_chlamydia_newborn_infant"], LIVE["azithromycin_chlamydia_newborn_infant"]]}
json.dump(ARCH, open(os.path.join(HERE, "round10_archived_entries.json"), "w"), indent=1, ensure_ascii=False)

# ---------------- Live patch proposal
LEVO_ALT = lambda lab, when, fd: ALT(lab, when, U["spclevo"], "SmPC 4.2 renal table, 500 mg/24 h regimen: 50-20 ml/min 'First dose: 500 mg, then 250 mg / 24 h'; 19-10 ml/min 'then 125 mg / 24 h'; <10 ml/min (including haemodialysis and CAPD) 'then 125 mg / 24 h'",
                                     fixed_dose=fd, frequency="once daily", min_age_years=18, duration="10 days (CDC)")
WHO3 = lambda t: ("30 to under 35 kg (include-all): WHO operational handbook 2022 Table 5.7 (children and adolescents over 25 kg, adult FDCs, first-line drug-susceptible TB, not TBM) prints 3 %s tablets; MSF/PIH Appendix 13 prints 2; SHINE paper (25.0-36.9 kg) 2. Same weight; WHO's table is for children and adolescents (under 16 on the 4-month regimen, or over 25 kg on the 6-month regimen). Both kept, neither ranked; the WHO count is an alternative dose." % t) + VA
WHO3ALT = lambda t: ALT("WHO 2022 Table 5.7 (children and adolescents): 3 tablets", "child or adolescent 30 to under 35 kg treated by the WHO child/adolescent table (4-month 2HRZ(E)/2HR under 16, or 6-month 2HRZE/4HR)", U["whotb"],
    "Table 5.7 'Recommended dosage by weight for children and adolescents weighing over 25 kg using adult fixed-dose combinations': 30-<35 kg 3 HRZE / 3 HR [fetch-tool summary, read twice by vetter A round 10, not verbatim]",
    fixed_dose="30 to under 35 kg: 3 adult %s tablets once daily (WHO handbook 2022 Table 5.7, child and adolescent table)." % t, frequency="once daily", min_weight_kg=30, max_weight_kg=35)
WHO3NOTE = "Vetter A round 10 2026-12-23: WHO 2022 child handbook Table 5.7 (title read) prints 3 tablets at 30-<35 kg, not 2; added as a disagreement and alternative dose (not ranked). WHO rows for 35-<50 kg (4), 50-<65 kg (4) and >=65 kg (5) also differ from MSF/PIH bands; not patched this round (fetch-tool summary only) - next round should re-read Table 5.7 and decide on the 35 kg+ entries."
PATCH = {
 "title": "Proposed patch to live tools/data/drug_doses.json from round 10 writer (2026-12-23). NOT applied. Apply only after both round 10 vets.",
 "how_to_apply": "Find each live entry by id. 'append': add each list item to the named list field. 'set': replace the field value. 'archive_and_remove': the entry is already copied to tools/data/staging/round10_archived_entries.json; remove it from the live table only when the round 10 replacement entries are merged in the same step (owner/coordinator decision - see round10_NOTES.md). Do not remove anything else.",
 "patches": [
  {"id": "erythromycin_chlamydia_newborn_infant", "archive_and_remove": True,
   "replaced_by": ["erythromycin_chlamydia_eye_newborn", "erythromycin_chlamydia_pneumonia_infant"],
   "reason": "Round 9 vetters A and B: split eye (CDC + MSF agree, Verified) from pneumonia (CDC only, Provisional). Keeping both the merged entry and the split entries would give duplicate answers and a choose list."},
  {"id": "azithromycin_chlamydia_newborn_infant", "archive_and_remove": True,
   "replaced_by": ["azithromycin_chlamydia_eye_newborn", "azithromycin_chlamydia_pneumonia_infant"],
   "reason": "Same split as erythromycin (eye: MSF 0-28 days; pneumonia: CDC alternative, 1-3 months)."},
  {"id": "doxycycline_epididymitis_adult",
   "set": {"avoid_in_pregnancy": True},
   "append": {
    "contraindications": [
     "Pregnancy: 'Doxycycline is contraindicated during the second and third trimesters of pregnancy because of risk for tooth discoloration' (CDC 2021 chlamydia page). MSF: 'avoid during the 2nd and 3rd trimester (risk of discolouration and malformation of teeth)'; 'Use only for severe infections when doxycycline is the most effective option, and the benefits outweigh the risks'; 'No contra-indication for single dose treatments.'",
     "Breastfeeding: 'avoid if possible (risk of infant teeth discolouration)' 'or do not exceed 10 days of treatment if there is no alternative' (MSF). This course is 10 days (CDC).",
     "Allergy to cyclines (tetracyclines) (MSF)."],
    "warnings": [
     "Iron (ferrous salts), zinc, calcium carbonate and antacids: 'Do not give simultaneously' - 'administer 2 hours apart' (MSF).",
     "Take during meals with a glass of water, upright, at least 1 hour before going to bed (MSF). Caution with liver or kidney problems (MSF). Rifampicin, phenobarbital, phenytoin, carbamazepine reduce doxycycline effect (MSF).", "May cause photosensitivity: protect exposed skin from the sun (MSF)."+VA],
    "sources": [S["cdcchl"], S["msfdoxy"]],
    "field_notes": ["Writer round 10 2026-12-23: avoid_in_pregnancy set and doxycycline cautions added from CDC 2021 chlamydia (pregnancy) and MSF doxycycline oral, both opened today; same wording class as the other live doxycycline entries that carry the flag. Note: the patient in this use is male (epididymitis), so the flag matters only if pregnant=True is passed (writer note)."]}},
  {"id": "levofloxacin_epididymitis_adult",
   "append": {
    "alternative_doses": [
     LEVO_ALT("Kidney function reduced: creatinine clearance 50-20 ml/min (SmPC)", "adult with creatinine clearance 50 to 20 ml/min (needs a blood test)", "Creatinine clearance 50-20 ml/min: first dose 500 mg, then 250 mg once every 24 hours (levofloxacin SmPC, 500 mg/24 h regimen)."),
     LEVO_ALT("Kidney function reduced: creatinine clearance 19-10 ml/min (SmPC)", "adult with creatinine clearance 19 to 10 ml/min (needs a blood test)", "Creatinine clearance 19-10 ml/min: then 125 mg once every 24 hours (levofloxacin SmPC, 500 mg/24 h regimen). First dose: the SmPC text as read prints 'first dose: 500 mg' only in the 50-20 row; the table may use one first-dose cell for all rows (round 9 vetter B read 500 mg first for every row). Both readings kept (vetter A round 10)."),
     LEVO_ALT("Kidney function reduced: creatinine clearance under 10 ml/min, haemodialysis or CAPD (SmPC)", "adult with creatinine clearance under 10 ml/min, including haemodialysis and CAPD", "Creatinine clearance under 10 ml/min (including haemodialysis and CAPD): then 125 mg once every 24 hours; no extra doses after dialysis (levofloxacin SmPC, 500 mg/24 h regimen). First dose: the SmPC text as read prints 'first dose: 500 mg' only in the 50-20 row; the table may use one first-dose cell for all rows (round 9 vetter B read 500 mg first for every row). Both readings kept (vetter A round 10).")],
    "warnings": [
     "Kidney disease (levofloxacin SmPC 4.2): the dose is lowered when creatinine clearance is 50 ml/min or less - see the three kidney alternatives. Liver disease: no change. Older adults: no change other than for kidney function. The earlier line '...no reduced dose in this entry - GAP' is superseded by the three kidney alternatives (kept for history)" + VB + ".",
     "inference from the SmPC (bands are set by creatinine clearance, a blood-test value): without a lab the band cannot be chosen from symptoms; with known kidney failure, use the band matching the last known result or get help (writer)."],
    "sources": [S["spclevo"]],
    "field_notes": ["Writer round 10 2026-12-23: renal table re-read cleanly (vetter B round 9 had found it garbled). First dose: the fetch tool says the table prints 'First dose: 500 mg' only in the 50-20 row; vetter B's round 9 read gave 500 mg first for the 19-10 and <10 rows too (in many SmPC layouts the first-dose cell spans all rows). Both readings kept; vetters re-open the table. Single source (SmPC) -> stays Provisional. Vetter A round 10 re-read: flattened page text shows 'first dose' only in row 1 (50-20) of all three regimen columns; no merge markup, so a spanning cell cannot be ruled out - both readings stay. Not applied to levofloxacin_tularemia_adult: that is 750 mg/24 h (CDC) and this SmPC has no 750 mg column (GAP)."]}},
  {"id": "lactulose_constipation_child_7to14",
   "append": {
    "disagreements": ["Maintenance dose 7-14 years: sachet SmPC (live source) '15 ml daily' start and maintenance; Bristol 3.335 g/5 ml bottle SmPC start '15 ml, corresponding to 10 g lactulose', maintenance '10-15 ml, corresponding to 7-10 g lactulose'. Same use; the start dose agrees; both maintenance figures kept."],
    "warnings": ["Bristol bottle SmPC (fetch-tool summary): 'If the maintenance dose is below 15 ml, lactulose in bottles should be used' - a 10 ml maintenance dose needs the bottle, not 15 ml sachets."+VA, "Under 7 years: now covered by round 10 entries lactulose_constipation_child_1to6 and lactulose_constipation_infant_under1 (Bristol bottle SmPC). The earlier GAP line above is kept for history (writer round 10)."],
    "sources": [S["spclac"]],
    "field_notes": ["Writer round 10 2026-12-23: second lactulose SmPC (Bristol Laboratories, bottle) opened; start dose 15 ml agrees with the live sachet SmPC; maintenance differs (10-15 ml vs 15 ml), kept as a disagreement. Two SmPCs of one medicine from two companies; status left to vetters (both Tier 2)."]}},
  {"id": "hrz_fdc_tb_child_16to24_9kg",
   "append": {"warnings": ["25 to under 30 kg: round 10 entries hrze_fdc_tb_intensive_25to29kg and hr_fdc_tb_continuation_25to29kg (WHO handbook 2022 Table 5.7: 2 adult tablets in both phases, 'Dosages based on expert opinion'). The earlier 'no tablet entry' line is kept for history (writer round 10)."]}},
  {"id": "hrze_fdc_tb_intensive_30to34kg",
   "append": {"warnings": ["25 to under 30 kg: round 10 entry hrze_fdc_tb_intensive_25to29kg (WHO 2022 Table 5.7, 2 adult HRZE tablets) (writer round 10)."],
     "disagreements": [WHO3("HRZE")], "alternative_doses": [WHO3ALT("HRZE 75/150/400/275")], "sources": [S["whotb"]], "field_notes": [WHO3NOTE]}},
  {"id": "hr_fdc_tb_continuation_30to34kg",
   "append": {"warnings": ["25 to under 30 kg: round 10 entry hr_fdc_tb_continuation_25to29kg (WHO 2022 Table 5.7, 2 adult HR tablets) (writer round 10)."],
     "disagreements": [WHO3("HR")], "alternative_doses": [WHO3ALT("HR 75/150")], "sources": [S["whotb"]], "field_notes": [WHO3NOTE]}},
 ]}
json.dump(PATCH, open(os.path.join(HERE, "round10_live_patch.json"), "w"), indent=1, ensure_ascii=False)
print(len(OUT), "entries; patch and archive written")
