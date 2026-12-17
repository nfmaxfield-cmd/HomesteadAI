import json
D="2026-12-17"
EX=" [fetch-tool excerpt; fetch tool returns a model summary, not raw page text]"
PA=" [fetch-tool PARAPHRASE of the page, not verbatim; vetters re-open]"
def src(name,url,quote,tier=1):
    return {"source":name,"url":url,"quote":quote,"tier":tier,"date":D}
U={
"shig":"https://medicalguidelines.msf.org/en/viewport/CG/english/shigellosis-16689596.html",
"cyst":"https://medicalguidelines.msf.org/en/viewport/CG/english/acute-cystitis-18482337.html",
"pyelo":"https://medicalguidelines.msf.org/en/viewport/CG/english/acute-pyelonephritis-18481483.html",
"nice_uti":"https://www.nice.org.uk:443/guidance/ng109/resources/urinary-tract-infection-lower-antimicrobial-prescribing-pdf-66141546350533",
"cell":"https://medicalguidelines.msf.org/en/viewport/CG/english/erysipelas-and-cellulitis-16689672.html",
"bites":"https://nice.org.uk/guidance/ng184/resources/human-and-animal-bites-antimicrobial-prescribing-pdf-66142021681861",
"burns":"https://medicalguidelines.msf.org/en/viewport/CG/english/burns-18482397.html",
"tula":"https://www.cdc.gov/tularemia/hcp/clinical-care/",
"onc449":"https://medicalguidelines.msf.org/sites/default/files/pdf/guideline-449-en.pdf",
"onc114":"https://medicalguidelines.msf.org/en/viewport/ONC/english/11-4-postpartum-complications-51418102.html",
"dent":"https://medicalguidelines.msf.org/en/viewport/CG/english/dental-infections-18482435.html",
"tet":"https://medicalguidelines.msf.org/en/viewport/CG/english/tetanus-16689919.html",
"eye":"https://moorfields.nhs.uk/for-health-professionals/common-eye-condition-management/corneal-abrasions",
"nema":"https://medicalguidelines.msf.org/en/viewport/CG/english/nematode-infections-16689807.html",
"sth":"https://www.cdc.gov/sth/hcp/clinical-care/index.html",
"trich":"https://www.cdc.gov/trichinellosis/hcp/clinical-care/",
"imp":"https://medicalguidelines.msf.org/en/viewport/CG/english/impetigo-16689666.html",
"fung":"https://medicalguidelines.msf.org/en/viewport/CG/english/superficial-fungal-infections-16689659.html",
"lepto":"https://medicalguidelines.msf.org/en/viewport/CG/english/leptospirosis-16689941.html",
"typh":"https://medicalguidelines.msf.org/en/viewport/CG/english/enteric-typhoid-and-paratyphoid-fevers-16689926.html",
"hepa":"https://www.cdc.gov/hepatitis-a/hcp/clinical-care/",
}
S={
"shig":src("MSF Clinical guidelines, Shigellosis (page undated, (c) 2026; refs 2018)",U["shig"],"Second-line (resistance, contra-indication to ciprofloxacin, or no improvement within 48 hours): azithromycin PO for 5 days: Children: one dose of 12 mg/kg on D1 then 6 mg/kg once daily from D2 to D5; Adults: one dose of 500 mg on D1 then 250 mg once daily from D2 to D5. Cefixime PO for 5 days: Children: 8 mg/kg once daily (max. 400 mg daily); Adults: 400 mg once daily. Ceftriaxone IM for 3 days (severe infection and/or oral not possible; in pregnant women): Children: 50 to 100 mg/kg once daily (max. 1 g daily); Adults: 1 to 2 g once daily. Ciprofloxacin should be avoided in pregnant women."+EX),
"cyst":src("MSF Clinical guidelines, Acute cystitis (last updated July 2021)",U["cyst"],"Girls aged 2 years and older: cefixime PO: 8 mg/kg once daily for 3 days, or amoxicillin/clavulanic acid PO (dose expressed in amoxicillin): 12.5 mg/kg 2 times daily for 3 days. Young non-pregnant women, treatment failure or recurrent cystitis: ciprofloxacin PO: 500 mg 2 times daily for 3 days. Pregnant or lactating women: fosfomycin-trometamol 3 g single dose; nitrofurantoin (contraindicated in the last month of pregnancy) 100 mg 3 times daily for 7 days; cefixime PO: 200 mg 2 times daily for 5 days."+EX),
"pyelo":src("MSF Clinical guidelines, Acute pyelonephritis (page undated, (c) 2026)",U["pyelo"],"Children 1 month and older: ceftriaxone IM or slow IV 50 mg/kg once daily for at least 3 days until improvement, then amoxicillin/clavulanic acid PO to complete 10 days: under 40 kg 25 mg/kg 2 times daily; 40 kg and over 2000 mg daily (ratio 8:1) or 1750 mg daily (ratio 7:1). Adults, uncomplicated (outpatient): ceftriaxone 1 g IM single dose or gentamicin 5 mg/kg IM single dose + ciprofloxacin PO 500 mg 2 times daily for 7 days; or amoxicillin/clavulanic acid PO 10-14 days; or cefixime PO 200 mg 2 times daily or 400 mg once daily for 10-14 days. Admitted: ceftriaxone IV 1 g once daily at least 3 days (+ gentamicin 5 mg/kg once daily 3 days if sepsis). Pregnant women: at risk of complications, admit."+PA),
"nice_uti":src("NICE NG109 Urinary tract infection (lower): antimicrobial prescribing (Oct 2018, updated May 2022)",U["nice_uti"],"Non-pregnant women 16+: trimethoprim 200 mg twice a day for 3 days. Men 16+: trimethoprim 200 mg twice a day for 7 days. Pregnant women 12+: nitrofurantoin first; second choice amoxicillin 500 mg three times a day for 7 days (only if culture shows susceptibility) or cefalexin 500 mg twice a day for 7 days; trimethoprim 'was not recommended because it is contraindicated in pregnancy' (first-trimester teratogenic risk). Under 16, 3 days: trimethoprim 3-5 months 4 mg/kg (max 200 mg per dose) or 25 mg twice a day; 6 months-5 years 4 mg/kg (max 200 mg) or 50 mg twice a day; 6-11 years 4 mg/kg (max 200 mg) or 100 mg twice a day; 12-15 years 200 mg twice a day. Cefalexin 3 days: 3-11 months 12.5 mg/kg or 125 mg twice a day; 1-4 years 12.5 mg/kg twice a day or 125 mg three times a day; 5-11 years 12.5 mg/kg twice a day or 250 mg three times a day; 12-15 years 500 mg twice a day. Under 3 months: refer, IV antibiotics."+PA),
"cell":src("MSF Clinical guidelines, Erysipelas and cellulitis (last updated Oct 2020)",U["cell"],"Outpatient, 7 to 10 days: amoxicillin/clavulanic acid (dose expressed as amoxicillin): Children < 40 kg: 25 mg/kg 2 times daily; Ratio 8:1: 2000 mg daily (2 tablets of 500/62.5 mg 2 times daily); Ratio 7:1: 1750 mg daily (1 tablet of 875/125 mg 2 times daily). In the event of worsening clinical signs after 48 hours of antibiotic treatment, consider IV route. Avoid NSAIDs that may increase the risk of necrotising fasciitis."+EX),
"bites":src("NICE NG184 Human and animal bites: antimicrobial prescribing (Nov 2020)",U["bites"],"Adults: penicillin allergy or co-amoxiclav unsuitable: Doxycycline: 200 mg on first day, then 100 mg or 200 mg daily; with Metronidazole: 400 mg three times a day (ages 12 to 17 same as adults). Children under 12 if co-amoxiclav unsuitable (off-label) co-trimoxazole: 6 weeks to 5 months: 120 mg or 24 mg/kg twice a day; 6 months to 5 years: 240 mg or 24 mg/kg twice a day; 6 years to 11 years: 480 mg or 24 mg/kg twice a day. Course length for prophylaxis (3 days) and treatment (5 days). Pregnancy alternatives: Seek specialist advice. Tetracyclines: They should not be given to pregnant or breastfeeding women. Clindamycin and clarithromycin not in the guideline."+EX),
"burns":src("MSF Clinical guidelines, Burns (last updated Aug 2022)",U["burns"],"In the event of systemic infection, start empiric antibiotherapy: cefazolin IV Children > 1 month: 25 mg/kg every 8 hours; Adults : 2 g every 8 hours + ciprofloxacin PO Children > 1 month: 15 mg/kg 2 times daily; Adults: 500 mg 3 times daily. Do not administer antibiotherapy in the absence of systemic infection. No duration given."+EX),
"tula":src("CDC Clinical Care of Tularemia (updated 16 Jan 2026)",U["tula"],"Adults (18+): ciprofloxacin 400 mg IV every 8 h or 750 mg PO every 12 h, 10 days; levofloxacin 750 mg IV or PO every 24 h, 10 days; gentamicin 6 mg/kg IV or IM every 24 h, 10 days; doxycycline 200 mg loading dose then 100 mg IV or PO every 12 h, 14-21 days. Children 1 month to 17 years: ciprofloxacin 10 mg/kg IV every 8-12 h (max 400 mg/dose) or 15 mg/kg PO every 8-12 h (max 500 mg/dose every 8 h or 750 mg/dose every 12 h), 10 days; levofloxacin under 5 y 10 mg/kg every 12 h (max 375 mg/dose), 5 y and over 10 mg/kg every 24 h (max 750 mg/dose), 10 days; gentamicin 5-7.5 mg/kg IV or IM every 24 h (by age; up to 9.5 mg/kg with levels), 10 days; doxycycline 4.4 mg/kg loading (max 200 mg) then 2.2 mg/kg every 12 h (max 100 mg/dose), 14-21 days. Doxycycline alone not for severe infection or delays over 2 weeks. Regimens may need adjustment for pregnancy (no specific doses)."+PA),
"onc449":src("MSF Essential obstetric and newborn care, 2019 ed., ch. 2.1.3 p.30 (septic abortion)",U["onc449"],"In the event of septic abortion (fever, abdominal pain, tender uterus, foul-smelling discharge): amoxicillin/clavulanic acid IV (dose expressed in amoxicillin): 1 g every 8 hours + gentamicin IM: 5 mg/kg once daily, or ampicillin IV: 2 g every 8 hours + metronidazole IV: 500 mg every 8 hours + gentamicin IM: 5 mg/kg once daily. Continue until the fever disappears (at least 48 hours), then change to amoxicillin/clavulanic acid PO to complete 5 days: Ratio 8:1: 3000 mg daily (= 2 tablets of 500/62.5 mg 3 times daily) or Ratio 7:1: 2625 mg daily (= 1 tablet of 875/125 mg 3 times daily); or amoxicillin PO 1 g 3 times daily + metronidazole PO 500 mg 3 times daily, 5 days. Infected perforated uterus or peritonitis: treat for 10 days."+EX),
"onc114":src("MSF Essential obstetric and newborn care (online), 11.4 Postpartum complications (page undated, (c) 2026)",U["onc114"],"Endometritis/salpingitis: amoxicillin/clavulanic acid IV (dose expressed in amoxicillin): 1 g every 8 hours + gentamicin IM: 5 mg/kg once daily, or ampicillin IV: 2 g every 8 hours + metronidazole IV: 500 mg every 8 hours + gentamicin IM: 5 mg/kg once daily. Continue this treatment 48 hours after resolution of fever and other clinical signs. For early, minor forms (no fever, minor pain), outpatient treatment is possible with amoxicillin/clavulanic acid PO for 5 to 7 days: Ratio 8:1: 3000 mg daily (2 tablets of 500/62.5 mg 3 times daily); Ratio 7:1: 2625 mg daily (1 tablet of 875/125 mg 3 times daily). Retained placenta: amoxicillin PO: 1 g 3 times daily + metronidazole PO: 500 mg 3 times daily, 5 days."+EX),
"dent":src("MSF Clinical guidelines, Dental infections (page undated, (c) 2026)",U["dent"],"Localised dental abscess: Treatment is only surgical (no antibiotic). Dento-alveolar abscess: incision and drainage or extraction, then amoxicillin PO for 5 days: children 25 mg/kg 2 times daily, adults 1 g 2 times daily; if the procedure must be delayed, start antibiotics first. No improvement 48-72 h after the procedure: same antibiotic, redo the procedure. Penicillin allergy not covered."+PA),
"tet":src("MSF Clinical guidelines, Tetanus (last updated Aug 2022)",U["tet"],"metronidazole IV infusion (30 minutes; 60 minutes in neonates) for 7 days: Neonates 0 to 7 days: 15 mg/kg on D1 then, after 24 hours, 7.5 mg/kg every 12 hours; 8 days to < 1 month (< 2 kg): same doses; 8 days to < 1 month (>= 2 kg): 15 mg/kg every 12 hours; Children 1 month and over: 10 mg/kg every 8 hours (max. 1500 mg daily); Adults: 500 mg every 8 hours. Alternative: clindamycin IV 7 days."+EX),
"eye":src("Moorfields Eye Hospital NHS Foundation Trust, Corneal abrasions - health professionals (last updated Nov 2017)",U["eye"],"Instil chloramphenicol ointment 1% stat. Oc chloramphenicol qds for 5 days after removal of pad or immediately in patients not padded. Double eye pad ... 12 - 24 hours. Advise oral analgesia, ibuprofen based if able to tolerate. Beware the possibility of a corneal ulcer in contact lens wearers, especially those who wear soft lenses."+EX,2),
"nema":src("MSF Clinical guidelines, Nematode infections (page undated, (c) 2026)",U["nema"],"Trichuriasis: albendazole PO for 3 days: 400 mg once daily children over 6 months and adults; 200 mg once daily children under 10 kg; or mebendazole PO 3 days as for ascariasis (100 mg 2 times daily; 50 mg 2 times daily children over 6 months under 10 kg). A single dose of albendazole or mebendazole is often insufficient. Enterobiasis: mebendazole single dose 100 mg (50 mg under 10 kg), repeat after 2-4 weeks. Trichinellosis 10 to 15 days: albendazole 5 mg/kg 2 times daily children over 2 years, 400 mg 2 times daily adults; or mebendazole 2.5 mg/kg 2 times daily children over 2 years, 200 mg 2 times daily adults; add prednisolone PO 0.5 to 1 mg/kg once daily for the duration of treatment. Strongyloidiasis: ivermectin 200 micrograms/kg single dose, children over 15 kg and adults."+PA),
"sth":src("CDC Clinical Care of Soil-transmitted Helminths (June 2024)",U["sth"],"Whipworm: Albendazole: 400 mg orally once daily for 3 days. Take on an empty stomach. Mebendazole: 100 mg orally twice a day for 3 days. Ivermectin: 200 mcg/kg/day orally for 3 days. Take with water on an empty stomach. (Albendazole and ivermectin not FDA-approved for whipworm.) Ascariasis/hookworm: mebendazole 100 mg orally twice daily for 3 days or 500 mg orally once. Dosage guidelines are the same for adults and children. There are limited data in children under 2 years old (mebendazole). The safe use of ivermectin in children weighing less than 15 kg (33 lbs) is unclear. The safety of albendazole in children less than 6 years old is not certain. Pregnancy category C; WHO allows albendazole and mebendazole in 2nd and 3rd trimesters in mass campaigns and excludes pregnant women from ivermectin campaigns."+EX),
"trich":src("CDC Clinical Care of Trichinellosis (Mar 2024)",U["trich"],"Albendazole: Adult and pediatric dose: 400 mg twice a day by mouth for 8 - 14 days. Mebendazole: 200-400 mg three times a day for 3 days, then 400-500 mg three times a day for 10 days (adult and pediatric). Steroids sometimes required in more severe cases (no dose). Albendazole not approved under 2; not approved in pregnancy (category C). Longer courses: serial blood counts for bone marrow suppression."+PA),
"imp":src("MSF Clinical guidelines, Impetigo (page undated, (c) 2026)",U["imp"],"2% mupirocin ointment: one application 3 times daily for 7 days. Reassess after 3 days."+EX),
"fung":src("MSF Clinical guidelines, Superficial fungal infections (page undated, (c) 2026)",U["fung"],"miconazole 2% cream, one application 2 times daily for 2 to 4 weeks (skin folds); body ringworm 2 to 4 weeks or for 2 weeks after clinical resolution; scalp local 2 times daily 2 weeks or longer. Scalp ringworm: griseofulvin PO for 6 weeks minimum (up to 8 to 12 weeks): children 1 to 12 years: 10 to 20 mg/kg once daily (max. 500 mg daily); children 12 and older and adults: 500 mg to 1 g once daily, depending on severity. Itraconazole: children 3 to 5 mg/kg once daily for 4 to 6 weeks (max. 200 mg daily); adults 200 mg once daily for 2 to 4 weeks. Pregnancy and breastfeeding: oral antifungals are contraindicated; use topical treatment."+EX),
"lepto":src("MSF Clinical guidelines, Leptospirosis (last updated Oct 2022)",U["lepto"],"Mild form: doxycycline 7 days (children < 45 kg 2-2.2 mg/kg max 100 mg 2 times daily; adults 100 mg 2 times daily). Alternative, particularly in pregnant women: azithromycin PO 3 days: children 10 mg/kg (max. 500 mg) D1 then 5 mg/kg (max. 250 mg) D2 and D3; adults 1 g D1 then 500 mg D2 and D3. If not available: amoxicillin PO 7 days: children 25 mg/kg (max. 1 g) 2 times daily; adults 1 g 2 times daily. Severe form: ceftriaxone IV 7 days once daily: children 80 to 100 mg/kg (max. 2 g); adults 2 g. Or benzylpenicillin IV 7 days: children 50 000 IU (30 mg)/kg (max. 2 MIU or 1200 mg) every 6 hours; adults 1 to 2 MIU (600 to 1200 mg) every 6 hours. Aspirin contraindicated. Watch for Jarisch-Herxheimer reaction 2 hours after first dose. No antibiotic prophylaxis listed."+PA),
"typh":src("MSF Clinical guidelines, Enteric (typhoid and paratyphoid) fevers (last updated Mar 2024)",U["typh"],"Cefixime PO for 10 to 14 days (except for third-generation cephalosporin resistance and XDR cases): Children: 10 mg/kg (max. 200 mg) 2 times daily; Adults: 200 mg 2 times daily. Alternatives only if recent regional data show susceptibility: amoxicillin PO for 14 days: Children: 30 mg/kg (max. 1 g) 3 times daily; Adults: 1 g 3 times daily. Co-trimoxazole PO for 14 days: Children: 20 mg SMX + 4 mg TMP/kg (max. 800 mg SMX + 160 mg TMP) 2 times daily; Adults: 800 mg SMX + 160 mg TMP 2 times daily."+EX),
"hepa":src("CDC Clinical Care of Hepatitis A (updated Jan 2025, reviewed Oct 2026)",U["hepa"],"a dose of single-antigen hepatitis A vaccine should be administered as soon as possible within 2 weeks of exposure (unvaccinated people 12 months and older). Immune globulin must be given within 2 weeks after exposure for maximum protection; PEP dose of GamaSTAN S/D is 0.1 mL/kg. Immunocompromised or chronic liver disease: receive both immune globulin and hepatitis A vaccine simultaneously (different sites). Pregnancy: There has been no observed increase in maternal or infant adverse events. Twinrix not recommended for PEP."+PA),
}
def Q(k): return S[k]["quote"]
DOX_PREG="Tetracyclines: 'They should not be given to pregnant or breastfeeding women' (NICE NG184)."
CIPRO_PREG="Ciprofloxacin should be avoided in pregnant women (MSF Shigellosis page; there it may be used if ceftriaxone is not available)."
BASE=dict(alternative_names=[],dose_mg_per_kg=None,frequency=None,max_single_dose_mg=None,max_daily_mg=None,max_daily_mg_per_kg=None,
 min_age_years=None,max_age_years=None,min_weight_kg=None,max_weight_kg=None,newborn_ok=False,adult_dose_mg=None,adult_dose=None,fixed_dose=None,
 duration=None,strengths=[],contraindications=[],warnings=[],seek_help=[],sources=[],disagreements=[],status="Provisional",alternative_doses=[],field_notes=[])
NAMES={"Azithromycin":["Zithromax"],"Ceftriaxone":["Rocephin"],"Ciprofloxacin":["Cipro","Ciproxin"],"Cefalexin":["cephalexin","Keflex"],
"Co-trimoxazole":["trimethoprim-sulfamethoxazole","TMP-SMX","sulfamethoxazole-trimethoprim","Bactrim","Septra"],"Metronidazole":["Flagyl"],
"Gentamicin":["Garamycin"],"Ampicillin":["Penbritin"],"Albendazole":["Zentel","Eskazole"],"Ivermectin":["Stromectol"],"prednisolone":["prednisone"],
"Amoxicillin-clavulanate":["co-amoxiclav","amoxicillin/clavulanic acid","Augmentin"],"Cefixime":["Suprax"],"Trimethoprim":[],"Mebendazole":["Vermox"],
"Doxycycline":[],"Levofloxacin":[],"Cefazolin":["cefazoline","Ancef"],"Amoxicillin":[],"Mupirocin":["Bactroban"],"Miconazole":[],"Griseofulvin":[],
"Itraconazole":[],"Benzylpenicillin":["penicillin G","crystalline penicillin"],"chloramphenicol eye ointment":["chloramphenicol"],
"hepatitis A vaccine":["HAV vaccine","Havrix","Vaqta"],"hepatitis A immune globulin":["immune globulin","GamaSTAN"]}
OUT=[]
def E(id,name,route,ind,srcs,**kw):
    e=dict(BASE); e.update(id=id,name=name,route=route,indication=ind,sources=[S[s] for s in srcs])
    e["alternative_names"]=list(NAMES.get(name,[]))
    for k in ("strengths","contraindications","warnings","seek_help","disagreements","alternative_doses","field_notes"): e[k]=list(kw.pop(k,[]))
    e.update(kw)
    if e["status"]=="Provisional" and len(srcs)==1: e["field_notes"].insert(0,"Single source -> Provisional.")
    e["field_notes"].append("Drafter round 6a 2026-12-17: alternative_names are writer knowledge, not read on a page.")
    OUT.append(e); return e
def ALT(label,when,url,quote,**kw):
    a=dict(label=label,when=when,dose_mg_per_kg=None,frequency=None,max_single_dose_mg=None,max_daily_mg=None,max_daily_mg_per_kg=None,duration=None,
           fixed_dose=None,source_url=url,quote=quote,min_age_years=None,max_age_years=None,min_weight_kg=None,max_weight_kg=None,covers_outside_main=False)
    a.update(kw); return a
CH="Child 1 month to 17 years: max_age 17.99 / min_age 0.083 are writer choices (source says only 'children'/'adults'). A source age would settle it; a design of experiment would not help."
INJ="An injection needs someone trained and sterile equipment; this is hospital-level care if at all possible."
CEF_IM="Ceftriaxone reconstituted with the lidocaine IM solvent must NEVER be given IV (MSF pyelonephritis and typhoid pages)."

# ---------------- SHIGELLOSIS
SH_W=["MSF second line: use if resistant, ciprofloxacin contra-indicated, or no improvement within 48 hours of ciprofloxacin. Give ORS; no anti-diarrhoeal medicines (see ciprofloxacin_shigellosis).", "Signs of serious illness: admit (MSF)."]
E("azithromycin_shigellosis","Azithromycin","oral","shigellosis (bloody diarrhoea; bacillary dysentery), second line: child 1 month to 17 years",["shig"],
  dose_mg_per_kg=[12,12],frequency="once daily",doses_per_day=[1,1],min_age_years=0.083,max_age_years=17.99,duration="5 days: 12 mg/kg on day 1, then 6 mg/kg once daily on days 2 to 5",
  fixed_dose=None,warnings=SH_W+["Main dose shown is DAY 1 (12 mg/kg). Days 2-5 are HALF that: 6 mg/kg once daily (alternative 'days 2 to 5')."],
  alternative_doses=[ALT("days 2 to 5 (MSF)","after the 12 mg/kg day-1 dose",U["shig"],"6 mg/kg once daily from D2 to D5"+EX,dose_mg_per_kg=[6,6],frequency="once daily",duration="days 2 to 5",min_age_years=0.083,max_age_years=17.99)],
  field_notes=[CH,"MSF gives no maximum dose for this use; none entered."])
E("azithromycin_shigellosis_adult","Azithromycin","oral","shigellosis (bloody diarrhoea; bacillary dysentery), second line: adults",["shig"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=18,adult_dose_mg=500,fixed_dose="Adults: 500 mg on day 1, then 250 mg once daily on days 2 to 5 (MSF).",duration="5 days",warnings=SH_W)
E("cefixime_shigellosis","Cefixime","oral","shigellosis (bloody diarrhoea; bacillary dysentery), second line: child 1 month to 17 years",["shig"],
  dose_mg_per_kg=[8,8],frequency="once daily",doses_per_day=[1,1],max_single_dose_mg=400,max_daily_mg=400,min_age_years=0.083,max_age_years=17.99,duration="5 days",
  warnings=SH_W,contraindications=["Allergy to cephalosporins (writer adaptation: standard class rule, not read on the opened page)."],field_notes=[CH,"max_single_dose_mg 400 = MSF 'max. 400 mg daily' with once-daily dosing (writer adaptation)."])
E("cefixime_shigellosis_adult","Cefixime","oral","shigellosis (bloody diarrhoea; bacillary dysentery), second line: adults",["shig"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=18,adult_dose_mg=400,fixed_dose="Adults: 400 mg once daily for 5 days (MSF).",duration="5 days",warnings=SH_W)
SHC_W=["MSF first line when the infection is severe and/or the person cannot take medicine by mouth, and for pregnant women (MSF).",CEF_IM,INJ]
E("ceftriaxone_shigellosis","Ceftriaxone","IM","shigellosis (bloody diarrhoea; bacillary dysentery), severe or cannot take by mouth: child 1 month to 17 years",["shig"],
  dose_mg_per_kg=[50,100],frequency="once daily",doses_per_day=[1,1],max_single_dose_mg=1000,max_daily_mg=1000,min_age_years=0.083,max_age_years=17.99,duration="3 days",warnings=SHC_W,
  disagreements=["Live entry ceftriaxone_severe_child is a different use (general severe infection); its dose may differ. This entry is MSF's shigellosis-specific dose (max 1 g daily)."],field_notes=[CH])
E("ceftriaxone_shigellosis_adult","Ceftriaxone","IM","shigellosis (bloody diarrhoea; bacillary dysentery), severe or cannot take by mouth: adults incl. pregnancy",["shig"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=18,adult_dose_mg=1000,fixed_dose="Adults (also pregnant women): 1 to 2 g once daily IM for 3 days (MSF).",duration="3 days",warnings=SHC_W)

# ---------------- UTI
E("ciprofloxacin_pyelonephritis_adult","Ciprofloxacin","oral","kidney infection (acute pyelonephritis), uncomplicated, outpatient: adults, after a single ceftriaxone or gentamicin dose",["pyelo"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=18,adult_dose_mg=500,fixed_dose="Adults: 500 mg 2 times daily for 7 days, after ceftriaxone 1 g IM single dose or gentamicin 5 mg/kg IM single dose (MSF).",duration="7 days",
  avoid_in_pregnancy=True,contraindications=[CIPRO_PREG,"MSF pyelonephritis page: pregnant women are at risk of complications and should be ADMITTED (no outpatient oral regimen given for pregnancy)."],
  warnings=["Avoid NSAIDs for fever and pain (MSF). Adults need about 1.5 litres of fluid a day (MSF).","See ciprofloxacin_shigellosis for ciprofloxacin cautions (tendons, QT drugs, antacids)."],
  seek_help=["Admit: men, children, pregnant women, urinary abnormality, severe immune deficiency; sepsis, shock, vomiting/dehydration preventing oral intake; women not better 24 h after starting oral antibiotics (MSF)."],
  field_notes=["Child pyelonephritis ciprofloxacin: not entered - MSF gives ceftriaxone then amoxicillin-clavulanate for children; the DailyMed child UTI dose (10-20 mg/kg q12h, max 750 mg) is recorded in the repo by round5a vetter B but was not re-opened in round 6a."])
E("ciprofloxacin_cystitis_adult","Ciprofloxacin","oral","bladder infection (acute cystitis), treatment failure or recurrent (more than 3-4 a year): young non-pregnant women",["cyst"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=16,adult_dose_mg=500,fixed_dose="500 mg 2 times daily for 3 days (MSF, young non-pregnant women, failure or recurrence).",duration="3 days",
  avoid_in_pregnancy=True,contraindications=[CIPRO_PREG,"Not in MSF's pregnant/lactating list (fosfomycin, nitrofurantoin, cefixime)."],
  warnings=["MSF first line is fosfomycin 3 g once or nitrofurantoin (live entries fosfomycin_cystitis, nitrofurantoin_cystitis_*). Symptoms may persist for 2 to 3 days despite adequate treatment (MSF)."],
  field_notes=["min_age 16 is a writer choice (MSF 'young women'; NICE adult tables start at 16)."])
TMP_PREG=["Pregnancy: trimethoprim 'was not recommended because it is contraindicated in pregnancy' - first-trimester risk of birth defects (NICE NG109). Use nitrofurantoin, cefalexin_cystitis_pregnancy or amoxicillin_cystitis_pregnancy."]
TMP_W=["NICE: use trimethoprim when the risk of resistance is low.","Under 3 months: refer to a paediatric specialist for IV antibiotics (NICE)."]
E("trimethoprim_cystitis_child","Trimethoprim","oral","bladder infection (lower urinary tract infection; cystitis): child 3 months to 11 years",["nice_uti"],
  dose_mg_per_kg=[4,4],frequency="twice a day",doses_per_day=[2,2],max_single_dose_mg=200,min_age_years=0.25,max_age_years=11.99,duration="3 days",
  avoid_in_pregnancy=True,contraindications=TMP_PREG,warnings=TMP_W,
  alternative_doses=[ALT("fixed dose 3-5 months (NICE)","same use",U["nice_uti"],"3-5 months 4 mg/kg (max 200 mg per dose) or 25 mg twice a day"+PA,fixed_dose="25 mg twice a day for 3 days",frequency="twice a day",min_age_years=0.25,max_age_years=0.49),
   ALT("fixed dose 6 months-5 years (NICE)","same use",U["nice_uti"],"6 months-5 years 4 mg/kg (max 200 mg) or 50 mg twice a day"+PA,fixed_dose="50 mg twice a day for 3 days",frequency="twice a day",min_age_years=0.5,max_age_years=5.99),
   ALT("fixed dose 6-11 years (NICE)","same use",U["nice_uti"],"6-11 years 4 mg/kg (max 200 mg) or 100 mg twice a day"+PA,fixed_dose="100 mg twice a day for 3 days",frequency="twice a day",min_age_years=6,max_age_years=11.99)],
  field_notes=["Band edges 0.49/5.99/11.99 encode NICE's month/year bands (writer conversion)."])
E("trimethoprim_cystitis_12to15","Trimethoprim","oral","bladder infection (lower urinary tract infection; cystitis): 12 to 15 years",["nice_uti"],
  frequency="twice a day",doses_per_day=[2,2],min_age_years=12,max_age_years=15.99,fixed_dose="200 mg twice a day for 3 days (NICE, 12-15 years).",duration="3 days",avoid_in_pregnancy=True,contraindications=TMP_PREG,warnings=TMP_W)
E("trimethoprim_cystitis_adult","Trimethoprim","oral","bladder infection (lower urinary tract infection; cystitis): 16 and over, not pregnant",["nice_uti"],
  frequency="twice a day",doses_per_day=[2,2],min_age_years=16,fixed_dose="200 mg twice a day: women 3 days; men 7 days (NICE).",duration="women 3 days; men 7 days",avoid_in_pregnancy=True,contraindications=TMP_PREG,warnings=TMP_W[:1])
CEF_C=["Allergy to cephalosporins; caution in penicillin allergy (writer adaptation: standard class rule, not read on the opened page)."]
E("cefalexin_cystitis","Cefalexin","oral","bladder infection (lower urinary tract infection; cystitis), second choice: child 3 months to 11 years",["nice_uti"],
  dose_mg_per_kg=[12.5,12.5],frequency="twice a day",doses_per_day=[2,2],min_age_years=0.25,max_age_years=11.99,duration="3 days",contraindications=CEF_C,
  alternative_doses=[ALT("fixed dose 3-11 months (NICE)","same use",U["nice_uti"],"3-11 months 12.5 mg/kg or 125 mg twice a day"+PA,fixed_dose="125 mg twice a day for 3 days",frequency="twice a day",min_age_years=0.25,max_age_years=0.99),
   ALT("fixed dose 1-4 years (NICE)","same use",U["nice_uti"],"1-4 years 12.5 mg/kg twice a day or 125 mg three times a day"+PA,fixed_dose="125 mg three times a day for 3 days",frequency="three times a day",min_age_years=1,max_age_years=4.99),
   ALT("fixed dose 5-11 years (NICE)","same use",U["nice_uti"],"5-11 years 12.5 mg/kg twice a day or 250 mg three times a day"+PA,fixed_dose="250 mg three times a day for 3 days",frequency="three times a day",min_age_years=5,max_age_years=11.99)],
  disagreements=["NICE gives no mg maximum for the 12.5 mg/kg dose; at 30 kg it gives 375 mg per dose."])
E("cefalexin_cystitis_12to15","Cefalexin","oral","bladder infection (lower urinary tract infection; cystitis), second choice: 12 to 15 years",["nice_uti"],
  frequency="twice a day",doses_per_day=[2,2],min_age_years=12,max_age_years=15.99,fixed_dose="500 mg twice a day for 3 days (NICE).",duration="3 days",contraindications=CEF_C)
E("cefalexin_cystitis_pregnancy","Cefalexin","oral","bladder infection (lower urinary tract infection; cystitis) in pregnancy: pregnant women 12 and over",["nice_uti"],
  frequency="twice a day",doses_per_day=[2,2],min_age_years=12,pregnancy_only=True,fixed_dose="Pregnant women: 500 mg twice a day for 7 days (NICE second choice; first choice nitrofurantoin, avoided at term).",duration="7 days",contraindications=CEF_C,
  seek_help=["Fever, back/flank pain or vomiting in pregnancy = possible kidney infection: MSF says pregnant women with pyelonephritis should be admitted."])
E("amoxicillin_cystitis_pregnancy","Amoxicillin","oral","bladder infection (lower urinary tract infection; cystitis) in pregnancy, only if culture shows the germ is susceptible: pregnant women 12 and over",["nice_uti"],
  frequency="three times a day",doses_per_day=[3,3],min_age_years=12,pregnancy_only=True,fixed_dose="Pregnant women: 500 mg three times a day for 7 days, ONLY if culture shows susceptibility (NICE).",duration="7 days",
  contraindications=["Penicillin allergy (writer adaptation: standard class rule)."],warnings=["Without a urine culture, NICE does not use amoxicillin for this - use cefalexin_cystitis_pregnancy or nitrofurantoin."])
E("cefixime_cystitis","Cefixime","oral","bladder infection (acute cystitis): girls 2 years and over",["cyst"],
  dose_mg_per_kg=[8,8],frequency="once daily",doses_per_day=[1,1],min_age_years=2,max_age_years=17.99,duration="3 days",contraindications=CEF_C,
  field_notes=["MSF gives no maximum for this use; none entered. max_age 17.99 is a writer choice (MSF 'girls')."])
E("cefixime_cystitis_pregnancy","Cefixime","oral","bladder infection (acute cystitis): pregnant or breastfeeding women",["cyst"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=12,fixed_dose="Pregnant or breastfeeding women: 200 mg 2 times daily for 5 days (MSF).",duration="5 days",contraindications=CEF_C,
  field_notes=["pregnancy_only NOT set because MSF's group includes breastfeeding (lactating) women. min_age 12 is a writer choice."])
E("amoxicillin_clavulanate_cystitis","Amoxicillin-clavulanate","oral","bladder infection (acute cystitis): girls 2 years and over",["cyst"],
  dose_mg_per_kg=[12.5,12.5],frequency="2 times daily",doses_per_day=[2,2],min_age_years=2,max_age_years=17.99,duration="3 days",
  contraindications=["Penicillin allergy (writer adaptation: standard class rule)."],warnings=["Dose is the AMOXICILLIN part of the tablet or suspension (MSF)."],field_notes=["MSF gives no maximum for this use. max_age 17.99 writer choice."])
AC_W=["Dose is the AMOXICILLIN part (MSF). Tablets come in ratio 8:1 (500/62.5 mg) or 7:1 (875/125 mg) - the daily totals differ by ratio (MSF)."]
E("ceftriaxone_pyelonephritis","Ceftriaxone","IM or slow IV","kidney infection (acute pyelonephritis): child 1 month and over",["pyelo"],
  dose_mg_per_kg=[50,50],frequency="once daily",doses_per_day=[1,1],min_age_years=0.083,max_age_years=17.99,duration="at least 3 days until better, then amoxicillin_clavulanate_pyelonephritis by mouth to complete 10 days",
  warnings=[CEF_IM,INJ],seek_help=["All children with kidney infection are at risk of complications (MSF). Infants: fever, low temperature, drowsiness, pale or grey colour = severe."],
  field_notes=["MSF gives no maximum on this page; none entered. Under 1 month MSF gives ampicillin+gentamicin or cefotaxime (see live *_severe_newborn_* entries)."])
E("ceftriaxone_pyelonephritis_adult","Ceftriaxone","IM or IV","kidney infection (acute pyelonephritis): adults",["pyelo"],
  frequency="once",min_age_years=18,adult_dose_mg=1000,fixed_dose="Adults outpatient: 1 g IM single dose, with ciprofloxacin 500 mg 2 times daily 7 days. Admitted: 1 g IV once daily for at least 3 days (+ gentamicin 5 mg/kg once daily 3 days if sepsis), then oral amoxicillin-clavulanate (MSF).",
  duration="single dose (outpatient) or at least 3 days (admitted)",warnings=[CEF_IM,INJ,"MSF prefers IV ampicillin 2 g every 6 h + gentamicin for admitted patients (covers enterococci)."])
E("amoxicillin_clavulanate_pyelonephritis","Amoxicillin-clavulanate","oral","kidney infection (acute pyelonephritis), by mouth after ceftriaxone: child 1 month and over, under 40 kg",["pyelo"],
  dose_mg_per_kg=[25,25],frequency="2 times daily",doses_per_day=[2,2],min_age_years=0.083,max_weight_kg=40,duration="to complete 10 days in total",warnings=AC_W,contraindications=["Penicillin allergy (writer adaptation)."])
E("amoxicillin_clavulanate_pyelonephritis_40kg","Amoxicillin-clavulanate","oral","kidney infection (acute pyelonephritis): 40 kg and over and adults",["pyelo"],
  frequency="2 to 3 times daily (by tablet ratio)",doses_per_day=[2,2],min_weight_kg=40,fixed_dose="40 kg and over: ratio 8:1 2000 mg amoxicillin a day, or ratio 7:1 1750 mg a day (MSF); children to complete 10 days, adults 10 to 14 days.",
  duration="children: to complete 10 days; adults: 10 to 14 days",warnings=AC_W,contraindications=["Penicillin allergy (writer adaptation)."],field_notes=["Tablet split per dose not given on the pyelonephritis page summary; the cellulitis page gives 2 x 500/62.5 mg twice daily (8:1) or 1 x 875/125 mg twice daily (7:1) for the same daily totals."])
E("cefixime_pyelonephritis_adult","Cefixime","oral","kidney infection (acute pyelonephritis), uncomplicated outpatient: adults",["pyelo"],
  frequency="2 times daily or once daily",doses_per_day=[1,2],min_age_years=18,adult_dose_mg=400,fixed_dose="Adults: 200 mg 2 times daily, or 400 mg once daily, for 10 to 14 days (MSF).",duration="10 to 14 days",contraindications=CEF_C)

# ---------------- CELLULITIS, BITES
E("amoxicillin_clavulanate_cellulitis","Amoxicillin-clavulanate","oral","skin infection (cellulitis; erysipelas), outpatient: child under 40 kg",["cell"],
  dose_mg_per_kg=[25,25],frequency="2 times daily",doses_per_day=[2,2],min_age_years=0.25,max_weight_kg=40,duration="7 to 10 days",warnings=AC_W+["Worse after 48 hours: consider IV (MSF). Avoid NSAIDs - may raise the risk of necrotising fasciitis (MSF)."],
  seek_help=["Hospital: children under 3 months, very ill-looking, local complications or debilitated (MSF)."],contraindications=["Penicillin allergy: clindamycin_skin (live) (MSF)."],
  field_notes=["min_age 0.25 (3 months) because MSF says children under 3 months must be hospitalised; writer adaptation."])
E("amoxicillin_clavulanate_cellulitis_40kg","Amoxicillin-clavulanate","oral","skin infection (cellulitis; erysipelas), outpatient: 40 kg and over and adults",["cell"],
  frequency="2 times daily",doses_per_day=[2,2],min_weight_kg=40,fixed_dose="Ratio 8:1: 2000 mg a day (2 tablets of 500/62.5 mg 2 times daily) OR ratio 7:1: 1750 mg a day (1 tablet of 875/125 mg 2 times daily) (MSF).",duration="7 to 10 days",
  warnings=AC_W+["Worse after 48 hours: consider IV (MSF). Avoid NSAIDs (MSF)."],contraindications=["Penicillin allergy: clindamycin_skin_adult (live) (MSF)."])
BITE_W=["NICE: prophylaxis 3 days, treatment of an infected bite 5 days.","First choice for bites is co-amoxiclav (live amoxicillin_clavulanate_bites*). These are the PENICILLIN-ALLERGY options. Clindamycin is NOT in NICE NG184 and was not found on any opened page (GAP)."]
E("doxycycline_bites_penicillin_allergy","Doxycycline","oral","animal or human bite, penicillin allergy (with metronidazole): 12 years and over",["bites"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=12,fixed_dose="200 mg on the first day, then 100 mg or 200 mg once daily, WITH metronidazole 400 mg three times a day (NICE).",duration="prophylaxis 3 days; treatment 5 days",
  avoid_in_pregnancy=True,contraindications=[DOX_PREG,"Pregnancy with penicillin allergy: NICE says 'Seek specialist advice'."],warnings=BITE_W)
E("metronidazole_bites_penicillin_allergy","Metronidazole","oral","animal or human bite, penicillin allergy (with doxycycline): 12 years and over",["bites"],
  frequency="three times a day",doses_per_day=[3,3],min_age_years=12,fixed_dose="400 mg three times a day, WITH doxycycline (NICE).",duration="prophylaxis 3 days; treatment 5 days",warnings=BITE_W,
  contraindications=["Pregnancy with penicillin allergy: NICE says 'Seek specialist advice'."])
E("cotrimoxazole_bites_child","Co-trimoxazole","oral","animal or human bite when co-amoxiclav is unsuitable (penicillin allergy): child 6 weeks to 11 years",["bites"],
  dose_mg_per_kg=[24,24],frequency="twice a day",doses_per_day=[2,2],min_age_years=0.115,max_age_years=11.99,duration="prophylaxis 3 days; treatment 5 days",warnings=BITE_W+["Dose is the COMBINED co-trimoxazole mg (120 mg = 100 mg sulfamethoxazole + 20 mg trimethoprim) - writer adaptation; NICE prints co-trimoxazole mg. Off-label use (NICE)."],
  alternative_doses=[ALT("fixed 6 weeks-5 months (NICE)","same use",U["bites"],"6 weeks to 5 months: 120 mg or 24 mg/kg twice a day"+EX,fixed_dose="120 mg twice a day",frequency="twice a day",min_age_years=0.115,max_age_years=0.49),
   ALT("fixed 6 months-5 years (NICE)","same use",U["bites"],"6 months to 5 years: 240 mg or 24 mg/kg twice a day"+EX,fixed_dose="240 mg twice a day",frequency="twice a day",min_age_years=0.5,max_age_years=5.99),
   ALT("fixed 6-11 years (NICE)","same use",U["bites"],"6 years to 11 years: 480 mg or 24 mg/kg twice a day"+EX,fixed_dose="480 mg twice a day",frequency="twice a day",min_age_years=6,max_age_years=11.99)],
  field_notes=["min_age 0.115 = 6 weeks (writer conversion). The 'combined mg' reading of 120 mg is writer knowledge; vetters confirm from the page."])

# ---------------- BURNS
BURN_W=["ONLY for SYSTEMIC infection (fever, spreading infection, sepsis). 'Do not administer antibiotherapy in the absence of systemic infection' (MSF). Local infection only: silver sulfadiazine dressing (not under 2 months) (MSF).","Given as cefazolin IV + ciprofloxacin by mouth together (MSF). MSF gives no duration.","Tetanus vaccination (MSF)."]
E("cefazolin_burn_infection","Cefazolin","IV","burn with systemic infection (with ciprofloxacin): child over 1 month",["burns"],
  dose_mg_per_kg=[25,25],frequency="every 8 hours",min_age_years=0.083,max_age_years=17.99,duration="not stated by MSF",warnings=BURN_W+[INJ],contraindications=CEF_C,field_notes=[CH])
E("cefazolin_burn_infection_adult","Cefazolin","IV","burn with systemic infection (with ciprofloxacin): adults",["burns"],
  frequency="every 8 hours",min_age_years=18,adult_dose_mg=2000,fixed_dose="Adults: 2 g IV every 8 hours (MSF).",duration="not stated by MSF",warnings=BURN_W+[INJ],contraindications=CEF_C)
E("ciprofloxacin_burn_infection","Ciprofloxacin","oral","burn with systemic infection (with cefazolin): child over 1 month",["burns"],
  dose_mg_per_kg=[15,15],frequency="2 times daily",doses_per_day=[2,2],min_age_years=0.083,max_age_years=17.99,duration="not stated by MSF",avoid_in_pregnancy=True,contraindications=[CIPRO_PREG],warnings=BURN_W,
  field_notes=[CH,"MSF burns page gives no maximum; the MSF shigellosis page caps children at 1 g daily (different use) - not applied."])
E("ciprofloxacin_burn_infection_adult","Ciprofloxacin","oral","burn with systemic infection (with cefazolin): adults",["burns"],
  frequency="3 times daily",doses_per_day=[3,3],min_age_years=18,adult_dose_mg=500,fixed_dose="Adults: 500 mg 3 times daily (MSF burns).",duration="not stated by MSF",avoid_in_pregnancy=True,contraindications=[CIPRO_PREG],warnings=BURN_W,
  disagreements=["Different uses: MSF burns adult dose is 500 mg THREE times daily; MSF shigellosis/pyelonephritis adult dose is 500 mg TWO times daily."])

# ---------------- TULAREMIA (CDC only)
TU_W=["Severe tularemia: start with gentamicin if possible; gentamicin + ciprofloxacin or doxycycline may be combined (CDC: little evidence it helps).","Persistent fever or abscesses: consider a longer course (CDC).","Pregnancy: CDC says regimens may need adjusting but prints no pregnancy dose."]
TU_S=["Tularemia (rabbit/hare/rodent handling, tick or deer-fly bite; ulcer with big lymph nodes, pneumonia) is serious: get trained help."]
E("ciprofloxacin_tularemia","Ciprofloxacin","oral","tularemia (rabbit fever): child 1 month to 17 years",["tula"],
  dose_mg_per_kg=[15,15],frequency="every 12 hours",doses_per_day=[2,2],max_single_dose_mg=750,min_age_years=0.083,max_age_years=17.99,duration="10 days",avoid_in_pregnancy=True,contraindications=[CIPRO_PREG],warnings=TU_W,seek_help=TU_S,
  alternative_doses=[ALT("every 8 hours (CDC)","same use; CDC allows every 8-12 h - at every 8 h the cap is lower",U["tula"],"15 mg/kg PO every 8-12 hours (max 500 mg/dose every 8 hours or 750 mg/dose every 12 hours)"+PA,dose_mg_per_kg=[15,15],frequency="every 8 hours",max_single_dose_mg=500,duration="10 days",min_age_years=0.083,max_age_years=17.99),
   ALT("IV (CDC)","if cannot take by mouth / severe",U["tula"],"10 mg/kg IV every 8-12 h (max 400 mg/dose)"+PA,dose_mg_per_kg=[10,10],frequency="every 8 to 12 hours",max_single_dose_mg=400,duration="10 days",min_age_years=0.083,max_age_years=17.99)],
  disagreements=["CDC gives two caps that depend on frequency: 500 mg per dose at every 8 h, 750 mg per dose at every 12 h. Both shown, not ranked (different schedules)."],field_notes=["CDC age band is 'children >=1 month to <=17 years' (as read)."])
E("ciprofloxacin_tularemia_adult","Ciprofloxacin","oral","tularemia (rabbit fever): adults",["tula"],
  frequency="every 12 hours",doses_per_day=[2,2],min_age_years=18,adult_dose_mg=750,fixed_dose="Adults: 750 mg by mouth every 12 hours for 10 days; or 400 mg IV every 8 hours (CDC).",duration="10 days",avoid_in_pregnancy=True,contraindications=[CIPRO_PREG],warnings=TU_W,seek_help=TU_S)
E("levofloxacin_tularemia_under5","Levofloxacin","oral or IV","tularemia (rabbit fever): child 1 month to under 5 years",["tula"],
  dose_mg_per_kg=[10,10],frequency="every 12 hours",doses_per_day=[2,2],max_single_dose_mg=375,min_age_years=0.083,max_age_years=4.99,duration="10 days",warnings=TU_W,seek_help=TU_S,
  contraindications=["Fluoroquinolone: see ciprofloxacin cautions (writer adaptation - same class; not read on the CDC page)."])
E("levofloxacin_tularemia_5to17","Levofloxacin","oral or IV","tularemia (rabbit fever): child 5 to 17 years",["tula"],
  dose_mg_per_kg=[10,10],frequency="every 24 hours",doses_per_day=[1,1],max_single_dose_mg=750,min_age_years=5,max_age_years=17.99,duration="10 days",warnings=TU_W,seek_help=TU_S,
  contraindications=["Fluoroquinolone: see ciprofloxacin cautions (writer adaptation)."])
E("levofloxacin_tularemia_adult","Levofloxacin","oral or IV","tularemia (rabbit fever): adults",["tula"],
  frequency="every 24 hours",doses_per_day=[1,1],min_age_years=18,adult_dose_mg=750,fixed_dose="Adults: 750 mg by mouth or IV every 24 hours for 10 days (CDC).",duration="10 days",warnings=TU_W,seek_help=TU_S)
E("gentamicin_tularemia","Gentamicin","IV or IM","tularemia (rabbit fever), incl. severe: child 1 month to 17 years",["tula"],
  dose_mg_per_kg=[5,7.5],frequency="every 24 hours",doses_per_day=[1,1],min_age_years=0.083,max_age_years=17.99,duration="10 days",warnings=TU_W+[INJ,"CDC: dose within 5-7.5 mg/kg is set by age; may go up to 9.5 mg/kg only with blood levels and kidney checks (not possible off-grid - do not exceed 7.5). See gentamicin_severe_* for deafness/kidney cautions."],seek_help=TU_S)
E("gentamicin_tularemia_adult","Gentamicin","IV or IM","tularemia (rabbit fever), incl. severe: adults",["tula"],
  dose_mg_per_kg=[6,6],frequency="every 24 hours",doses_per_day=[1,1],min_age_years=18,duration="10 days",warnings=TU_W+[INJ],seek_help=TU_S)
E("doxycycline_tularemia","Doxycycline","oral or IV","tularemia (rabbit fever), mild only: child 1 month to 17 years",["tula"],
  dose_mg_per_kg=[2.2,2.2],frequency="every 12 hours",doses_per_day=[2,2],max_single_dose_mg=100,min_age_years=0.083,max_age_years=17.99,duration="14 to 21 days",
  warnings=TU_W+["Start with a LOADING dose 4.4 mg/kg (max 200 mg) - alternative 'loading dose'.","Doxycycline alone is NOT for severe tularemia or when treatment was delayed over 2 weeks (CDC)."],seek_help=TU_S,
  alternative_doses=[ALT("loading dose (CDC)","first dose only",U["tula"],"4.4 mg/kg loading dose (max 200 mg)"+PA,dose_mg_per_kg=[4.4,4.4],frequency="once",max_single_dose_mg=200,duration="first dose",min_age_years=0.083,max_age_years=17.99)],
  avoid_in_pregnancy=True,contraindications=[DOX_PREG])
E("doxycycline_tularemia_adult","Doxycycline","oral or IV","tularemia (rabbit fever), mild only: adults",["tula"],
  frequency="every 12 hours",doses_per_day=[2,2],min_age_years=18,adult_dose_mg=100,fixed_dose="Adults: 200 mg loading dose, then 100 mg every 12 hours for 14 to 21 days (CDC).",duration="14 to 21 days",
  warnings=TU_W+["Not alone for severe tularemia or delay over 2 weeks (CDC)."],seek_help=TU_S,avoid_in_pregnancy=True,contraindications=[DOX_PREG])

# ---------------- OBSTETRIC PELVIC INFECTION (septic abortion; postpartum endometritis) - MSF (2 books = 1 source)
OB_IND="pelvic infection after abortion, miscarriage or birth (septic abortion; postpartum endometritis)"
OB_W=["MSF regimens: (A) amoxicillin-clavulanate IV 1 g every 8 h + gentamicin IM 5 mg/kg once daily, OR (B) ampicillin IV 2 g every 8 h + metronidazole IV 500 mg every 8 h + gentamicin IM 5 mg/kg once daily.",
 "Septic abortion: continue until fever gone at least 48 h, then by mouth to complete 5 days; perforated uterus or peritonitis: 10 days (MSF 2019). Endometritis: continue 48 h after fever and signs resolve (MSF 11.4).",
 "Uterine evacuation (retained products/placenta) is usually needed - after 24-48 h of antibiotics (MSF 11.4).",INJ]
OB_S=["Fever, belly pain, tender womb or foul discharge after abortion, miscarriage or birth can kill within days: give the first dose and get skilled help."]
PO="pregnancy_only: the calculator gives this only with pregnant=True (pregnant or just given birth/aborted). min_age 12 is a writer choice (MSF gives no age)."
for (id_,nm,rt,fd,mg,mgkg) in [
 ("amoxicillin_clavulanate_iv_obstetric_infection","Amoxicillin-clavulanate","IV",None,1000,None),
 ("ampicillin_obstetric_infection","Ampicillin","IV",None,2000,None),
 ("metronidazole_iv_obstetric_infection","Metronidazole","IV",None,500,None),
 ("gentamicin_obstetric_infection","Gentamicin","IM",None,None,[5,5])]:
    kw=dict(min_age_years=12,pregnancy_only=True,warnings=OB_W,seek_help=OB_S,field_notes=[PO,"Two MSF books (2019 PDF and online 11.4) count as ONE source -> Provisional."],duration="see warnings (septic abortion vs endometritis)")
    if mgkg: kw.update(dose_mg_per_kg=mgkg,frequency="once daily",doses_per_day=[1,1],contraindications=["Pregnancy: gentamicin only if clearly needed - risk of deafness in the baby (MSF EssDr, quoted in live gentamicin entries); here the pregnancy has ended or is septic (writer note)."])
    else: kw.update(frequency="every 8 hours",fixed_dose="%s mg IV every 8 hours (MSF)%s"%(mg," - dose expressed in amoxicillin" if "clav" in id_ else ""))
    E(id_,nm,rt,OB_IND+": first doses (IV/IM)",["onc449","onc114"],**kw)
E("amoxicillin_clavulanate_obstetric_infection_oral","Amoxicillin-clavulanate","oral",OB_IND+": by mouth (step-down after IV, or early minor endometritis)",["onc449","onc114"],
  frequency="3 times daily",doses_per_day=[3,3],min_age_years=12,pregnancy_only=True,fixed_dose="Ratio 8:1: 3000 mg a day (2 tablets of 500/62.5 mg 3 times daily) OR ratio 7:1: 2625 mg a day (1 tablet of 875/125 mg 3 times daily) (MSF).",
  duration="septic abortion: to complete 5 days after IV; early minor endometritis (no fever, minor pain): 5 to 7 days",warnings=OB_W[1:],seek_help=OB_S,field_notes=[PO,"Two MSF books = one source."])
E("amoxicillin_obstetric_infection_oral","Amoxicillin","oral",OB_IND+": by mouth with metronidazole (step-down, or retained placenta)",["onc449","onc114"],
  frequency="3 times daily",doses_per_day=[3,3],min_age_years=12,pregnancy_only=True,fixed_dose="1 g 3 times daily WITH metronidazole 500 mg 3 times daily, 5 days (MSF).",duration="5 days",warnings=OB_W[1:],seek_help=OB_S,field_notes=[PO,"Two MSF books = one source."])
E("metronidazole_obstetric_infection_oral","Metronidazole","oral",OB_IND+": by mouth with amoxicillin (step-down, or retained placenta)",["onc449","onc114"],
  frequency="3 times daily",doses_per_day=[3,3],min_age_years=12,pregnancy_only=True,fixed_dose="500 mg 3 times daily WITH amoxicillin 1 g 3 times daily, 5 days (MSF).",duration="5 days",warnings=OB_W[1:],seek_help=OB_S,field_notes=[PO,"Two MSF books = one source."])

# ---------------- DENTAL
DEN_W=["Localised dental abscess: treatment is ONLY surgical (drain/extract) - no antibiotic (MSF). Antibiotic is for an abscess spreading into bone and tissue, AFTER drainage or extraction (start first if the procedure must wait).","No better 48-72 h after the procedure: keep the antibiotic, redo the procedure (MSF).","Penicillin allergy: no option on the MSF page (GAP)."]
DEN_S=["Swelling spreading to the neck or floor of the mouth, trouble swallowing or breathing: emergency - high-dose IV antibiotics and surgery (MSF)."]
E("amoxicillin_dental_abscess","Amoxicillin","oral","dental abscess spreading into bone/tissue (dento-alveolar abscess), after drainage or extraction: child 1 month to 17 years",["dent"],
  dose_mg_per_kg=[25,25],frequency="2 times daily",doses_per_day=[2,2],min_age_years=0.083,max_age_years=17.99,duration="5 days",warnings=DEN_W,seek_help=DEN_S,
  field_notes=[CH,"MSF gives no maximum on this page."])
E("amoxicillin_dental_abscess_adult","Amoxicillin","oral","dental abscess spreading into bone/tissue (dento-alveolar abscess), after drainage or extraction: adults",["dent"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=18,adult_dose_mg=1000,fixed_dose="Adults: 1 g 2 times daily for 5 days (MSF).",duration="5 days",warnings=DEN_W,seek_help=DEN_S)

# ---------------- TETANUS metronidazole (MSF)
TT_W=["Part of tetanus treatment with tetanus immune globulin (live tetanus_immune_globulin_treatment), wound care and spasm control; MSF alternative: clindamycin IV 7 days.",INJ,"Infuse over 30 minutes (60 minutes in newborns) (MSF)."]
TT_S=["Tetanus needs hospital/ICU-level care; spasms can stop breathing."]
E("metronidazole_tetanus_newborn_0to7d","Metronidazole","IV","tetanus: newborn 0 to 7 days",["tet"],
  dose_mg_per_kg=[7.5,7.5],frequency="every 12 hours (from 24 h after the day-1 dose)",doses_per_day=[2,2],min_age_years=0,max_age_years=0.0218,newborn_ok=True,duration="7 days",warnings=TT_W+["Day 1: ONE dose of 15 mg/kg; after 24 hours start 7.5 mg/kg every 12 hours (MSF)."],seek_help=TT_S,
  alternative_doses=[ALT("day-1 dose (MSF)","first day only",U["tet"],"15 mg/kg on D1 then, after 24 hours, 7.5 mg/kg every 12 hours"+EX,dose_mg_per_kg=[15,15],frequency="once",duration="day 1",min_age_years=0,max_age_years=0.0829)],
  field_notes=["Newborn band edges 0.0218 (7 days) and 0.0829 (<1 month) copied from round 5a conventions."])
E("metronidazole_tetanus_newborn_8to28d","Metronidazole","IV","tetanus: newborn 8 days to under 1 month",["tet"],
  dose_mg_per_kg=[15,15],frequency="every 12 hours",doses_per_day=[2,2],min_age_years=0.0219,max_age_years=0.0829,min_weight_kg=2,newborn_ok=True,duration="7 days",warnings=TT_W,seek_help=TT_S,
  alternative_doses=[ALT("under 2 kg (MSF)","8 days to <1 month and under 2 kg: same as 0-7 days",U["tet"],"8 days to < 1 month (< 2 kg): same doses [as 0-7 days: 15 mg/kg on D1 then, after 24 hours, 7.5 mg/kg every 12 hours]"+EX,dose_mg_per_kg=[7.5,7.5],frequency="every 12 hours (after a 15 mg/kg day-1 dose)",duration="7 days",min_age_years=0.0219,max_age_years=0.0829,max_weight_kg=2,covers_outside_main=True)])
E("metronidazole_tetanus_child","Metronidazole","IV","tetanus: child 1 month to 17 years",["tet"],
  dose_mg_per_kg=[10,10],frequency="every 8 hours",doses_per_day=[3,3],max_daily_mg=1500,min_age_years=0.083,max_age_years=17.99,duration="7 days",warnings=TT_W,seek_help=TT_S,field_notes=[CH])
E("metronidazole_tetanus_adult","Metronidazole","IV","tetanus: adults",["tet"],
  frequency="every 8 hours",doses_per_day=[3,3],min_age_years=18,adult_dose_mg=500,fixed_dose="Adults: 500 mg IV every 8 hours for 7 days (MSF).",duration="7 days",warnings=TT_W,seek_help=TT_S)

# ---------------- EYE
E("chloramphenicol_eye_corneal_abrasion","chloramphenicol eye ointment","eye (ointment)","scratched eye surface (corneal abrasion)",["eye"],
  frequency="four times a day",fixed_dose="Chloramphenicol 1% eye ointment: put in once straight away, then four times a day for 5 days (after the pad comes off, or straight away if no pad) (Moorfields).",duration="5 days",
  warnings=["Pad (optional, 12-24 h) may be removed if uncomfortable; sunglasses (Moorfields). Pain: ibuprofen by mouth if tolerated (Moorfields).","Contact lens wearers (especially soft lenses): beware a corneal ulcer (Moorfields)."],
  seek_help=["Pain or redness getting worse, a white spot on the cornea, worse vision, or a chemical or high-speed injury: get skilled eye care (writer adaptation - Moorfields only says 'Review as appropriate')."],
  field_notes=["Age range not stated by the source; newborns refused by the default rule (writer choice)."])

# ---------------- WORMS
WM_PREG=["Pregnancy: CDC - category C; WHO allows albendazole and mebendazole in the 2nd and 3rd trimesters in mass campaigns (not the 1st). CDC trichinellosis page: not approved for pregnant women."]
E("mebendazole_worms","Mebendazole","oral","worms (whipworm; roundworm; hookworm), 3-day course: 10 kg and over (over 6 months)",["nema","sth"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=0.5,min_weight_kg=10,fixed_dose="100 mg 2 times daily for 3 days (MSF; CDC - same for adults and children).",duration="3 days",status="Verified",
  contraindications=WM_PREG,warnings=["Limited data in children under 2 (CDC).","A single dose is often insufficient for whipworm (MSF). CDC also gives 500 mg once for roundworm/hookworm (not whipworm) - alternative.","Pinworm: 100 mg once, repeat after 2-4 weeks (MSF)."],
  alternative_doses=[ALT("500 mg single dose (CDC)","roundworm or hookworm only (NOT whipworm)",U["sth"],"Mebendazole: 100 mg orally twice daily for 3 days or 500 mg orally once"+EX,fixed_dose="500 mg once",frequency="once",min_age_years=0.5,min_weight_kg=10),
   ALT("pinworm single dose (MSF)","pinworm (enterobiasis)",U["nema"],"mebendazole single dose 100 mg; second dose after 2 to 4 weeks"+PA,fixed_dose="100 mg once; repeat after 2-4 weeks",frequency="once",min_age_years=0.5,min_weight_kg=10)],
  disagreements=["Dose agrees (MSF and CDC: 100 mg twice daily 3 days). Lower age: MSF 'over 6 months'; CDC 'limited data under 2 years' - MSF limit used, CDC caution shown."],
  field_notes=["Verified: MSF + CDC agree on 100 mg x2 x3 days (two publishers)."])
E("mebendazole_worms_under10kg","Mebendazole","oral","worms (whipworm; roundworm; hookworm), 3-day course: child over 6 months, under 10 kg",["nema"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=0.5,max_weight_kg=10,fixed_dose="50 mg 2 times daily for 3 days (MSF, children over 6 months under 10 kg). Pinworm: 50 mg once.",duration="3 days",
  contraindications=WM_PREG,warnings=["Limited data in children under 2 (CDC)."])
E("albendazole_whipworm","Albendazole","oral","whipworm (trichuriasis), 3-day course: 10 kg and over (over 6 months)",["nema","sth"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=0.5,min_weight_kg=10,fixed_dose="400 mg once daily for 3 days (MSF; CDC - on an empty stomach).",duration="3 days",status="Verified",
  contraindications=WM_PREG,warnings=["A single dose is often insufficient for whipworm (MSF) - this is a different use from the live single-dose albendazole_worms.","Safety under 6 years not certain (CDC); MSF uses it from over 6 months.","CDC: take on an empty stomach."],
  disagreements=["Dose agrees (MSF and CDC 400 mg once daily 3 days). Age: MSF over 6 months; CDC 'safety in children less than 6 years old is not certain' - both shown."])
E("albendazole_whipworm_under10kg","Albendazole","oral","whipworm (trichuriasis), 3-day course: child over 6 months, under 10 kg",["nema"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=0.5,max_weight_kg=10,fixed_dose="200 mg once daily for 3 days (MSF).",duration="3 days",contraindications=WM_PREG)
E("ivermectin_whipworm","Ivermectin","oral","whipworm (trichuriasis), 3-day course: 15 kg and over",["sth"],
  dose_mg_per_kg=[0.2,0.2],frequency="once daily",doses_per_day=[1,1],min_weight_kg=15,duration="3 days",
  contraindications=["Pregnancy: category C; WHO excludes pregnant women from ivermectin mass campaigns (CDC)."],
  warnings=["Take with water on an empty stomach (CDC). Not FDA-approved for whipworm (CDC).","The ivermectin + albendazole COMBINATION for whipworm is not on any opened page (GAP); this is ivermectin alone (CDC)."],
  field_notes=["0.2 mg/kg = 200 mcg/kg (unit conversion). min_weight 15 from CDC 'safe use ... less than 15 kg is unclear'."])
TR_W=["MSF: add prednisolone 0.5-1 mg/kg once daily for the whole course (prednisolone_trichinellosis). CDC: steroids 'sometimes required in more severe cases'.","Long courses: blood counts for bone-marrow suppression (CDC) - not possible off-grid; watch for infection, bleeding, pallor."]
E("albendazole_trichinellosis","Albendazole","oral","trichinellosis (trichinosis; from undercooked pork, bear or wild game): child 2 to 17 years",["nema","trich"],
  dose_mg_per_kg=[5,5],frequency="2 times daily",doses_per_day=[2,2],min_age_years=2,max_age_years=17.99,duration="10 to 15 days (MSF)",contraindications=WM_PREG,warnings=TR_W,
  alternative_doses=[ALT("CDC adult and pediatric dose","same use; CDC gives one dose for adults and children",U["trich"],"Adult and pediatric dose: 400 mg twice a day by mouth for 8 - 14 days"+PA,fixed_dose="400 mg twice a day for 8-14 days",frequency="twice a day",duration="8 to 14 days",min_age_years=2,max_age_years=17.99)],
  disagreements=["Same use, same quantity (mg per dose): MSF 5 mg/kg twice daily for children over 2 is lower (stricter) than CDC's 400 mg twice daily for all ages - MSF main, CDC shown. Duration MSF 10-15 days vs CDC 8-14 days."],
  field_notes=["Provisional: the two sources disagree for children. Both opened."])
E("albendazole_trichinellosis_adult","Albendazole","oral","trichinellosis (trichinosis; from undercooked pork, bear or wild game): adults",["nema","trich"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=18,adult_dose_mg=400,fixed_dose="Adults: 400 mg 2 times daily; MSF 10 to 15 days, CDC 8 to 14 days.",duration="MSF 10-15 days; CDC 8-14 days",status="Verified",contraindications=WM_PREG,warnings=TR_W,
  disagreements=["Dose agrees (400 mg twice daily). Duration differs: MSF 10-15 days, CDC 8-14 days - both shown."])
E("mebendazole_trichinellosis","Mebendazole","oral","trichinellosis (trichinosis): child 2 to 17 years",["nema","trich"],
  dose_mg_per_kg=[2.5,2.5],frequency="2 times daily",doses_per_day=[2,2],min_age_years=2,max_age_years=17.99,duration="10 to 15 days (MSF)",contraindications=WM_PREG,warnings=TR_W,
  alternative_doses=[ALT("CDC adult and pediatric dose","same use",U["trich"],"200-400 mg three times a day for 3 days, then 400-500 mg three times a day for 10 days (adult and pediatric)"+PA,fixed_dose="200-400 mg three times a day for 3 days, then 400-500 mg three times a day for 10 days",frequency="three times a day",duration="13 days",min_age_years=2,max_age_years=17.99)],
  disagreements=["Same use: MSF 2.5 mg/kg twice daily (children over 2) is far lower than CDC 200-500 mg three times daily - MSF main as stricter; CDC shown."])
E("mebendazole_trichinellosis_adult","Mebendazole","oral","trichinellosis (trichinosis): adults",["nema","trich"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=18,adult_dose_mg=200,fixed_dose="Adults: 200 mg 2 times daily for 10 to 15 days (MSF).",duration="10 to 15 days",contraindications=WM_PREG,warnings=TR_W,
  alternative_doses=[ALT("CDC dose","same use",U["trich"],"200-400 mg three times a day for 3 days, then 400-500 mg three times a day for 10 days"+PA,fixed_dose="200-400 mg three times a day for 3 days, then 400-500 mg three times a day for 10 days",frequency="three times a day",duration="13 days",min_age_years=18)],
  disagreements=["Same use, same quantity: MSF 200 mg twice daily vs CDC 200-400 mg three times daily for 3 days then 400-500 mg three times daily for 10 days. MSF is stricter and main; CDC shown."])
E("prednisolone_trichinellosis","prednisolone","oral","trichinellosis (trichinosis), with albendazole or mebendazole: child over 2 years and adults",["nema"],
  dose_mg_per_kg=[0.5,1],frequency="once daily",doses_per_day=[1,1],min_age_years=2,duration="for the whole anthelmintic course (10 to 15 days) (MSF)",
  warnings=["Given WITH the worm medicine, never alone (MSF).","CDC prints no steroid dose ('sometimes required in more severe cases')."],field_notes=["MSF gives no maximum mg for this use; none entered."])

# ---------------- SKIN / FUNGAL
E("mupirocin_impetigo","Mupirocin","topical (skin)","impetigo (crusted skin sores), few lesions",["imp"],
  frequency="3 times daily",fixed_dose="2% mupirocin ointment: one application 3 times daily for 7 days; reassess after 3 days (MSF).",duration="7 days",
  warnings=["Many sores, spreading, fever or sores around a newborn's navel: oral antibiotic (cefalexin_skin; cloxacillin_impetigo) or IV for newborns (MSF)."],field_notes=["No age limit stated by MSF; newborns refused by the default rule (writer choice)."])
E("miconazole_skin","Miconazole","topical (skin)","fungal skin infection (ringworm; skin-fold candidiasis)",["fung"],
  frequency="2 times daily",fixed_dose="Miconazole 2% cream: one application 2 times daily; skin folds 2 to 4 weeks; body ringworm 2 to 4 weeks or until 2 weeks after it clears; scalp ringworm (with oral treatment) 2 weeks or longer (MSF).",
  duration="2 to 4 weeks",warnings=["Scalp ringworm needs oral treatment too (griseofulvin or itraconazole), except in pregnancy/breastfeeding where cream is used until oral treatment is possible (MSF)."],
  field_notes=["clotrimazole_skin (live) is for the same use from other sources."])
GR_PREG=["Pregnancy and breastfeeding: for scalp ringworm 'oral antifungals are contraindicated' - use miconazole cream until oral treatment is possible (MSF)."]
E("griseofulvin_scalp_ringworm","Griseofulvin","oral","scalp ringworm (tinea capitis): child 1 to 11 years",["fung"],
  dose_mg_per_kg=[10,20],frequency="once daily",doses_per_day=[1,1],max_single_dose_mg=500,max_daily_mg=500,min_age_years=1,max_age_years=11.99,duration="6 weeks minimum (up to 8 to 12 weeks)",avoid_in_pregnancy=True,contraindications=GR_PREG,
  field_notes=["MSF band '1 to 12 years' and '12 and older' overlap at 12; split at 12 (writer choice)."])
E("griseofulvin_scalp_ringworm_12plus","Griseofulvin","oral","scalp ringworm (tinea capitis): 12 years and over and adults",["fung"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=12,fixed_dose="500 mg to 1 g once daily, depending on severity, for 6 weeks minimum (up to 8 to 12 weeks) (MSF).",duration="6 weeks minimum (up to 8 to 12 weeks)",avoid_in_pregnancy=True,contraindications=GR_PREG)
E("itraconazole_scalp_ringworm","Itraconazole","oral","scalp ringworm (tinea capitis): child",["fung"],
  dose_mg_per_kg=[3,5],frequency="once daily",doses_per_day=[1,1],max_single_dose_mg=200,max_daily_mg=200,min_age_years=1,max_age_years=17.99,duration="4 to 6 weeks",avoid_in_pregnancy=True,contraindications=GR_PREG,
  field_notes=["MSF gives no child age range for itraconazole; min_age 1 copied from the griseofulvin band and max 17.99 are writer choices."])
E("itraconazole_scalp_ringworm_adult","Itraconazole","oral","scalp ringworm (tinea capitis): adults",["fung"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=18,adult_dose_mg=200,fixed_dose="Adults: 200 mg once daily for 2 to 4 weeks (MSF).",duration="2 to 4 weeks",avoid_in_pregnancy=True,contraindications=GR_PREG)

# ---------------- LEPTOSPIROSIS (MSF)
LP_W=["Doxycycline is MSF first line for mild leptospirosis (live doxycycline_general).","Watch for a Jarisch-Herxheimer reaction (fever, chills, low blood pressure) for 2 hours after the first dose (MSF).","Do not give aspirin (bleeding risk) (MSF)."]
LP_S=["Severe leptospirosis (jaundice, bleeding, little urine, breathing trouble) needs hospital care: IV ceftriaxone or benzylpenicillin (MSF)."]
E("azithromycin_leptospirosis","Azithromycin","oral","leptospirosis, mild (also first choice in pregnancy): child 1 month to 17 years",["lepto"],
  dose_mg_per_kg=[10,10],frequency="once daily",doses_per_day=[1,1],max_single_dose_mg=500,min_age_years=0.083,max_age_years=17.99,duration="3 days: 10 mg/kg (max 500 mg) day 1, then 5 mg/kg (max 250 mg) days 2 and 3",
  warnings=LP_W+["Main dose is DAY 1. Days 2-3: 5 mg/kg (max 250 mg) - alternative."],seek_help=LP_S,
  alternative_doses=[ALT("days 2 and 3 (MSF)","after day 1",U["lepto"],"then 5 mg/kg (max. 250 mg) daily on days 2 and 3"+PA,dose_mg_per_kg=[5,5],frequency="once daily",max_single_dose_mg=250,duration="days 2 and 3",min_age_years=0.083,max_age_years=17.99)],field_notes=[CH])
E("azithromycin_leptospirosis_adult","Azithromycin","oral","leptospirosis, mild (also first choice in pregnancy): adults",["lepto"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=18,adult_dose_mg=1000,fixed_dose="Adults (MSF: particularly pregnant women): 1 g on day 1, then 500 mg once daily on days 2 and 3.",duration="3 days",warnings=LP_W,seek_help=LP_S)
E("amoxicillin_leptospirosis","Amoxicillin","oral","leptospirosis, mild, if azithromycin is not available: child 1 month to 17 years",["lepto"],
  dose_mg_per_kg=[25,25],frequency="2 times daily",doses_per_day=[2,2],max_single_dose_mg=1000,min_age_years=0.083,max_age_years=17.99,duration="7 days",warnings=LP_W,seek_help=LP_S,field_notes=[CH])
E("amoxicillin_leptospirosis_adult","Amoxicillin","oral","leptospirosis, mild, if azithromycin is not available: adults",["lepto"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=18,adult_dose_mg=1000,fixed_dose="Adults: 1 g 2 times daily for 7 days (MSF).",duration="7 days",warnings=LP_W,seek_help=LP_S)
E("ceftriaxone_leptospirosis","Ceftriaxone","IV","leptospirosis, severe: child 1 month to 17 years",["lepto"],
  dose_mg_per_kg=[80,100],frequency="once daily",doses_per_day=[1,1],max_single_dose_mg=2000,min_age_years=0.083,max_age_years=17.99,duration="7 days",warnings=LP_W[1:]+["Dilute only with water for injection (MSF).",INJ],seek_help=LP_S,field_notes=[CH])
E("ceftriaxone_leptospirosis_adult","Ceftriaxone","IV","leptospirosis, severe: adults",["lepto"],
  frequency="once daily",doses_per_day=[1,1],min_age_years=18,adult_dose_mg=2000,fixed_dose="Adults: 2 g IV once daily for 7 days (MSF).",duration="7 days",warnings=LP_W[1:]+["Dilute only with water for injection (MSF).",INJ],seek_help=LP_S)
E("benzylpenicillin_leptospirosis","Benzylpenicillin","IV","leptospirosis, severe (alternative to ceftriaxone): child 1 month to 17 years",["lepto"],
  dose_mg_per_kg=[30,30],frequency="every 6 hours",doses_per_day=[4,4],max_single_dose_mg=1200,min_age_years=0.083,max_age_years=17.99,duration="7 days",
  warnings=LP_W[1:]+["MSF prints 50 000 IU (30 mg)/kg, max 2 MIU (1200 mg). The mg figures are MSF's own conversion.",INJ],seek_help=LP_S,contraindications=["Penicillin allergy (writer adaptation)."],field_notes=[CH])
E("benzylpenicillin_leptospirosis_adult","Benzylpenicillin","IV","leptospirosis, severe (alternative to ceftriaxone): adults",["lepto"],
  frequency="every 6 hours",doses_per_day=[4,4],min_age_years=18,adult_dose_mg=1200,fixed_dose="Adults: 1 to 2 MIU (600 to 1200 mg) IV every 6 hours for 7 days (MSF).",duration="7 days",warnings=LP_W[1:]+[INJ],seek_help=LP_S,contraindications=["Penicillin allergy (writer adaptation)."])

# ---------------- TYPHOID oral alternatives (MSF)
TY_W=["MSF first line by mouth is azithromycin (live azithromycin_typhoid*), also in pregnancy and resistant cases."]
E("cefixime_typhoid","Cefixime","oral","typhoid fever (enteric fever), uncomplicated: child 1 month to 17 years",["typh"],
  dose_mg_per_kg=[10,10],frequency="2 times daily",doses_per_day=[2,2],max_single_dose_mg=200,min_age_years=0.083,max_age_years=17.99,duration="10 to 14 days",contraindications=CEF_C,
  warnings=TY_W+["Not for third-generation-cephalosporin-resistant or XDR typhoid (MSF). MSF does not say whether cefixime suits pregnancy."],field_notes=[CH])
E("cefixime_typhoid_adult","Cefixime","oral","typhoid fever (enteric fever), uncomplicated: adults",["typh"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=18,adult_dose_mg=200,fixed_dose="Adults: 200 mg 2 times daily for 10 to 14 days (MSF).",duration="10 to 14 days",contraindications=CEF_C,warnings=TY_W+["Not for cephalosporin-resistant or XDR typhoid (MSF)."])
AMR="ONLY if recent regional data show the strain is susceptible (MSF) - off-grid this is usually unknown; prefer azithromycin."
E("amoxicillin_typhoid","Amoxicillin","oral","typhoid fever (enteric fever), only if known susceptible: child 1 month to 17 years",["typh"],
  dose_mg_per_kg=[30,30],frequency="3 times daily",doses_per_day=[3,3],max_single_dose_mg=1000,min_age_years=0.083,max_age_years=17.99,duration="14 days",warnings=TY_W+[AMR],field_notes=[CH])
E("amoxicillin_typhoid_adult","Amoxicillin","oral","typhoid fever (enteric fever), only if known susceptible: adults",["typh"],
  frequency="3 times daily",doses_per_day=[3,3],min_age_years=18,adult_dose_mg=1000,fixed_dose="Adults: 1 g 3 times daily for 14 days (MSF).",duration="14 days",warnings=TY_W+[AMR])
E("cotrimoxazole_typhoid","Co-trimoxazole","oral","typhoid fever (enteric fever), only if known susceptible: child 1 month to 17 years",["typh"],
  dose_mg_per_kg=[20,20],frequency="2 times daily",doses_per_day=[2,2],max_single_dose_mg=800,min_age_years=0.083,max_age_years=17.99,duration="14 days",
  warnings=TY_W+[AMR,"The mg/kg and maximum here are the SULFAMETHOXAZOLE (SMX) part: 20 mg SMX + 4 mg TMP per kg, max 800 mg SMX + 160 mg TMP (MSF)."],field_notes=[CH,"MSF does not address pregnancy for co-trimoxazole in typhoid."])
E("cotrimoxazole_typhoid_adult","Co-trimoxazole","oral","typhoid fever (enteric fever), only if known susceptible: adults",["typh"],
  frequency="2 times daily",doses_per_day=[2,2],min_age_years=18,adult_dose_mg=960,fixed_dose="Adults: 800 mg SMX + 160 mg TMP 2 times daily for 14 days (MSF).",duration="14 days",warnings=TY_W+[AMR],
  field_notes=["adult_dose_mg 960 = 800 + 160 (writer arithmetic)."])

# ---------------- HEPATITIS A PEP (CDC)
E("hepatitis_a_vaccine_pep","hepatitis A vaccine","IM","hepatitis A post-exposure (after contact with a case): unvaccinated, 12 months and over",["hepa"],
  frequency="once",min_age_years=1,fixed_dose="ONE dose of single-antigen hepatitis A vaccine as soon as possible, within 2 weeks of exposure (CDC). Dose volume: per the product label (not read on the opened page).",duration="one dose (finish the 2-dose series later)",
  warnings=["Immunocompromised or chronic liver disease: give BOTH immune globulin and vaccine at the same time in different sites; second vaccine dose 6 months later (CDC).","Combined hepatitis A/B vaccine (Twinrix) is not recommended for PEP (CDC).","Pregnancy: no observed increase in maternal or infant adverse events with vaccine or IG (CDC)."],
  field_notes=["Age bands for vaccine vs IG (e.g. over 40, under 12 months) are in MMWR 2020, not on the opened page - GAP."])
E("hepatitis_a_immune_globulin_pep","hepatitis A immune globulin","IM","hepatitis A post-exposure (after contact with a case): IG",["hepa"],
  frequency="once",fixed_dose="GamaSTAN S/D 0.1 mL/kg IM, once, within 2 weeks of exposure (CDC).",duration="one dose",
  warnings=["Who gets IG (besides vaccine) depends on age and health - CDC refers to MMWR 2020 (not opened). Immunocompromised/chronic liver disease: IG + vaccine together (CDC).","Pregnant patients with increased exposure risk can receive IG (CDC)."],
  field_notes=["The dose is in mL/kg, so it is text only (the calculator computes mg). Age limits not read; newborns refused by the default rule (writer choice)."])


CAPS={'ceftriaxone_pyelonephritis': 1000, 'amoxicillin_dental_abscess': 1000, 'ciprofloxacin_burn_infection': 500, 'cefazolin_burn_infection': 2000, 'azithromycin_shigellosis': 500}
for e in OUT:
    if e["id"] in CAPS:
        e["max_single_dose_mg"]=CAPS[e["id"]]
        e["field_notes"].append("WRITER ADAPTATION: the page prints no child maximum; max_single_dose_mg %d mg = the same page's ADULT dose, used as a cap so a heavy child never gets more than an adult. Vetters: keep, or replace with a printed maximum." % CAPS[e["id"]])
        if e["alternative_doses"] and e["id"]=="azithromycin_shigellosis":
            pass

json.dump(OUT,open("/home/claude/homesteadai/tools/data/staging/round6a.json","w"),indent=1,ensure_ascii=False)
print(len(OUT))
