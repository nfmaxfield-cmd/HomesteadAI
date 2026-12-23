"""Round 7 drafter build script (2026-12-23). Writes tools/data/staging/round7.json."""
import json, os
D="2026-12-23"
EX=" [fetch-tool excerpt; fetch tool returns a model summary, not raw page text]"
PA=" [fetch-tool PARAPHRASE of the page, not verbatim; vetters re-open]"
def src(name,url,quote,tier=1): return {"source":name,"url":url,"quote":quote,"tier":tier,"date":D}
U={
"tbpdf":"https://medicalguidelines.msf.org/sites/default/files/pdf/guideline-1063-en.pdf",
"tbapp13":"https://medicalguidelines.msf.org/ar/node/1205",
"fluc":"https://medicalguidelines.msf.org/en/viewport/EssDr/english/fluconazole-oral-16683670.html",
"flucspc":"https://www.medicines.org.uk/emc/product/5268",
"nsw":"https://www.seslhd.health.nsw.gov.au/sites/default/files/documents/SevereandorUrgentHypertensioninPregnancy.pdf",
"uihc":"https://www.healthcare.uiowa.edu/familymedicine/fpinfo/OB/OB2020/Severe%20HTN%20Pregnancy%2010.28.2020.pdf",
"epa":"https://www.epa.gov/sites/default/files/documents/rmpp_6thed_ch18_rodenticides.pdf",
"qc":"https://www.ciusss-capitalenationale.gouv.qc.ca/en/antidotes/vitamin-k1",
"b12":"https://swlimo.southwestlondon.icb.nhs.uk/clinical-guidance/nutrition-and-blood/vitamin-deficiency/vitamin-b12/",
}
TBN="MSF/Partners In Health, Tuberculosis: Practical guide (Feb 2025, ISBN 978-2-37585-289-7)"
S={
"tb_h":src(TBN+", Appendix 10 Isoniazid (update Jan 2022)",U["tbpdf"],"Isoniazid standard dose: Child under 30 kg: 10 mg/kg (7 to 15 mg/kg) once daily. Child 30 kg and over and adult: 5 mg/kg (4 to 6 mg/kg) once daily. Maximum 300 mg daily. Do not administer to patients with severe hepatic impairment. Give pyridoxine to patients at risk of neuropathy (child 5 to 10 mg once daily; adult 10 mg once daily). Pregnancy/breast-feeding: no contra-indication."+EX),
"tb_r":src(TBN+", Appendix 10 Rifampicin (update Jan 2022)",U["tbpdf"],"Rifampicin: Child under 30 kg: 15 mg/kg (10 to 20 mg/kg) once daily. Child 30 kg and over and adult: 10 mg/kg (8 to 12 mg/kg) once daily. Maximum 600 mg daily. Hepatic impairment: 8 mg/kg once daily maximum. Contra-indications: hypersensitivity, or severe haematologic disorders (thrombocytopenia, purpura) during previous rifamycin treatment. Pregnancy: no contra-indication."+EX),
"tb_z":src(TBN+", Appendix 10 Pyrazinamide (update Jan 2022)",U["tbpdf"],"Pyrazinamide: Child under 30 kg: 35 mg/kg (30 to 40 mg/kg) once daily. Child 30 kg and over and adult: 25 mg/kg (20 to 30 mg/kg) once daily. Maximum 2000 mg daily. Renal insufficiency: 25 mg/kg three times a week. Contra-indications: severe hepatic impairment or severe gout. Pregnancy/breast-feeding: no contra-indication."+EX),
"tb_e":src(TBN+", Appendix 10 Ethambutol (update Jan 2022)",U["tbpdf"],"\"Child and adult: 15 to 25 mg/kg once daily.\" Maximum \"1200 mg daily.\" \"Do not administer to patients with severe renal impairment or optic neuritis (e.g. diabetic retinopathy).\" Dose must be carefully adjusted to weight, \"especially for children under 5 years\". Pregnancy/breast-feeding: \"no contra-indication.\""+EX),
"tb_reg":src(TBN+", Chapter 9 Table 9.1 p.74 and 9.4.1 p.77",U["tbpdf"],"2(HRZE)/2(HR) 4 months: children over 3 months and adolescents under 16 with non-severe PTB or EPTB. 2(HRZE)/4(HR) 6 months: PTB and EPTB (except miliary TB, TB meningitis, bone/joint TB) in adolescents 16 and over and adults, and children not eligible for the 4-month regimen. 2(HRZE)/10(HR) 12 months: miliary TB and TB meningitis. 2(HRZE)/7-10(HR): bone and joint TB. Ethambutol can be removed in non-HIV-infected children where HIV and/or isoniazid resistance is low. All conventional TB drugs except rifabutin can be used in pregnancy and breastfeeding. Pyridoxine 10 mg PO daily for pregnant and breastfeeding women; 5 mg daily for breastfed infants. Women in late pregnancy on rifampicin or rifabutin: phytomenadione 10 mg PO daily for 2 weeks before expected delivery; neonates 1 mg IM once at birth."+PA),
"tb_fdc":src(TBN+", Appendix 13 Daily dose of TB drugs using fixed-dose combinations (update Oct 2022), pp.246-247",U["tbpdf"],"13.1 intensive phase, adult EHZR (E 275 mg / H 75 mg / Z 400 mg / R 150 mg): 30-34 kg 2 tab; 35-39 kg 2 1/2 tab; 40-54 kg 3 tab; 55-70 kg 4 tab; over 70 kg 4 tab. 13.2 continuation phase, adult HR 75/150: 30-34 kg 2 tab; 35-39 kg 3 tab; 40-54 kg 3 tab; 55-70 kg 4 tab; over 70 kg 4 tab. (Rows under 30 kg read garbled - not used.)"+EX),
"tb_fdc_web":src("MSF/PIH TB guide online, Appendix 13 Daily dose of TB drugs using fixed-dose combinations (update Oct 2022)",U["tbapp13"],"Intensive phase bands 30-34: 2 tab; 35-39: 2 1/2 tab; 40-54: 3 tab; 55-70: 4 tab; over 70: 4 tab. Continuation phase 30-34: 2 tab; 35-39: 3 tab; 40-54: 3 tab; 55-70: 4 tab; over 70: 4 tab. Text extraction scrambles the column layout below about 23 kg (fetch tool). Note: 'ethambutol is not routinely given to all children: see Chapter 9.'"+EX),
"fluc":src("MSF Essential drugs, Fluconazole oral (last updated Sept 2023)",U["fluc"],"Oesophageal candidiasis: Child >=1 month: 3 to 6 mg/kg once daily (max. 200 mg); Adult: 50 to 200 mg once daily (max. 400 mg); 14 to 21 days. Oropharyngeal candidiasis (moderate to severe): same doses, 7 to 14 days. Cryptococcal meningitis after amphotericin B + flucytosine: child 12 mg/kg once daily 1 week then 6 to 12 mg/kg once daily 8 weeks, max. 800 mg once daily; adult 1200 mg once daily 1 week then 800 mg once daily 8 weeks. In combination with amphotericin B or flucytosine: same doses, first step 2 weeks. Secondary prophylaxis of cryptococcal infections: child 6 mg/kg once daily (max. 200 mg), adult 200 mg once daily. Pregnancy: use only for severe or life-threatening infections, especially in the first trimester (risk of foetal malformations). Neonates: every 72 hours (<14 days old) or every 48 hours (>=14 days old). Genital candidiasis: 150 mg single dose in adults, only if local treatment fails. Halve the dose in renal impairment. Separate from rifampicin by 12 hours."+PA),
"flucspc":src("Fluconazole 50mg/5ml powder for oral suspension SmPC, Genus Pharmaceuticals (rev. 29/10/2024), emc",U["flucspc"],"Adults: oropharyngeal candidiasis loading 200-400 mg day 1 then 100-200 mg once daily 7-21 days; oesophageal 200-400 mg day 1 then 100-200 mg once daily 14-30 days; vaginal candidiasis/balanitis 150 mg single dose (table layout unclear in fetch); cryptococcal meningitis 400 mg day 1 then 200-400 mg once daily, usually at least 6-8 weeks, up to 800 mg daily in life-threatening infection; maintenance 200 mg once daily. Children 28 days-11 years: mucosal candidiasis initial 6 mg/kg then 3 mg/kg once daily; cryptococcal meningitis 6-12 mg/kg once daily; maintenance 6 mg/kg; maximum 400 mg daily. Term newborns 0-14 days: every 72 hours, max 12 mg/kg every 72 hours; 15-27 days: every 48 hours, max 12 mg/kg every 48 hours. Pregnancy: 'Fluconazole in standard doses and short-term treatments should not be used in pregnancy unless clearly necessary.' Contraindicated with cisapride, astemizole, pimozide, quinidine, erythromycin; terfenadine at 400 mg/day or more."+PA,2),
"nsw":src("Royal Hospital for Women (NSW Health, SESLHD), Severe and/or Urgent Hypertension in Pregnancy, RHW CLIN112 rev 3 (Dec 2024)",U["nsw"],"Oral Nifedipine (immediate release) PRN for severe hypertension: \"10-20mg, up to max of 40mg\"; onset 30-45 minutes; \"Repeat after 45 minutes if required.\" Urgent hypertension SBP >=160 and/or DBP >=110. \"Aim to reduce SBP to <=160 mmHg and DBP to <=110 mmHg\" (lower target <=150/95 may be considered); not below 120/80. IV labetalol preferred; oral IR nifedipine \"an alternative option\". BP every 5-15 minutes until stable."+EX,1),
"uihc":src("University of Iowa Hospitals and Clinics, Emergent Therapy for Acute-Onset, Severe Hypertension during Pregnancy and the Postpartum Period (rev. Oct 2020; adapted from ACOG)",U["uihc"],"\"Dose: 10 mg orally; if not effective in 20 minutes, give 20 mg orally; if not effective in 20 minutes, give 20 mg orally\" then \"Move to another antihypertensive.\" Repeat BP at 20 minutes; give next dose if SBP >=160 and/or DBP >=110. Goal SBP 140-150, DBP 90-100. \"Administer orally and do not puncture or otherwise administer sublingually.\" Adverse: maternal hypotension, maternal tachycardia; notify if SBP below 110 or DBP below 70, HR >120 or <60. Onset 10 min, peak 30 min, duration 4-8 hours. Postpartum use up to 6 weeks."+EX,2),
"epa":src("US EPA, Recognition and Management of Pesticide Poisonings, 6th ed., Ch.18 Rodenticides, pp.175-176",U["epa"],"Phytonadione: adults 10-50 mg orally 2-4 times per day; children 5-10 mg (or 0.4 mg/kg/dose) orally 2-4 times per day; large doses (100 mg to 400 mg initially) may be needed for second-generation agents, for weeks to months; superwarfarin ingestions 'may need to be treated for as long as 3 or 4 months.' Oral preferred; IM or SC 'can result in significant hematoma'; IV only if critically ill: 'Anaphylactoid reactions resulting in death have been reported via the IV route.' Give only after laboratory evidence of excessive anticoagulation; 'not recommended empirically after ingestion'. 'Neither vitamin K3 (menadione, Hykinone) nor vitamin K4 (menadiol) is an antidote for these anticoagulants.' 'Phytonadione, specifically, is required.' Active bleeding: fresh frozen plasma or whole blood."+EX),
"qc":src("Sante Quebec Capitale-Nationale (Centre antipoison du Quebec), Canadian antidote guide: Vitamin K1 (updated 2026-02-23)",U["qc"],"Adults, active bleeding: \"5 to 10 mg slow IV over 30 minutes\"; \"Some patients have received up to 125 mg/day.\" Adults, no active bleeding, not on warfarin: \"2.5 to 10 mg PO\". Paediatric active bleeding: \"1 to 5 mg slow IV over 30 minutes\"; no active bleeding: \"1 to 5 mg PO\". INR 1.5 to <5 check every 24 h; INR >=5 every 8-12 h; bleeding every 6-8 h. \"Do not give vitamin K prophylactically if the INR is normal.\" 70 kg person: \"At least 100 mg\" over 24 hours (context per fetch). Superwarfarin: onset 48-72 hrs, anticoagulation can last several months; stop when INR stable 48 h. Slow IV: dilute in 10 mL, max rate 1 mg/min; direct IV not recommended; SC no longer recommended; IM generally not recommended. Rapid IV: \"cyanosis, dizziness, hypotension, bronchospasm, death\". Pregnancy: \"Safety has not been established\" but use if toxic effects pose significant risk."+PA),
"b12":src("NHS South West London Integrated Medicines Optimisation Committee, Vitamin B12 deficiency (approved 16/11/2022)",U["b12"],"With neurological involvement: \"IM hydroxocobalamin 1 mg once daily on alternate days until no further improvement. Review after 3 weeks.\" then \"IM hydroxocobalamin 1 mg every 2 months for life.\" Without neurological involvement: \"IM hydroxocobalamin 1 mg 3 times a week for 2 weeks.\" then (not diet related) \"IM hydroxocobalamin 1 mg every 2- 3 months for life.\" Diet related: \"Twice-yearly hydroxocobalamin 1 mg injections.\" \"Cyanocobalamin tablets 50-150 micrograms daily between meals\". Refer to haematologist \"If the patient is pregnant or neurological symptoms are present\". FBC and reticulocytes within 7 to 10 days and after 8 weeks."+EX),
}
BASE=dict(alternative_names=[],dose_mg_per_kg=None,frequency=None,max_single_dose_mg=None,max_daily_mg=None,max_daily_mg_per_kg=None,
 min_age_years=None,max_age_years=None,min_weight_kg=None,max_weight_kg=None,newborn_ok=False,adult_dose_mg=None,adult_dose=None,fixed_dose=None,
 duration=None,strengths=[],contraindications=[],warnings=[],seek_help=[],sources=[],disagreements=[],status="Provisional",alternative_doses=[],field_notes=[])
NAMES={"Isoniazid":["INH","H"],"Rifampicin":["rifampin","Rifadin"],"Pyrazinamide":["PZA","Z"],"Ethambutol":["EMB","E"],
"HRZE fixed-dose combination":["RHZE","EHZR","4FDC","isoniazid-rifampicin-pyrazinamide-ethambutol"],
"HR fixed-dose combination":["RH","isoniazid-rifampicin","2FDC"],
"vitamin K":["phytomenadione","phytonadione","vitamin K1","Konakion"],"Fluconazole":["Diflucan"],"Nifedipine":["Adalat"],
"Hydroxocobalamin":["vitamin B12","hydroxycobalamin"],"Cyanocobalamin":["vitamin B12"]}
OUT=[]
def E(id,name,route,ind,srcs,**kw):
    e=dict(BASE); e.update(id=id,name=name,route=route,indication=ind,sources=[S[s] for s in srcs])
    e["alternative_names"]=list(NAMES.get(name,[]))
    for k in ("strengths","contraindications","warnings","seek_help","disagreements","alternative_doses","field_notes"): e[k]=list(kw.pop(k,[]))
    e.update(kw)
    e["field_notes"].append("Drafter round 7 2026-12-23: alternative_names are writer knowledge, not read on a page.")
    OUT.append(e); return e
def ALT(label,when,url,quote,**kw):
    a=dict(label=label,when=when,dose_mg_per_kg=None,frequency=None,max_single_dose_mg=None,max_daily_mg=None,max_daily_mg_per_kg=None,duration=None,
           fixed_dose=None,source_url=url,quote=quote,min_age_years=None,max_age_years=None,min_weight_kg=None,max_weight_kg=None,covers_outside_main=False)
    a.update(kw); return a
ONE_MSF="Provisional: all sources are MSF/PIH (one publisher = one source). No second publisher opened (WHO handbook tables are images; NCBI copy blocked by a browser check)."

# ---------------- TB
TB_W=["TB treatment needs FOUR medicines together for the first 2 months (isoniazid, rifampicin, pyrazinamide, ethambutol = intensive phase) then TWO (isoniazid + rifampicin = continuation phase). Never give one TB medicine alone (MSF/PIH regimen tables).",
"Regimen length (MSF/PIH Table 9.1): 6 months 2(HRZE)/4(HR) for adolescents 16+ and adults and children not eligible for 4 months; 4 months 2(HRZE)/2(HR) for children over 3 months and adolescents under 16 with non-severe TB; 12 months 2(HRZE)/10(HR) for miliary TB and TB meningitis; 9-12 months 2(HRZE)/7-10(HR) for bone and joint TB.",
"Fixed-dose combination tablets by weight band exist (see HRZE fixed-dose combination and HR fixed-dose combination entries); this single-drug entry is for when only loose tablets are available.",
"Pregnancy and breastfeeding (MSF/PIH 9.4.1): all conventional TB drugs except rifabutin can be used. Pyridoxine 10 mg daily for pregnant and breastfeeding women, 5 mg daily for breastfed infants (see pyridoxine entries). Late pregnancy on rifampicin: phytomenadione 10 mg by mouth daily for 2 weeks before expected delivery (see vitamin_k_rifampicin_late_pregnancy); newborn 1 mg IM at birth.",
"Writer adaptation: TB diagnosis and drug-resistance testing normally need a laboratory; treating presumed TB without them risks wrong treatment and resistance. Missed doses breed resistance - the full course matters."]
TB_HELP=["Yellow skin or eyes, dark urine, vomiting or abdominal pain on treatment (possible liver damage from isoniazid, rifampicin or pyrazinamide - MSF lists hepatotoxicity for all three): stop and get help."]
UNDER30="'Child under 30 kg' (MSF/PIH). No minimum age printed in the opened appendix text; newborns left uncovered by the calculator (newborn_ok false) - writer choice, re-open for a newborn line."
def tbsingle(id,name,ind,s,mgkg,mx,**kw):
    e=E(id,name,"oral",ind,[s,"tb_reg"],dose_mg_per_kg=mgkg,frequency="once daily",max_single_dose_mg=mx,max_daily_mg=mx,
      duration=kw.pop("duration","Intensive phase (first 2 months) and, for isoniazid and rifampicin, the continuation phase; total 4, 6, 9-12 or 12 months by regimen (MSF/PIH Table 9.1)."),
      warnings=TB_W+kw.pop("warn",[]),seek_help=TB_HELP+kw.pop("help",[]),
      field_notes=[ONE_MSF]+kw.pop("notes",[]),**kw)
    return e
HC=["Severe hepatic impairment (MSF/PIH isoniazid sheet)."]
HW=["Isoniazid adverse effects (MSF/PIH): peripheral neuropathy, hepatotoxicity, hypersensitivity reactions, arthralgias, optic neuritis, psychotic reactions, seizures, depression. Monitor closely in pregnancy, breastfeeding, renal impairment, diabetes, malnutrition, HIV, alcohol dependence, chronic liver disease, age 35 or over.",
 "Pyridoxine to patients at risk of neuropathy: child 5 to 10 mg once daily; adult 10 mg once daily (MSF/PIH isoniazid sheet) - see pyridoxine_isoniazid_prevention.",
 "High-dose isoniazid (Hh, MSF/PIH, other regimens only): child under 30 kg 15-20 mg/kg, 30 kg and over 10-15 mg/kg, max 600 mg daily - NOT the standard first-line dose; not drafted."]
tbsingle("isoniazid_tb_child_under30kg","Isoniazid","tuberculosis (drug-susceptible) treatment: child under 30 kg","tb_h",[7,15],300,
  max_weight_kg=30,contraindications=HC,warn=HW,
  notes=[UNDER30,"Main dose shown as the printed RANGE 7-15 mg/kg; the printed target is 10 mg/kg (in warnings)."],
  )
OUT[-1]["warnings"].insert(0,"Printed target dose 10 mg/kg once daily (range 7 to 15 mg/kg), max 300 mg daily (MSF/PIH).")
tbsingle("isoniazid_tb_30kg_adult","Isoniazid","tuberculosis (drug-susceptible) treatment: 30 kg and over (child or adult)","tb_h",[4,6],300,
  min_weight_kg=30,contraindications=HC,warn=HW,notes=["Printed target 5 mg/kg (range 4-6 mg/kg)."])
OUT[-1]["warnings"].insert(0,"Printed target dose 5 mg/kg once daily (range 4 to 6 mg/kg), max 300 mg daily (MSF/PIH).")
RC=["Hypersensitivity to rifamycins, or severe haematologic disorder (thrombocytopenia, purpura) during a previous rifamycin treatment (MSF/PIH)."]
RW=["Rifampicin adverse effects (MSF/PIH): hepatotoxicity; influenza-like symptoms, thrombocytopenia, hypersensitivity reactions. Avoid or use with caution in hepatic disorders: hepatic impairment max 8 mg/kg once daily.",
 "Rifampicin reduces the effect of many drugs (MSF/PIH), including hormonal contraceptives (writer knowledge - not read on the opened page; check). With fluconazole: give 12 hours apart (MSF fluconazole sheet)."]
tbsingle("rifampicin_tb_child_under30kg","Rifampicin","tuberculosis (drug-susceptible) treatment: child under 30 kg","tb_r",[10,20],600,
  max_weight_kg=30,contraindications=RC,warn=RW,notes=[UNDER30])
OUT[-1]["warnings"].insert(0,"Printed target dose 15 mg/kg once daily (range 10 to 20 mg/kg), max 600 mg daily (MSF/PIH).")
tbsingle("rifampicin_tb_30kg_adult","Rifampicin","tuberculosis (drug-susceptible) treatment: 30 kg and over (child or adult)","tb_r",[8,12],600,
  min_weight_kg=30,contraindications=RC,warn=RW)
OUT[-1]["warnings"].insert(0,"Printed target dose 10 mg/kg once daily (range 8 to 12 mg/kg), max 600 mg daily (MSF/PIH).")
ZC=["Severe hepatic impairment or severe gout (MSF/PIH)."]
ZW=["Pyrazinamide adverse effects (MSF/PIH): gout and arthralgias; hepatotoxicity; gastrointestinal disturbances; hypersensitivity; rarely photosensitivity. Renal insufficiency: 25 mg/kg three times a week (MSF/PIH)."]
ZD="Intensive phase only: first 2 months (HRZE) (MSF/PIH Table 9.1)."
tbsingle("pyrazinamide_tb_child_under30kg","Pyrazinamide","tuberculosis (drug-susceptible) treatment: child under 30 kg","tb_z",[30,40],2000,
  max_weight_kg=30,contraindications=ZC,warn=ZW,duration=ZD,notes=[UNDER30])
OUT[-1]["warnings"].insert(0,"Printed target dose 35 mg/kg once daily (range 30 to 40 mg/kg), max 2000 mg daily (MSF/PIH).")
tbsingle("pyrazinamide_tb_30kg_adult","Pyrazinamide","tuberculosis (drug-susceptible) treatment: 30 kg and over (child or adult)","tb_z",[20,30],2000,
  min_weight_kg=30,contraindications=ZC,warn=ZW,duration=ZD)
OUT[-1]["warnings"].insert(0,"Printed target dose 25 mg/kg once daily (range 20 to 30 mg/kg), max 2000 mg daily (MSF/PIH).")
tbsingle("ethambutol_tb","Ethambutol","tuberculosis (drug-susceptible) treatment: child and adult","tb_e",[15,25],1200,
  contraindications=["Severe renal impairment or optic neuritis (e.g. diabetic retinopathy) (MSF/PIH)."],duration=ZD,
  warn=["Ethambutol adverse effect (MSF/PIH): dose-related retrobulbar optic neuritis (vision loss), worse in renal impairment; hypersensitivity. Dose must be carefully adjusted to weight 'especially for children under 5 years' (visual changes hard to detect).",
        "MSF/PIH: ethambutol is not routinely given to all children; it can be removed in non-HIV-infected children where HIV and/or isoniazid resistance is low."],
  help=["Blurred vision or trouble telling red from green on ethambutol: stop it and get help (writer adaptation of MSF 'optic neuritis')."],
  notes=["MSF/PIH prints one range for child and adult (no 30 kg split). Newborn: not covered (newborn_ok false, writer choice)."])

# FDC bands (adult formulation, 30 kg and over)
FDC_W=["Adult tablet strengths as printed (MSF/PIH Appendix 13): intensive EHZR = ethambutol 275 mg / isoniazid 75 mg / pyrazinamide 400 mg / rifampicin 150 mg; continuation HR = isoniazid 75 mg / rifampicin 150 mg.",
"Under 30 kg: the Appendix 13 rows (paediatric HZR 50/150/75 + ethambutol 100 mg, HR 50/75) came back garbled in two fetches - NOT used. Use the single-drug child entries (isoniazid/rifampicin/pyrazinamide _tb_child_under30kg, ethambutol_tb) or re-open the table.",
TB_W[0],TB_W[1],TB_W[3]]
FDCN=["Two reads of the same MSF/PIH Appendix 13 (PDF guide and online page) agree on the 30 kg and over rows - one publisher = one source.",
"Band edges are writer choices from the printed bands: '30-34' = 30 to under 35 kg, '35-39' = 35 to under 40, '40-54' = 40 to under 55; '55-70' and 'over 70' both print 4 tablets, merged as 55 kg and over. A source with decimal edges would settle it; a design of experiment would not help."]
def fdc(id,name,phase,lo,hi,tabs,dur,quote):
    band=("%s to under %s kg"%(lo,hi)) if hi else ("%s kg and over"%lo)
    E(id,name,"oral","tuberculosis %s phase fixed-dose combination: %s"%(phase,band),["tb_fdc","tb_fdc_web","tb_reg"],
      fixed_dose="%s: %s tablet%s once daily (MSF/PIH Appendix 13)."%(band,tabs,"" if tabs=="1" else "s"),frequency="once daily",
      min_weight_kg=lo,max_weight_kg=hi,duration=dur,warnings=list(FDC_W),seek_help=TB_HELP,
      contraindications=["See the single-drug TB entries for each component's contra-indications (MSF/PIH): severe hepatic impairment (H, Z), severe gout (Z), severe renal impairment or optic neuritis (E), past severe blood disorder on a rifamycin (R)."],
      field_notes=[ONE_MSF]+FDCN)
INT="Intensive phase: first 2 months (MSF/PIH Table 9.1)."
CON="Continuation phase: 4 months (6-month regimen), 2 months (4-month child regimen), 10 months (TB meningitis/miliary) or 7-10 months (bone and joint) (MSF/PIH Table 9.1)."
fdc("hrze_fdc_tb_intensive_30to34kg","HRZE fixed-dose combination","intensive",30,35,"2",INT,"")
fdc("hrze_fdc_tb_intensive_35to39kg","HRZE fixed-dose combination","intensive",35,40,"2 1/2",INT,"")
fdc("hrze_fdc_tb_intensive_40to54kg","HRZE fixed-dose combination","intensive",40,55,"3",INT,"")
fdc("hrze_fdc_tb_intensive_55kg","HRZE fixed-dose combination","intensive",55,None,"4",INT,"")
fdc("hr_fdc_tb_continuation_30to34kg","HR fixed-dose combination","continuation",30,35,"2",CON,"")
fdc("hr_fdc_tb_continuation_35to54kg","HR fixed-dose combination","continuation",35,55,"3",CON,"")
fdc("hr_fdc_tb_continuation_55kg","HR fixed-dose combination","continuation",55,None,"4",CON,"")
OUT[-2]["field_notes"].append("35-39 kg and 40-54 kg both print 3 tablets (merged). Note 35-39 kg gets 3 HR tablets (450 mg rifampicin, 11.5-12.9 mg/kg) but 2 1/2 HRZE in the intensive phase: as printed in both reads - vetter check.")
OUT[-3]["field_notes"].append("Printed: 30-34 kg 2 tablets, fewer than the 3 tablets printed for 22-29 kg (under-30 rows not used): as printed - vetter check.")

E("vitamin_k_rifampicin_late_pregnancy","vitamin K","oral","late pregnancy on rifampicin for TB: pregnant woman, last 2 weeks before delivery",["tb_reg"],
  fixed_dose="Pregnant woman on rifampicin or rifabutin: phytomenadione 10 mg by mouth once daily for 2 weeks before expected delivery (MSF/PIH).",
  frequency="once daily",duration="2 weeks before expected delivery",pregnancy_only=True,
  warnings=["The newborn still needs vitamin K 1 mg IM once at birth (MSF/PIH; see vitamin_k_newborn_term)."],
  field_notes=["Single source -> Provisional.","pregnancy_only: the source line is for pregnant women in late pregnancy."])

# ---------------- Fluconazole
FC=["Hypersensitivity to fluconazole or related azoles; with terfenadine 400 mg/day or more, cisapride, astemizole, pimozide, quinidine, erythromycin (SmPC 4.3).",
"Pregnancy: MSF - use only for severe or life-threatening infections, especially in the first trimester (risk of foetal malformations); SmPC - 'should not be used in pregnancy unless clearly necessary'; high-dose or prolonged regimens not in pregnancy except potentially life-threatening infections."]
FW=["Caution in hepatic or renal impairment and cardiac disorders (bradycardia, rhythm disorders); halve the dose in renal impairment (MSF; SmPC: 50% if creatinine clearance 50 ml/min or less).",
"Adverse (MSF): GI upset, headache, sometimes severe skin reactions, anaphylaxis, severe hepatic disorders, leukopenia, thrombocytopenia, QT prolongation. Stop for anaphylaxis, liver problems or severe skin reaction.",
"Interactions (MSF): give rifampicin in the morning and fluconazole in the evening (12 h apart); avoid or monitor with QT-prolonging drugs (amiodarone, chloroquine, erythromycin, haloperidol, mefloquine, pentamidine, quinine); raises levels of warfarin, carbamazepine, phenytoin, rifabutin, benzodiazepines, calcium-channel blockers, nevirapine, zidovudine.",
"Breastfeeding (SmPC): may continue after a single 150 mg dose; not recommended after repeated or high doses."]
FS=["50 mg and 200 mg capsules; 50 mg/5 ml oral suspension (MSF)"]
FN=["Two publishers (MSF, Genus SmPC) but doses differ -> Provisional; both shown, neither ranked (different schedules for the same use)."]
E("fluconazole_thrush_child","Fluconazole","oral","oral thrush (oropharyngeal candidiasis, moderate to severe) or oesophageal candidiasis: child 1 month to 17 years",["fluc","flucspc"],
  dose_mg_per_kg=[3,6],frequency="once daily",max_single_dose_mg=200,max_daily_mg=200,min_age_years=0.083,max_age_years=17.99,
  duration="Oropharyngeal 7 to 14 days; oesophageal 14 to 21 days (MSF)",strengths=FS,contraindications=FC,warnings=FW+[
  "Mild oral thrush: MSF/WHO usually use a local treatment first (see nystatin_thrush_infant / nystatin_thrush); fluconazole here is for moderate to severe thrush (MSF wording).",
  "Secondary prophylaxis of recurrent candidiasis (immunocompromised): same doses, as long as required (MSF)."],
  avoid_in_pregnancy=True,
  alternative_doses=[ALT("SmPC mucosal candidiasis (28 days to 11 years)","same use; loading dose then lower daily dose",U["flucspc"],"Mucosal candidiasis 28 days-11 years: initial 6 mg/kg (may be used on day 1) then 3 mg/kg once daily; max 400 mg daily (SmPC)"+PA,
      dose_mg_per_kg=[3,3],frequency="once daily",max_daily_mg=400,max_single_dose_mg=400,duration="day 1 may be 6 mg/kg; oropharyngeal 7-21 days, oesophageal 14-30 days (adult SmPC durations; child duration not in fetch)",min_age_years=0.077,max_age_years=11.99),
    ALT("newborn 0 to 14 days (SmPC; MSF remark)","term newborn under 15 days",U["flucspc"],"Term newborns 0-14 days: child mg/kg dosing every 72 hours, max 12 mg/kg every 72 hours (SmPC); MSF remark: neonates every 72 hours (<14 days old)"+PA,
      dose_mg_per_kg=[3,6],frequency="every 72 hours",min_age_years=0,max_age_years=0.038,covers_outside_main=True),
    ALT("newborn 15 to 27 days (SmPC; MSF remark)","term newborn 15 to 27 days",U["flucspc"],"Term newborns 15-27 days: child mg/kg dosing every 48 hours, max 12 mg/kg every 48 hours (SmPC); MSF remark: every 48 hours (>=14 days old)"+PA,
      dose_mg_per_kg=[3,6],frequency="every 48 hours",min_age_years=0.038,max_age_years=0.083,covers_outside_main=True)],
  disagreements=["Child dose: MSF 3-6 mg/kg once daily (max 200 mg); SmPC 6 mg/kg day 1 then 3 mg/kg daily (max 400 mg daily). Same use; MSF cap is the lower. Newborn: SmPC and MSF both lengthen the interval (72 h under 2 weeks, 48 h after); MSF main table starts at 1 month."],
  field_notes=FN+["Newborn alternatives: mg/kg range 3-6 is writer adaptation = MSF child range applied at the newborn interval the sources print; SmPC prints 'child mg/kg dosing'. Age edges 14 days = 0.038 y and 28 days = 0.077 y are writer conversions.",
   "max_age 17.99: SmPC says for 12-17 years the prescriber judges adult or child dosing by weight and puberty; MSF says only 'child'. Writer choice; a design of experiment would not help."])
E("fluconazole_thrush_adult","Fluconazole","oral","oral thrush (oropharyngeal candidiasis, moderate to severe) or oesophageal candidiasis: adult",["fluc","flucspc"],
  fixed_dose="Adults: 50 to 200 mg once daily (max. 400 mg) (MSF).",frequency="once daily",min_age_years=18,max_daily_mg=400,
  duration="Oropharyngeal 7 to 14 days; oesophageal 14 to 21 days (MSF)",strengths=FS,contraindications=FC,warnings=list(FW),avoid_in_pregnancy=True,
  alternative_doses=[ALT("SmPC adult (loading then daily)","same use",U["flucspc"],"Oropharyngeal: loading 200-400 mg day 1 then 100-200 mg once daily 7-21 days; oesophageal: 200-400 mg day 1 then 100-200 mg once daily 14-30 days (SmPC)"+PA,
      fixed_dose="Adults: 200 to 400 mg on day 1, then 100 to 200 mg once daily; oropharyngeal 7-21 days, oesophageal 14-30 days (SmPC).",frequency="once daily",min_age_years=18)],
  disagreements=["MSF 50-200 mg daily (max 400 mg), no loading dose, 7-14 / 14-21 days; SmPC 200-400 mg on day 1 then 100-200 mg, 7-21 / 14-30 days. Same use; both shown."],
  field_notes=list(FN))
E("fluconazole_vaginal_candidiasis_adult","Fluconazole","oral","vaginal yeast infection (vulvovaginal candidiasis) or candidal balanitis: adult",["fluc","flucspc"],
  fixed_dose="Adults: 150 mg as a single dose (MSF: only if local treatment fails; SmPC).",frequency="single dose",min_age_years=18,
  strengths=FS,contraindications=FC,warnings=FW+["MSF: use oral fluconazole only if local treatment fails (see clotrimazole_vaginal).",
  "Recurrent vaginal candidiasis (4 or more episodes a year, SmPC): 150 mg on days 1, 4 and 7, then 150 mg once weekly for 6 months."],
  avoid_in_pregnancy=True,
  field_notes=["Both sources print 150 mg single dose, but the SmPC row was read with an unclear table layout ('doesn't clearly show which row it applies to') and MSF prints it only as a remark -> Provisional; a vetter who reads the SmPC row cleanly could make this Verified."])
CW=["Cryptococcal meningitis is normally treated FIRST with amphotericin B and/or flucytosine (hospital medicines); MSF fluconazole doses are for after or alongside them. Fluconazole alone is weaker (writer adaptation of MSF table structure; MSF prints no fluconazole-alone regimen).",
"Secondary prophylaxis (maintenance after treatment): see the alternative dose."]
E("fluconazole_cryptococcal_child","Fluconazole","oral","cryptococcal meningitis (with or after amphotericin B / flucytosine): child 1 month to 17 years",["fluc","flucspc"],
  dose_mg_per_kg=[12,12],frequency="once daily",max_single_dose_mg=800,max_daily_mg=800,min_age_years=0.083,max_age_years=17.99,
  duration="12 mg/kg for 1 week (after amphotericin B + flucytosine) or 2 weeks (in combination with amphotericin B or flucytosine), then 6 to 12 mg/kg once daily for 8 weeks (MSF)",
  strengths=FS,contraindications=FC,warnings=FW+CW,avoid_in_pregnancy=True,
  seek_help=["Headache with fever, stiff neck, confusion or fits: meningitis - hospital care needed (writer adaptation)."],
  alternative_doses=[ALT("MSF consolidation (next 8 weeks)","after the first 1 or 2 weeks",U["fluc"],"then 6 to 12 mg/kg once daily for 8 weeks; max. 800 mg once daily (MSF)"+PA,dose_mg_per_kg=[6,12],frequency="once daily",max_single_dose_mg=800,max_daily_mg=800,duration="8 weeks",min_age_years=0.083,max_age_years=17.99),
    ALT("MSF secondary prophylaxis","after treatment, as long as required",U["fluc"],"Secondary prophylaxis of cryptococcal infections: child 6 mg/kg once daily (max. 200 mg), as long as required (MSF)"+PA,dose_mg_per_kg=[6,6],frequency="once daily",max_single_dose_mg=200,max_daily_mg=200,duration="as long as required",min_age_years=0.083,max_age_years=17.99),
    ALT("SmPC cryptococcal meningitis (28 days to 11 years)","same use",U["flucspc"],"Invasive candidiasis and cryptococcal meningitis 28 days-11 years: 6-12 mg/kg once daily depending on severity; maintenance 6 mg/kg; maximum 400 mg daily (SmPC)"+PA,dose_mg_per_kg=[6,12],frequency="once daily",max_single_dose_mg=400,max_daily_mg=400,min_age_years=0.077,max_age_years=11.99)],
  disagreements=["MSF caps at 800 mg once daily; SmPC child maximum 400 mg daily. MSF starts 12 mg/kg; SmPC 6-12 mg/kg by severity. Same use; the SmPC cap is the lower (stricter) cap for the same use - both shown."],
  field_notes=FN+["Newborn cryptococcal: no fetched line - not covered."])
E("fluconazole_cryptococcal_adult","Fluconazole","oral","cryptococcal meningitis (with or after amphotericin B / flucytosine): adult",["fluc","flucspc"],
  fixed_dose="Adults: 1200 mg once daily for 1 week (after amphotericin B + flucytosine) or 2 weeks (with amphotericin B or flucytosine), then 800 mg once daily for 8 weeks (MSF).",
  frequency="once daily",min_age_years=18,duration="1 or 2 weeks, then 8 weeks (MSF)",strengths=FS,contraindications=FC,warnings=FW+CW,avoid_in_pregnancy=True,
  seek_help=["Headache with fever, stiff neck, confusion or fits: meningitis - hospital care needed (writer adaptation)."],
  alternative_doses=[ALT("MSF secondary prophylaxis","after treatment, as long as required",U["fluc"],"Secondary prophylaxis: adult 200 mg once daily, as long as required (MSF)"+PA,fixed_dose="Adults: 200 mg once daily, as long as required (MSF).",frequency="once daily",min_age_years=18),
    ALT("SmPC adult","same use",U["flucspc"],"Cryptococcal meningitis 400 mg day 1 then 200-400 mg once daily, usually at least 6-8 weeks; up to 800 mg daily in life-threatening infection; maintenance 200 mg once daily (SmPC)"+PA,fixed_dose="Adults: 400 mg on day 1, then 200 to 400 mg once daily for usually at least 6-8 weeks (up to 800 mg daily in life-threatening infection); maintenance 200 mg once daily (SmPC).",frequency="once daily",min_age_years=18)],
  disagreements=["MSF 1200 mg then 800 mg; SmPC 400 mg then 200-400 mg (up to 800 mg). Same use, very different amounts; MSF's regimen is tied to amphotericin B / flucytosine. Both shown, not ranked."],
  field_notes=list(FN))

# ---------------- Nifedipine
E("nifedipine_severe_hypertension_pregnancy","Nifedipine","oral (immediate-release)","severe high blood pressure in pregnancy or after birth (systolic 160 or more or diastolic 110 or more): pregnant or postpartum woman",["uihc","nsw"],
  fixed_dose="Pregnant or postpartum woman: immediate-release nifedipine 10 mg by mouth; if BP still 160/110 or more after 20 minutes give 20 mg; if still high after another 20 minutes give 20 mg; then move to another antihypertensive (UIHC, adapted from ACOG).",
  frequency="up to 3 doses, 20 minutes apart",duration="acute treatment only",pregnancy_only=True,
  warnings=["Swallow the IMMEDIATE-RELEASE tablet or capsule: 'Administer orally and do not puncture or otherwise administer sublingually' (UIHC). Slow-release (SR) nifedipine is for ongoing control, not this emergency step (NSW RHW).",
   "Targets differ: UIHC goal SBP 140-150 and DBP 90-100; NSW RHW 'Aim to reduce SBP to <=160 mmHg and DBP to <=110 mmHg', lower target <=150/95 may be considered, not below 120/80. Live MSF entries: diastolic must not go below 90 mmHg (see hydralazine_severe_hypertension_pregnancy).",
   "Adverse effects: maternal hypotension and fast heart rate (UIHC). Get help if SBP below 110, DBP below 70, pulse over 120 or under 60 (UIHC).",
   "Check BP every 5-15 minutes until stable (NSW RHW); repeat BP at 20 minutes (UIHC). Onset 10 min, peak 30 min, lasts 4-8 hours (UIHC); onset 30-45 min (NSW RHW).",
   "Give magnesium sulfate for severe pre-eclampsia/eclampsia (see magnesium_sulfate_eclampsia). NSW RHW prefers IV labetalol; oral IR nifedipine is 'an alternative option'.",
   "Postpartum: UIHC clinic use is limited to 6 weeks or less after birth."],
  seek_help=["Severe hypertension in pregnancy is an emergency: deliver care at a hospital if at all possible; headache, vision changes, fits or pain under the ribs mean severe pre-eclampsia (writer adaptation)."],
  alternative_doses=[ALT("NSW RHW (Australia)","same use; different steps",U["nsw"],"Oral Nifedipine (immediate release): '10-20mg, up to max of 40mg'; 'Repeat after 45 minutes if required' (NSW RHW CLIN112)"+EX,
     fixed_dose="Pregnant or postpartum woman: immediate-release nifedipine 10 to 20 mg by mouth; repeat after 45 minutes if required; maximum 40 mg (NSW RHW; no time window printed for the maximum).",frequency="repeat after 45 minutes if required")],
  disagreements=["UIHC/ACOG: 10 mg, then 20 mg, then 20 mg at 20-minute steps (up to 50 mg in about 40 minutes), then change drug. NSW RHW: 10-20 mg, repeat after 45 minutes, max 40 mg. Same use; NSW total (40 mg) is the lower maximum; neither ranked - interval and step sizes differ."],
  field_notes=["Two publishers (UIHC Tier 2 hospital guideline adapted from ACOG; NSW Health hospital rule Tier 1) give different schedules -> Provisional.","pregnancy_only: both sources are for pregnancy and the postpartum period.","No WHO, NICE or MSF dose opened: NICE NG133 prints no dose in the search; MSF ONC 4.5 does not mention nifedipine (opened 2026-12-23)."])

# ---------------- Vitamin K1 rodenticide
KW=["Give ONLY after the clotting test (INR/prothrombin time) shows the blood is too thin, or for bleeding: EPA 'not recommended empirically after ingestion' (early vitamin K1 can hide how serious the poisoning is); Quebec 'Do not give vitamin K prophylactically if the INR is normal'.",
"Writer adaptation for the homestead: without an INR test, watch for bleeding signs (gums, nose, blood in urine or stool, big bruises) for the days after a swallowed rat poison; onset 48-72 hours (Quebec).",
"Must be vitamin K1 (phytonadione/phytomenadione): 'Neither vitamin K3 (menadione, Hykinone) nor vitamin K4 (menadiol) is an antidote' (EPA).",
"Long-acting (superwarfarin, e.g. brodifacoum) poisoning can need treatment for weeks to months - EPA 'as long as 3 or 4 months'; Quebec 'several weeks', stop when INR stable 48 hours.",
"By mouth is preferred (EPA, Quebec). IM/SC: hematoma risk (EPA), SC no longer recommended, IM generally not recommended (Quebec). IV only if critically ill: 'Anaphylactoid reactions resulting in death have been reported via the IV route' (EPA); slow IV diluted in 10 mL at max 1 mg/min, never direct IV push (Quebec).",
"Active bleeding also needs fresh frozen plasma or whole blood (EPA) - hospital care."]
KH=["Any bleeding after swallowing rat or mouse poison: get help (EPA: plasma or whole blood)."]
E("vitamin_k_rodenticide_child","vitamin K","oral","anticoagulant rat poison (warfarin or superwarfarin rodenticide) with prolonged clotting test or bleeding: child",["epa","qc"],
  dose_mg_per_kg=[0.4,0.4],frequency="2 to 4 times a day",min_age_years=0.083,max_age_years=17.99,duration="until clotting test is normal and stable; weeks to months for superwarfarins (EPA, Quebec)",
  warnings=KW,seek_help=KH,contraindications=[],
  alternative_doses=[ALT("EPA child fixed dose","same use; fixed instead of mg/kg",U["epa"],"children 5-10 mg (or 0.4 mg/kg/dose) orally 2-4 times per day (EPA)"+EX,fixed_dose="Child: 5 to 10 mg by mouth, 2 to 4 times a day (EPA).",frequency="2 to 4 times a day",min_age_years=0.083,max_age_years=17.99),
    ALT("Quebec antidote guide, no active bleeding","no bleeding; INR 1.5 or more",U["qc"],"Paediatric, no active bleeding, not on warfarin: '1 to 5 mg PO' (Quebec)"+PA,fixed_dose="Child: 1 to 5 mg by mouth, repeat as needed by INR (Quebec).",frequency="repeat as needed",min_age_years=0.083,max_age_years=17.99),
    ALT("Quebec antidote guide, active bleeding (IV)","active bleeding, IV only with trained staff",U["qc"],"Paediatric, active bleeding: '1 to 5 mg slow IV over 30 minutes' (Quebec)"+PA,fixed_dose="Child with active bleeding: 1 to 5 mg slow IV over 30 minutes, max rate 1 mg/min (Quebec).",frequency="repeat by INR every 6-8 hours",min_age_years=0.083,max_age_years=17.99)],
  disagreements=["EPA child 0.4 mg/kg or 5-10 mg per dose, 2-4 times a day (for rodenticides); Quebec child 1-5 mg PO or slow IV (written for warfarin/no-bleeding generally). Same use broadly; Quebec's amount is lower. EPA adds that second-generation agents may need large doses (100-400 mg initially; not split by age). Both shown, not ranked.",
   "EPA's two child forms diverge with weight: 0.4 mg/kg per dose passes the 10 mg top of the EPA fixed child dose (5-10 mg) above 25 kg (calculator arithmetic: 0.4 x 25 = 10). No child maximum is printed; both shown."],
  field_notes=["Two publishers (US EPA, Quebec poison centre), doses differ -> Provisional.","Age edges 0.083 / 17.99 are writer choices (sources say 'children'/'paediatric'). No child maximum printed.","Name 'vitamin K' matches the live newborn entry (alternative names phytonadione, phytomenadione, vitamin K1)."])
E("vitamin_k_rodenticide_adult","vitamin K","oral","anticoagulant rat poison (warfarin or superwarfarin rodenticide) with prolonged clotting test or bleeding: adult",["epa","qc"],
  fixed_dose="Adults: 10 to 50 mg by mouth, 2 to 4 times a day (EPA).",frequency="2 to 4 times a day",min_age_years=18,
  duration="until clotting test is normal and stable; weeks to months for superwarfarins (EPA, Quebec)",warnings=KW,seek_help=KH,
  alternative_doses=[ALT("EPA large initial dose, second-generation (superwarfarin)","large superwarfarin ingestion",U["epa"],"large doses (100 mg to 400 mg initially) may be needed for second-generation agents, for weeks to months (EPA)"+EX,fixed_dose="Adults, second-generation (superwarfarin) agents: 100 mg to 400 mg initially may be needed, for weeks to months (EPA).",frequency="2 to 4 times a day",min_age_years=18),
    ALT("Quebec antidote guide, no active bleeding","no bleeding; INR 1.5 or more",U["qc"],"Adults, no active bleeding, not on warfarin: '2.5 to 10 mg PO'; 'Some patients have received up to 125 mg/day'; 70 kg person 'At least 100 mg' over 24 hours (Quebec)"+PA,fixed_dose="Adults: 2.5 to 10 mg by mouth, repeat as needed by INR (Quebec). Quebec also prints 'Some patients have received up to 125 mg/day' and, for a 70 kg person, 'At least 100 mg' over 24 hours (context of that line unclear in the fetch).",frequency="repeat as needed",min_age_years=18),
    ALT("Quebec antidote guide, active bleeding (IV)","active bleeding, IV only with trained staff",U["qc"],"Adults, active bleeding: '5 to 10 mg slow IV over 30 minutes' (Quebec)"+PA,fixed_dose="Adults with active bleeding: 5 to 10 mg slow IV over 30 minutes, max rate 1 mg/min (Quebec).",frequency="repeat by INR every 6-8 hours",min_age_years=18)],
  disagreements=["EPA adult 10-50 mg PO 2-4 times a day (100-400 mg initially for superwarfarins); Quebec 2.5-10 mg PO, up to 125 mg/day reported, 'at least 100 mg' per 24 h for 70 kg. Same use; amounts differ widely - both shown, not ranked."],
  contraindications=["Pregnancy: 'Safety has not been established' but use if expected toxic effects pose a significant risk (Quebec) - not an avoid."],
  field_notes=["Two publishers, doses differ -> Provisional."])

# ---------------- B12
BW=["Pregnant, or numbness/tingling/weak legs/memory problems (neurological symptoms): the NHS guideline refers to a haematologist - get help.",
"Check blood count and reticulocytes 7-10 days after starting and after 8 weeks; iron and folate after 8 weeks (NHS SWL). Nerve symptoms begin to improve within a week; full recovery 6 weeks to 3 months.",
"Writer adaptation: do not give folic acid alone to someone who may be B12 deficient (live folic_acid entry: 'can hide B12 deficiency')."]
E("hydroxocobalamin_b12_deficiency_adult","Hydroxocobalamin","IM","vitamin B12 deficiency (pernicious anaemia or low B12) without nerve symptoms: adult",["b12"],
  fixed_dose="Adults: 1 mg IM 3 times a week for 2 weeks, then 1 mg every 2-3 months for life if not diet related; diet related: 1 mg twice a year (NHS SWL).",
  frequency="3 times a week",duration="2 weeks, then maintenance",min_age_years=18,adult_dose_mg=1,warnings=BW,
  seek_help=["Nerve symptoms (numbness, tingling, unsteady walking, memory change) or pregnancy: get help (NHS SWL refers to haematology)."],
  alternative_doses=[ALT("with nerve (neurological) symptoms","neurological involvement",U["b12"],"'IM hydroxocobalamin 1 mg once daily on alternate days until no further improvement. Review after 3 weeks.' then 'IM hydroxocobalamin 1 mg every 2 months for life.' (NHS SWL)"+EX,
      fixed_dose="Adults with nerve symptoms: 1 mg IM on alternate days until no further improvement (review after 3 weeks), then 1 mg every 2 months for life (NHS SWL).",frequency="every other day",min_age_years=18)],
  field_notes=["Single source -> Provisional.","No child dose on the opened page - GAP.","Owner rule note: frequency '3 times a week' gives doses_per_day None in the calculator (fixed dose; arithmetic not needed)."])
E("cyanocobalamin_b12_diet_adult","Cyanocobalamin","oral","vitamin B12 deficiency from diet (e.g. vegan) or maintenance: adult",["b12"],
  fixed_dose="Adults: cyanocobalamin tablets 50 to 150 micrograms daily, between meals (NHS SWL).",frequency="once daily",min_age_years=18,
  warnings=BW+["Writer adaptation: tablets suit diet-caused deficiency; absorption problems (pernicious anaemia) need injections (see hydroxocobalamin_b12_deficiency_adult)."],
  field_notes=["Single source -> Provisional.","adult_dose_mg left null: the dose is in micrograms (0.05-0.15 mg)."])

json.dump(OUT,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"round7.json"),"w"),indent=1,ensure_ascii=False)
print(len(OUT),"entries")
