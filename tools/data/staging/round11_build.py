"""Round 11 medicine DRAFTER build script (2026-12-24). STAGING ONLY - NOT merged, NOT vetted.

Writes tools/data/staging/round11.json (new entries) and validates them against the live schema
(homestead_tools/test_structure.validate on a temporary copy = live table + round 11 entries),
then runs calculator smoke checks on that temporary copy. It NEVER writes tools/data/drug_doses.json.

  python3 round11_build.py                  # build round11.json, then validate + smoke checks
  python3 round11_build.py --validate-only  # validate the existing round11.json only (writes nothing)

Two independent vetters must check round 11 before any merge (CLAUDE.md, Vetting).
"""
import json, os, sys, copy, tempfile, subprocess

D = "2026-12-24"
EX = " [fetch-tool excerpt; the fetch tool returns a model summary, not raw page text]"
PA = " [fetch-tool PARAPHRASE of the page, not verbatim; vetters re-open]"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
LIVE_PATH = os.path.join(HERE, "..", "drug_doses.json")
OUT_PATH = os.path.join(HERE, "round11.json")


def src(name, url, quote, tier=1, stored=None):
    return {"source": name + ("; fetch tool served a stored copy dated %s" % stored if stored else ""),
            "url": url, "quote": quote, "tier": tier, "date": D}


U = {
 "msfal": "https://medicalguidelines.msf.org/en/viewport/EssDr/english/artemether-lumefantrine-al-oral-16685143.html",
 "cdcmal": "https://www.cdc.gov/malaria/media/pdfs/2026/06/Malaria-Treatment-Tables-8-11-26.pdf",
 "cdcmal_jun": "https://www.cdc.gov/malaria/media/pdfs/2026/06/Malaria-Treatment-Tables_20260624.pdf",
 "whoal": "https://extranet.who.int/prequal/sites/default/files/whopar_files/MA091part4v3.pdf",
 "cdcalt": "https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html",
 "aafpalt": "https://www.aafp.org/afp/2020/0415/p505.html",
 "spcacz": "https://www.medicines.org.uk/emc/product/2785/smpc",
}

S = {
"msfal": src("MSF Essential drugs, Artemether/lumefantrine = AL oral (content updated June 2026; published November 2026)", U["msfal"],
  "Indications: 'Treatment of uncomplicated falciparum and non-falciparum malaria' (also oral follow-on after parenteral treatment of severe malaria). "
  "Presentation: 2.5/30 mg dispersible (12 tablets); 20/120 mg dispersible (6 or 12); 20/120 mg tablet (18 or 24); 80/480 mg tablet (6). "
  "Dosage (weight; daily A/L dose; tablets per dose, twice daily): 2 to <5 kg 10/120 mg, two 2.5/30 mg dispersible tablets; 5 to <15 kg 40/240 mg, one 20/120 mg dispersible tablet; "
  "15 to <25 kg 80/480 mg, two 20/120 mg tablets; 25 to <35 kg 120/720 mg, three 20/120 mg tablets; >=35 kg 160/960 mg, four 20/120 mg tablets or one 80/480 mg tablet. No age column. "
  "'The treatment is administered 2 times daily for 3 days.' D1: 'the first dose is given at 0 hour and the second dose 8 to 12 hours later'; D2 and D3 morning and evening. "
  "'Administer with caution to patients with risk factors for QT prolongation', and hepatic impairment; caution/monitoring with QT-prolonging drugs (amiodarone, fluoroquinolones, macrolides, ondansetron), tricyclics, neuroleptics (lumefantrine 'may increase the plasma concentration of these drugs and increase their toxicity'). "
  "Adverse: 'headache, arthralgia, myalgia, asthenia, movement disorders, dizziness', skin reactions, GI disturbance, QT prolongation. 'Pregnancy and breast-feeding: no contra-indication.' "
  "Remarks: take with meals or a fat-containing drink (milk); disperse in about 10 ml water, take at once, rinse and take the rinse; if vomiting within one hour, repeat the full dose. Store below 25 C." + EX, 1, stored="unknown date"),
"cdcmal": src("CDC Malaria Treatment Tables (Appendix A), Table 1 'Uncomplicated malaria: Plasmodium falciparum or species unknown', Last Updated August 11, 2026 (PDF pages 1-2); same AL rows read in the June 26, 2026 version", U["cdcmal"],
  "'A. Artemether-lumefantrine (Coartem)' '(1 tab: 20 mg artemether and 120 mg lumefantrine)' 'Adults: 4 tabs po per dose'. Pediatric: '5–<15 kg: 1 tab po per dose' '15–<25 kg: 2 tabs po per dose' '25–<35 kg: 3 tabs po per dose' '≥35 kg: 4 tabs po per dose'. "
  "'Five-day course' 'Day 1: Initial dose and second dose 8 h later' 'Days 2–5: BID dosing'. Footnotes: 1 'If an antimalarial was taken for chemoprophylaxis, a different drug should be used for treatment.' 2 'Not to exceed adult dose.' "
  "3 'To maximize absorption, artemether-lumefantrine and atovaquone-proguanil should be taken with a fatty food or drink.' 4 'Artemether-lumefantrine can be used in pregnancy. Not recommended for infants <5 kg or women breastfeeding infants <5 kg.' 'May be considered if other treatment options are not available or not tolerated, and benefits outweigh risks.' "
  "5 'Artemether-lumefantrine should be extended to a 5-day course due to multiple factors including its safety profile,' 'immune status, and body size of U.S. travelers, and increasing spread of partial artemisinin resistance' 'and decreasing susceptibility of lumefantrine.' "
  "June 2026 version, Table 4 (pregnant women, P. falciparum): 'All trimesters (refer to Table 1 for dosing):' 'Artemether-lumefantrine (Coartem®)3(preferred)'; footnote 3 'Artemether-lumefantrine can be used in all trimesters in pregnancy per WHO evidence review and policy.'" + EX, 1, stored="2026-12-22"),
"whoal": src("WHO Prequalification public assessment report (WHOPAR) MA091 Part 4, product information: Artemether/lumefantrine 20 mg/120 mg tablets (Macleods Pharmaceuticals Ltd; text revised March 2023, WHOPAR May 2023, section 6 updated August 2026), via extranet.who.int", U["whoal"],
  "4.2: 5 to <15 kg 1 tablet twice daily; 15 to <25 kg 2 tablets; 25 to <35 kg 3 tablets; 35 kg or more 4 tablets; twice daily for 3 days, six doses. 'The first and second doses should be given 8 hours apart.' Later doses '12 hours apart, in the morning and evening.' No minimum age printed; lowest weight 5 kg. "
  "Take with food or a milky drink. 'Patients who vomit within 1 hour of taking the medicine should repeat the dose.' Missed dose: take when remembered, continue. "
  "4.3: hypersensitivity; severe malaria (WHO definition); personal or family history of congenital QTc prolongation or sudden death, other QTc-prolonging conditions (arrhythmia, clinically relevant bradycardia, severe cardiac disease); QTc-prolonging drugs (class IA and III antiarrhythmics, neuroleptics, certain antidepressants, some macrolides, fluoroquinolones, azole antifungals, terfenadine, astemizole); electrolyte disturbance (hypokalaemia, hypomagnesaemia); CYP2D6 substrates (flecainide, metoprolol, imipramine, amitriptyline, clomipramine); strong CYP3A4 inducers rifampicin, carbamazepine, phenytoin, St John's wort. "
  "4.4: deteriorating patient - alternative treatment without delay, ECG and electrolytes; not indicated for P. vivax, malariae, ovale, knowlesi (mixed infection with vivax needs follow-up treatment for hypnozoites); severe renal/hepatic impairment not studied (ECG, potassium); patients who cannot eat may have higher recrudescence risk. "
  "4.5: hormonal contraceptives may be less effective - extra non-hormonal method 'for about one month'; mefloquine lowers lumefantrine 30-40%; halofantrine wait at least one month; IV quinine after AL raises QTc risk; ritonavir/cobicistat/darunavir raise, efavirenz/nevirapine lower exposure; grapefruit caution. "
  "4.6: 'is recommended by WHO to treat uncomplicated falciparum malaria during the first trimester of pregnancy'; second and third trimesters can also be used; data 'cannot definitively establish the absence of risk'; breastfeeding women can receive ACTs including this product (small milk levels)." + PA, 2, stored="2026-11-25"),
"cdcalt": src("CDC Yellow Book (Health Information for International Travel), High-Altitude Travel and Altitude Illness, Table 3.5.2 'Recommended medication dosing to prevent and treat altitude illness' (last reviewed April 23, 2025)", U["cdcalt"],
  "Read twice. Table columns Medication, Indication, Route, Dose (pediatric doses inside the Dose cells). Acetazolamide (FDA-approved for this use): AMS/HACE prevention adult 125 mg twice a day, 250 mg twice a day if over 100 kg; pediatric 1.25 mg/kg every 12 hours up to 125 mg (first read; second read: 'weight-based, capped at 125 mg'). "
  "AMS treatment adult 250 mg twice a day; pediatric 2.5 mg/kg every 12 hours up to 250 mg. Dexamethasone (off-label): prevention adult 2 mg every 6 hours or 4 mg every 12 hours, 'not recommended for pediatric prophylaxis'; treatment AMS 4 mg every 6 hours; HACE 8 mg once, then 4 mg every 6 hours; oral, IV or IM; pediatric 0.15 mg/kg per dose every 6 hours up to 4 mg. "
  "Nifedipine (off-label) HAPE prevention and treatment: 30 mg sustained-release every 12 hours or 20 mg sustained-release every 8 hours, by mouth. Sildenafil 50 mg every 8 hours and tadalafil 10 mg twice a day, HAPE prevention (off-label). Text: ibuprofen 600 mg every 8 hours helps prevent AMS, less well than acetazolamide. "
  "'Acetazolamide is a sulfonamide derivative, but cross-sensitivity between antimicrobial sulfonamides and acetazolamide' has not been reported; history of anaphylaxis or multiple drug allergies: caution. Acetazolamide prophylaxis starts the day before ascent and continues the first two days at altitude, longer if ascent continues; can also be taken as needed for AMS symptoms. "
  "Dexamethasone: stopping at altitude before acclimatization can cause mild rebound; generally reserved for treatment, usually with descent, rarely needed beyond 1-2 days. 'Nifedipine both prevents and ameliorates HAPE'; prophylaxis generally reserved for people especially susceptible to HAPE; 'amlodipine is preferred in children under 50 kg'. "
  "AMS improves with descent of at least 300 m (1,000 ft); never ascend to sleep with symptoms; descend if symptoms worsen. HACE in remote areas: start descent, dexamethasone and oxygen if available; if descent not feasible, oxygen or portable hyperbaric device plus dexamethasone can be lifesaving. HAPE: descent urgent and mandatory in most cases; oxygen; minimize exertion; mild HAPE with oxygen may be managed with 2-4 days of oxygen and bed rest; in the field nifedipine can be added to descent, oxygen or a portable hyperbaric device. "
  "Pregnancy: no studies or case reports of fetal harm from brief trips; clinicians may advise pregnant women not to sleep above 3,050 m (10,000 ft); low-risk pregnancy and good maternal health required (no acetazolamide pregnancy or breastfeeding statement on the page)." + PA, 1, stored="unknown date"),
"aafpalt": src("Armstrong C. Acute Altitude Illness: Updated Prevention and Treatment Guidelines from the Wilderness Medical Society. Am Fam Physician 2020;101(8):505-507 (summary of the WMS guidelines published June 2019); no tables, doses in text", U["aafpalt"],
  "Acetazolamide: 'The recommended prophylactic dosage for adults is 125 mg every 12 hours'; 'the dosage for children is 2.5 mg per kg (maximum: 125 mg) every 12 hours'; treatment 'The recommended dosage is 250 mg every 12 hours in adults' and '2.5 mg per kg (maximum: 250 mg) every 12 hours in children'; 'Acetazolamide can be used as an adjunct to dexamethasone for AMS or HACE treatment.' "
  "Dexamethasone: 'The recommended adult prophylactic dosage is 2 mg every six hours or 4 mg every 12 hours'; 'Dexamethasone prophylaxis is not recommended in children.'; 'The recommended dosage of dexamethasone for AMS treatment is 4 mg every six hours in adults' 'or 0.15 mg per kg (maximum: 4 mg) every six hours in children'; HACE 'an initial 8-mg dose given orally, intravenously, or intramuscularly, then 4 mg every six hours until symptoms resolve' (no child HACE dose printed). "
  "Prophylaxis (acetazolamide, dexamethasone) 'should be started the day before ascent and continued for two to four days after arrival at the target altitude'; 'If dexamethasone is used for longer than 10 days, it should be tapered over one week instead of being stopped abruptly.' "
  "Nifedipine: 'The preferred medication is extended-release nifedipine, 30 mg every 12 hours' starting the day before ascent, 'continuing for four to seven days after reaching target elevation or until descent'; 'Pharmacologic prophylaxis should be considered only for people with a history of HAPE, especially recurrent episodes.' Treatment, if neither supplemental oxygen nor a hyperbaric chamber is available: '10 mg of immediate-release nifedipine can be given, followed by 20 mg of extended-release nifedipine every six hours' (read twice). "
  "Ibuprofen: 'Two studies found that 600 mg three times daily is more effective than placebo'. Tadalafil 10 mg every 12 hours (HAPE prevention). 'Salmeterol (Serevent) is not recommended'. Descent 'until symptoms resolve (typically a descent of 1,000 to 3,300 ft [300 to 1,000 m])'; oxygen 'at flow rates sufficient to relieve symptoms'; portable hyperbaric chamber for severe AMS or HACE. "
  "'Although acetazolamide is a sulfonamide, it is extremely unlikely to cause an allergic reaction'; 'Acetazolamide is contraindicated in patients with a history of anaphylaxis or Stevens-Johnson syndrome from a sulfonamide.' Risk: 'People without a history of AMS who do not sleep above 9,200 ft (2,800 m) are at low risk of AMS.' 'All people with a history of HACE or HAPE are at high risk of AMS, regardless of sleeping elevation or rate of ascent.' No pregnancy statement." + EX, 1, stored="2026-12-23"),
"spcacz": src("Acetazolamide Mercury Pharma 250mg Tablets (DIAMOX 250mg Tablets), SmPC (Mercury Pharmaceuticals Ltd; text revised October 2024), via emc medicines.org.uk", U["spcacz"],
  "4.1: glaucoma, abnormal fluid retention, epilepsy (adjunct). Altitude/mountain sickness NOT mentioned on this SmPC. 4.2 children (epilepsy): 'Children: 8-30mg/kg in daily divided doses and not to exceed 750mg/day.'; elderly: particular caution (urinary obstruction, electrolytes, liver). "
  "4.3: hypersensitivity; low sodium or potassium; marked kidney or liver disease; adrenal failure; hyperchloraemic acidosis; sulphonamide hypersensitivity; hepatic cirrhosis (encephalopathy); long-term use in chronic non-congestive angle-closure glaucoma. "
  "4.4: suicidal ideation; blood counts and electrolytes in long-term use; stop for a sharp fall in blood cells or toxic skin reactions; caution in pulmonary obstruction or emphysema; kidney-stone history; non-cardiogenic pulmonary oedema; choroidal effusion. "
  "4.5: aspirin may cause severe acidosis and CNS toxicity; raises phenytoin levels; potentiates folic acid antagonists, hypoglycaemics, oral anticoagulants; may raise ciclosporin; reduces methenamine; increases lithium excretion; renal calculi risk with sodium bicarbonate. "
  "4.6: teratogenic and embryotoxic in animals at high doses; should not be used in pregnancy, especially the first trimester; low levels in breast milk - extreme caution in breast-feeding." + PA, 2, stored="unknown date"),
}

BASE = dict(alternative_names=[], dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None,
            min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None, newborn_ok=False, adult_dose_mg=None, adult_dose=None,
            fixed_dose=None, duration=None, strengths=[], contraindications=[], warnings=[], seek_help=[], sources=[], disagreements=[],
            status="Provisional", alternative_doses=[], field_notes=[])

LIVEDATA = json.load(open(LIVE_PATH, encoding="utf-8"))
LIVE = {e["id"]: e for e in LIVEDATA["entries"]}
NAMES = {}
for _e in LIVE.values():
    NAMES.setdefault(_e["name"], set()).update(_e.get("alternative_names") or [])
NEW_NAMES = {
 "artemether-lumefantrine": ["artemether/lumefantrine", "artemether lumefantrine", "AL", "Coartem"],
 "acetazolamide": ["Diamox"],
}
OUT = []
WN = "Drafter round 11 2026-12-24: alternative_names copied from live entries of the same medicine where they exist; otherwise 'Coartem', 'AL' and 'Diamox' were read on the source pages as product/short names and the spelling variants are drafter knowledge."


def E(id, name, route, ind, srcs, **kw):
    assert id not in LIVE, id
    e = copy.deepcopy(BASE)
    e.update(id=id, name=name, route=route, indication=ind, sources=[S[s] for s in srcs])
    e["alternative_names"] = sorted(NAMES.get(name, set())) or list(NEW_NAMES.get(name, []))
    for k in ("strengths", "contraindications", "warnings", "seek_help", "disagreements", "alternative_doses", "field_notes"):
        e[k] = list(kw.pop(k, []))
    e.update(kw)
    e["field_notes"].append(WN)
    OUT.append(e)
    return e


def ALT(label, when, url, quote, **kw):
    a = dict(label=label, when=when, dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None,
             duration=None, fixed_dose=None, source_url=url, quote=quote, min_age_years=None, max_age_years=None, min_weight_kg=None,
             max_weight_kg=None, covers_outside_main=False)
    a.update(kw)
    return a


# ===================================================== 1. Artemether-lumefantrine (uncomplicated falciparum malaria) - card H695
AL_CI = [
 "Severe malaria (WHO definition): contraindicated - this is for UNCOMPLICATED malaria only (WHO-prequalified label MA091 4.3). (MSF lists AL also as oral follow-on after injectable treatment of severe malaria - different use, not in this entry.)",
 "Allergy to artemether, lumefantrine or the tablet ingredients (MA091 4.3).",
 "Personal or family history of congenital long QT or sudden death; other QT-prolonging conditions (heart rhythm problems, clinically relevant slow heart rate, severe heart disease); low potassium or magnesium (MA091 4.3). MSF: 'Administer with caution to patients with risk factors for QT prolongation'.",
 "Taking rifampicin (TB), carbamazepine, phenytoin or St John's wort (strong CYP3A4 inducers) (MA091 4.3).",
 "Taking QT-prolonging drugs (class IA/III antiarrhythmics, neuroleptics, certain antidepressants, some macrolides, fluoroquinolones, azole antifungals) or CYP2D6 substrates (flecainide, metoprolol, imipramine, amitriptyline, clomipramine) (MA091 4.3). MSF lists the same drug classes as caution and monitoring rather than contraindication - both kept.",
]
AL_W = [
 "Course length - sources differ (both kept, not ranked): MSF and the WHO-prequalified label: twice daily for 3 days = 6 doses. CDC (Aug 2026): 5-day course = 10 doses, 'due to multiple factors including its safety profile,' 'immune status, and body size of U.S. travelers, and increasing spread of partial artemisinin resistance' 'and decreasing susceptibility of lumefantrine.' The CDC course is the alternative dose.",
 "Day 1: the first two doses 8 hours apart (CDC; MA091); MSF: second dose '8 to 12 hours later'. Then morning and evening.",
 "Take with food or a fatty/milky drink such as milk (MSF; CDC; MA091). Someone who cannot eat may absorb less and may relapse - watch closely (MA091).",
 "Vomits within 1 hour of a dose: repeat the dose (MSF: 'repeat the full dose'; MA091).",
 "Missed dose: take it when remembered, then continue (MA091).",
 "If an antimalarial was taken for prevention (chemoprophylaxis), a different drug should be used for treatment (CDC footnote 1).",
 "Pregnancy: CDC 'can be used in all trimesters in pregnancy per WHO evidence review and policy' (preferred for P. falciparum in pregnancy); MSF 'no contra-indication'; MA091 'recommended by WHO ... during the first trimester', second and third trimesters can also be used, data 'cannot definitively establish the absence of risk'.",
 "Breastfeeding: MSF 'no contra-indication'; MA091 breastfeeding women can receive it. CDC: 'Not recommended for ... women breastfeeding infants <5 kg' ('May be considered if other treatment options are not available or not tolerated'). All kept.",
 "Hormonal contraception may fail: use an extra non-hormonal method for about one month (MA091 4.5).",
 "Not for P. vivax, ovale, malariae or knowlesi on this label; mixed infection with vivax needs follow-up treatment for the liver stage (MA091 4.4). (MSF lists non-falciparum malaria as an indication - different reading kept.)",
 "Liver disease: caution (MSF); severe liver or kidney disease not studied - ECG and potassium advised (MA091).",
 "Side effects (MSF): headache, joint and muscle pain, weakness, movement disorders, dizziness, skin reactions, stomach upset, QT prolongation.",
 "Dispersible tablets: disperse in about 10 ml of water, take at once, rinse the cup and take the rinse (MSF).",
 "Store below 25 C (MSF).",
]
AL_H = [
 "Getting worse on treatment: switch to another treatment without delay (MA091 4.4) - get help.",
 "Signs of severe malaria: this entry does not apply (contraindicated). Severe-malaria signs and injectable treatment were not read this round - GAP; see card H695.",
]
AL_CDC_Q = "CDC Table 1 (Aug 11, 2026): '(1 tab: 20 mg artemether and 120 mg lumefantrine)'; '%s'; 'Five-day course' 'Day 1: Initial dose and second dose 8 h later' 'Days 2–5: BID dosing'; footnote 2 'Not to exceed adult dose.'"
AL_CONF = {"keywords": ["uncomplicated"], "question": "This entry is for UNCOMPLICATED falciparum malaria only. Severe malaria is a contraindication (WHO-prequalified label MA091 4.3). Also contraindicated with rifampicin, carbamazepine, phenytoin or St John's wort, or a long-QT history (MA091). Can the person swallow and keep tablets down with no severe signs, and is none of those present? If yes, call again with 'uncomplicated' in the indication. Whether malaria is confirmed (test) or suspected is the AI's/card H695's call (drafter note - testing advice not read this round)."}
AL_NOTE_STATUS = "Drafter round 11: tablets per dose agree in three opened sources (MSF Tier 1, CDC Tier 1, WHO-prequalified label Tier 2). Status Provisional ONLY because the course length disagrees (3 days MSF + MA091 vs 5 days CDC, both shown). Vetters may decide whether the main 3-day dose, with two agreeing sources, can be Verified with CDC as a labelled alternative."
AL_NOTE_AGE = "No age limits are printed by any source (weight bands only). newborn_ok false and min_age null = the calculator refuses under 1 month (drafter choice; no source addresses newborns)."


def al_band(id, lo, hi, n_tab, cdc_row, strengths, extra_fn=()):
    band = ("%d to under %d kg" % (lo, hi)) if hi else ("%d kg and over (including adults)" % lo)
    tab = "%d tablet%s" % (n_tab, "" if n_tab == 1 else "s")
    fd = "%s: %s of artemether 20 mg/lumefantrine 120 mg per dose, twice a day for 3 days = 6 doses (MSF; WHO-prequalified label MA091); CDC: same tablets per dose for 5 days (alternative)." % (band, tab)
    if id.endswith("35kg"):
        fd = "%s: 4 tablets of artemether 20 mg/lumefantrine 120 mg (or one 80/480 mg tablet, MSF) per dose, twice a day for 3 days = 6 doses (MSF; MA091; CDC 'Adults: 4 tabs po per dose'); CDC: 5 days (alternative)." % band
    E(id, "artemether-lumefantrine", "oral", "uncomplicated falciparum malaria: %s" % band, ["msfal", "cdcmal", "whoal"],
      fixed_dose=fd, frequency="twice a day (day 1: second dose 8 hours after the first)", doses_per_day=[2, 2],
      min_weight_kg=lo, max_weight_kg=hi, duration="3 days, 6 doses (MSF; MA091). CDC 2026: 5 days, 10 doses (alternative). Not ranked - see disagreements.",
      strengths=strengths, contraindications=AL_CI, warnings=AL_W, seek_help=AL_H, confirm_condition=AL_CONF,
      disagreements=["Course length (same use, same tablets per dose): 3 days / 6 doses (MSF; WHO-prequalified label MA091) vs 5 days / 10 doses (CDC Aug 2026, reasons: safety profile, immune status and body size of U.S. travelers, partial artemisinin resistance, lower lumefantrine susceptibility). Owner rule: both kept, neither ranked as stricter (the longer course is more medicine, the shorter is fewer doses - neither is simply 'stricter'). The main dose shows the 3-day course; the CDC course is an alternative dose with the same band.",
                     "Drug interactions: MA091 lists QT-prolonging drugs and CYP2D6 substrates as CONTRAINDICATIONS; MSF lists QT drugs, tricyclics and neuroleptics as caution and monitoring. Both kept."],
      alternative_doses=[ALT("CDC 2026: five-day course", "same weight band, CDC U.S. guidance (non-immune U.S. travelers; resistance spreading)", U["cdcmal"], AL_CDC_Q % cdc_row,
                             fixed_dose="%s: %s of artemether 20 mg/lumefantrine 120 mg per dose; day 1 two doses 8 hours apart, days 2 to 5 twice a day (10 doses) (CDC 2026)." % (band, tab),
                             frequency="twice a day", duration="5 days, 10 doses (CDC)", min_weight_kg=lo, max_weight_kg=hi)],
      field_notes=[AL_NOTE_STATUS, AL_NOTE_AGE] + list(extra_fn))


E("artemether_lumefantrine_malaria_2to4kg", "artemether-lumefantrine", "oral", "uncomplicated falciparum malaria: 2 to under 5 kg (MSF only)", ["msfal", "cdcmal"],
  fixed_dose="2 to under 5 kg: 2 dispersible tablets of artemether 2.5 mg/lumefantrine 30 mg per dose, twice a day for 3 days = 6 doses (MSF). CDC: 'Not recommended for infants <5 kg' - see disagreements.",
  frequency="twice a day (day 1: second dose 8 to 12 hours after the first, MSF)", doses_per_day=[2, 2], min_weight_kg=2, max_weight_kg=5,
  duration="3 days, 6 doses (MSF)", strengths=["artemether 2.5 mg/lumefantrine 30 mg dispersible tablet (MSF)"],
  contraindications=AL_CI, warnings=AL_W[1:] + ["Only MSF gives a dose under 5 kg. The WHO-prequalified 20/120 mg label (MA091) starts at 5 kg; CDC: 'Not recommended for infants <5 kg' but 'May be considered if other treatment options are not available or not tolerated, and benefits outweigh risks.'"],
  seek_help=AL_H + ["A baby under 5 kg with malaria: get help if at all possible (drafter adaptation; CDC does not recommend AL under 5 kg)."],
  confirm_condition=AL_CONF,
  disagreements=["Under 5 kg (same use): MSF prints 2 to <5 kg = two 2.5/30 mg dispersible tablets per dose twice daily for 3 days; CDC 'Not recommended for infants <5 kg' ('May be considered if other treatment options are not available or not tolerated, and benefits outweigh risks'); MA091 label lowest band 5 kg. All kept; the CDC sentence is stricter (no dose) and is shown here, not dropped."],
  field_notes=["Drafter round 11: single source for the dose (MSF) -> Provisional. CDC (Tier 1) opened and quoted for its 'not recommended <5 kg' statement only.", AL_NOTE_AGE,
               "Drafter: most babies of 2 to 5 kg are under 1 month, so the calculator will refuse many of them (newborn rule) - vetters decide whether MSF's weight-only band should set newborn_ok true (no source addresses newborns)."])
al_band("artemether_lumefantrine_malaria_5to14kg", 5, 15, 1, "5–<15 kg: 1 tab po per dose",
        ["artemether 20 mg/lumefantrine 120 mg dispersible tablet (MSF: 5 to <15 kg)", "artemether 20 mg/lumefantrine 120 mg tablet"])
al_band("artemether_lumefantrine_malaria_15to24kg", 15, 25, 2, "15–<25 kg: 2 tabs po per dose", ["artemether 20 mg/lumefantrine 120 mg tablet"])
al_band("artemether_lumefantrine_malaria_25to34kg", 25, 35, 3, "25–<35 kg: 3 tabs po per dose", ["artemether 20 mg/lumefantrine 120 mg tablet"])
al_band("artemether_lumefantrine_malaria_35kg", 35, None, 4, "≥35 kg: 4 tabs po per dose' and 'Adults: 4 tabs po per dose",
        ["artemether 20 mg/lumefantrine 120 mg tablet", "artemether 80 mg/lumefantrine 480 mg tablet (MSF)"],
        ["No upper weight or age printed; CDC 'Adults: 4 tabs po per dose' and footnote 'Not to exceed adult dose.'"])

# ===================================================== 2. Altitude illness - card H643
ALT_GEN = [
 "Descent is the main treatment: AMS improves with descent of at least 300 m / 1,000 ft (CDC); descend 'until symptoms resolve (typically a descent of 1,000 to 3,300 ft [300 to 1,000 m])' (AAFP/WMS). Never go higher to sleep with symptoms; descend if symptoms worsen (CDC).",
 "Oxygen 'at flow rates sufficient to relieve symptoms' and a portable hyperbaric bag if available (AAFP/WMS; CDC).",
 "Ascent (CDC): avoid going from under 1,200 m directly to a sleeping altitude over 2,750 m in one day; above 3,000 m raise sleeping altitude no more than 500 m a day, with an extra rest day for every 1,000 m gained.",
 "Pregnancy and altitude (CDC): no reports of fetal harm from brief trips; clinicians may advise pregnant women not to sleep above 3,050 m (10,000 ft).",
]
ACZ_CI = [
 "History of anaphylaxis or Stevens-Johnson syndrome from a sulfonamide: 'Acetazolamide is contraindicated' (AAFP/WMS). CDC: no cross-sensitivity reported with sulfa antibiotics, so sulfa-antibiotic allergy alone is not a bar; anaphylaxis to any drug or multiple drug allergies - caution. SmPC 4.3 lists 'sulphonamide hypersensitivity' as a contraindication. All kept (the SmPC is the stricter reading).",
 "SmPC 4.3: low sodium or low potassium; marked kidney or liver disease; liver cirrhosis; adrenal failure; hyperchloraemic acidosis; allergy to acetazolamide.",
 "Pregnancy: the SmPC says it should not be used in pregnancy, especially the first trimester (animal studies: teratogenic at high doses). CDC and AAFP print no pregnancy statement for acetazolamide.",
]
ACZ_W = [
 "Breastfeeding: low levels in breast milk - extreme caution (SmPC 4.6).",
 "Aspirin with acetazolamide may cause severe acidosis and nervous-system toxicity (SmPC 4.5). Also raises phenytoin levels; may affect lithium, ciclosporin, diabetes medicines and anticoagulants (SmPC).",
 "Caution with lung obstruction or emphysema, or past kidney stones (SmPC 4.4). Older adults: particular caution (SmPC 4.2).",
 "Stop for a toxic skin reaction (SmPC 4.4).",
 "The UK SmPC does not list altitude sickness as a use (glaucoma, fluid retention, epilepsy); CDC says acetazolamide is FDA-approved for altitude illness. The altitude doses come from CDC and AAFP/WMS only.",
]
ACZ_H = ["Rash, blistering skin or breathing trouble after a dose: stop and get help (SmPC 4.4 toxic skin reactions; drafter adaptation)."]
ACZ_PREV_CONF = {"keywords": ["prevent", "prophyla"], "question": "Prevention is for people at moderate or high risk of altitude illness. AAFP/WMS: 'People without a history of AMS who do not sleep above 9,200 ft (2,800 m) are at low risk of AMS.' 'All people with a history of HACE or HAPE are at high risk'. Is this for prevention before ascent (not treatment of symptoms)? If yes, call again with 'prevention' in the indication; for symptoms use the treatment entry."}
ACZ_PREV_DUR = "Start the day before ascent (CDC; AAFP/WMS). Continue: CDC 'the first two days at altitude, longer if ascent continues'; AAFP/WMS 'two to four days after arrival at the target altitude'. Both kept."

E("acetazolamide_altitude_prevention_adult", "acetazolamide", "oral", "altitude sickness prevention (AMS and HACE): adult", ["cdcalt", "aafpalt", "spcacz"],
  fixed_dose="Adult: 125 mg by mouth every 12 hours (CDC; AAFP/WMS). CDC: 250 mg twice a day if over 100 kg (alternative).",
  frequency="every 12 hours", doses_per_day=[2, 2], adult_dose="125 mg every 12 hours", adult_dose_mg=125, duration=ACZ_PREV_DUR,
  strengths=["250 mg tablet (SmPC); a 125 mg dose is half a 250 mg tablet (drafter arithmetic)"], avoid_in_pregnancy=True,
  contraindications=ACZ_CI, warnings=ALT_GEN + ACZ_W, seek_help=ACZ_H, confirm_condition=ACZ_PREV_CONF,
  disagreements=["Duration: CDC continue the first two days at altitude (longer if ascent continues) vs AAFP/WMS two to four days after arrival. Both kept.",
                 "Sulfa allergy: AAFP/WMS contraindicated only after anaphylaxis/SJS from a sulfonamide; CDC caution; SmPC 'sulphonamide hypersensitivity' contraindicated. All kept."],
  alternative_doses=[ALT("CDC: over 100 kg", "adult over 100 kg (CDC Table 3.5.2)", U["cdcalt"], "Table 3.5.2 acetazolamide AMS/HACE prevention: adult 125 mg twice daily, 'or 250 mg twice daily if over 100 kg' [fetch-tool paraphrase, read twice]",
                         fixed_dose="Adult over 100 kg: 250 mg twice a day (CDC).", frequency="twice a day", min_age_years=18, min_weight_kg=100, duration=ACZ_PREV_DUR)],
  field_notes=["Drafter round 11: 125 mg every 12 hours read on CDC (paraphrase, read twice) and AAFP/WMS (quote) -> two Tier 1 agree -> Verified. The >100 kg dose is CDC only (alternative). Pregnancy flag from the SmPC (Tier 2, read as paraphrase).",
               "Alternative min_weight 100: CDC says 'over 100 kg'; the calculator covers weight >= min, so exactly 100 kg is included (drafter boundary; vetters may prefer 100.1)."],
  status="Verified")
E("acetazolamide_altitude_prevention_child", "acetazolamide", "oral", "altitude sickness prevention (AMS and HACE): child", ["cdcalt", "aafpalt", "spcacz"],
  dose_mg_per_kg=[1.25, 1.25], frequency="every 12 hours", doses_per_day=[2, 2], max_single_dose_mg=125, max_age_years=17.99, duration=ACZ_PREV_DUR,
  strengths=["250 mg tablet (SmPC)"], avoid_in_pregnancy=True, contraindications=ACZ_CI, warnings=ALT_GEN + ACZ_W, seek_help=ACZ_H, confirm_condition=ACZ_PREV_CONF,
  disagreements=["Child prevention dose (same use, same quantity): CDC 1.25 mg/kg every 12 hours, max 125 mg (first CDC read; the second read said only 'weight-based, capped at 125 mg') vs AAFP/WMS 2.5 mg/kg every 12 hours, max 125 mg. CDC is the stricter and is the main dose; AAFP/WMS is the alternative. Both kept. Vetters: re-open the CDC table cell to confirm 1.25."],
  alternative_doses=[ALT("AAFP/WMS 2019: 2.5 mg/kg", "child, prevention (AAFP summary of WMS 2019)", U["aafpalt"], "'the dosage for children is 2.5 mg per kg (maximum: 125 mg) every 12 hours'",
                         dose_mg_per_kg=[2.5, 2.5], frequency="every 12 hours", max_single_dose_mg=125, max_age_years=17.99, duration=ACZ_PREV_DUR)],
  field_notes=["Drafter round 11: the two sources disagree on mg/kg -> Provisional. No child minimum age is printed by either source (missing); min_age null and newborn_ok false = under 1 month refused (drafter). max_age 17.99 = under 18 (drafter boundary for 'children')."])
E("acetazolamide_altitude_treatment_adult", "acetazolamide", "oral", "altitude sickness treatment (AMS): adult", ["cdcalt", "aafpalt", "spcacz"],
  fixed_dose="Adult: 250 mg by mouth every 12 hours (CDC; AAFP/WMS).", frequency="every 12 hours", doses_per_day=[2, 2], adult_dose="250 mg every 12 hours", adult_dose_mg=250,
  duration="No fixed length printed (missing); descend if symptoms do not improve or worsen (CDC).",
  strengths=["250 mg tablet (SmPC)"], avoid_in_pregnancy=True, contraindications=ACZ_CI,
  warnings=ALT_GEN + ACZ_W + ["'Acetazolamide can be used as an adjunct to dexamethasone for AMS or HACE treatment' (AAFP/WMS). CDC: it 'can also be taken as needed for AMS symptoms' (paraphrase)."],
  seek_help=ACZ_H + ["Confusion, unsteady walking or drowsiness (possible HACE) or breathlessness at rest (possible HAPE): descend now; see dexamethasone_hace_adult and nifedipine_hape_treatment_adult (drafter adaptation; HACE and HAPE treatment per CDC)."],
  field_notes=["Drafter round 11: 250 mg every 12 hours read on CDC and AAFP/WMS -> two Tier 1 agree -> Verified."], status="Verified")
E("acetazolamide_altitude_treatment_child", "acetazolamide", "oral", "altitude sickness treatment (AMS): child", ["cdcalt", "aafpalt", "spcacz"],
  dose_mg_per_kg=[2.5, 2.5], frequency="every 12 hours", doses_per_day=[2, 2], max_single_dose_mg=250, max_age_years=17.99,
  duration="No fixed length printed (missing).", strengths=["250 mg tablet (SmPC)"], avoid_in_pregnancy=True, contraindications=ACZ_CI, warnings=ALT_GEN + ACZ_W, seek_help=ACZ_H,
  field_notes=["Drafter round 11: 2.5 mg/kg every 12 hours, max 250 mg, read on CDC (paraphrase; second read confirms the 250 mg cap) and AAFP/WMS (quote) -> Verified. No child minimum age printed (missing); under 1 month refused (drafter)."],
  status="Verified")

DEX_MISSING = "Dexamethasone contraindications, pregnancy and breastfeeding were NOT read for this use this round (missing - GAP). Live dexamethasone entries (croup, asthma) are a different use; their sources do not cover altitude."
DEX_W = ["Off-label use (CDC). Stopping dexamethasone at altitude before acclimatization can cause mild rebound (CDC). Used longer than 10 days: taper over one week, do not stop abruptly (AAFP/WMS).",
         "Dexamethasone treats symptoms but does not help acclimatization; it is generally reserved for treatment, usually with descent, rarely needed beyond 1-2 days (CDC, paraphrase)."]
E("dexamethasone_altitude_prevention_adult", "dexamethasone", "oral", "altitude sickness prevention (AMS and HACE): adult", ["cdcalt", "aafpalt"],
  fixed_dose="Adult: 2 mg every 6 hours, or 4 mg every 12 hours (CDC; AAFP/WMS). Not for children: 'Dexamethasone prophylaxis is not recommended in children' (AAFP/WMS; CDC).",
  frequency="every 6 hours (2 mg) or every 12 hours (4 mg)", adult_dose="2 mg every 6 hours or 4 mg every 12 hours",
  duration="Start the day before ascent and continue two to four days after arrival at the target altitude (AAFP/WMS). Over 10 days: taper over one week (AAFP/WMS).",
  contraindications=[DEX_MISSING], warnings=ALT_GEN + DEX_W + ["Acetazolamide is the other prevention medicine (acetazolamide_altitude_prevention_adult)."],
  confirm_condition={"keywords": ["prevent", "prophyla"], "question": "This dexamethasone entry is PREVENTION before ascent for an adult (children: not recommended, AAFP/WMS and CDC). For symptoms use dexamethasone_ams_treatment_adult or dexamethasone_hace_adult. Is this prevention? If yes, call again with 'prevention' in the indication."},
  field_notes=["Drafter round 11: both regimens read on CDC and AAFP/WMS -> two Tier 1 agree -> Verified. doses_per_day not set because the two regimens differ (4 or 2 doses a day); the calculator reads 'frequency' text - vetters check it parses (drafter).",
               "Child refusal: fixed_dose starts 'Adult' so the calculator refuses under 18 (matches the sources' 'not recommended in children')."],
  status="Verified")
E("dexamethasone_ams_treatment_adult", "dexamethasone", "oral", "altitude sickness treatment (AMS): adult", ["cdcalt", "aafpalt"],
  fixed_dose="Adult: 4 mg every 6 hours (CDC; AAFP/WMS).", frequency="every 6 hours", doses_per_day=[4, 4], adult_dose="4 mg every 6 hours", adult_dose_mg=4,
  duration="No fixed length printed; rarely needed beyond 1-2 days (CDC, paraphrase).", contraindications=[DEX_MISSING], warnings=ALT_GEN + DEX_W,
  seek_help=["Confusion, unsteady walking or drowsiness: possible HACE - descend now and use dexamethasone_hace_adult (CDC HACE section; drafter pointer)."],
  field_notes=["Drafter round 11: 4 mg every 6 hours read on CDC and AAFP/WMS -> Verified."], status="Verified")
E("dexamethasone_hace_adult", "dexamethasone", "oral", "high altitude cerebral edema (HACE) treatment: adult", ["cdcalt", "aafpalt"],
  fixed_dose="Adult: 8 mg once, then 4 mg every 6 hours (CDC; AAFP/WMS: 'until symptoms resolve'). The same doses may be given by mouth, IV or IM (AAFP/WMS 'orally, intravenously, or intramuscularly'; CDC routes oral, IV, IM).",
  frequency="8 mg first dose, then every 6 hours", adult_dose="8 mg once, then 4 mg every 6 hours",
  duration="Until symptoms resolve (AAFP/WMS).", contraindications=[DEX_MISSING],
  warnings=["HACE (CDC): in remote areas start descent at once, with dexamethasone and oxygen if available; if descent is not possible, oxygen or a portable hyperbaric bag plus dexamethasone can be lifesaving. Portable hyperbaric chamber 'can be used for patients with severe AMS or HACE' (AAFP/WMS).",
            "Acetazolamide can be added to dexamethasone (AAFP/WMS 'adjunct ... for AMS or HACE treatment')."] + ALT_GEN + DEX_W,
  seek_help=["HACE is an emergency: descend now (CDC). Child: see dexamethasone_hace_child."],
  field_notes=["Drafter round 11: 8 mg then 4 mg every 6 hours read on CDC and AAFP/WMS -> Verified. Route stored as 'oral' (calculator route filter is exact-match); IV/IM are in fixed_dose text (drafter choice, so a route='oral' call still finds it). doses_per_day not set (first dose differs)."],
  status="Verified")
DEX_CHILD_Q = "Table 3.5.2 dexamethasone treatment, pediatric: 0.15 mg/kg per dose every 6 hours, up to 4 mg [fetch-tool paraphrase; second read: 'weight-based, capped at 4 mg']"
E("dexamethasone_ams_treatment_child", "dexamethasone", "oral", "altitude sickness treatment (AMS): child", ["cdcalt", "aafpalt"],
  dose_mg_per_kg=[0.15, 0.15], frequency="every 6 hours", doses_per_day=[4, 4], max_single_dose_mg=4, max_age_years=17.99,
  duration="No fixed length printed (missing).", contraindications=[DEX_MISSING], warnings=ALT_GEN + DEX_W,
  seek_help=["Confusion, unsteady walking or drowsiness: possible HACE - descend now (CDC); see dexamethasone_hace_child."],
  field_notes=["Drafter round 11: 0.15 mg/kg every 6 hours, max 4 mg, read on CDC (paraphrase) and AAFP/WMS (quote) -> Verified. No child minimum age printed (missing); under 1 month refused (drafter)."],
  status="Verified")
E("dexamethasone_hace_child", "dexamethasone", "oral", "high altitude cerebral edema (HACE) treatment: child", ["cdcalt"],
  dose_mg_per_kg=[0.15, 0.15], frequency="every 6 hours", doses_per_day=[4, 4], max_single_dose_mg=4, max_age_years=17.99,
  duration="No fixed length printed (missing).", contraindications=[DEX_MISSING],
  warnings=["HACE (CDC): descend at once, with dexamethasone and oxygen if available; if descent is not possible, oxygen or a portable hyperbaric bag plus dexamethasone can be lifesaving."] + ALT_GEN + DEX_W,
  seek_help=["HACE is an emergency: descend now (CDC)."],
  field_notes=["Drafter round 11: SINGLE SOURCE -> Provisional. CDC Table 3.5.2 gives one pediatric dexamethasone treatment dose (0.15 mg/kg every 6 hours, max 4 mg) in the treatment row that covers AMS and HACE (paraphrase - vetters confirm the cell covers HACE). AAFP/WMS prints no child HACE dose (read twice). No child 8 mg-style first dose is printed for children (none used)."])

NIF_MISSING = "Nifedipine contraindications, pregnancy and breastfeeding were NOT read for this use this round (missing - GAP). Live entry nifedipine_severe_hypertension_pregnancy is a different use (immediate-release, blood pressure in pregnancy)."
NIF_W = ["Off-label use (CDC). Children: nifedipine is difficult to dose in children; 'amlodipine is preferred in children under 50 kg' (CDC) - no amlodipine HAPE dose was read (GAP).",
         "Sustained-release / extended-release tablets are a different product from immediate-release capsules: check the label (drafter note from the sources' wording)."]
E("nifedipine_hape_treatment_adult", "Nifedipine", "oral", "high altitude pulmonary edema (HAPE) treatment: adult", ["cdcalt", "aafpalt"],
  fixed_dose="Adult (CDC): 30 mg sustained-release every 12 hours, or 20 mg sustained-release every 8 hours. AAFP/WMS (if neither oxygen nor a hyperbaric chamber is available): 10 mg immediate-release, then 20 mg extended-release every 6 hours (alternative). Not ranked.",
  frequency="every 12 hours (30 mg SR) or every 8 hours (20 mg SR)", adult_dose="30 mg sustained-release every 12 hours, or 20 mg sustained-release every 8 hours (CDC)",
  duration="No fixed length printed for treatment (missing).", contraindications=[NIF_MISSING],
  warnings=["HAPE (CDC): descent is urgent and mandatory in most cases; give oxygen if available and minimize exertion; mild HAPE with oxygen available may be managed with 2-4 days of oxygen and bed rest at the same altitude; in the field nifedipine is added to descent, oxygen or a portable hyperbaric device."] + NIF_W + ALT_GEN,
  seek_help=["Breathless at rest, cough, can't keep up: HAPE is an emergency - descend now (CDC; drafter wording)."],
  disagreements=["Treatment regimen (same use, different products and amounts): CDC 30 mg SR every 12 h or 20 mg SR every 8 h vs AAFP/WMS 10 mg immediate-release then 20 mg ER every 6 h (when no oxygen or hyperbaric chamber). Not the same quantity, so neither is labelled stricter; both kept. Vetters: re-open WMS wording if possible (wms.org not approved)."],
  alternative_doses=[ALT("AAFP/WMS 2019: no oxygen or hyperbaric chamber", "adult HAPE when neither supplemental oxygen nor a hyperbaric chamber is available (AAFP/WMS)", U["aafpalt"],
                         "'10 mg of immediate-release nifedipine can be given, followed by 20 mg of extended-release nifedipine every six hours' (read twice)",
                         fixed_dose="Adult: 10 mg immediate-release nifedipine once, then 20 mg extended-release every 6 hours (AAFP/WMS).", frequency="every 6 hours", min_age_years=18)],
  field_notes=["Drafter round 11: the two sources give different treatment regimens -> Provisional. Adult-only (fixed_dose 'Adult') is a drafter choice: CDC says nifedipine is hard to dose in children and prefers amlodipine under 50 kg; no child nifedipine dose is printed."])
E("nifedipine_hape_prevention_adult", "Nifedipine", "oral", "high altitude pulmonary edema (HAPE) prevention: adult with past HAPE", ["cdcalt", "aafpalt"],
  fixed_dose="Adult: 30 mg extended-release (sustained-release) every 12 hours (CDC; AAFP/WMS). CDC also: 20 mg sustained-release every 8 hours (alternative).",
  frequency="every 12 hours", doses_per_day=[2, 2], adult_dose="30 mg extended-release every 12 hours", adult_dose_mg=30,
  duration="Start the day before ascent; continue four to seven days after reaching the target elevation or until descent (AAFP/WMS).",
  contraindications=[NIF_MISSING], warnings=NIF_W + ALT_GEN,
  confirm_condition={"keywords": ["history", "past hape", "previous hape", "had hape"], "question": "Nifedipine prevention is only for people who have had HAPE before. AAFP/WMS: 'Pharmacologic prophylaxis should be considered only for people with a history of HAPE, especially recurrent episodes.' CDC: generally reserved for people especially susceptible to HAPE. Has this person had HAPE before? If yes, call again with 'history of HAPE' in the indication."},
  alternative_doses=[ALT("CDC: 20 mg every 8 hours", "adult HAPE prevention (CDC Table 3.5.2 second option)", U["cdcalt"], "Table 3.5.2 nifedipine HAPE prevention and treatment: '30 mg sustained-release every 12 hours or 20 mg sustained-release every 8 hours' [fetch-tool paraphrase, read twice]",
                         fixed_dose="Adult: 20 mg sustained-release every 8 hours (CDC).", frequency="every 8 hours", min_age_years=18)],
  field_notes=["Drafter round 11: 30 mg ER every 12 hours read on CDC and AAFP/WMS -> Verified. The 20 mg every 8 hours option is CDC only (alternative, single source)."],
  status="Verified")

E("ibuprofen_altitude_prevention_adult", "ibuprofen", "oral", "altitude sickness prevention (AMS): adult", ["cdcalt", "aafpalt"],
  fixed_dose="Adult: 600 mg every 8 hours (CDC text: helps prevent AMS, less well than acetazolamide; AAFP/WMS: 'Two studies found that 600 mg three times daily is more effective than placebo').",
  frequency="every 8 hours", doses_per_day=[3, 3], adult_dose="600 mg every 8 hours", adult_dose_mg=600,
  duration="No length printed (missing).",
  contraindications=["Not read for this use this round. The live entry ibuprofen_oral_adult carries the sourced contraindications (asthma triggered by aspirin or NSAIDs; past stomach bleeding/perforation from NSAIDs or recurrent ulcer; severe kidney failure; MSF) - apply them here (drafter pointer)."],
  warnings=["This 600 mg dose is ABOVE the live ibuprofen_oral_adult main maximum (MSF: 400 mg single, 1200 mg a day); the live NZ-label alternative allows more. Different use (altitude prevention vs pain/fever) and different source - both kept, not merged (H643 first vet).",
            "Acetazolamide works better for prevention (CDC)."] + ALT_GEN,
  disagreements=["Single dose vs the general ibuprofen entry: CDC/AAFP altitude 600 mg vs MSF pain/fever max 400 mg single dose. Different uses, labelled as different uses (owner rule)."],
  field_notes=["Drafter round 11: CDC (paraphrase of body text, not the table) and AAFP/WMS (a study finding, not worded as a recommendation) agree on 600 mg three times a day / every 8 hours. Left Provisional because neither is a formal dosing recommendation as read - vetters decide. Pregnancy not read (missing); avoid_in_pregnancy not set here - vetters check the live ibuprofen entries for a pregnancy flag to copy."])

assert len(OUT) == 17, len(OUT)


# ===================================================== validation (never writes the live table)
def validate_entries(entries):
    sys.path.insert(0, TOOLS)
    from homestead_tools.test_structure import validate
    live = json.load(open(LIVE_PATH, encoding="utf-8"))
    ids = {e["id"] for e in live["entries"]}
    errs = ["round 11 id already live: %s" % e["id"] for e in entries if e["id"] in ids]
    tmp = copy.deepcopy(live)
    tmp["entries"] = tmp["entries"] + entries
    errs += validate(tmp, allow_test=False)
    for e in entries:
        if e.get("status") == "Verified" and len({s["url"] for s in e["sources"] if s["tier"] in (1, 2)}) < 2:
            errs.append("%s: Verified needs two Tier 1/2 sources" % e["id"])
        for s in e["sources"]:
            if s["date"] != D:
                errs.append("%s: source date not %s" % (e["id"], D))
    return errs, tmp


SMOKE = [
 ("artemether-lumefantrine", 30, 70, "uncomplicated falciparum malaria"), ("artemether-lumefantrine", 2, 12, "uncomplicated falciparum malaria"),
 ("artemether-lumefantrine", 6, 20, "uncomplicated falciparum malaria"), ("artemether-lumefantrine", 10, 30, "uncomplicated falciparum malaria"),
 ("artemether-lumefantrine", 0.3, 4, "uncomplicated falciparum malaria"), ("artemether-lumefantrine", 30, 70, "malaria"),
 ("acetazolamide", 40, 80, "altitude sickness prevention"), ("acetazolamide", 40, 110, "altitude sickness prevention"), ("acetazolamide", 8, 25, "altitude sickness prevention"),
 ("acetazolamide", 40, 80, "altitude sickness treatment"), ("acetazolamide", 8, 25, "altitude sickness treatment"), ("acetazolamide", 15, 120, "altitude sickness treatment"),
 ("dexamethasone", 40, 80, "HACE"), ("dexamethasone", 8, 25, "high altitude cerebral edema (HACE) treatment"), ("dexamethasone", 8, 25, "altitude sickness prevention"),
 ("dexamethasone", 40, 80, "altitude sickness treatment"), ("dexamethasone", 4, 16, "croup"),
 ("nifedipine", 40, 80, "high altitude pulmonary edema (HAPE) treatment"), ("nifedipine", 40, 80, "HAPE prevention history of HAPE"), ("nifedipine", 12, 40, "high altitude pulmonary edema (HAPE) treatment"),
 ("ibuprofen", 40, 80, "altitude sickness prevention"), ("ibuprofen", 40, 80, "pain"),
]


def smoke(tmp):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "for m,a,w,i in json.loads(sys.argv[1]):\n"
                "    r = drug_dose(m, a, w, indication=i)\n"
                "    keep = {k: r.get(k) for k in ('id','status','error','refused','confirm','choose','dose_text','message','dose_mg') if r.get(k) is not None}\n"
                "    print(m, a, w, repr(i), '->', json.dumps(keep, ensure_ascii=False)[:400])\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(SMOKE)], env=env, capture_output=True, text=True)
        print(p.stdout + p.stderr)


if __name__ == "__main__":
    if "--validate-only" in sys.argv:
        entries = json.load(open(OUT_PATH, encoding="utf-8"))
    else:
        entries = OUT
        json.dump(OUT, open(OUT_PATH, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("wrote", OUT_PATH)
    errs, tmp = validate_entries(entries)
    print("%d round 11 entries; validate() on live+round11 temp copy: %s" % (len(entries), "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    smoke(tmp)
    print("live drug_doses.json NOT written.")
    sys.exit(1 if errs else 0)
