"""Round 9 medicine writer build script (2026-12-23). Writes tools/data/staging/round9.json (18 entries)
and round9_live_patch.json (iron_anaemia_adult spacing warning). Not merged."""
import json, os, copy
D = "2026-12-23"
EX = " [fetch-tool excerpt; fetch tool returns a model summary, not raw page text]"
PA = " [fetch-tool PARAPHRASE of the page, not verbatim; vetters re-open]"
HERE = os.path.dirname(os.path.abspath(__file__))
def src(name, url, quote, tier=1, stored=None): return {"source": name + ("; fetch tool served a stored copy dated %s" % stored if stored else ""), "url": url, "quote": quote, "tier": tier, "date": D}
U = {
 "nhslop": "https://www.nhs.uk/medicines/loperamide/how-and-when-to-take-loperamide/",
 "nhslop2": "https://www.nhs.uk/medicines/loperamide/who-can-and-cannot-take-loperamide/",
 "spclop": "https://www.medicines.org.uk/emc/product/13500/smpc",
 "nhsome": "https://www.nhs.uk/medicines/omeprazole/how-and-when-to-take-omeprazole/",
 "niceA": "https://www.nice.org.uk/guidance/cg184/chapter/appendix-a-dosage-information-on-proton-pump-inhibitors",
 "nicerec": "https://www.nice.org.uk/guidance/cg184/chapter/Recommendations",
 "spcome": "https://www.medicines.org.uk/emc/product/15127/smpc",
 "rennie": "https://www.medicines.org.uk/emc/product/13863/smpc",
 "cdcchl": "https://www.cdc.gov/std/treatment-guidelines/chlamydia.htm",
 "msfnc": "https://medicalguidelines.msf.org/en/viewport/CG/english/neonatal-conjunctivitis-16689727.html",
 "msftr": "https://medicalguidelines.msf.org/en/viewport/CG/english/trachoma-16689733.html",
 "whotr": "https://www.who.int/news-room/questions-and-answers/item/trachoma",
 "cdcepi": "https://www.cdc.gov/std/treatment-guidelines/epididymitis.htm",
 "msffe": "https://medicalguidelines.msf.org/en/viewport/EssDr/english/ferrous-salts-16683659.html",
 "fersamal": "https://www.medicines.org.uk/emc/product/2822/smpc",
}
S = {
"nhslop": src("NHS, How and when to take loperamide (last reviewed 10 Apr 2024)", U["nhslop"],
  "'Loperamide comes as tablets and capsules that contain 2mg of loperamide.' Adults, short-term diarrhoea or IBS: 'the usual starting dose is 2 capsules or tablets, taken immediately. Then take 1 capsule or tablet after each runny poo.' Maximum in a day: '6 capsules or tablets, if you buy loperamide from a shop or a pharmacy'; '8 capsules or tablets, if you have a prescription for loperamide'. 'Stop taking loperamide as soon as your symptoms settle down.' Long-lasting or recurring diarrhoea: 'The usual starting dose for adults (18 years or over) is 2 to 4 capsules or tablets a day, spaced evenly throughout the day.' 'The maximum dose is 8 tablets or capsules in 24 hours.' 'Do not give loperamide to children under 12 years old unless their doctor prescribes it.' 'For children aged 12 years or over with short-term diarrhoea, the dose is the same as for adults.' 12 to 17 with IBS or long-lasting diarrhoea: follow the doctor. 'Most people only need to take loperamide for 1 to 2 days.' Shop-bought: not more than 48 hours without talking to a doctor (paraphrase). 'Taking 1 extra dose of loperamide once is unlikely to harm you. But taking higher doses can cause serious heart problems.' Urgent advice if 'you take 2 extra doses of loperamide or more'." + EX),
"nhslop2": src("NHS, Who can and cannot take loperamide (last reviewed 10 Apr 2024, next review 10 Apr 2027)", U["nhslop2"],
  "Sold for 'anyone aged 12 years or over with short-term diarrhoea'; adults with IBS 'but only if a doctor has diagnosed IBS'. Prescription only: 'children aged 11 years or under' and 'adults with long-lasting diarrhoea'. Do not take if you: 'have severe diarrhoea after taking antibiotics'; 'are having a flare-up of an inflammatory bowel condition like ulcerative colitis'; 'are constipated or your stomach looks swollen'. Talk to your doctor first if you: 'have blood in your poo and a high temperature – these can be signs of dysentery'; 'have had diarrhoea for more than 48 hours'; 'have HIV and your stomach becomes swollen'; 'have liver problems'; 'are trying to get pregnant, are already pregnant or you're breastfeeding'." + EX),
"spclop": src("Loperamide 2 mg Capsules, hard (GSL), Summary of Product Characteristics (Flamingo Pharma (UK) Ltd; revision 28/01/2025), via emc medicines.org.uk", U["spclop"],
  "4.1 'For the symptomatic treatment of acute diarrhoea in adults and children aged 12 years and over.' 4.2 'Two capsules (4 mg) initially, followed by one capsule (2 mg) after each loose stool.' 'The total daily dose should not exceed 6 capsules (12 mg).' Acute diarrhoea: 'if clinical improvement is not observed within 48 hours' stop and see a doctor. 'contraindicated in children less than 12 years of age.' Elderly: 'No dose adjustment is required'. 4.3: hypersensitivity; under 12; acute dysentery (blood in stools and high fever); acute ulcerative colitis; bacterial enterocolitis from invasive organisms (Salmonella, Shigella, Campylobacter); pseudomembranous colitis with broad-spectrum antibiotics; where inhibiting peristalsis must be avoided (ileus, megacolon, toxic megacolon). 4.4: 'Cardiac events including QT interval and QRS complex prolongation' reported with overdose, some fatal; 'The priority in acute diarrhoea is the prevention or reversal of fluid and electrolyte depletion' (young children, frail or elderly). 4.6: 'Safety in human pregnancy has not been established'; advises against use in pregnancy, especially the first trimester; 'Small amounts of loperamide may appear in human breast milk', not recommended while breastfeeding. 4.9: CNS depression, constipation, urinary retention, ileus; 'ECG monitoring for QT interval prolongation should be initiated'; naloxone for CNS symptoms; monitor at least 48 hours." + EX, 2, stored="2026-10-25"),
"nhsome": src("NHS, How and when to take omeprazole (last reviewed 17 Sep 2025, next review 17 Sep 2028)", U["nhsome"],
  "No doses, strengths or maximum printed (points to the leaflet, emc, Medicines for Children, pharmacist). Usually once or twice a day; with or without food; once-daily doses each morning. Uses listed: stomach ulcers, heartburn, GORD, H. pylori (with antibiotics), severe reflux discomfort in children. Over the counter: tablets sold without a prescription are for adults over 18; do not take them longer than 2 weeks without a prescription; see a GP if symptoms get worse or do not improve." + PA),
"niceA": src("NICE CG184, Gastro-oesophageal reflux disease and dyspepsia in adults, Appendix A: Dosage information on proton pump inhibitors (no page date read)", U["niceA"],
  "Table 1 ('Proton pump inhibitor doses relating to evidence synthesis and recommendations in the original guideline (CG17; 2004)'), omeprazole: full/standard '20 mg once a day'; low (on-demand) '10 mg once a day'; double 'Off-label dose for GORD'. Table 2 ('Proton pump inhibitor doses for severe oesophagitis in this guideline update (2014)'), omeprazole: full/standard '40 mg once a day'; low (on-demand) '20 mg once a day'; high/double '40 mg twice a day'. Table 3 ('Proton pump inhibitor doses for H pylori eradication therapy in this guideline update (2014)'), omeprazole '20 to 40 mg'. No antibiotic doses, maintenance or ulcer durations on this page." + EX),
"nicerec": src("NICE CG184, Recommendations (sections 1.2, 1.5, 1.7, 1.8, 1.9, 1.11; no page date read)", U["nicerec"],
  "1.9.4: 'Offer people who test positive for H pylori a 7-day, twice-daily course of treatment with:' a PPI (table 3, appendix A), amoxicillin, and either clarithromycin or metronidazole; 'Choose the treatment regimen with the lowest acquisition cost'. 1.9.5: 'Offer people who are allergic to penicillin a 7-day, twice-daily course of treatment with:' PPI, clarithromycin and metronidazole. 1.9.6: penicillin allergy with previous clarithromycin: PPI, bismuth, metronidazole and tetracycline (7 days). 1.9.8: second line PPI, amoxicillin and whichever of clarithromycin or metronidazole was not used. 1.9.12: 'Seek advice from a gastroenterologist if eradication of H pylori is not successful with second-line treatment.' 1.9.2 retest with carbon-13 urea breath test; 1.7.4 peptic ulcer retest '6 to 8 weeks after beginning treatment'. 1.7.2: 'For people using NSAIDs with diagnosed peptic ulcer, stop the use of NSAIDs where possible.' 'Offer full-dose PPI (see table 1 in appendix A) or H2RA therapy for 8 weeks.' 1.7.5 (H. pylori negative, not on NSAIDs): full-dose PPI or H2RA 'for 4 to 8 weeks'. 1.5.2 / 1.2.5: return to 'self-treatment with antacid and/or alginate therapy'. 1.8.7: 'Avoid long-term, frequent dose, continuous antacid therapy.' 1.11.1: consider specialist referral for people 'of any age with gastro-oesophageal symptoms that are non-responsive to treatment or unexplained'." + EX),
"spcome": src("Omeprazole 20 mg Gastro-resistant Capsules, hard, Summary of Product Characteristics (Zentiva Pharma UK Ltd; text revised 29/08/2025), via emc medicines.org.uk", U["spcome"],
  "4.2 adults: duodenal ulcer 20 mg once daily, most heal within 2 weeks, a further 2 weeks if needed, poor responders 40 mg once daily for up to 4 weeks; gastric ulcer 20 mg once daily, most heal within 4 weeks, a further 4 weeks if needed, poor responders 40 mg once daily up to 8 weeks; NSAID-associated ulcer 20 mg once daily for 4 weeks (+4 if needed); reflux oesophagitis 20 mg once daily for 4 weeks (+4), severe 40 mg once daily up to 8 weeks; maintenance after healed oesophagitis 10 mg once daily, up to 20-40 mg; symptomatic GORD/heartburn 20 mg daily, 10 mg may be enough, investigate if symptoms persist after 4 weeks. H. pylori (one week, regimen by local resistance): omeprazole 20 mg + clarithromycin 500 mg + amoxicillin 1,000 mg, each twice daily; omeprazole 20 mg + clarithromycin 250 mg (or 500 mg) + metronidazole 400 mg (or 500 mg, or tinidazole 500 mg), each twice daily; omeprazole 40 mg once daily + amoxicillin 500 mg + metronidazole 400 mg (or 500 mg, or tinidazole 500 mg), the last two three times daily; repeat if still positive. Children over 1 year and >=10 kg (reflux oesophagitis, heartburn): 10-20 kg 10 mg once daily (up to 20 mg); over 20 kg (age >=2) 20 mg once daily (up to 40 mg); 4-8 weeks oesophagitis, 2-4 weeks heartburn. Over 4 years, H. pylori duodenal ulcer (one week, twice daily, specialist): 15-30 kg omeprazole 10 mg + amoxicillin 25 mg/kg + clarithromycin 7.5 mg/kg; 31-40 kg omeprazole 20 mg + amoxicillin 750 mg + clarithromycin 7.5 mg/kg; over 40 kg omeprazole 20 mg + amoxicillin 1 g + clarithromycin 500 mg. Renal and elderly: no adjustment; hepatic: 10-20 mg daily may be sufficient. 4.3: hypersensitivity; not with nelfinavir. 4.4: alarm symptoms (unintentional weight loss, recurrent vomiting, dysphagia, haematemesis, melaena) - exclude malignancy; hypomagnesaemia with 3 months or more; fracture risk with high dose or over 1 year; slightly increased GI infections incl. C. difficile; B12; subacute cutaneous lupus. 4.5: clopidogrel (active metabolite about 46% lower; discourage); atazanavir not recommended; methotrexate levels may rise. 4.6: 'can be used during pregnancy'; excreted in milk, not likely to affect the child at therapeutic doses." + PA, 2, stored="2026-11-25"),
"rennie": src("Rennie Peppermint chewable tablets, Summary of Product Characteristics (Bayer plc; revision 08/02/2023), via emc medicines.org.uk", U["rennie"],
  "Each tablet 680.0 mg calcium carbonate and 80.0 mg heavy magnesium carbonate. 4.2 adults and children over 12: two tablets as a single dose, preferably one hour after meals and at bedtime, and between meals for heartburn or gastric pain; 'A maximum daily dose of 8 g calcium carbonate, corresponding to 10 tablets a day, must not be exceeded.' Children under 12: not recommended. Symptoms persisting after 14 days: diagnostic measures strongly recommended. 4.3: hypersensitivity; hypercalcaemia or conditions causing it; calcium kidney stones; severe renal insufficiency; hypophosphataemia. 4.4: avoid prolonged use; caution in mild to moderate renal impairment; long-term high doses can cause hypercalcaemia, hypermagnesaemia and milk-alkali syndrome; avoid in hypercalciuria; avoid large amounts of milk or dairy; not with fructose intolerance, glucose-galactose malabsorption or sucrase-isomaltase insufficiency. 4.5: take separately from other drugs - eltrombopag at least 4 hours before or after; all other drugs a 1 to 2 hour interval; calcium and magnesium reduce absorption of tetracyclines, quinolones, digoxin, bisphosphonates, dolutegravir, levothyroxine; calcium reduces absorption of fluorides and iron; thiazides: monitor calcium. 4.6: can be used in pregnancy as directed but not for more than 2 weeks; avoid excess milk and dairy; can be used while breastfeeding. 4.9: prolonged high doses (especially kidney impairment): renal insufficiency, hypermagnesaemia, hypercalcaemia, alkalosis; stop, encourage fluids." + PA, 2, stored="2026-11-23"),
"cdcchl": src("CDC Sexually Transmitted Infections Treatment Guidelines 2021, Chlamydial Infections - neonates and infants", U["cdcchl"],
  "Ophthalmia neonatorum: 'Erythromycin base or ethylsuccinate 50 mg/kg body weight/day orally, divided into 4 doses daily for 14 days'; 'Topical antibiotic therapy alone is inadequate for treating ophthalmia neonatorum caused by chlamydia'; IHPS reported 'among infants aged <6 weeks'; 'infants treated with either of these antimicrobials should be followed for IHPS signs and symptoms'; 'a second course of therapy might be required'; 'follow-up of infants is recommended to determine whether the initial treatment was effective'; mothers and partners 'should be evaluated and presumptively treated for chlamydia'. Infant pneumonia: same erythromycin regimen; alternative 'Azithromycin suspension 20 mg/kg body weight/day orally, 1 dose daily for 3 days'; 'a second course of therapy might be required'. Infants and children <45 kg: same erythromycin regimen." + EX, 1, stored="2026-12-22"),
"msfnc": src("MSF Clinical guidelines, Neonatal conjunctivitis (no update date on page)", U["msfnc"],
  "Gonococcal and/or chlamydial neonatal conjunctivitis, one plan. 0 to 7 days: 'ceftriaxone IM: 50 mg/kg single dose (max. 125 mg)'; 'If ceftriaxone contra-indicated: cefotaxime IM: 100 mg/kg single dose'. 8 to 28 days: 'ceftriaxone IM: 50 mg/kg single dose' plus 'azithromycin PO: 20 mg/kg once daily for' '3 days'; 'If azithromycin unavailable: erythromycin PO: 12.5 mg/kg 4 times daily for 14 days'. 'If symptoms persist 48 hours after parenteral treatment alone, administer azithromycin PO (or erythromycin PO as above).' Paraphrase: clean both eyes 4 times daily with sterile 0.9% saline or Ringer lactate; if systemic treatment not immediately available, 1% tetracycline eye ointment hourly until it is; treat the mother's and partner's genital infection; azithromycin and erythromycin carry a higher risk of pyloric stenosis (more with erythromycin); prevention 1% tetracycline ointment 1 cm in each eye, preferably within one hour of birth. No pneumonia section." + EX),
"msftr": src("MSF Clinical guidelines, Trachoma (no update date on page)", U["msftr"],
  "Stages 1 and 2: 'Clean eyes and face several times per day.' 'The treatment of choice is azithromycin PO:' 'Children: 20 mg/kg single dose'; 'Adults: 1 g single dose'. 'Failing the above, 1% tetracycline eye ointment' 'one application 2 times daily for 6 weeks'. 'as a last resort, erythromycin PO: 20 mg/kg (max. 1 g) 2 times daily for 14 days.' Stage 4 (trichiasis): taping eyelashes to the eyelid 'is a palliative measure'; replace the plaster about once a week, 'continue treatment for 3 months'; 'epilation of ingrowing eyelashes is not recommended since it offers only temporary relief'. Stages 3 and 5: 'no treatment'. No pregnancy notes or age limits on the page." + EX),
"whotr": src("WHO, Trachoma: questions and answers (29 Jul 2024)", U["whotr"],
  "'single-dose oral azithromycin 20mg/kg body weight, to a maximum of 1g'; '1% topical tetracycline eye ointment into both eyes twice a day for six weeks'. SAFE strategy: 'Surgery to treat the blinding stage', 'Antibiotics to clear infection', 'Facial cleanliness', 'Environmental improvement, particularly improving access to water and sanitation'. Mass drug administration of azithromycin. No age limits, infant or pregnancy wording read." + EX, 1, stored="2026-12-15"),
"cdcepi": src("CDC Sexually Transmitted Infections Treatment Guidelines 2021, Epididymitis (last reviewed 22 Jul 2021)", U["cdcepi"],
  "Acute epididymitis most likely caused by chlamydia or gonorrhea: 'Ceftriaxone 500 mg* IM in a single dose' PLUS 'Doxycycline 100 mg orally 2 times/day for 10 days'. Chlamydia, gonorrhea or enteric organisms (men who practice insertive anal sex): 'Ceftriaxone 500 mg* IM in a single dose' PLUS 'Levofloxacin 500 mg orally once daily for 10 days'. Enteric organisms only: 'Levofloxacin 500 mg orally once daily for 10 days'. *persons weighing >=150 kg should receive 1 g of ceftriaxone. 'The risk for penicillin cross-reactivity is negligible between all third-generation cephalosporins (e.g., ceftriaxone).' 'Alternative regimens have not been studied' (consult an infectious disease specialist). Supportive: 'bed rest, scrotal elevation, and nonsteroidal anti-inflammatory drugs are recommended' until fever and local inflammation subside. Return 'if their symptoms do not improve <72 hours after treatment'; persistent swelling and tenderness: evaluate for tumor, abscess, infarction, testicular cancer, TB, fungal epididymitis. 'high index of suspicion for spermatic cord (testicular) torsion should be maintained' with sudden onset; surgical emergency; 'occurs more frequently among adolescents and men without evidence of inflammation or infection'. 'Age, history of diabetes, fever, and elevated C-reactive protein can indicate more severe disease requiring hospitalization.' Older men: nonsexually transmitted epididymitis associated with prostate biopsy, urinary instrumentation or surgery, systemic disease or immunosuppression." + EX, 1, stored="2026-12-23"),
}
BASE = dict(alternative_names=[], dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None,
 min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None, newborn_ok=False, adult_dose_mg=None, adult_dose=None, fixed_dose=None,
 duration=None, strengths=[], contraindications=[], warnings=[], seek_help=[], sources=[], disagreements=[], status="Provisional", alternative_doses=[], field_notes=[])
LIVE = {e["id"]: e for e in json.load(open(os.path.join(HERE, "..", "drug_doses.json")))["entries"]}
NAMES = {}
for e in LIVE.values():  # alternative_names identical to live entries of the same medicine
    NAMES.setdefault(e["name"], set()).update(e.get("alternative_names") or [])
NEW_NAMES = {"Loperamide": ["Imodium", "loperamide hydrochloride"], "Omeprazole": ["Prilosec", "Losec"],
             "Calcium carbonate (antacid)": ["Rennie", "calcium carbonate", "calcium carbonate and magnesium carbonate", "antacid", "Tums"]}
OUT = []
def E(id, name, route, ind, srcs, **kw):
    assert id not in LIVE, id
    e = copy.deepcopy(BASE); e.update(id=id, name=name, route=route, indication=ind, sources=[S[s] for s in srcs])
    e["alternative_names"] = sorted(NAMES.get(name, set())) or list(NEW_NAMES.get(name, []))
    for k in ("strengths", "contraindications", "warnings", "seek_help", "disagreements", "alternative_doses", "field_notes"): e[k] = list(kw.pop(k, []))
    e.update(kw)
    e["field_notes"].append("Writer round 9 2026-12-23: alternative_names are writer knowledge (copied from live entries of the same medicine where they exist), not read on a page.")
    OUT.append(e); return e
def ALT(label, when, url, quote, **kw):
    a = dict(label=label, when=when, dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None, duration=None,
             fixed_dose=None, source_url=url, quote=quote, min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None, covers_outside_main=False)
    a.update(kw); return a

# ---------------- 1-2. Loperamide
LC = ["Under 12 years: do not give unless a doctor prescribes it (NHS); SmPC: 'contraindicated in children less than 12 years of age'.",
      "Blood in the stool with high fever (dysentery): SmPC contraindication 'acute dysentery'; NHS 'talk to your doctor first' with 'blood in your poo and a high temperature'. Writer adaptation (as card H536): with no doctor, do not give; treat as dysentery (see shigellosis entries).",
      "Severe diarrhoea after antibiotics (NHS) / pseudomembranous colitis after broad-spectrum antibiotics (SmPC).",
      "Flare-up of ulcerative colitis or other inflammatory bowel condition (NHS; SmPC 'acute ulcerative colitis').",
      "Constipated or the stomach looks swollen (NHS); anywhere slowing the gut must be avoided - risk of ileus, megacolon, toxic megacolon (SmPC).",
      "Bacterial enterocolitis from invasive germs such as Salmonella, Shigella or Campylobacter (SmPC).",
      "Allergy to loperamide (SmPC).",
      "Pregnancy: SmPC advises against use in pregnancy, especially the first trimester ('Safety in human pregnancy has not been established'); NHS: talk to a doctor first if pregnant, trying to get pregnant or breastfeeding."]
LW = ["Loperamide is a BACKUP: 'The priority in acute diarrhoea is the prevention or reversal of fluid and electrolyte depletion' (SmPC). Give ORS first and keep giving it (writer adaptation; ORS entries ors_plan_a_no_dehydration, ors_plan_b_some_dehydration).",
      "Overdose and heart: 'Taking 1 extra dose of loperamide once is unlikely to harm you. But taking higher doses can cause serious heart problems' (NHS). SmPC: QT and QRS prolongation reported with overdose, some fatal. Never go above the daily maximum.",
      "Talk to a doctor first (NHS): diarrhoea more than 48 hours, liver problems, HIV with a swollen stomach, trying to get pregnant, pregnant or breastfeeding.",
      "Pregnancy: 'Safety in human pregnancy has not been established' - SmPC advises against use in pregnancy, especially the first trimester. Breastfeeding: 'Small amounts of loperamide may appear in human breast milk', not recommended (SmPC).",
      "Not a controlled substance; listed here because the owner rule excludes opioids: loperamide is not on the table's controlled list (writer note, not read on a page)."]
LS = ["No better after 48 hours: stop and get help (SmPC, NHS).",
      "Took 2 or more extra doses: urgent help (NHS) - heart rhythm problems (SmPC).",
      "Blood in stool, high fever, swollen or hard stomach, or signs of dehydration: stop loperamide, give ORS and get help (writer adaptation from NHS and SmPC)."]
E("loperamide_diarrhoea_12plus", "Loperamide", "oral", "short-term watery diarrhoea (acute diarrhoea): 12 years and over and adults",
  ["nhslop", "spclop", "nhslop2"],
  fixed_dose="12 years and over and adults: 4 mg (two 2 mg capsules or tablets) straight away, then 2 mg (one) after each loose stool. Maximum 12 mg (6 capsules or tablets) in 24 hours (NHS when bought without prescription; SmPC). Stop as soon as stools settle; stop and get help if not better within 48 hours.",
  frequency="once at the start, then after each loose stool", adult_dose_mg=4, max_single_dose_mg=4, max_daily_mg=12, min_age_years=12,
  avoid_in_pregnancy=True, duration="Usually 1 to 2 days (NHS); stop if no improvement within 48 hours (SmPC, NHS).",
  strengths=["2 mg capsule", "2 mg tablet"], contraindications=LC, warnings=LW, seek_help=LS,
  confirm_condition={"keywords": [], "question": "Loperamide is only for short-term WATERY diarrhoea in someone 12 or over, after ORS is started. Is there NO blood in the stool, NO high fever, NO severe diarrhoea after antibiotics, NO ulcerative colitis flare, and NO constipation or swollen stomach? If any of these is present, do not give it (blood with fever: treat as dysentery). If all are absent, call again with indication set to this entry id."},
  disagreements=["Daily maximum: NHS 6 capsules or tablets (12 mg) when bought from a shop or pharmacy, 8 (16 mg) 'if you have a prescription'; SmPC (pharmacy-sale product) 12 mg. 12 mg is the main (stricter; both sources print it for unsupervised use). The prescription 16 mg figure is kept as an alternative for a prescriber-supervised setting (different setting, same use)."],
  alternative_doses=[ALT("NHS prescription maximum", "short-term diarrhoea, 12 and over, when a prescriber has prescribed loperamide (different setting)", U["nhslop"],
    "'8 capsules or tablets, if you have a prescription for loperamide'", fixed_dose="Same start (4 mg, then 2 mg after each loose stool) with a daily maximum of 16 mg (8 x 2 mg) when prescribed (NHS).",
    max_daily_mg=16, min_age_years=12)],
  field_notes=["Start dose, after-stool dose and the 12 mg unsupervised maximum agree between NHS and the SmPC -> Verified (writer). mg figures from NHS are writer arithmetic from 'contain 2mg' x number of capsules.",
   "avoid_in_pregnancy set because the SmPC advises against use in pregnancy.",
   "confirm_condition with no keywords is a writer design choice (as misoprostol in round 8b): the AI must call with the entry id after checking the danger signs."],
  status="Verified")
E("loperamide_chronic_diarrhoea_adult", "Loperamide", "oral", "long-lasting or recurring diarrhoea (doctor-diagnosed cause): adult 18 and over, prescription use",
  ["nhslop", "nhslop2"],
  fixed_dose="Adult 18 and over: usual start 4 to 8 mg a day (2 to 4 capsules or tablets of 2 mg) spaced evenly through the day; maximum 16 mg (8) in 24 hours (NHS).",
  frequency="2 to 4 times a day, spaced evenly", doses_per_day=[2, 4], adult_dose_mg=2, max_single_dose_mg=None, max_daily_mg=16, min_age_years=18,
  avoid_in_pregnancy=True, duration="As prescribed (NHS gives no duration for this use - GAP).",
  strengths=["2 mg capsule", "2 mg tablet"], contraindications=LC[1:], warnings=LW + ["NHS: loperamide for long-lasting diarrhoea is prescription only; children 12 to 17 with long-lasting diarrhoea or IBS follow their doctor (no dose printed - GAP)."],
  seek_help=LS[1:] + ["Long-lasting diarrhoea can be an infection (for example dysentery or parasites) or a bowel disease: find the cause before slowing the gut (writer adaptation)."],
  confirm_condition={"keywords": ["long-lasting", "chronic", "recurring", "persistent"], "question": "This entry is for long-lasting or recurring diarrhoea whose cause a doctor has already diagnosed (NHS: prescription only). Is that the case? For new short-term diarrhoea use loperamide_diarrhoea_12plus; for blood in the stool or fever do not use loperamide."},
  field_notes=["Single source for this use (NHS) -> Provisional. adult_dose_mg 2 = one capsule, writer reading of '2 to 4 capsules or tablets a day'; doses_per_day 2-4 is writer reading (one capsule each time)."])

# ---------------- 3. Antacid
E("calcium_carbonate_antacid_12plus", "Calcium carbonate (antacid)", "oral (chewed)", "heartburn or indigestion (antacid): 12 years and over and adults",
  ["rennie", "nicerec"],
  fixed_dose="12 years and over and adults: 2 chewable tablets (each 680 mg calcium carbonate + 80 mg magnesium carbonate) as one dose, preferably 1 hour after meals and at bedtime, and between meals for heartburn; maximum 10 tablets (8 g calcium carbonate) a day (Rennie SmPC).",
  frequency="when needed: after meals, at bedtime and between meals", adult_dose_mg=1360, max_daily_mg=8000, min_age_years=12,
  duration="If symptoms last more than 14 days, get checked (SmPC). In pregnancy not more than 2 weeks (SmPC). NICE: 'Avoid long-term, frequent dose, continuous antacid therapy.'",
  strengths=["680 mg calcium carbonate + 80 mg magnesium carbonate chewable tablet (Rennie Peppermint)", "Other antacid products: check the label for the amount per tablet (writer note)"],
  contraindications=["High blood calcium (hypercalcaemia) or conditions causing it; calcium kidney stones; severe kidney failure; low phosphate (SmPC).", "Allergy to an ingredient (SmPC).", "Children under 12: not recommended (SmPC)."],
  warnings=["Take OTHER medicines 1 to 2 hours apart from the antacid (eltrombopag at least 4 hours) (SmPC). Calcium and magnesium reduce absorption of tetracyclines (doxycycline), quinolones (ciprofloxacin, levofloxacin), digoxin, bisphosphonates, dolutegravir and levothyroxine; calcium reduces absorption of iron and fluoride (SmPC). The iron entries say at least 2 hours apart from antacids (MSF).",
   "Long-term high doses: high calcium, high magnesium and milk-alkali syndrome, kidney stones, especially with kidney problems; avoid lots of milk or dairy with it (SmPC).",
   "Pregnancy: can be used as directed, not for more than 2 weeks; avoid excess milk and dairy. Breastfeeding: can be used (SmPC).",
   "NICE: self-treatment with antacid and/or alginate is an appropriate step for reflux and indigestion; acid reducer for longer or frequent symptoms: see omeprazole_heartburn_reflux_adult.",
   "Not for fructose intolerance, glucose-galactose malabsorption or sucrase-isomaltase insufficiency (SmPC; sugar content)."],
  seek_help=["Symptoms last more than 14 days, or with weight loss, repeated vomiting, trouble swallowing, vomiting blood or black stools: get checked (SmPC Rennie 14 days; omeprazole SmPC alarm list)."],
  field_notes=["Single source for the dose (Rennie SmPC; NICE names antacids without a dose) -> Provisional. adult_dose_mg 1360 is writer arithmetic (2 x 680 mg calcium carbonate); max_daily_mg 8000 is calcium carbonate as printed ('8 g calcium carbonate').",
   "Name is product-family wording chosen by the writer so 'antacid' requests route here; other antacid types (aluminium hydroxide, magnesium hydroxide, alginates) are not drafted (GAP)."])

# ---------------- 4-6. Omeprazole
OW = ["Alarm symptoms - unintentional weight loss, repeated vomiting, trouble swallowing, vomiting blood, black (tarry) stools: omeprazole can hide stomach cancer; get checked (SmPC).",
      "Clopidogrel: avoid together (active clopidogrel about 46% lower in a study) (SmPC). Not with nelfinavir (contraindicated); atazanavir not recommended; high-dose methotrexate levels may rise (SmPC).",
      "Long use: low magnesium (3 months or more), fracture risk (high dose or over 1 year), slightly more gut infections including C. difficile, low vitamin B12 (SmPC).",
      "Pregnancy: 'can be used during pregnancy'; breastfeeding: in milk but not likely to affect the child (SmPC).",
      "Liver disease: 10 to 20 mg a day may be enough (SmPC). Kidney disease and older adults: no change (SmPC).",
      "Take once-daily doses in the morning; with or without food (NHS). Swallow capsules whole (writer note, not read)."]
E("omeprazole_heartburn_reflux_adult", "Omeprazole", "oral", "heartburn or acid reflux (GORD) or indigestion (dyspepsia): adult",
  ["spcome", "niceA", "nhsome", "nicerec"],
  fixed_dose="Adult: 20 mg once a day (SmPC symptomatic GORD/heartburn; NICE full/standard dose). 10 mg once a day may be enough (SmPC; NICE low/on-demand dose). Bought without prescription: adults over 18, not longer than 2 weeks without a prescription (NHS). Proven reflux oesophagitis (SmPC): 20 mg once a day for 4 weeks, a further 4 weeks if needed; severe 40 mg once a day for up to 8 weeks.",
  frequency="once a day", adult_dose_mg=20, min_age_years=18,
  duration="Self-treatment: up to 2 weeks without a prescription (NHS). SmPC: investigate if symptoms persist after 4 weeks; oesophagitis 4 to 8 weeks.",
  strengths=["10 mg, 20 mg, 40 mg gastro-resistant capsules (writer note; 20 mg capsule read on the SmPC)"],
  contraindications=["Allergy to omeprazole or similar medicines (substituted benzimidazoles) (SmPC).", "Taking nelfinavir (SmPC)."],
  warnings=OW + ["NICE: step down to self-treatment with antacid and/or alginate when symptoms allow (calcium_carbonate_antacid_12plus)."],
  seek_help=["Symptoms not better after 2 weeks of self-treatment (NHS), or after 4 weeks of treatment (SmPC), or any alarm symptom: get checked.", "NICE: consider specialist referral at any age for symptoms that do not respond or are unexplained."],
  disagreements=["Duration: NHS self-treatment limit 2 weeks without a prescription; SmPC (prescribed) investigate after 4 weeks; oesophagitis 4 to 8 weeks. Different settings; all kept.",
   "Severe oesophagitis (endoscopy-proven, different use): NICE 2014 full dose 40 mg once a day, low 20 mg, high/double 40 mg twice a day; SmPC severe reflux oesophagitis 40 mg once a day up to 8 weeks. Both kept as an alternative; NICE 40 mg twice a day is above the SmPC figure.",
   "Double dose for GORD: NICE 2004 table calls it 'Off-label dose for GORD' (no number printed for omeprazole)."],
  alternative_doses=[
   ALT("Severe oesophagitis (NICE 2014)", "endoscopy-proven severe oesophagitis, adult (different use)", U["niceA"],
     "Table 2 omeprazole: full/standard '40 mg once a day'; low '20 mg once a day'; high/double '40 mg twice a day'",
     fixed_dose="Severe oesophagitis: 40 mg once a day (NICE full dose); 20 mg once a day low dose; 40 mg twice a day high/double dose (NICE 2014). SmPC severe oesophagitis: 40 mg once a day for up to 8 weeks.",
     frequency="once a day (high dose twice a day)", max_daily_mg=80, min_age_years=18),
   ALT("Child over 1 year, 10 to under 20 kg (SmPC)", "child reflux oesophagitis or heartburn (SmPC paediatric)", U["spcome"],
     "Children over 1 year and >=10 kg: 10-20 kg 10 mg once daily (up to 20 mg); 4-8 weeks oesophagitis, 2-4 weeks heartburn [paraphrase]",
     fixed_dose="Child over 1 year, 10 to under 20 kg: 10 mg once a day, up to 20 mg if needed; heartburn 2-4 weeks, oesophagitis 4-8 weeks (SmPC).",
     frequency="once a day", max_daily_mg=20, min_age_years=1, max_age_years=17.99, min_weight_kg=10, max_weight_kg=20, covers_outside_main=True),
   ALT("Child 2 years and over, 20 kg and over (SmPC)", "child reflux oesophagitis or heartburn (SmPC paediatric)", U["spcome"],
     "over 20 kg (age >=2) 20 mg once daily (up to 40 mg) [paraphrase]",
     fixed_dose="Child 2 years and over, over 20 kg: 20 mg once a day, up to 40 mg if needed; heartburn 2-4 weeks, oesophagitis 4-8 weeks (SmPC).",
     frequency="once a day", max_daily_mg=40, min_age_years=2, max_age_years=17.99, min_weight_kg=20, covers_outside_main=True)],
  field_notes=["20 mg once a day agrees between the SmPC and NICE (full dose); 10 mg low dose agrees too -> Verified for the main dose (writer). SmPC read was a fetch-tool paraphrase; vetters re-open.",
   "max_daily_mg left null for this use: neither source prints a maximum for heartburn; 40 mg (severe oesophagitis, SmPC) and 80 mg (NICE high dose) are different uses kept in the alternative.",
   "Child alternatives: SmPC prints '10-20 kg' and 'over 20 kg'; the writer gives exactly 20.0 kg to the over-20 kg band (calculator max_weight is exclusive). Vetters check the boundary."],
  status="Verified")
E("omeprazole_peptic_ulcer_adult", "Omeprazole", "oral", "stomach or duodenal ulcer (peptic ulcer), including ulcer from NSAID painkillers: adult",
  ["spcome", "niceA", "nicerec"],
  fixed_dose="Adult: 20 mg once a day. Duodenal ulcer: 2 weeks, a further 2 weeks if needed; poor response 40 mg once a day for up to 4 weeks. Gastric (stomach) ulcer: 4 weeks, a further 4 weeks if needed; poor response 40 mg once a day for up to 8 weeks. NSAID ulcer: 20 mg once a day for 4 weeks, a further 4 if needed (SmPC). NICE: full-dose PPI (omeprazole 20 mg once a day) for 8 weeks for NSAID ulcer; 4 to 8 weeks when H. pylori negative and not on NSAIDs.",
  frequency="once a day", adult_dose_mg=20, max_daily_mg=40, min_age_years=18,
  duration="Duodenal 2-4 weeks, gastric 4-8 weeks, NSAID ulcer 4-8 weeks (SmPC); NICE NSAID ulcer 8 weeks, other ulcer 4 to 8 weeks.",
  strengths=["20 mg gastro-resistant capsule (SmPC)"],
  contraindications=["Allergy to omeprazole or similar medicines (SmPC).", "Taking nelfinavir (SmPC)."],
  warnings=["Stop NSAID painkillers (ibuprofen, aspirin, naproxen etc.) where possible (NICE 1.7.2).",
   "NICE: people with an ulcer are tested for H. pylori and, if positive, given eradication treatment (omeprazole_h_pylori_adult with amoxicillin_h_pylori_adult and clarithromycin_h_pylori_adult or metronidazole_h_pylori_adult). Without a test, this is a clinician decision (writer adaptation).",
   "Relapse prevention after healing (SmPC): 20 mg once a day (duodenal: some need only 10 mg; up to 40 mg)."] + OW,
  seek_help=["Vomiting blood or 'coffee grounds', black tarry stools, sudden severe stomach pain or a rigid belly: emergency - bleeding or perforated ulcer (writer adaptation; SmPC lists haematemesis and melaena as alarm symptoms).", "No better after the course: get checked (NICE 1.11.1; SmPC alarm symptoms)."],
  disagreements=["NSAID ulcer duration: SmPC 4 weeks plus a further 4 if needed; NICE 8 weeks. Same use; both kept (NICE is the longer fixed course).",
   "Other ulcer duration: SmPC duodenal 2 (+2) weeks, gastric 4 (+4) weeks; NICE 4 to 8 weeks for H. pylori-negative ulcer. Both kept."],
  field_notes=["20 mg once a day agrees between SmPC and NICE (full dose, table 1) -> Verified for the dose (writer). Poor-response 40 mg and the duodenal/gastric split are SmPC only (paraphrase read); vetters re-open.",
   "max_daily_mg 40 = SmPC poor-responder dose."],
  status="Verified")
HPQ = {"keywords": [],
       "question": "NICE offers this 7-day course to people who TEST POSITIVE for H. pylori (breath, stool or biopsy test). Has a test been positive? If no test is possible, starting it is a clinician decision (writer note). If positive, call again with indication set to this entry id."}
HPW = ["Whole course (NICE 1.9.4): omeprazole + amoxicillin + clarithromycin OR metronidazole, all twice a day for 7 days; choose the cheapest regimen. Penicillin allergy (NICE 1.9.5): omeprazole + clarithromycin + metronidazole. Second line (NICE 1.9.8): use whichever of clarithromycin or metronidazole was not used first.",
       "SmPC regimens (one week): (a) omeprazole 20 mg + clarithromycin 500 mg + amoxicillin 1,000 mg, each twice a day; (b) omeprazole 20 mg + clarithromycin 250 mg (or 500 mg) + metronidazole 400 mg (or 500 mg, or tinidazole 500 mg), each twice a day; (c) omeprazole 40 mg once a day + amoxicillin 500 mg + metronidazole 400 mg (or 500 mg or tinidazole 500 mg) three times a day.",
       "Retest with a breath test after treatment (NICE 1.9.2); ulcer retest 6 to 8 weeks after starting (NICE 1.7.4). Failure after second line: gastroenterologist (NICE 1.9.12).",
       "Bismuth-containing regimens (NICE 1.9.6, 1.9.11): no doses read (GAP)."]
E("omeprazole_h_pylori_adult", "Omeprazole", "oral", "H. pylori eradication (stomach-ulcer germ), with two antibiotics: adult",
  ["spcome", "niceA", "nicerec"],
  fixed_dose="Adult: omeprazole 20 mg twice a day for 7 days, with the two antibiotics (SmPC regimens a and b; NICE PPI dose 20 to 40 mg, twice-daily 7-day course). SmPC regimen c: omeprazole 40 mg once a day with amoxicillin 500 mg + metronidazole 400 mg three times a day.",
  frequency="twice a day", adult_dose_mg=20, max_daily_mg=40, min_age_years=18, duration="7 days (NICE; SmPC 'one week')",
  strengths=["20 mg gastro-resistant capsule (SmPC)"],
  contraindications=["Allergy to omeprazole or similar medicines (SmPC).", "Taking nelfinavir (SmPC)."],
  warnings=HPW + OW, confirm_condition=HPQ,
  seek_help=["Symptoms persist after the course: retest (NICE); alarm symptoms: get checked (SmPC)."],
  disagreements=["PPI dose: NICE table 3 omeprazole '20 to 40 mg' (twice a day); SmPC 20 mg twice a day (regimens a, b) or 40 mg once a day (regimen c). Same use; 20 mg twice a day is in both; NICE upper 40 mg twice a day kept (alternative)."],
  alternative_doses=[ALT("NICE upper PPI dose", "H. pylori eradication, adult (same use)", U["niceA"], "Table 3 omeprazole '20 to 40 mg'; 1.9.4 'a 7-day, twice-daily course'",
     fixed_dose="Omeprazole up to 40 mg twice a day for 7 days (NICE PPI dose range 20 to 40 mg, twice-daily course; 80 mg a day is writer arithmetic).", frequency="twice a day", max_daily_mg=80, min_age_years=18, duration="7 days")],
  field_notes=["Omeprazole 20 mg twice a day for 7 days agrees between SmPC and NICE -> Verified for the PPI part (writer). Antibiotic doses are SmPC only (separate entries, Provisional).",
   "Children over 4 (SmPC, specialist): see amoxicillin_h_pylori_adult and clarithromycin_h_pylori_adult alternatives; omeprazole 10 mg (15-30 kg) or 20 mg (31 kg and over) twice a day - not drafted as an alternative here (GAP for a child omeprazole H. pylori band)."],
  status="Verified")

# ---------------- 7-9. H. pylori antibiotics (SmPC only)
E("amoxicillin_h_pylori_adult", "Amoxicillin", "oral", "H. pylori eradication (stomach-ulcer germ), with omeprazole and a second antibiotic: adult",
  ["spcome", "nicerec"],
  fixed_dose="Adult: amoxicillin 1,000 mg twice a day for 7 days with omeprazole 20 mg + clarithromycin 500 mg twice a day (SmPC regimen a). Or amoxicillin 500 mg three times a day with omeprazole 40 mg once a day + metronidazole 400 mg three times a day (SmPC regimen c).",
  frequency="twice a day", adult_dose_mg=1000, max_daily_mg=2000, min_age_years=18, duration="7 days (NICE; SmPC 'one week')",
  contraindications=["Penicillin allergy: NICE 1.9.5 uses omeprazole + clarithromycin + metronidazole instead (no amoxicillin)."],
  warnings=HPW, confirm_condition=HPQ, seek_help=["Rash, swelling or breathing trouble: stop - allergy (writer adaptation)."],
  disagreements=["SmPC regimen a: 1,000 mg twice a day; regimen c: 500 mg three times a day (with a different PPI dose and metronidazole). Different combinations; both kept; regimen c as an alternative."],
  alternative_doses=[
   ALT("SmPC regimen c", "H. pylori, adult, with omeprazole 40 mg once a day and metronidazole", U["spcome"], "omeprazole 40 mg once daily + amoxicillin 500 mg + metronidazole 400 mg ... three times daily [paraphrase]",
     fixed_dose="Amoxicillin 500 mg three times a day for 7 days (with omeprazole 40 mg once a day and metronidazole 400 mg three times a day).", frequency="three times a day", max_daily_mg=1500, min_age_years=18, duration="7 days"),
   ALT("Child over 4, 15 to 30 kg (SmPC, specialist)", "H. pylori duodenal ulcer, child over 4 years, specialist-supervised", U["spcome"], "15-30 kg: omeprazole 10 mg, amoxicillin 25 mg/kg, clarithromycin 7.5 mg/kg, twice daily, one week [paraphrase]",
     dose_mg_per_kg=[25, 25], frequency="twice a day", duration="7 days", min_age_years=4, max_age_years=17.99, min_weight_kg=15, max_weight_kg=31, covers_outside_main=True),
   ALT("Child over 4, 31 to 40 kg (SmPC, specialist)", "H. pylori duodenal ulcer, child over 4 years", U["spcome"], "31-40 kg: omeprazole 20 mg, amoxicillin 750 mg, clarithromycin 7.5 mg/kg [paraphrase]",
     fixed_dose="Amoxicillin 750 mg twice a day for 7 days (with omeprazole 20 mg and clarithromycin 7.5 mg/kg twice a day).", frequency="twice a day", max_daily_mg=1500, duration="7 days", min_age_years=4, max_age_years=17.99, min_weight_kg=31, max_weight_kg=41, covers_outside_main=True),
   ALT("Child over 4, over 40 kg (SmPC, specialist)", "H. pylori duodenal ulcer, child over 4 years", U["spcome"], "Over 40 kg: omeprazole 20 mg, amoxicillin 1 g, clarithromycin 500 mg [paraphrase]",
     fixed_dose="Amoxicillin 1 g twice a day for 7 days (with omeprazole 20 mg and clarithromycin 500 mg twice a day).", frequency="twice a day", max_daily_mg=2000, duration="7 days", min_age_years=4, max_age_years=17.99, min_weight_kg=41, covers_outside_main=True)],
  field_notes=["Single source for the antibiotic dose (omeprazole SmPC, paraphrase read; NICE names amoxicillin without a dose) -> Provisional.",
   "Child weight bands: SmPC prints 15-30, 31-40, over 40 kg; the writer closes the gaps (30-31, 40-41 kg) by giving 30.x kg to the lower band and 40.x kg to the middle band (max_weight exclusive). Vetters check. 'Over 4 years' entered as min_age 4 (writer)."])
E("clarithromycin_h_pylori_adult", "Clarithromycin", "oral", "H. pylori eradication (stomach-ulcer germ), with omeprazole and a second antibiotic: adult",
  ["spcome", "nicerec"],
  fixed_dose="Adult: clarithromycin 500 mg twice a day for 7 days with omeprazole 20 mg + amoxicillin 1,000 mg twice a day (SmPC regimen a). With metronidazole instead of amoxicillin: clarithromycin 250 mg (or 500 mg) twice a day with omeprazole 20 mg + metronidazole 400 mg twice a day (SmPC regimen b).",
  frequency="twice a day", adult_dose_mg=500, max_daily_mg=1000, min_age_years=18, duration="7 days (NICE; SmPC 'one week')",
  warnings=HPW + ["NICE 1.9.6: penicillin allergy AND clarithromycin used before: bismuth + metronidazole + tetracycline regimen (no doses read)."], confirm_condition=HPQ,
  disagreements=["SmPC regimen b allows 250 mg or 500 mg twice a day with metronidazole; regimen a uses 500 mg. Both kept (alternative)."],
  alternative_doses=[
   ALT("SmPC regimen b, lower dose", "H. pylori, adult, with omeprazole 20 mg and metronidazole", U["spcome"], "omeprazole 20 mg + clarithromycin 250 mg (or 500 mg) + metronidazole 400 mg ... each twice daily [paraphrase]",
     fixed_dose="Clarithromycin 250 mg (or 500 mg) twice a day for 7 days with omeprazole 20 mg and metronidazole 400 mg twice a day.", frequency="twice a day", max_daily_mg=1000, min_age_years=18, duration="7 days"),
   ALT("Child over 4, 15 to 40 kg (SmPC, specialist)", "H. pylori duodenal ulcer, child over 4 years, specialist-supervised", U["spcome"], "15-30 kg and 31-40 kg: clarithromycin 7.5 mg/kg twice daily, one week [paraphrase]",
     dose_mg_per_kg=[7.5, 7.5], frequency="twice a day", duration="7 days", min_age_years=4, max_age_years=17.99, min_weight_kg=15, max_weight_kg=41, covers_outside_main=True),
   ALT("Child over 4, over 40 kg (SmPC, specialist)", "H. pylori duodenal ulcer, child over 4 years", U["spcome"], "Over 40 kg: omeprazole 20 mg, amoxicillin 1 g, clarithromycin 500 mg [paraphrase]",
     fixed_dose="Clarithromycin 500 mg twice a day for 7 days (with omeprazole 20 mg and amoxicillin 1 g).", frequency="twice a day", max_daily_mg=1000, duration="7 days", min_age_years=4, max_age_years=17.99, min_weight_kg=41, covers_outside_main=True)],
  field_notes=["Single source for the dose (omeprazole SmPC, paraphrase read) -> Provisional. Clarithromycin's own SmPC (interactions, pregnancy) not opened - GAP; no pregnancy flag set for lack of a read source."])
E("metronidazole_h_pylori_adult", "Metronidazole", "oral", "H. pylori eradication (stomach-ulcer germ), with omeprazole and a second antibiotic: adult",
  ["spcome", "nicerec"],
  fixed_dose="Adult: metronidazole 400 mg (or 500 mg) twice a day for 7 days with omeprazole 20 mg + clarithromycin 250 mg (or 500 mg) twice a day (SmPC regimen b). Or 400 mg (or 500 mg) three times a day with omeprazole 40 mg once a day + amoxicillin 500 mg three times a day (SmPC regimen c). Tinidazole 500 mg can replace metronidazole (SmPC).",
  frequency="twice a day", adult_dose_mg=400, max_daily_mg=1000, min_age_years=18, duration="7 days (NICE; SmPC 'one week')",
  warnings=HPW + ["Penicillin allergy (NICE 1.9.5): omeprazole + clarithromycin + metronidazole."], confirm_condition=HPQ,
  disagreements=["SmPC prints 400 mg or 500 mg, twice a day (regimen b) or three times a day (regimen c). All kept; regimen c as an alternative."],
  alternative_doses=[ALT("SmPC regimen c", "H. pylori, adult, with omeprazole 40 mg once a day and amoxicillin", U["spcome"], "omeprazole 40 mg once daily + amoxicillin 500 mg + metronidazole 400 mg (or 500 mg, or tinidazole 500 mg) ... three times daily [paraphrase]",
     fixed_dose="Metronidazole 400 mg (or 500 mg) three times a day for 7 days with omeprazole 40 mg once a day and amoxicillin 500 mg three times a day.", frequency="three times a day", max_daily_mg=1500, min_age_years=18, duration="7 days")],
  field_notes=["Single source for the dose (omeprazole SmPC, paraphrase read) -> Provisional. max_daily_mg 1000 = 500 mg twice a day (regimen b upper, writer arithmetic). Metronidazole's own cautions (alcohol, pregnancy) were not read this round - see live metronidazole entries; GAP here."])

# ---------------- 10-12. Newborn / infant chlamydia and neonatal conjunctivitis
NCW = ["Pyloric stenosis: CDC reports an association with oral erythromycin and azithromycin 'among infants aged <6 weeks'; 'Infants ... should be followed for IHPS signs and symptoms' (CDC). MSF: higher risk with erythromycin than azithromycin. Forceful vomiting after feeds: get help (writer adaptation).",
       "'Topical antibiotic therapy alone is inadequate for treating ophthalmia neonatorum caused by chlamydia' (CDC): eye ointment alone is not enough.",
       "Clean both eyes 4 times a day with sterile 0.9% saline or Ringer lactate (MSF).",
       "Treat the mother and her partner for chlamydia (CDC; MSF) - see azithromycin_chlamydia_adult, doxycycline_chlamydia_adult.",
       "'a second course of therapy might be required'; follow up the baby to check the treatment worked (CDC)."]
E("erythromycin_chlamydia_newborn_infant", "Erythromycin", "oral", "chlamydia eye infection in a newborn (ophthalmia neonatorum) or chlamydia pneumonia in an infant: newborn and infant under 1 year",
  ["cdcchl", "msfnc"], dose_mg_per_kg=[12.5, 12.5], frequency="4 times a day", min_age_years=0, max_age_years=0.99, newborn_ok=True,
  duration="14 days (CDC; MSF)", strengths=["erythromycin ethylsuccinate oral suspension (strength: check the label - not read)"],
  warnings=NCW + ["MSF neonatal conjunctivitis, 8 to 28 days: erythromycin is the option 'If azithromycin unavailable', given with ceftriaxone 50 mg/kg IM once (ceftriaxone_neonatal_conjunctivitis).", "No mg maximum is printed for this use (GAP)."],
  seek_help=["Baby with breathing trouble, poor feeding, or fever: get help - pneumonia in a young infant can be severe (writer adaptation).", "Eye pus in the first days of life may be gonorrhoea: ceftriaxone is needed (MSF; ceftriaxone_neonatal_conjunctivitis)."],
  field_notes=["CDC '50 mg/kg body weight/day ... divided into 4 doses' = 12.5 mg/kg per dose (writer arithmetic); MSF prints '12.5 mg/kg 4 times daily for 14 days' (8-28 days, eye). Eye-infection dose: two Tier 1 sources agree. Pneumonia: CDC only. Status Provisional by the weakest use; vetters may split or lift.",
   "max_age 0.99 (under 1 year) is a writer age band: CDC says 'neonates' (eye) and 'infants' (pneumonia) without an upper age; live erythromycin_chlamydia_child_under45kg (same mg/kg, genital infection) covers 1 month+ for a different use."])
E("azithromycin_chlamydia_newborn_infant", "Azithromycin", "oral", "chlamydia eye infection in a newborn (with ceftriaxone from 8 to 28 days) or chlamydia pneumonia in an infant: newborn and infant under 1 year",
  ["cdcchl", "msfnc"], dose_mg_per_kg=[20, 20], frequency="once daily", min_age_years=0, max_age_years=0.99, newborn_ok=True,
  duration="3 days (CDC; MSF)", strengths=["200 mg/5 mL suspension (writer note from live azithromycin entries)"],
  warnings=NCW + ["MSF neonatal conjunctivitis: 0 to 7 days = ceftriaxone alone; azithromycin only 'If symptoms persist 48 hours after parenteral treatment alone'. 8 to 28 days = ceftriaxone + azithromycin first line.",
   "CDC: azithromycin is the ALTERNATIVE for infant pneumonia (erythromycin first); for the eye CDC prints only erythromycin.", "No mg maximum is printed for this use (GAP)."],
  seek_help=["Baby with breathing trouble, poor feeding, or fever: get help (writer adaptation)."],
  disagreements=["Eye infection: MSF gives azithromycin first line (8 to 28 days, with ceftriaxone) and erythromycin if unavailable; CDC gives erythromycin only. Pneumonia: CDC erythromycin first, azithromycin alternative. Same dose (20 mg/kg once daily for 3 days) wherever azithromycin is printed; ranking differs. Both kept."],
  field_notes=["Dose 20 mg/kg once daily for 3 days printed by CDC (pneumonia) and MSF (eye, 8-28 days) - different uses, one source each -> Provisional.", "max_age 0.99 writer band (as erythromycin_chlamydia_newborn_infant)."])
E("ceftriaxone_neonatal_conjunctivitis", "Ceftriaxone", "IM", "newborn eye infection (neonatal conjunctivitis; gonorrhoea and/or chlamydia): newborn 0 to 28 days",
  ["msfnc"], dose_mg_per_kg=[50, 50], frequency="once", max_single_dose_mg=125, min_age_years=0, max_age_years=0.08, newborn_ok=True,
  duration="Single dose (MSF)", strengths=["250 mg, 1 g powder for injection (writer note from live ceftriaxone entries)"],
  contraindications=["If ceftriaxone is contra-indicated: cefotaxime 100 mg/kg IM single dose (MSF) - no cefotaxime entry in the table.", "Newborns with jaundice, and calcium-containing fluids: see the live ceftriaxone_severe_newborn cautions (MSF, read in earlier rounds)."],
  warnings=["8 to 28 days: give with azithromycin 20 mg/kg once daily for 3 days (azithromycin_chlamydia_newborn_infant); erythromycin if azithromycin unavailable (MSF).",
   "0 to 7 days: ceftriaxone alone; if symptoms persist 48 hours later add azithromycin (or erythromycin) (MSF).",
   "If injection is not available at once: 1% tetracycline eye ointment hourly until it is (MSF). Clean both eyes 4 times a day with sterile saline or Ringer lactate (MSF).",
   "Treat the mother and her partner (MSF). Prevention for every newborn: tetracycline_eye_newborn."],
  seek_help=["Swollen eyelids with heavy pus in a newborn: urgent - gonococcal infection can blind within days (writer adaptation)."],
  field_notes=["Single source (MSF CG) -> Provisional. Maximum 125 mg is printed in the 0-7 day row; the 8-28 day fragment read shows '50 mg/kg single dose' without the max - the writer applies 125 mg to both (the first fetch summary gave 'maximum 125 mg' for the whole plan). Vetters confirm.",
   "max_age 0.08 years (about 29 days) is the writer's rounding of '28 days'."])

# ---------------- 13-15. Trachoma
TW = ["Clean eyes and face several times a day (MSF); SAFE: surgery, antibiotics, facial cleanliness, environmental improvement - water and sanitation (WHO).",
      "Trichiasis (in-turned eyelashes, stage 4): taping lashes to the lid is a palliative measure, replace about weekly, continue 3 months; plucking lashes is not recommended (MSF). Surgery is the treatment (WHO).",
      "Pregnancy and age limits: not on the opened pages (GAP)."]
E("azithromycin_trachoma", "Azithromycin", "oral", "trachoma (active; stages 1-2): child and adult",
  ["whotr", "msftr"], dose_mg_per_kg=[20, 20], frequency="once", max_single_dose_mg=1000, adult_dose_mg=1000, adult_dose="1 g single dose (MSF; WHO maximum 1 g)",
  duration="Single dose (WHO; MSF)", strengths=["200 mg/5 mL suspension; 250 mg, 500 mg tablets (writer note from live azithromycin entries)"],
  warnings=TW + ["Under 1 month: no source opened covers newborns for trachoma (refused by the newborn rule)."],
  seek_help=["Eye pain, worsening redness, or in-turned lashes scratching the eye: get help - risk of blindness (writer adaptation)."],
  field_notes=["20 mg/kg single dose agrees (WHO, MSF); maximum 1 g (WHO) agrees with MSF adult 1 g -> Verified."], status="Verified")
E("tetracycline_eye_trachoma", "Tetracycline eye ointment", "eye (ointment)", "trachoma (active; stages 1-2): eye ointment",
  ["whotr", "msftr"], fixed_dose="1% tetracycline eye ointment into both eyes twice a day for 6 weeks (WHO; MSF).", frequency="twice a day",
  duration="6 weeks (WHO; MSF)", strengths=["1% eye ointment"],
  warnings=TW + ["MSF ranks it after azithromycin ('Failing the above'); WHO lists both."],
  field_notes=["Strength, frequency and duration agree (WHO, MSF) -> Verified. No age band printed: calculator newborn rule refuses under 1 month (writer choice, min_age null)."], status="Verified")
E("erythromycin_trachoma", "Erythromycin", "oral", "trachoma (active; stages 1-2): last resort when azithromycin and tetracycline ointment are not available",
  ["msftr"], dose_mg_per_kg=[20, 20], frequency="twice a day", max_single_dose_mg=1000, duration="14 days (MSF)",
  warnings=TW + ["MSF: 'as a last resort' only."],
  field_notes=["Single source (MSF CG) -> Provisional. max 1 g is per dose as printed ('20 mg/kg (max. 1 g) 2 times daily')."])

# ---------------- 16-18. Epididymitis (CDC 2021 only)
EPQ = {"keywords": [],
       "question": "Sudden severe testicle pain, especially in a teenager or young man without signs of infection, may be testicular TORSION - a surgical emergency needing help within hours (CDC). Is this epididymitis (pain and swelling that came on more gradually, often with burning urine, discharge or fever) rather than torsion? If yes, call again with indication set to this entry id."}
EPW = ["Which regimen (CDC 2021): likely chlamydia or gonorrhoea = ceftriaxone + doxycycline; men who have insertive anal sex = ceftriaxone + levofloxacin; enteric germs only (for example older men after urinary instrumentation or prostate procedures) = levofloxacin alone.",
       "Supportive: bed rest, scrotal elevation and NSAIDs until fever and local inflammation settle (CDC). Full recovery of discomfort can take a few weeks after the course (CDC).",
       "Treat sex partners and avoid sex until treatment is complete (writer adaptation from live chlamydia/gonorrhoea entries; not read on the epididymitis page).",
       "Alternative regimens 'have not been studied' (CDC). Under 18: no age band read (GAP).",
       "'Age, history of diabetes, fever, and elevated C-reactive protein can indicate more severe disease requiring hospitalization' (CDC)."]
EPS = ["No better within 72 hours: get re-checked (CDC) - consider abscess, testicular tumour, infarction, TB or fungal infection.",
       "Sudden severe pain or a high-riding testicle: possible torsion - surgical emergency (CDC 'high index of suspicion')."]
E("ceftriaxone_epididymitis_adult", "Ceftriaxone", "IM", "epididymitis (painful swollen testicle from infection): adult, with doxycycline or levofloxacin",
  ["cdcepi"], fixed_dose="Adult under 150 kg: ceftriaxone 500 mg IM, single dose, together with doxycycline (or levofloxacin) (CDC 2021).",
  frequency="once", adult_dose_mg=500, min_age_years=18, max_weight_kg=150, duration="Single dose (CDC)",
  strengths=["250 mg, 1 g powder for injection (writer note from live ceftriaxone entries)"],
  contraindications=["Severe allergy to cephalosporins. CDC: 'The risk for penicillin cross-reactivity is negligible between all third-generation cephalosporins (e.g., ceftriaxone).'"],
  warnings=EPW, seek_help=EPS, confirm_condition=EPQ,
  alternative_doses=[ALT("150 kg and over (CDC)", "epididymitis, adult weighing 150 kg or more", U["cdcepi"], "*persons weighing >=150 kg should receive 1 g of ceftriaxone",
     fixed_dose="Adult 150 kg and over: ceftriaxone 1 g IM, single dose (CDC).", frequency="once", min_age_years=18, min_weight_kg=150, covers_outside_main=True, duration="Single dose")],
  field_notes=["Single source (CDC 2021) -> Provisional. min_age 18 is a writer choice (CDC says 'men'; adolescent band not read).", "Weight split: main max_weight 150 (exclusive) and alternative from 150 kg, per CDC '>=150 kg'."])
E("doxycycline_epididymitis_adult", "Doxycycline", "oral", "epididymitis likely from chlamydia or gonorrhoea: adult, with ceftriaxone",
  ["cdcepi"], fixed_dose="Adult: doxycycline 100 mg by mouth twice a day for 10 days, with ceftriaxone 500 mg IM once (CDC 2021).",
  frequency="twice a day", adult_dose_mg=100, max_daily_mg=200, min_age_years=18, duration="10 days (CDC)",
  strengths=["100 mg tablet or capsule"], warnings=EPW, seek_help=EPS, confirm_condition=EPQ,
  field_notes=["Single source (CDC 2021) -> Provisional. min_age 18 writer choice. Doxycycline general cautions (sun, upright with water, iron/antacid spacing) live on other doxycycline entries; not re-read this round."])
E("levofloxacin_epididymitis_adult", "Levofloxacin", "oral", "epididymitis from enteric (gut) germs, or in men who have insertive anal sex (with ceftriaxone): adult",
  ["cdcepi"], fixed_dose="Adult: levofloxacin 500 mg by mouth once a day for 10 days - with ceftriaxone 500 mg IM once for men who have insertive anal sex; alone when enteric germs only are likely (CDC 2021).",
  frequency="once daily", adult_dose_mg=500, max_daily_mg=500, min_age_years=18, duration="10 days (CDC)",
  strengths=["250 mg, 500 mg tablets (writer note)"], warnings=EPW + ["Antacids, iron, calcium and zinc reduce quinolone absorption: give apart (Rennie SmPC: other drugs 1 to 2 hours apart; Fersamal SmPC: iron reduces levofloxacin absorption)."],
  seek_help=EPS, confirm_condition=EPQ,
  field_notes=["Single source (CDC 2021) -> Provisional. min_age 18 writer choice. Levofloxacin's own SmPC cautions (tendons, QT, pregnancy) were not read this round - GAP; live levofloxacin_tularemia_adult has CDC wording only."])

assert len(OUT) == 18, len(OUT)
json.dump(OUT, open(os.path.join(HERE, "round9.json"), "w"), indent=1, ensure_ascii=False)

# ---------------- Live patch proposal: iron_anaemia_adult spacing warning from its own sources
PATCH = {
 "title": "Proposed patch to live tools/data/drug_doses.json from round 9 writer (2026-12-23). NOT applied. Apply only after both round 9 vets.",
 "how_to_apply": "Find the live entry by id; append each list item to the named list field; for 'set' replace the field value. Do not remove anything.",
 "reason": "Card H533/H536 first vetter: iron_anaemia_adult lacks the antacid spacing warning that iron_anaemia_6to11 and iron_folic_acid_pregnancy carry. Both sources of iron_anaemia_adult were re-opened today.",
 "patches": [{
  "id": "iron_anaemia_adult",
  "append": {
   "warnings": [
    "Do not give at the same time as doxycycline, ciprofloxacin, dolutegravir, antacids (aluminium hydroxide or magnesium, etc.), levodopa or zinc sulfate: give each at least 2 hours apart (MSF: 'Do not give simultaneously with doxycycline, ciprofloxacin, dolutegravir, antacids (aluminium hydroxide or magnesium, etc.), levodopa or zinc sulfate'; 'Administer each drug at least 2 hours apart.').",
    "Fersamal SmPC 4.5: 'Absorption of oral iron is reduced by calcium salts, Magnesium salts (as magnesium trisilicate), Trientine.' Iron reduces absorption of penicillamine, bisphosphonates, ciprofloxacin, entacapone, levodopa, levofloxacin, levothyroxine ('give at least 2 hours apart'), moxifloxacin, mycophenolate, norfloxacin, ofloxacin and zinc; with tetracycline both may be reduced; some inhibition with cholestyramine, tea, eggs or milk. The SmPC prints a 2-hour gap only for levothyroxine; MSF prints at least 2 hours for its list (incl. antacids). Both kept.",
    "Take during meals to reduce stomach upset and increase the dose gradually; vitamin C increases iron absorption (MSF)."
   ],

   "field_notes": [
    "Writer round 9 2026-12-23: spacing warnings added from the entry's own two sources, re-opened today. MSF ferrous salts page (stored copy dated 2026-10-25), exact fragments: 'Do not give simultaneously with doxycycline, ciprofloxacin, dolutegravir, antacids' / '(aluminium hydroxide or magnesium, etc.), levodopa or zinc sulfate' / 'Administer each drug at least 2 hours apart.' / 'To reduce gastrointestinal disturbances, take during meals and gradually increase dosage.' Fersamal 140mg/5ml SmPC rev. 23/07/2026, 4.5 exact fragments as quoted in the warning. Fersamal does not name antacids as a class; it names calcium salts and magnesium trisilicate. No numbers other than the 2 hours were added."
   ]
  }
 }]
}
json.dump(PATCH, open(os.path.join(HERE, "round9_live_patch.json"), "w"), indent=1, ensure_ascii=False)
print(len(OUT), "entries; patch written")
