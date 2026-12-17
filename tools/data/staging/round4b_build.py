import json
D="2026-12-17"
def S(source,url,quote,tier=1): return {"source":source,"url":url,"quote":quote,"tier":tier,"date":D}
def E(**k):
    base=dict(id=None,name=None,alternative_names=[],route="oral",indication=None,dose_mg_per_kg=None,
      frequency=None,max_single_dose_mg=None,max_daily_mg=None,max_daily_mg_per_kg=None,min_age_years=None,
      max_age_years=None,min_weight_kg=None,max_weight_kg=None,newborn_ok=False,adult_dose_mg=None,adult_dose=None,
      fixed_dose=None,duration=None,strengths=[],contraindications=[],warnings=[],seek_help=[],sources=[],
      disagreements=[],status="Provisional",alternative_doses=[],field_notes=[])
    for x in k:
        assert x in base or x=="doses_per_day", x
    base.update(k); return base
def A(**k):
    base=dict(label=None,when=None,dose_mg_per_kg=None,frequency=None,max_single_dose_mg=None,max_daily_mg=None,
      max_daily_mg_per_kg=None,duration=None,fixed_dose=None,source_url=None,quote=None,min_age_years=None,
      max_age_years=None,min_weight_kg=None,max_weight_kg=None,covers_outside_main=False)
    for x in k: assert x in base or x=="doses_per_day", x
    base.update(k); return base
FX="[fetch-tool excerpt; fetch tool returns a model summary, not raw page text]"
# ---------------- URLs (all returned by WebSearch or by a fetched page)
U=dict(
 cdc_em="https://www.cdc.gov/lyme/hcp/clinical-care/erythema-migrans-rash.html",
 nice_lyme_pdf="https://www.nice.org.uk/guidance/ng95/resources/lyme-disease-pdf-1837756839877",
 nice_lyme="https://www.nice.org.uk/guidance/ng95/chapter/Recommendations",
 aafp_lyme="https://www.aafp.org/pubs/afp/issues/2021/1200/p652.html",
 cdc_pep="https://stacks.cdc.gov/view/cdc/119586/cdc_119586_DS1.pdf",
 msf_doxy="https://medicalguidelines.msf.org/en/viewport/EssDr/english/doxycycline-oral-16683506.html",
 msf_penv="https://medicalguidelines.msf.org/en/viewport/EssDr/english/phenoxymethylpenicillin-penicillin-v-oral-16684434.html",
 nice_throat="https://nice.org.uk/guidance/ng84/resources/sore-throat-acute-antimicrobial-prescribing-pdf-1837694694085",
 msf_nitro="https://medicalguidelines.msf.org/en/viewport/EssDr/english/nitrofurantoin-oral-16684353.html",
 msf_fosfo="https://medicalguidelines.msf.org/en/viewport/EssDr/english/fosfomycin-trometamol-oral-16683787.html",
 nice_uti="https://www.nice.org.uk:443/guidance/ng109/resources/urinary-tract-infection-lower-antimicrobial-prescribing-pdf-66141546350533",
 msf_clinda="https://medicalguidelines.msf.org/en/viewport/EssDr/english/clindamycin-oral-16683372.html",
 msf_ceftri="https://medicalguidelines.msf.org/en/viewport/EssDr/english/ceftriaxone-injectable-16682532.html",
 msf_ugti="https://medicalguidelines.msf.org/en/viewport/CG/english/upper-genital-tract-infections-ugti-18482365.html",
 msd_pid="https://www.msdmanuals.com/professional/multimedia/table/regimens-for-treatment-of-pelvic-inflammatory-disease",
 hse_pid="https://assets.hse.ie/media/documents/Pelvic_inflammatory_disease_guideline.pdf",
 aafp_pid="https://www.aafp.org/afp/2026/1200/pelvic-inflammatory-disease",
 msf_clotri="https://medicalguidelines.msf.org/en/viewport/EssDr/english/clotrimazole-vaginal-tablet-16687079.html",
 nhs_clotri="https://www.nhs.uk/medicines/clotrimazole/?hl=ar-001",
 msf_bruc="https://medicalguidelines.msf.org/en/viewport/CG/english/brucellosis-16689930.html",
 cdc_bruc="https://www.cdc.gov/brucellosis/treatment/",
 msd_bruc="https://www.msdmanuals.com/professional/infectious-diseases/gram-negative-bacilli/brucellosis",
 cdc_q="https://www.cdc.gov/q-fever/hcp/clinical-guidance/",
 msf_vitc="https://medicalguidelines.msf.org/en/viewport/EssDr/english/ascorbic-acid-vitamin-c-oral-16685261.html",
 msf_vitd="https://medicalguidelines.msf.org/en/viewport/EssDr/english/colecalciferol-vitamin-d3-oral-16686762.html",
 msf_b1="https://medicalguidelines.msf.org/en/viewport/EssDr/english/thiamine-vitamin-b1-oral-16684704.html",
 mhgap="https://www.afro.who.int/sites/default/files/2017-06/9789241549790-eng.pdf",
 msf_b3="https://medicalguidelines.msf.org/en/viewport/EssDr/english/nicotinamide-vitamin-pp-vitamin-b3-oral-16684331.html",
 msf_iod="https://medicalguidelines.msf.org/en/viewport/EssDr/english/iodized-oil-oral-16683900.html",
 msf_iron="https://medicalguidelines.msf.org/en/viewport/EssDr/english/ferrous-salts-16683659.html",
 msf_ami="https://medicalguidelines.msf.org/en/viewport/EssDr/english/amitriptyline-oral-16685047.html",
 msf_cbz="https://medicalguidelines.msf.org/en/viewport/EssDr/english/carbamazepine-oral-16685480.html",
)
s_cdc_em=S("CDC, Clinical Care and Treatment of Erythema Migrans Rash (last reviewed 27 Mar 2026)",U["cdc_em"],
 "Children: Doxycycline 4.4 mg/kg per day orally, divided into 2 doses; max 100 mg per dose; 10-14 days. Amoxicillin 50 mg/kg per day orally, divided into 3 doses; max 500 mg per dose; 14 days. Adults: doxycycline 100 mg twice per day, 10-14 days; amoxicillin 500 mg three times per day, 14 days "+FX)
s_nice_lyme=S("NICE NG95 Lyme disease (2018, minor update May 2026), Tables 1-2",U["nice_lyme_pdf"],
 "Adults and young people 12+: doxycycline 100 mg twice per day or 200 mg once per day for 21 days; amoxicillin 1 g 3 times per day for 21 days. Children 9 to 12: doxycycline 5 mg/kg in 2 divided doses on day 1 followed by 2.5 mg/kg daily in 1 or 2 divided doses for a total of 21 days. Amoxicillin for children 33 kg and under: 30 mg/kg 3 times per day for 21 days "+FX)
s_nice_rec=S("NICE NG95 Lyme disease, Recommendations page",U["nice_lyme"],
 "Oral doxycycline for children under 45 kg: 5 mg/kg in 2 divided doses on day 1 followed by 2.5 mg/kg daily in 1 or 2 divided doses for a total of 21 days. For severe infections, up to 5 mg/kg daily for 21 days. [9-12 years; under 9: amoxicillin] "+FX)
s_aafp_lyme=S("AAFP, Lyme Disease: Updated Recommendations from the IDSA, AAN, and ACR (Am Fam Physician 2021)",U["aafp_lyme"],
 "Doxycycline, 200 mg as a single dose; For children, doxycycline, 4.4 mg per kg up to 200 mg; Treatment recommended within 72 hours of tick removal; High-risk tick bites include those from an Ixodes tick in an endemic area that was attached for 36 hours or more. EM: Doxycycline, 100 mg twice daily for 10 days; Amoxicillin, 500 mg three times daily for 14 days "+FX,2)
s_cdc_pep=S("CDC, Lyme Disease Prophylaxis After Tick Bite (stacks.cdc.gov flowchart, undated)",U["cdc_pep"],
 "Single dose of doxycycline (200 mg for adults or 4.4 mg/kg for children of any age weighing less than 45 kg); 72-hour window after tick removal "+FX)
s_msf_doxy=S("MSF Essential Drugs, DOXYCYCLINE oral (last updated Sep 2023)",U["msf_doxy"],
 "In children under 8 years, doxycycline can be used in treatments no longer than 21 days. [quote copied from live entry doxycycline_general; not re-opened in round 4b]")
out=[]
LYME_WARN=["Tooth staining: MSF allows doxycycline under 8 years only for courses no longer than 21 days (quoted in doxycycline_general). NICE uses amoxicillin under 9 years instead.",
 "Do not combine with vitamin A or oral retinoids (Medsafe, quoted in doxycycline_general).",
 "Give iron, zinc, calcium or antacids 2 hours apart (MSF, quoted in doxycycline_general)."]
out.append(E(id="doxycycline_lyme",name="Doxycycline",alternative_names=["Vibramycin","Doxine"],
 indication="Lyme disease: early, erythema migrans (bull's-eye rash) or non-focal symptoms, child under 45 kg",
 dose_mg_per_kg=[2.2,2.2],frequency="twice daily (4.4 mg/kg per day divided into 2 doses)",doses_per_day=[2,2],
 max_single_dose_mg=100,max_daily_mg=None,max_weight_kg=45,newborn_ok=False,
 duration="10-14 days (CDC); NICE 21 days",strengths=["100 mg tablet"],
 contraindications=["Allergy to any tetracycline","Pregnancy: use amoxicillin (see amoxicillin Lyme entry); CDC says regimens may need adjusting for pregnancy"],
 warnings=LYME_WARN,seek_help=["Facial palsy, heart symptoms (palpitations, fainting), swollen joints, or meningitis signs: these are not early Lyme - get help (different treatment)."],
 sources=[s_cdc_em,s_nice_rec,s_nice_lyme],
 disagreements=["OWNER DECISION 2026-11-19 (children 9-12): 'both and notate the difference', neither ranked. CDC: 2.2 mg/kg twice daily (4.4 mg/kg/day), max 100 mg per dose, 10-14 days. NICE: 5 mg/kg in 2 doses on day 1, then 2.5 mg/kg daily in 1 or 2 doses, 21 days (severe: up to 5 mg/kg daily). Difference: after day 1 NICE gives about half the CDC daily amount but for longer (21 vs 10-14 days). CDC sits in the main slot only because the calculator needs one; it is NOT ranked above NICE.",
  "Age: CDC table gives the child dose with no age limit; NICE uses doxycycline only from 9 years (amoxicillin under 9). Under 9 both are shown: CDC doxycycline here, NICE amoxicillin in amoxicillin_lyme."],
 status="Provisional",
 alternative_doses=[A(label="NICE 9 to 12 years (owner: shown alongside CDC, neither ranked)",when="children 9 to under 12, under 45 kg",
  dose_mg_per_kg=[2.5,2.5],frequency="day 1: 5 mg/kg in 2 divided doses (2.5 mg/kg each); then 2.5 mg/kg daily in 1 or 2 divided doses",doses_per_day=[1,2],
  duration="21 days total (severe: up to 5 mg/kg daily for 21 days)",source_url=U["nice_lyme"],
  quote="5 mg/kg in 2 divided doses on day 1 followed by 2.5 mg/kg daily in 1 or 2 divided doses for a total of 21 days",
  min_age_years=9,max_age_years=11.99,max_weight_kg=45)],
 field_notes=["Provisional: owner's both-and-notate decision means the two sources do not agree on the after-day-1 dose.",
  "max_weight 45: NICE 'children under 45 kg'; CDC child cap 100 mg/dose reached at 45.5 kg (writer arithmetic).",
  "No minimum age set: CDC EM table gives no age limit (writer reading). Newborns refused: no opened source mentions newborns for Lyme. COORDINATOR/OWNER QUESTION: keep under-8 doxycycline for Lyme, or set min_age 8/9 so amoxicillin is the only answer?",
  "NICE alt doses_per_day [1,2]: upper total 5 mg/kg/day = day-1 total and NICE severe maximum."]))
out.append(E(id="doxycycline_lyme_adult",name="Doxycycline",alternative_names=["Vibramycin","Doxine"],
 indication="Lyme disease: early, erythema migrans or non-focal symptoms, 45 kg and over and adults",
 min_weight_kg=45,adult_dose_mg=100,adult_dose="100 mg twice daily",
 fixed_dose="45 kg and over and adults: 100 mg twice daily for 10-14 days (CDC; AAFP/IDSA 10 days; NICE 21 days, or 200 mg once daily).",
 duration="CDC 10-14 days; AAFP/IDSA 10 days; NICE 21 days",strengths=["100 mg tablet"],
 contraindications=["Allergy to any tetracycline","Pregnancy: use amoxicillin (amoxicillin_lyme_adult)"],
 warnings=LYME_WARN[1:],seek_help=["Facial palsy, heart symptoms, swollen joints, meningitis signs: get help (different treatment)."],
 sources=[s_cdc_em,s_aafp_lyme,s_nice_lyme],
 disagreements=["Dose agrees (100 mg twice daily: CDC, AAFP/IDSA, NICE). Duration differs: CDC 10-14 days, AAFP/IDSA 10 days, NICE 21 days. NICE also allows 200 mg once daily."],
 status="Verified",field_notes=["Verified on dose (3 Tier 1/2 sources agree); duration shown from each source.","min_weight 45 = same boundary as child entry (chosen to meet it)."]))
out.append(E(id="doxycycline_lyme_prophylaxis",name="Doxycycline",alternative_names=["Vibramycin","Doxine"],
 indication="Lyme disease prevention after a high-risk tick bite: single dose, child under 45 kg",
 dose_mg_per_kg=[4.4,4.4],frequency="once (single dose)",doses_per_day=[1,1],max_single_dose_mg=200,max_weight_kg=45,
 duration="single dose, within 72 hours of tick removal",strengths=["100 mg tablet"],
 contraindications=["Allergy to any tetracycline","Not for every bite: only Ixodes (deer/black-legged) tick, Lyme area, attached 36 hours or more / engorged, within 72 h of removal (AAFP, CDC)"],
 warnings=["Watch the bite site for 30 days; a spreading rash or fever still needs treatment (prophylaxis does not rule Lyme out)."],
 seek_help=["Rash at the bite, fever, aches in the weeks after the bite: treat as Lyme (doxycycline_lyme)."],
 sources=[s_cdc_pep,s_aafp_lyme],
 disagreements=["CDC and AAFP/IDSA agree: 4.4 mg/kg, single dose; AAFP cap 200 mg. CDC: 'children of any age'. NICE NG95 (opened) does not mention prophylaxis."],
 status="Verified",field_notes=["max_single 200 = AAFP 'up to 200 mg'.","Newborns refused (no source names them; CDC 'any age' read as from 1 month - chosen, cautious).","The 30-day watch warning is writer wording (not quoted) - vetter to source or delete."]))
out.append(E(id="doxycycline_lyme_prophylaxis_adult",name="Doxycycline",alternative_names=["Vibramycin","Doxine"],
 indication="Lyme disease prevention after a high-risk tick bite: single dose, 45 kg and over and adults",
 min_weight_kg=45,adult_dose_mg=200,adult_dose="200 mg once",
 fixed_dose="45 kg and over and adults: 200 mg as a single dose within 72 hours of tick removal (CDC, AAFP/IDSA).",
 duration="single dose",strengths=["100 mg tablet"],
 contraindications=["Allergy to any tetracycline","Only after a high-risk bite (Ixodes tick, Lyme area, attached 36 h+ / engorged, within 72 h)"],
 warnings=["Pregnancy: no opened source covers single-dose prophylaxis in pregnancy (MSF doxycycline page: single dose OK in pregnancy - quoted in doxycycline_general contraindications)."],
 seek_help=["Rash or fever in the following weeks: treat as Lyme."],sources=[s_cdc_pep,s_aafp_lyme],
 disagreements=["CDC and AAFP agree: 200 mg single dose."],status="Verified"))
# amoxicillin Lyme
out.append(E(id="amoxicillin_lyme",name="Amoxicillin",alternative_names=["Amoxil","amoxycillin"],
 indication="Lyme disease: early, erythema migrans, child (alternative to doxycycline; first choice under 9 in NICE)",
 dose_mg_per_kg=[16.666,16.666],frequency="3 times daily (50 mg/kg per day divided into 3 doses)",doses_per_day=[3,3],
 max_single_dose_mg=500,max_daily_mg_per_kg=50,max_age_years=17.99,newborn_ok=False,duration="14 days (CDC); NICE 21 days",
 strengths=["250 mg and 500 mg capsules","125 mg/5 ml and 250 mg/5 ml suspension"],
 contraindications=["Penicillin allergy"],warnings=[],seek_help=["Facial palsy, heart symptoms, swollen joints: get help."],
 sources=[s_cdc_em,s_nice_rec,s_nice_lyme],
 disagreements=["Same use, same measure (mg/kg/day): CDC 50 mg/kg/day in 3 doses, max 500 mg per dose, 14 days; NICE 30 mg/kg 3 times daily (90 mg/kg/day), 33 kg and under, 21 days. Main = CDC (lower). OWNER QUESTION: confirm lower = main here (as for pneumonia), or 'both and notate'."],
 status="Provisional",
 alternative_doses=[A(label="NICE children 33 kg and under",when="children under 12, 33 kg and under",dose_mg_per_kg=[30,30],
  frequency="3 times per day",doses_per_day=[3,3],duration="21 days",source_url=U["nice_lyme"],
  quote="Oral amoxicillin for children 33 kg and under: 30 mg/kg 3 times per day for 21 days",
  max_age_years=11.99,max_weight_kg=33.01)],
 field_notes=["16.666 mg/kg per dose = 50 mg/kg/day / 3, rounded down so 3 doses never exceed the 50 mg/kg/day read on CDC (writer arithmetic). 50 mg/kg/day kept as the daily max.",
  "max_age 17.99: CDC table says 'children' with no age; 18 = calculator adult age (chosen).",
  "NICE max_weight 33.01 encodes '33 kg and under' (calculator excludes weight equal to max) - writer encoding.",
  "Newborns refused: no opened Lyme source names them."]))
out.append(E(id="amoxicillin_lyme_adult",name="Amoxicillin",alternative_names=["Amoxil","amoxycillin"],
 indication="Lyme disease: early, erythema migrans, adults incl. pregnancy (alternative to doxycycline)",
 min_age_years=18,adult_dose_mg=500,adult_dose="500 mg three times daily",frequency="three times daily",doses_per_day=[3,3],
 fixed_dose="Adults (also pregnant women): 500 mg three times daily for 14 days (CDC, AAFP/IDSA). NICE: 1 g three times daily for 21 days.",
 duration="14 days (CDC, AAFP); NICE 21 days",strengths=["500 mg capsule"],contraindications=["Penicillin allergy"],
 warnings=["Pregnancy: NICE says treat with 'appropriate antibiotics for the stage of pregnancy'; CDC says regimens may need adjusting for pregnancy. Amoxicillin avoids doxycycline (MSF: avoid doxycycline in 2nd/3rd trimester)."],
 sources=[s_cdc_em,s_aafp_lyme,s_nice_lyme],
 disagreements=["CDC and AAFP/IDSA agree: 500 mg three times daily, 14 days. NICE: 1 g three times daily, 21 days (same use; main = lower, CDC/AAFP)."],
 status="Verified",
 alternative_doses=[A(label="NICE adults and young people 12+",when="12 and over",fixed_dose="1 g 3 times per day for 21 days",
  frequency="3 times per day",doses_per_day=[3,3],duration="21 days",source_url=U["nice_lyme_pdf"],quote="Amoxicillin: 1 g 3 times per day for 21 days",min_age_years=12)],
 field_notes=["fixed_dose starts with 'Adults' so the calculator refuses under 18; under 18 uses amoxicillin_lyme (capped 500 mg/dose = same as adult)."]))
# penicillin V strep throat
s_msf_penv=S("MSF Essential Drugs, PHENOXYMETHYLPENICILLIN = PENICILLIN V oral (content updated Jul 2026)",U["msf_penv"],
 "Streptococcal pharyngitis/scarlet fever, 2 times daily: under 1 year (under 10 kg) 125 mg; 1 to under 6 years (10 to under 21 kg) 250 mg; 6 to under 12 years (21 to under 39 kg) 500 mg; 12 years and adult (39 kg and over) 1 g; 10 days "+FX)
s_nice_throat=S("NICE NG84 Sore throat (acute): antimicrobial prescribing (2018, updated Feb 2023)",U["nice_throat"],
 "Phenoxymethylpenicillin: 1 to 11 months 62.5 mg four times a day or 125 mg twice a day; 1 to 5 years 125 mg 4x or 250 mg 2x; 6 to 11 years 250 mg 4x or 500 mg 2x; 12 to 17 years and adults 500 mg 4x or 1,000 mg 2x; 5 to 10 days "+FX)
PENV_C=["Penicillin allergy (MSF): see clindamycin / NICE clarithromycin or erythromycin (not in this table)."]
PENV_W=["Caution in cephalosporin allergy and severe kidney disease (MSF).","Do not combine with methotrexate (MSF)."]
for pid,lab,mn,mx,nb,txt,q2 in [
 ("penicillin_v_strep_under1","under 1 year (from 1 month)",None,0.99,False,"Under 1 year (under 10 kg): 125 mg twice daily (MSF; NICE 1-11 months 125 mg twice or 62.5 mg four times daily).","1 to 11 months"),
 ("penicillin_v_strep_1to5","1 to 5 years",1,5.99,False,"1 to 5 years (10 to under 21 kg): 250 mg twice daily (MSF, NICE; NICE also 125 mg four times daily).","1 to 5"),
 ("penicillin_v_strep_6to11","6 to 11 years",6,11.99,False,"6 to 11 years (21 to under 39 kg): 500 mg twice daily (MSF, NICE; NICE also 250 mg four times daily).","6 to 11"),
 ("penicillin_v_strep_12plus","12 years and over and adults",12,None,False,"12 years and over and adults (39 kg and over): 1 g twice daily (MSF, NICE; NICE also 500 mg four times daily).","12+")]:
    out.append(E(id=pid,name="Phenoxymethylpenicillin",alternative_names=["penicillin V","Pen V","penicillin VK","Pen VK"],
     indication="strep throat (streptococcal pharyngitis) and scarlet fever: "+lab,min_age_years=mn,max_age_years=mx,newborn_ok=nb,
     fixed_dose=txt,frequency="twice daily",doses_per_day=[2,2],duration="10 days (MSF); NICE 5 to 10 days (5 may cure symptoms; 10 more likely to clear the germ)",
     strengths=["250 mg tablet","125 mg/5 ml and 250 mg/5 ml oral solution"],contraindications=PENV_C,warnings=PENV_W,
     seek_help=["Cannot swallow, drooling, muffled voice, one-sided neck swelling: get help (abscess)."],
     sources=[s_msf_penv,s_nice_throat],
     disagreements=["Amounts agree (MSF and NICE twice-daily doses by age). Duration: MSF 10 days; NICE 5-10 days. MSF age edge 'under 6' = NICE '1 to 5'."],
     status="Verified",field_notes=["Age bands encode MSF '1 to < 6', '6 to < 12' as 5.99/11.99.","Newborns refused: NICE band starts at 1 month; MSF 'under 1 year' has no lower bound (chosen, cautious)." if pid.endswith("under1") else "Bands by age; MSF weight bands in the text."]))
# nitrofurantoin
s_msf_nitro=S("MSF Essential Drugs, NITROFURANTOIN oral (no update date shown)",U["msf_nitro"],
 "Uncomplicated cystitis, without fever or lower back pain, when no other antibiotic can be used. Adult: 100 mg 3 times daily for 5 to 7 days. CONTRA-INDICATED during the last month of pregnancy "+FX)
s_nice_uti=S("NICE NG109 UTI (lower): antimicrobial prescribing (2018, minor update May 2022)",U["nice_uti"],
 "Non-pregnant women 16+: nitrofurantoin 100 mg modified-release twice a day (or, if unavailable, 50 mg four times a day) for 3 days; men 7 days; pregnant 7 days, avoid at term; children 3 months to 11 years 750 micrograms/kg four times a day for 3 days; 12 to 15 years 50 mg four times a day or 100 mg modified-release twice a day for 3 days; fosfomycin 3 g single dose sachet "+FX)
NIT_C=["Kidney impairment (MSF; NICE: not if eGFR under 45)","G6PD deficiency (MSF)","Last month of pregnancy / at term (MSF, NICE)","Breast-feeding: avoid in the baby's first month (MSF)"]
NIT_W=["May cause nausea, headache, brown urine; lung and liver reactions (MSF).","Not with antacids; doses at least 2 hours apart; take with meals (MSF).","Do not use to prevent cystitis (MSF)."]
NIT_H=["Fever, back/flank pain, vomiting: kidney infection - this dose is not enough; get help.","Not better in 48 hours or symptoms in a man/child: get help."]
out.append(E(id="nitrofurantoin_cystitis_child",name="Nitrofurantoin",alternative_names=["Macrobid","Macrodantin"],
 indication="simple cystitis (bladder infection, no fever or back pain): child 3 months to 11 years",
 dose_mg_per_kg=[0.75,0.75],frequency="four times a day",doses_per_day=[4,4],min_age_years=0.25,max_age_years=11.99,
 duration="3 days (NICE)",strengths=["25 mg/5 ml suspension (if stocked)","50 mg capsule"],contraindications=NIT_C,warnings=NIT_W,
 seek_help=NIT_H+["Under 3 months: NICE says refer for IV antibiotics - get help."],sources=[s_nice_uti],
 disagreements=["MSF gives an adult dose only."],status="Provisional",field_notes=["Single source (NICE) -> Provisional. 0.75 mg/kg = 750 micrograms/kg."]))
out.append(E(id="nitrofurantoin_cystitis_12to15",name="Nitrofurantoin",alternative_names=["Macrobid","Macrodantin"],
 indication="simple cystitis (bladder infection, no fever or back pain): 12 to 15 years",
 min_age_years=12,max_age_years=15.99,fixed_dose="12 to 15 years: 50 mg four times a day, or 100 mg modified-release twice a day, for 3 days (NICE).",
 duration="3 days",strengths=["50 mg capsule","100 mg modified-release capsule"],contraindications=NIT_C,warnings=NIT_W,seek_help=NIT_H,
 sources=[s_nice_uti],status="Provisional",field_notes=["Single source (NICE). 15.99 = NICE '12 to 15 years' (under 16)."]))
out.append(E(id="nitrofurantoin_cystitis_adult",name="Nitrofurantoin",alternative_names=["Macrobid","Macrodantin"],
 indication="simple cystitis (bladder infection, no fever or back pain): 16 and over and adults",
 min_age_years=16,adult_dose_mg=100,adult_dose="100 mg modified-release twice a day (NICE)",
 fixed_dose="16 and over: 100 mg modified-release twice a day (or 50 mg four times a day) - women 3 days; men and pregnant women 7 days (NICE). Not in the last month of pregnancy.",
 frequency="twice a day",doses_per_day=[2,2],duration="women 3 days; men and pregnancy 7 days (NICE); MSF 5-7 days",
 strengths=["100 mg modified-release capsule","50 mg and 100 mg capsules"],contraindications=NIT_C,warnings=NIT_W,seek_help=NIT_H,
 sources=[s_nice_uti,s_msf_nitro],
 disagreements=["Same use: NICE 100 mg MR twice a day (200 mg/day) for 3 days (women) vs MSF 100 mg 3 times daily (300 mg/day) for 5-7 days, and MSF only 'when no other antibiotic can be used'. Main = NICE (lower)."],
 status="Provisional",
 alternative_doses=[A(label="MSF adult",when="adults, when no other antibiotic can be used",fixed_dose="100 mg 3 times daily for 5 to 7 days",
  frequency="3 times daily",doses_per_day=[3,3],duration="5 to 7 days",source_url=U["msf_nitro"],quote="Adult: 100 mg 3 times daily for 5 to 7 days",min_age_years=18)],
 field_notes=["NICE 'women 16 and over' / 'men 16 and over' -> min_age 16."]))
out.append(E(id="fosfomycin_cystitis",name="Fosfomycin",alternative_names=["fosfomycin trometamol","Monurol","Monuril"],
 indication="simple cystitis in women (bladder infection, no fever or back pain): 16 and over",
 min_age_years=16,adult_dose_mg=3000,adult_dose="3 g single dose",fixed_dose="Women 16 and over: 3 g as a single dose (one sachet) (MSF, NICE).",
 frequency="once (single dose)",doses_per_day=[1,1],duration="single dose; symptoms should improve within 3 days (MSF)",strengths=["3 g sachet"],
 contraindications=["Severe kidney impairment (MSF)","Allergy to fosfomycin"],
 warnings=["Take between meals or at bedtime - food lowers absorption (MSF).","Pregnancy and breast-feeding: no contra-indication (MSF); MSF also uses it for bacteria in urine in pregnancy. NICE's pregnancy table does not list fosfomycin."],
 seek_help=NIT_H,sources=[s_msf_fosfo:=S("MSF Essential Drugs, FOSFOMYCIN TROMETAMOL oral (no update date shown)",U["msf_fosfo"],
  "Acute uncomplicated cystitis in women, without fever nor flank pain; Asymptomatic bacteriuria in pregnant women. 3 g single dose. Pregnancy: no contra-indication "+FX),s_nice_uti],
 disagreements=["MSF and NICE agree: 3 g single dose. NICE second choice for non-pregnant women 16+; MSF 'women'."],status="Verified",
 field_notes=["min_age 16 from NICE; MSF gives no age. Men/children: no opened source -> calculator text says women; no child dose (refusal under 16)."]))
# clindamycin
s_msf_clinda=S("MSF Essential Drugs, CLINDAMYCIN oral (last updated Sep 2022)",U["msf_clinda"],
 "Children: 10 to 13 mg/kg 3 times daily (max. 600 mg per dose); adult 600 mg 3 times daily; erysipelas and cellulitis 7 to 10 days; includes beta-lactam-allergic patients; 13 years and over (45 kg and over) two 300 mg capsules 3 times daily "+FX)
CL_C=["Allergy to lincosamides (clindamycin/lincomycin)","Past pseudomembranous colitis"]
CL_W=["Severe or bloody diarrhoea (C. difficile colitis): stop; MSF treats with oral metronidazole.","Reduce dose in liver impairment (MSF).","Breast-feeding: only if no alternative; watch the baby's stools (MSF)."]
CL_H=["Spreading redness with fever, red streaks, blistering, or very painful/dark skin: get help (severe or deep infection)."]
out.append(E(id="clindamycin_skin",name="Clindamycin",alternative_names=["Cleocin","Dalacin"],
 indication="skin infection (cellulitis, erysipelas) when allergic to penicillin: child under 45 kg",
 dose_mg_per_kg=[10,13],frequency="3 times daily",doses_per_day=[3,3],max_single_dose_mg=600,max_weight_kg=45,
 duration="7 to 10 days (MSF)",strengths=["150 mg and 300 mg capsules"],contraindications=CL_C,warnings=CL_W,seek_help=CL_H,
 sources=[s_msf_clinda],status="Provisional",
 field_notes=["Single source (MSF) -> Provisional.","Newborns refused: MSF capsule table starts at 1 year/10 kg; mg/kg line names no age (chosen, cautious). Capsules cannot be split for small children - MSF table: 1-<6 y 150 mg, 6-<9 y 300 mg, 9-<13 y 450 mg 3 times daily."]))
out.append(E(id="clindamycin_skin_adult",name="Clindamycin",alternative_names=["Cleocin","Dalacin"],
 indication="skin infection (cellulitis, erysipelas) when allergic to penicillin: 45 kg and over and adults",
 min_weight_kg=45,adult_dose_mg=600,adult_dose="600 mg 3 times daily",fixed_dose="45 kg and over (13 years and over) and adults: 600 mg 3 times daily for 7 to 10 days (MSF).",
 frequency="3 times daily",doses_per_day=[3,3],duration="7 to 10 days",strengths=["300 mg capsule"],contraindications=CL_C,
 warnings=CL_W+["Pregnancy: no contra-indication (MSF)."],seek_help=CL_H,sources=[s_msf_clinda],status="Provisional"))
# ceftriaxone
s_msf_cef=S("MSF Essential Drugs, CEFTRIAXONE injectable (content updated Jul 2026)",U["msf_ceftri"],
 "Neonate: 50 to 80 mg/kg once daily (up to 100 mg/kg for meningitis); Child 1 month and over (< 50 kg): 50 to 100 mg/kg (max. 4 g) once daily; Child 50 kg and over and adult: 1 to 2 g once daily (up to 2 g 2 times daily or 4 g once daily for meningitis; gonococcal: Child under 45 kg: 125 mg IM single dose; Child 45 kg and over and adult: 500 mg IM single dose "+FX)
CF_C=["Allergy to cephalosporins or penicillins (cross-sensitivity) (MSF)","Newborns with jaundice (MSF)","Anyone receiving calcium gluconate; never mix with calcium solutions such as Ringer lactate (MSF)"]
CF_W=["IM: reconstituted with lidocaine solvent - that solution must NEVER be given IV (MSF).","Switch to oral treatment as soon as possible (MSF).","Pregnancy and breast-feeding: no contra-indication (MSF)."]
CF_H=["An injection needs someone trained; severe infections (meningitis, sepsis) need hospital care if at all possible."]
for pid,lab,kw in [
 ("ceftriaxone_severe_newborn","newborn (under 1 month)",dict(dose_mg_per_kg=[50,80],min_age_years=0,max_age_years=0.083,newborn_ok=True,warnings=CF_W+["Use with caution in all newborns, especially premature (MSF). Meningitis: up to 100 mg/kg once daily (MSF)."])),
 ("ceftriaxone_severe_child","child 1 month and over, under 50 kg",dict(dose_mg_per_kg=[50,100],max_single_dose_mg=4000,max_daily_mg=4000,min_age_years=0.083,max_weight_kg=50)),
 ("ceftriaxone_severe_adult","50 kg and over and adults",dict(min_weight_kg=50,adult_dose_mg=1000,adult_dose="1 to 2 g once daily",fixed_dose="50 kg and over and adults: 1 to 2 g once daily (meningitis: up to 2 g twice daily or 4 g once daily) (MSF)."))]:
    kw.setdefault("warnings",CF_W)
    out.append(E(id=pid,name="Ceftriaxone",alternative_names=["Rocephin"],route="IM or IV",
     indication="severe bacterial infection (sepsis, meningitis, pneumonia, typhoid, shigellosis): "+lab,
     frequency="once daily",doses_per_day=[1,1],duration="varies by infection and response; change to oral as soon as possible (MSF)",
     strengths=["250 mg, 1 g powder vials"],contraindications=CF_C,seek_help=CF_H,sources=[s_msf_cef],status="Provisional",
     field_notes=["Single source (MSF) -> Provisional.","0.083 = 1 month (writer arithmetic, same as live entries)."],**kw))
out.append(E(id="ceftriaxone_gonorrhoea",name="Ceftriaxone",alternative_names=["Rocephin"],route="IM",
 indication="gonorrhoea (cervicitis, urethritis): child under 45 kg, single dose",max_weight_kg=45,min_age_years=0.083,
 fixed_dose="Child under 45 kg: 125 mg IM single dose (MSF).",frequency="once (single dose)",duration="single dose",
 strengths=["250 mg powder vial"],contraindications=CF_C,warnings=CF_W,seek_help=["Gonorrhoea in a child can mean abuse: get help."],
 sources=[s_msf_cef],status="Provisional",field_notes=["Single source. Newborn eye infection is a different MSF dose (50 mg/kg IM single, max 125 mg) - not entered (GAP)."]))
out.append(E(id="ceftriaxone_gonorrhoea_adult",name="Ceftriaxone",alternative_names=["Rocephin"],route="IM",
 indication="gonorrhoea (cervicitis, urethritis): 45 kg and over and adults, single dose",min_weight_kg=45,adult_dose_mg=500,
 fixed_dose="45 kg and over and adults: 500 mg IM single dose (MSF).",frequency="once (single dose)",duration="single dose",
 strengths=["250 mg and 1 g powder vials"],contraindications=CF_C,warnings=CF_W,seek_help=["Partners need treatment too."],sources=[s_msf_cef],status="Provisional"))
# PID combination
s_msf_ugti=S("MSF Clinical guidelines, Upper genital tract infections (UGTI) (last updated Mar 2023)",U["msf_ugti"],
 "Outpatient (sexually transmitted): ceftriaxone 500 mg IM single dose (or cefixime 400 mg PO single dose) + doxycycline 100 mg PO twice daily for 14 days + metronidazole 500 mg PO twice daily for 14 days. Pregnancy/breast-feeding: erythromycin 1 g PO twice daily or 500 mg PO four times daily for 14 days instead of doxycycline "+FX)
s_msd_pid=S("MSD Manual Professional, Regimens for Treatment of PID (from CDC 2021 STI guidelines; (c) 2026)",U["msd_pid"],
 "Regimen A: Ceftriaxone 500 mg IM single dose (1 g if over 150 kg) plus doxycycline 100 mg orally twice daily for 14 days and metronidazole 500 mg orally twice daily for 14 days "+FX,2)
s_hse_pid=S("HSE Ireland, Pelvic inflammatory disease guideline v2.0 (reviewed Apr 2024)",U["hse_pid"],
 "Ceftriaxone 1 g deep IM single dose; doxycycline 100 mg oral every 12 hours 14 days; metronidazole 400 mg oral every 12 hours 14 days; doxycycline contraindicated in pregnancy "+FX)
s_aafp_pid=S("AAFP, Pelvic Inflammatory Disease (Am Fam Physician, 1 Dec 2026)",U["aafp_pid"],
 "500-mg intramuscular ceftriaxone dose, followed by oral doxycycline and metronidazole for 14 days; hospitalization indicated for pregnant patients [paraphrase] "+FX,2)
PID_note="Pelvic infection (PID) is treated with THREE medicines together: ceftriaxone once + doxycycline + metronidazole for 14 days (MSF, CDC via MSD). Pregnant: erythromycin replaces doxycycline (MSF); AAFP: hospital care in pregnancy."
PID_H=["Pregnant, very ill, vomiting, high fever, or no better within 72 hours: get help (MSD: re-evaluate, IV treatment).","Partners need treatment too."]
out.append(E(id="ceftriaxone_pelvic",name="Ceftriaxone",alternative_names=["Rocephin"],route="IM",
 indication="pelvic infection (pelvic inflammatory disease, salpingitis): adult women, outpatient, single dose (part of a 3-medicine combination)",
 min_age_years=None,adult_dose_mg=500,fixed_dose="Adult women: 500 mg IM single dose, with doxycycline and metronidazole for 14 days (MSF, CDC via MSD).",
 frequency="once (single dose)",duration="single dose",strengths=["1 g powder vial"],contraindications=CF_C,
 warnings=[PID_note]+CF_W+["MSF oral alternative: cefixime 400 mg by mouth single dose (not in this table)."],seek_help=PID_H,
 sources=[s_msf_ugti,s_msd_pid,s_hse_pid,s_aafp_pid],
 disagreements=["MSF, CDC (via MSD) and AAFP: 500 mg IM. HSE Ireland: 1 g IM (same use). Main = 500 mg (lower, two agreeing). CDC: 1 g if over 150 kg with gonorrhoea."],
 status="Verified",alternative_doses=[A(label="HSE Ireland",when="adult women, outpatient",fixed_dose="1 g deep IM single dose",frequency="once",source_url=U["hse_pid"],quote="1 g deep intramuscular (IM) injection, Single dose",min_age_years=18)],
 field_notes=["fixed_dose starts with 'Adult' -> refused under 18 (no opened source gives an adolescent PID dose)."]))
out.append(E(id="doxycycline_pelvic",name="Doxycycline",alternative_names=["Vibramycin","Doxine"],
 indication="pelvic infection (pelvic inflammatory disease, salpingitis): adult women, not pregnant (part of a 3-medicine combination)",
 adult_dose_mg=100,fixed_dose="Adult women (not pregnant): 100 mg twice daily for 14 days, with ceftriaxone once and metronidazole (MSF, CDC via MSD, HSE).",
 frequency="twice daily",doses_per_day=[2,2],duration="14 days",strengths=["100 mg tablet"],
 contraindications=["Pregnancy (HSE: contraindicated) - MSF uses erythromycin instead (erythromycin_pelvic)","Allergy to any tetracycline"],
 warnings=[PID_note],seek_help=PID_H,sources=[s_msf_ugti,s_msd_pid,s_hse_pid],disagreements=["MSF, CDC (MSD) and HSE agree: 100 mg twice daily, 14 days."],status="Verified"))
out.append(E(id="metronidazole_pelvic",name="Metronidazole",alternative_names=["Flagyl"],
 indication="pelvic infection (pelvic inflammatory disease, salpingitis): adult women (part of a 3-medicine combination)",
 adult_dose_mg=500,fixed_dose="Adult women: 500 mg twice daily for 14 days, with ceftriaxone once and doxycycline (MSF, CDC via MSD). HSE: 400 mg twice daily.",
 frequency="twice daily",doses_per_day=[2,2],duration="14 days",strengths=["250 mg and 500 mg tablets"],
 contraindications=[],warnings=[PID_note,"No alcohol during treatment (standard metronidazole warning - see live metronidazole entries)."],seek_help=PID_H,
 sources=[s_msf_ugti,s_msd_pid,s_hse_pid],
 disagreements=["MSF and CDC (MSD): 500 mg twice daily 14 days. HSE: 400 mg every 12 hours 14 days. Same use. OWNER QUESTION: rule says main = stricter (400 mg, HSE single source); writer put the two agreeing sources (500 mg) as main and HSE as alternative - confirm or swap."],
 status="Provisional",alternative_doses=[A(label="HSE Ireland",when="adult women",fixed_dose="400 mg every 12 hours for 14 days",frequency="every 12 hours",duration="14 days",source_url=U["hse_pid"],quote="400 mg oral, every 12 hours, 14 days",min_age_years=18)],
 field_notes=["Provisional until owner answers which is main. Alcohol warning is writer cross-reference, not read this round."]))
out.append(E(id="erythromycin_pelvic",name="Erythromycin",alternative_names=["Erythrocin","Ery-Tab"],
 indication="pelvic infection (pelvic inflammatory disease, salpingitis): adult women who are pregnant or breast-feeding (replaces doxycycline in the combination)",
 adult_dose_mg=1000,fixed_dose="Adult women, pregnant or breast-feeding: 1 g twice daily or 500 mg four times daily for 14 days, with ceftriaxone once and metronidazole (MSF).",
 frequency="twice daily (or 500 mg four times daily)",doses_per_day=[2,2],duration="14 days",strengths=["250 mg and 500 mg tablets"],
 contraindications=["Single-dose azithromycin does NOT work for this (MSF)."],warnings=[PID_note],seek_help=PID_H+["Pelvic infection in pregnancy: AAFP says hospital care."],
 sources=[s_msf_ugti],status="Provisional",field_notes=["Single source (MSF). Calculator mg (1 g x 2) is the twice-daily option; the 500 mg x 4 option is in the text (same 2 g/day)."]))
# clotrimazole
s_msf_clo=S("MSF Essential Drugs, CLOTRIMAZOLE vaginal tablet (no update date shown)",U["msf_clotri"],
 "Vaginal candidiasis. Adult: one vaginal tablet [500 mg] single dose, at bedtime, preferably lying down; 100 mg tablet: once daily at bedtime for 6 days; pregnancy: no contra-indication but do not use the applicator; may damage latex condoms "+FX)
s_nhs_clo=S("NHS, Clotrimazole (page last reviewed 8 Jul 2026)",U["nhs_clotri"],
 "100mg pessary - use 1 pessary every night for 6 nights in a row or 2 pessaries for 3 nights in a row; 200mg pessary - 1 every night for 3 nights; 500mg pessary - use 1 pessary for 1 night only. Cream: 2 or 3 times a day for 2 to 4 weeks. Thrush: may not be suitable if 15 or younger or over 60 "+FX)
out.append(E(id="clotrimazole_vaginal",name="Clotrimazole",alternative_names=["Canesten","Lotrimin","Gyne-Lotrimin"],route="vaginal",
 indication="vaginal thrush (vaginal yeast infection, candidiasis): 16 and over",min_age_years=16,
 fixed_dose="16 and over: one 500 mg vaginal tablet (pessary) once at bedtime, OR 100 mg every night for 6 nights (MSF, NHS); NHS also 200 mg every night for 3 nights.",
 frequency="once (500 mg) or once nightly",duration="500 mg: single dose; 100 mg: 6 nights; 200 mg: 3 nights",strengths=["500 mg vaginal tablet with applicator","100 mg and 200 mg pessaries"],
 contraindications=[],warnings=["Damages latex condoms and diaphragms (up to 5 days after, NHS).","Pregnancy: can be used, but do NOT use the applicator - insert by hand (MSF; NHS: check first).","Do not stop during a period (MSF)."],
 seek_help=["Not better after 7 days (NHS), 15 or younger or over 60 (NHS), fever or pelvic pain, or repeated episodes: get help."],
 sources=[s_msf_clo,s_nhs_clo],disagreements=["MSF and NHS agree on 500 mg once and 100 mg for 6 nights. NHS adds 200 mg for 3 nights."],status="Verified",
 field_notes=["min_age 16 from NHS ('15 or younger may not be suitable'); MSF says 'adult'. Under 16: refusal (get help)."]))
out.append(E(id="clotrimazole_skin",name="Clotrimazole",alternative_names=["Canesten","Lotrimin"],route="topical",
 indication="fungal skin infection (ringworm, athlete's foot, jock itch, candida rash): cream",
 fixed_dose="Cream 1% (or 2%): apply thinly 2 or 3 times a day for 2 to 4 weeks, depending on what it is for (NHS).",
 frequency="2 or 3 times a day",duration="2 to 4 weeks",strengths=["1% cream"],warnings=["Cream damages latex condoms/diaphragms if used on genitals (NHS)."],
 seek_help=["Not better after 7 days (NHS); scalp or nail fungus (cream will not reach it); spreading redness or fever."],
 sources=[s_nhs_clo],status="Provisional",
 field_notes=["Single source (NHS) -> Provisional. NHS: 'Most adults and children can use' - no age given; newborns refused (chosen, cautious)."]))
# brucellosis / Q fever (doxycycline + partners)
s_msf_br=S("MSF Clinical guidelines, Brucellosis (last updated Sep 2022)",U["msf_bruc"],
 "Doxycycline PO for 6 weeks: Children >= 8 years and < 45 kg: 2 to 2.2 mg/kg (max. 100 mg) 2 times daily; Children >= 45 kg and adults: 100 mg 2 times daily. Rifampicin PO 6 weeks: Children 15 to 20 mg/kg (max. 600 mg) once daily; Adults 600 to 900 mg once daily. Co-trimoxazole children < 8 years: 20 mg SMX + 4 mg TMP/kg (max. 800 mg SMX + 160 mg TMP) 2 times daily. Pregnant/breast-feeding: rifampicin. Localised forms 6 weeks to 4 months "+FX)
s_cdc_br=S("CDC, Brucellosis treatment (last reviewed 12 Nov 2012)",U["cdc_bruc"],"Generally, the antibiotics doxycycline and rifampin are recommended in combination for a minimum of 6-8 weeks. [no doses on page]")
s_msd_br=S("MSD Manual Professional, Brucellosis (full review Jun 2024)",U["msd_bruc"],"In patients > 8 years, doxycycline plus rifampin...; In children < 8 years, TMP/SMX and rifampin for 4 to 6 weeks have been used [no mg doses on page] "+FX,2)
BR_note="Brucellosis needs TWO medicines together for 6 weeks (MSF; CDC 6-8 weeks): 8 and over - doxycycline + rifampicin; under 8 - co-trimoxazole + rifampicin; pregnant/breast-feeding - rifampicin (MSF). Bone/joint or other localised forms: 6 weeks to 4 months (MSF)."
BR_H=["Back/joint pain with fever, heart or nerve symptoms: localised or complicated brucellosis - get help (longer treatment, often 3 medicines)."]
out.append(E(id="doxycycline_brucellosis",name="Doxycycline",alternative_names=["Vibramycin","Doxine"],
 indication="brucellosis (undulant fever, from raw milk or livestock): child 8 years and over, under 45 kg (with rifampicin)",
 dose_mg_per_kg=[2,2.2],frequency="2 times daily",doses_per_day=[2,2],max_single_dose_mg=100,min_age_years=8,max_weight_kg=45,
 duration="6 weeks (MSF); CDC minimum 6-8 weeks",strengths=["100 mg tablet"],contraindications=["Under 8: use co-trimoxazole + rifampicin (MSF)","Pregnancy/breast-feeding: rifampicin only (MSF)"],
 warnings=[BR_note]+LYME_WARN[1:],seek_help=BR_H,sources=[s_msf_br,s_cdc_br,s_msd_br],
 disagreements=["Only MSF gives doses. CDC (6-8 weeks) and MSD (6 weeks; doxycycline over 8) agree on drugs and duration, no mg."],
 status="Provisional",field_notes=["Dose single source (MSF) -> Provisional."]))
out.append(E(id="doxycycline_brucellosis_adult",name="Doxycycline",alternative_names=["Vibramycin","Doxine"],
 indication="brucellosis (undulant fever, from raw milk or livestock): 45 kg and over and adults (with rifampicin)",
 min_weight_kg=45,min_age_years=8,adult_dose_mg=100,fixed_dose="45 kg and over and adults: 100 mg 2 times daily for 6 weeks, with rifampicin (MSF).",
 frequency="2 times daily",doses_per_day=[2,2],duration="6 weeks",strengths=["100 mg tablet"],contraindications=["Pregnancy/breast-feeding: rifampicin only (MSF)"],
 warnings=[BR_note],seek_help=BR_H,sources=[s_msf_br,s_cdc_br,s_msd_br],status="Provisional"))
out.append(E(id="rifampicin_brucellosis",name="Rifampicin",alternative_names=["rifampin","Rifadin"],
 indication="brucellosis (undulant fever): child (with doxycycline from 8 years, with co-trimoxazole under 8)",
 dose_mg_per_kg=[15,20],frequency="once daily",doses_per_day=[1,1],max_single_dose_mg=600,max_daily_mg=600,max_age_years=17.99,
 duration="6 weeks (MSF)",strengths=["150 mg and 300 mg capsules/tablets"],contraindications=[],
 warnings=[BR_note,"Turns urine, tears and sweat orange-red (standard; not read this round)."],seek_help=BR_H,sources=[s_msf_br],
 status="Provisional",field_notes=["Single source (MSF). max_age 17.99: MSF 'Children' vs 'Adults' (chosen boundary = calculator adult age).","Newborns refused (no source names them).","Orange-urine warning is writer knowledge - vetter to source or delete."]))
out.append(E(id="rifampicin_brucellosis_adult",name="Rifampicin",alternative_names=["rifampin","Rifadin"],
 indication="brucellosis (undulant fever): adults, including pregnant or breast-feeding women (rifampicin alone in pregnancy)",
 min_age_years=18,adult_dose_mg=600,fixed_dose="Adults: 600 to 900 mg once daily for 6 weeks, with doxycycline; pregnant or breast-feeding women: rifampicin (MSF).",
 frequency="once daily",doses_per_day=[1,1],duration="6 weeks",strengths=["150 mg and 300 mg capsules/tablets"],
 warnings=[BR_note,"Rifampicin weakens hormonal contraceptives and many other medicines (standard interaction; not read this round)."],seek_help=BR_H,
 sources=[s_msf_br],status="Provisional",field_notes=["Single source. MSF table gives 'rifampicin' for pregnancy without a separate dose; adult dose assumed to apply (writer reading).","Interaction warning is writer knowledge - vetter to source or delete."]))
out.append(E(id="cotrimoxazole_brucellosis",name="Co-trimoxazole",alternative_names=["trimethoprim-sulfamethoxazole","TMP-SMX","sulfamethoxazole-trimethoprim","Bactrim","Septra"],
 indication="brucellosis (undulant fever): child under 8 years (with rifampicin)",
 dose_mg_per_kg=[20,20],frequency="2 times daily",doses_per_day=[2,2],max_single_dose_mg=800,max_age_years=7.99,
 duration="6 weeks (MSF); MSD 4 to 6 weeks",strengths=["400 mg SMX + 80 mg TMP tablet","200 mg SMX + 40 mg TMP per 5 ml suspension"],
 contraindications=[],warnings=["mg here = SULFAMETHOXAZOLE (SMX) part: 20 mg SMX + 4 mg TMP per kg, max 800 mg SMX + 160 mg TMP per dose (MSF).",BR_note],seek_help=BR_H,
 sources=[s_msf_br,s_msd_br],disagreements=["Only MSF gives the dose; MSD: 'TMP/SMX and rifampin for 4 to 6 weeks have been used'."],status="Provisional",
 field_notes=["Newborns refused (no source names them; sulfonamides in newborns not checked this round)."]))
s_cdc_q=S("CDC, Clinical Guidance for Q fever (last reviewed 23 Nov 2026)",U["cdc_q"],
 "Adults: Doxycycline, 100 mg every 12 hours for 14 days. Children 8 years or older: doxycycline, 2.2 mg/kg body weight (up to 100mg) every 12 hours for 14 days. Children under 8, mild illness: 5 days; high-risk: 14 days. Pregnancy: trimethoprim/sulfamethoxazole, 160 mg/800 mg given every 12 hours throughout pregnancy but not beyond 32 weeks gestation "+FX)
Q_H=["Q fever in pregnancy, heart-valve disease, or symptoms lasting months: get help (chronic Q fever: doxycycline + hydroxychloroquine for at least 18 months, CDC)."]
out.append(E(id="doxycycline_q_fever",name="Doxycycline",alternative_names=["Vibramycin","Doxine"],
 indication="Q fever (acute, from goats, sheep, cattle, birthing fluids): child",
 dose_mg_per_kg=[2.2,2.2],frequency="every 12 hours",doses_per_day=[2,2],max_single_dose_mg=100,max_age_years=17.99,
 duration="14 days; under 8 years with mild illness: 5 days (CDC)",strengths=["100 mg tablet"],contraindications=["Pregnancy: co-trimoxazole instead (cotrimoxazole_q_fever_pregnancy)"],
 warnings=LYME_WARN[1:],seek_help=Q_H,sources=[s_cdc_q,s_msf_doxy],
 disagreements=["Dose single source for Q fever (CDC); MSF general doxycycline dose (2-2.2 mg/kg, max 100 mg, twice daily) is the same amount but not Q-fever specific."],
 status="Provisional",field_notes=["Newborns refused (CDC names no newborn dose; chosen, cautious). max_age 17.99: CDC 'children' (chosen)."]))
out.append(E(id="doxycycline_q_fever_adult",name="Doxycycline",alternative_names=["Vibramycin","Doxine"],
 indication="Q fever (acute, from goats, sheep, cattle, birthing fluids): adults",min_age_years=18,adult_dose_mg=100,
 fixed_dose="Adults: 100 mg every 12 hours for 14 days (CDC).",frequency="every 12 hours",doses_per_day=[2,2],duration="14 days",
 strengths=["100 mg tablet"],contraindications=["Pregnancy: co-trimoxazole instead (cotrimoxazole_q_fever_pregnancy)"],seek_help=Q_H,sources=[s_cdc_q],status="Provisional"))
out.append(E(id="cotrimoxazole_q_fever_pregnancy",name="Co-trimoxazole",alternative_names=["trimethoprim-sulfamethoxazole","TMP-SMX","sulfamethoxazole-trimethoprim","Bactrim","Septra"],
 indication="Q fever in pregnancy: pregnant women (until 32 weeks)",
 adult_dose_mg=800,fixed_dose="Adult pregnant women: 160 mg trimethoprim / 800 mg sulfamethoxazole every 12 hours throughout pregnancy, but not beyond 32 weeks (CDC).",
 frequency="every 12 hours",doses_per_day=[2,2],duration="throughout pregnancy, not beyond 32 weeks; after 32 weeks consult an infectious disease specialist (CDC)",
 strengths=["800 mg SMX + 160 mg TMP tablet"],contraindications=["Beyond 32 weeks of pregnancy (CDC)"],warnings=["adult_dose_mg 800 = sulfamethoxazole part."],
 seek_help=Q_H,sources=[s_cdc_q],status="Provisional",field_notes=["Single source (CDC). fixed_dose starts with 'Adult' so the calculator refuses under 18 (it cannot check pregnancy; pregnant under-18s get a get-help refusal - chosen, cautious)."]))
# vitamin C
s_vc=S("MSF Essential Drugs, ASCORBIC ACID = VITAMIN C oral (no update date shown)",U["msf_vitc"],
 "Treatment of scurvy - The optimal dose has not been established. For information: Child 1 month to 11 years: 100 mg 3 times daily; Child 12 years and over and adult: 250 mg 3 times daily / or: Child 1 month to 3 years: 100 mg 2 times daily; Child 4 to 11 years: 250 mg 2 times daily; Child 12 years and over and adult: 500 mg 2 times daily. At least 2 weeks. Prevention: Child and adult: 50 mg daily "+FX)
VC_W=["High doses only for scurvy signs (bleeding gums, bruising, poor wound healing). Over 1 g a day: stomach upset, kidney stones (MSF).","Pregnancy: no contra-indication, do not exceed 1 g daily (MSF)."]
out.append(E(id="vitamin_c_scurvy_child",name="Vitamin C",alternative_names=["ascorbic acid"],
 indication="scurvy (vitamin C deficiency) treatment: child 1 month to 11 years, ONLY with signs of scurvy",
 min_age_years=0.083,max_age_years=11.99,fixed_dose="Child 1 month to 11 years: 100 mg 3 times daily (MSF option 1).",
 frequency="3 times daily",doses_per_day=[3,3],duration="at least 2 weeks, until symptoms resolve; then prevention dose (MSF)",
 strengths=["50 mg and 250 mg tablets"],warnings=VC_W,seek_help=["Bleeding, very swollen gums, painful legs and refusing to walk in a child: get help."],
 sources=[s_vc],disagreements=["MSF gives two options ('optimal dose has not been established'); both shown, option 1 in main slot only because the calculator needs one."],
 status="Provisional",alternative_doses=[
  A(label="MSF option 2: 1 month to 3 years",when="1 month to 3 years",fixed_dose="100 mg 2 times daily",frequency="2 times daily",doses_per_day=[2,2],source_url=U["msf_vitc"],quote="Child 1 month to 3 years: 100 mg 2 times daily",min_age_years=0.083,max_age_years=3.99),
  A(label="MSF option 2: 4 to 11 years",when="4 to 11 years",fixed_dose="250 mg 2 times daily",frequency="2 times daily",doses_per_day=[2,2],source_url=U["msf_vitc"],quote="Child 4 to 11 years: 250 mg 2 times daily",min_age_years=4,max_age_years=11.99)],
 field_notes=["Single source (MSF). 3.99 encodes MSF '1 month to 3 years' (under 4)."]))
out.append(E(id="vitamin_c_scurvy_adult",name="Vitamin C",alternative_names=["ascorbic acid"],
 indication="scurvy (vitamin C deficiency) treatment: 12 years and over and adults, ONLY with signs of scurvy",
 min_age_years=12,fixed_dose="12 years and over and adults: 250 mg 3 times daily (MSF option 1).",frequency="3 times daily",doses_per_day=[3,3],
 duration="at least 2 weeks, until symptoms resolve; then prevention dose (MSF)",strengths=["250 mg tablet"],warnings=VC_W,sources=[s_vc],
 disagreements=["MSF option 2: 500 mg 2 times daily (both MSF; shown, not ranked)."],status="Provisional",
 alternative_doses=[A(label="MSF option 2",when="12 and over and adults",fixed_dose="500 mg 2 times daily",frequency="2 times daily",doses_per_day=[2,2],source_url=U["msf_vitc"],quote="Child 12 years and over and adult : 500 mg 2 times daily",min_age_years=12)]))
out.append(E(id="vitamin_c_scurvy_prevention",name="Vitamin C",alternative_names=["ascorbic acid"],
 indication="scurvy prevention (when fresh food is not available): child and adult",
 fixed_dose="Child and adult: 50 mg once daily, as long as the situation requires (MSF).",frequency="once daily",doses_per_day=[1,1],
 duration="as long as the situation requires",strengths=["50 mg tablet"],warnings=VC_W[1:],sources=[s_vc],status="Provisional",
 field_notes=["Single source. Newborns refused (MSF treatment bands start at 1 month; prevention line names no age - chosen, cautious)."]))
# vitamin D
s_vd=S("MSF Essential Drugs, COLECALCIFEROL = VITAMIN D3 oral (no update date shown)",U["msf_vitd"],
 "Treatment: Child < 3 months: 2 000 IU once daily for 3 months; Child from 3 to < 12 months: 2 000 IU once daily for 3 months or 50 000 IU single dose; Child from 12 months to < 12 years: 3 000 to 6 000 IU once daily for 3 months or 150 000 IU single dose; Child >= 12 years and adult: 6 000 IU once daily for 3 months or 300 000 IU single dose. Then Child < 12 months: 400 IU once daily; >= 12 months and adult: 600 IU once daily. Do not exceed 600 000 IU yearly. Prevention: Term neonate: 400 to 800 IU once daily until 6 months of age (high prevalence 600 to 1200 IU); Pregnant woman: 100 000 IU single dose in the 6th or 7th month "+FX)
VD_C=["High calcium in blood or urine, calcium kidney stones, severe kidney impairment (MSF)"]
VD_W=["Units are IU (international units), not mg.","Do not exceed 600,000 IU in a year (MSF).","Stop if signs of overdose: headache, no appetite, nausea, vomiting, thirst, passing lots of urine (MSF).","Avoid with thiazide diuretics (e.g. hydrochlorothiazide) (MSF).","During the first 3 months of treatment also give calcium 500 mg once daily (MSF).","Mother on treatment doses and breast-feeding: do not give vitamin D to the baby (MSF)."]
VD_H=["Rickets (bowed legs, wide wrists, delayed walking, soft skull) needs follow-up; seizures or spasms in a baby (low calcium): get help."]
for pid,lab,kw,txt in [
 ("vitamin_d_rickets_under3m","under 3 months, including newborns",dict(min_age_years=0,max_age_years=0.2499,newborn_ok=True),"Under 3 months: 2,000 IU once daily for 3 months (MSF)."),
 ("vitamin_d_rickets_3to11m","3 to 11 months",dict(min_age_years=0.25,max_age_years=0.99),"3 to 11 months: 2,000 IU once daily for 3 months, OR 50,000 IU as a single dose (MSF)."),
 ("vitamin_d_rickets_1to11y","1 to 11 years",dict(min_age_years=1,max_age_years=11.99),"1 to 11 years: 3,000 to 6,000 IU once daily for 3 months, OR 150,000 IU as a single dose (MSF)."),
 ("vitamin_d_rickets_12plus","12 years and over and adults",dict(min_age_years=12),"12 years and over and adults: 6,000 IU once daily for 3 months, OR 300,000 IU as a single dose (MSF).")]:
    out.append(E(id=pid,name="Vitamin D",alternative_names=["colecalciferol","cholecalciferol","vitamin D3","ergocalciferol","vitamin D2"],
     indication="rickets or vitamin D deficiency treatment (also osteomalacia): "+lab,fixed_dose=txt+" Then maintenance 400 IU daily under 12 months, 600 IU daily from 12 months, as long as needed.",
     frequency="once daily (or single dose)",duration="3 months, then maintenance as long as the situation requires (MSF)",strengths=["colecalciferol 100,000 IU/2 ml ampoule (oral)","drops (IU per drop varies by brand)"],
     contraindications=VD_C,warnings=VD_W,seek_help=VD_H,sources=[s_vd],status="Provisional",
     field_notes=["Single source (MSF) -> Provisional. 0.2499 / 0.99 / 11.99 encode MSF '< 3 months' / '< 12 months' / '< 12 years' (writer arithmetic).","MSF ergocalciferol page only says 'See COLECALCIFEROL'."],**kw))
out.append(E(id="vitamin_d_prevention_infant",name="Vitamin D",alternative_names=["colecalciferol","cholecalciferol","vitamin D3","ergocalciferol","vitamin D2"],
 indication="vitamin D prevention for babies: term newborn to 6 months",min_age_years=0,max_age_years=0.499,newborn_ok=True,
 fixed_dose="Term newborn until 6 months: 400 to 800 IU once daily; where vitamin D deficiency is common: 600 to 1,200 IU once daily (MSF).",
 frequency="once daily",doses_per_day=[1,1],duration="until 6 months of age",strengths=["drops (IU per drop varies by brand)"],contraindications=VD_C,warnings=VD_W[:3],
 seek_help=["Premature babies: MSF dose is for term newborns - get help."],sources=[s_vd],status="Provisional",
 field_notes=["Single source. 0.499 = under 6 months. No opened source gives a routine prevention dose after 6 months (GAP) - only post-treatment maintenance."]))
out.append(E(id="vitamin_d_prevention_pregnancy",name="Vitamin D",alternative_names=["colecalciferol","cholecalciferol","vitamin D3","ergocalciferol","vitamin D2"],
 indication="vitamin D prevention in pregnancy: pregnant women",
 fixed_dose="Adult pregnant women: 100,000 IU as a single dose (one 2 ml ampoule, by mouth) in the 6th or 7th month of pregnancy (MSF).",
 frequency="once (single dose)",duration="single dose",strengths=["100,000 IU/2 ml ampoule"],contraindications=VD_C,warnings=VD_W[:3],sources=[s_vd],status="Provisional",
 field_notes=["Single source. fixed_dose starts with 'Adult' so under 18 is refused (calculator cannot check pregnancy) - chosen, cautious."]))
# thiamine
s_b1=S("MSF Essential Drugs, THIAMINE = VITAMIN B1 oral (no update date shown)",U["msf_b1"],
 "Infantile beriberi: 10 mg once daily, until complete recovery (3 to 4 weeks); Acute beriberi: 50 mg 3 times daily for a few days, until symptoms improve, then 10 mg once daily until complete recovery (several weeks); Mild chronic deficiency: 10 to 25 mg once daily "+FX)
s_mh=S("WHO mhGAP Intervention Guide version 2.0 (2016), SUB module pp.110, 113",U["mhgap"],
 "For alcohol withdrawal only: Give thiamine 100 mg daily for five days (p.110). Wernicke encephalopathy: Treat with thiamine 100-500 mg 2-3 times daily i.v. or i.m. for 3-5 days (p.113) "+FX)
out.append(E(id="thiamine_beriberi",name="Thiamine",alternative_names=["vitamin B1","aneurine"],
 indication="beriberi (vitamin B1 deficiency): child and adult",
 fixed_dose="Acute beriberi: 50 mg 3 times daily for a few days until better, then 10 mg once daily until full recovery (several weeks). Infantile beriberi (breast-fed baby): 10 mg once daily until full recovery (3 to 4 weeks). Mild long-term deficiency: 10 to 25 mg once daily (MSF).",
 frequency="see dose text",duration="until complete recovery (weeks)",strengths=["50 mg tablet","10 mg tablet"],
 contraindications=["None known for oral thiamine (MSF); pregnancy and breast-feeding: no contra-indication (MSF)."],
 warnings=["Severe cases (heart failure, breathing trouble, confusion): injectable thiamine to correct quickly (MSF) - see thiamine_wernicke for the WHO injected dose.","Often comes with other B-vitamin deficiency, especially in heavy drinkers (MSF)."],
 seek_help=["Baby with hoarse/weak cry, vomiting, fast breathing, swelling, or adult with breathlessness or swollen legs: get help urgently (wet beriberi)."],
 sources=[s_b1],status="Provisional",
 field_notes=["Single source (MSF); MSF gives no separate child/adult amounts - one all-ages entry. Newborns refused (chosen, cautious: MSF 'infantile beriberi' names no age)."]))
out.append(E(id="thiamine_alcohol",name="Thiamine",alternative_names=["vitamin B1","aneurine"],
 indication="alcohol withdrawal (heavy drinker stopping): adults",adult_dose_mg=100,
 fixed_dose="Adults in alcohol withdrawal: thiamine 100 mg once daily for 5 days (WHO mhGAP).",frequency="once daily",doses_per_day=[1,1],duration="5 days",
 strengths=["50 mg and 100 mg tablets"],warnings=["Heavy drinkers often lack several B vitamins (MSF)."],
 seek_help=["Confusion, unsteady walking, or abnormal eye movements: possible Wernicke encephalopathy - emergency; injected thiamine (thiamine_wernicke).","Shaking, sweating, seeing things, seizures in withdrawal: get help (withdrawal can kill)."],
 sources=[s_mh,s_b1],disagreements=["Dose from WHO mhGAP only; MSF thiamine page supports deficiency in heavy drinkers but gives no alcohol-specific dose."],status="Provisional",
 field_notes=["fixed_dose starts with 'Adults' -> refused under 18."]))
out.append(E(id="thiamine_wernicke",name="Thiamine",alternative_names=["vitamin B1","aneurine"],route="IM or IV",
 indication="Wernicke encephalopathy (confusion, unsteady gait, eye-movement problems in a heavy drinker): adults",adult_dose_mg=100,
 fixed_dose="Adults: thiamine 100 to 500 mg 2 to 3 times daily by IV or IM injection for 3 to 5 days (WHO mhGAP).",frequency="2 to 3 times daily",doses_per_day=[2,3],
 duration="3 to 5 days",strengths=["100 mg/ml ampoule"],warnings=["Needs someone who can give injections."],seek_help=["This is an emergency: get help."],
 sources=[s_mh],status="Provisional",field_notes=["Single source (WHO mhGAP). adult_dose_mg 100 = low end."]))
# nicotinamide
s_b3=S("MSF Essential Drugs, NICOTINAMIDE = VITAMIN PP = VITAMIN B3 oral (no update date shown)",U["msf_b3"],
 "Child and adult: 100 mg 3 times daily, with a diet rich in protein, until the patient is fully cured. Pregnancy and breast-feeding: avoid, except if clearly needed (safety is not established) "+FX)
out.append(E(id="nicotinamide_pellagra",name="Nicotinamide",alternative_names=["niacinamide","vitamin B3","vitamin PP","niacin"],
 indication="pellagra (vitamin B3 deficiency - rash on sun-exposed skin; diarrhoea; confusion): child and adult",
 fixed_dose="Child and adult: 100 mg 3 times daily, with a protein-rich diet, until fully cured (MSF).",frequency="3 times daily",doses_per_day=[3,3],
 duration="until fully cured",strengths=["50 mg or 100 mg tablet"],contraindications=["Pregnancy and breast-feeding: avoid unless clearly needed (MSF)."],
 warnings=["Only for pellagra signs. Nicotinic acid (niacin) is NOT the same - flushing; MSF: no longer used.","Common where the diet is almost all maize, sorghum or millet (MSF)."],
 seek_help=["Confusion or severe diarrhoea: get help."],sources=[s_b3],status="Provisional",
 field_notes=["Single source (MSF). Newborns refused (chosen, cautious). 'niacin' listed as a lookup name only so a search finds this; warning says it is a different chemical."]))
# iodized oil
s_io=S("MSF Essential Drugs, IODIZED OIL oral (no update date shown)",U["msf_iod"],
 "Prevention and treatment of severe iodine deficiency. 190 mg capsule of iodine. Child under 1 year: 1 capsule (190 mg) once a year; Child from 1 to < 6 years: 2 capsules (380 mg) once a year; Child from 6 to 15 years: 3 capsules (570 mg) once a year; Pregnant woman or women of childbearing age: 2 capsules (380 mg) once a year. Do not administer to patients over 45 years "+FX)
IO_C=["Allergy to iodine; overactive thyroid (hyperthyroidism) (MSF)","Over 45 years (MSF)"]
IO_W=["NOT the same as potassium iodide for a radiation emergency - different use and dose (see potassium_iodide entries).","Once a YEAR only. May cause allergic reactions, thyroid upset (MSF).","Small children: open the capsule and empty it into the mouth (MSF)."]
IO_H=["Goitre (neck swelling) with breathing or swallowing trouble, or a baby with poor feeding and floppiness: get help."]
for pid,lab,kw,txt in [
 ("iodized_oil_under1","child under 1 year",dict(min_age_years=0,max_age_years=0.99,newborn_ok=True),"Child under 1 year: 1 capsule (190 mg iodine) once a year (MSF)."),
 ("iodized_oil_1to5","child 1 to 5 years",dict(min_age_years=1,max_age_years=5.99),"Child 1 to under 6 years: 2 capsules (380 mg iodine) once a year (MSF)."),
 ("iodized_oil_6to15","child 6 to 15 years",dict(min_age_years=6,max_age_years=15.99),"Child 6 to 15 years: 3 capsules (570 mg iodine) once a year (MSF)."),
 ("iodized_oil_women","women of childbearing age and pregnant women, 16 to 45",dict(min_age_years=16,max_age_years=45),"Pregnant women or women of childbearing age: 2 capsules (380 mg iodine) once a year (MSF). MSF gives NO dose for men, and none over 45.")]:
    out.append(E(id=pid,name="Iodized oil",alternative_names=["iodised oil","Lipiodol"],
     indication="severe iodine deficiency (goitre, cretinism), prevention and treatment where it is common: "+lab,fixed_dose=txt,frequency="once a year",
     duration="once a year",strengths=["190 mg iodine capsule"],contraindications=IO_C,warnings=IO_W+(["Pregnancy and breast-feeding: no contra-indication (MSF)."] if "women" in pid else []),
     seek_help=IO_H,sources=[s_io],status="Provisional",
     field_notes=["Single source (MSF). 0.99/5.99 = 'under 1'/'under 6'. 15.99 reads '6 to 15 years' as through 15 (chosen). Women band min_age 16 chosen to follow the 6-15 band; 45 from MSF 'over 45 years' contraindication.","Newborns: MSF 'under 1 year' has no lower bound -> newborn_ok true (as vitamin A under-6-months precedent).","Daily iodine (iodised salt/tablets) dose: no opened source this round (GAP)."],**kw))
# iron 6-11
out.append(E(id="iron_anaemia_6to11",name="Iron (ferrous sulfate/elemental iron)",
 alternative_names=["ferrous sulphate","ferrous mixture","iron","ferrous fumarate","ferrous salts","ferrous sulfate"],
 indication="iron-deficiency anaemia: child 6 to under 12 years",min_age_years=6,max_age_years=11.99,
 fixed_dose="Child 6 to under 12 years: 65 mg ELEMENTAL iron 2 times daily for 3 months (MSF).",frequency="2 times daily",doses_per_day=[2,2],duration="3 months (MSF)",
 strengths=["ferrous sulfate 200 mg tablet = 65 mg elemental iron (MSF tablet; check your label)"],
 warnings=["Doses are ELEMENTAL iron, not tablet weight (ferrous fumarate 140 mg = about 45 mg iron).","Overdose: 20 mg/kg elemental iron is toxic (MSF) - store out of children's reach."],
 sources=[S("MSF Essential Drugs, FERROUS SALTS oral (page undated)",U["msf_iron"],"Child 6 to < 12 years: 65 mg 2 times daily. Treatment: 3 months [quote copied from live entry iron_anaemia; page not re-opened in round 4b]")],
 status="Provisional",
 field_notes=["Fills the gap between iron_anaemia (under 6) and iron_anaemia_adult (12+). Single source -> Provisional. Warnings copied from the live iron entries.","Strength line '200 mg = 65 mg' is writer knowledge NOT read on an opened page - vetter to source or delete."]))
# amitriptyline
s_ami=S("MSF Essential Drugs, AMITRIPTYLINE oral (last updated Mar 2024)",U["msf_ami"],
 "Neuropathic pain, adult: 25 mg once daily at bedtime (Week 1); 50 mg once daily at bedtime (Week 2); 75 mg once daily at bedtime (as of Week 3). Major depression, adult: 25 mg once daily at bedtime, increased over 8 to 10 days up to 75 mg once daily at bedtime. Do not exceed 150 mg daily. Reduce the dose by half in older patients "+FX)
s_mh_ami=S("WHO mhGAP Intervention Guide version 2.0 (2016), DEP Table 1 p.29",U["mhgap"],
 "Start 25 mg at bedtime. Increase by 25-50 mg per week to 100-150 mg daily (maximum 300 mg). Minimum effective dose in adults is 75 mg. Elderly/Medically Ill: Start 25 mg at bedtime to 50-75 mg daily (maximum 100 mg). Children/Adolescents: Do not use "+FX)
AMI_C=["Recent heart attack, irregular heartbeat, closed-angle glaucoma, prostate disorders (MSF)","Children and adolescents: do not use (WHO mhGAP)"]
AMI_W=["Overdose is dangerous to the heart: keep only small supplies where someone may be at risk of suicide (writer note - not read this round; vetter to source).",
 "Drowsiness, dizziness on standing, dry mouth, constipation, blurred vision; stop for confusion, unable to pass urine, heart rhythm problems (MSF).","No alcohol (MSF). Caution in epilepsy, bipolar disorder, kidney/liver disease (halve dose) (MSF).",
 "Pregnancy: reassess need; if starting depression treatment in pregnancy MSF prefers sertraline. Breast-feeding: watch the baby for sleepiness (MSF)."]
out.append(E(id="amitriptyline_depression",name="Amitriptyline",alternative_names=["Elavil"],
 indication="depression (major depression): adults",adult_dose_mg=25,adult_dose="25 mg at bedtime to start",
 fixed_dose="Adults: start 25 mg once daily at bedtime; increase over 8 to 10 days up to 75 mg at bedtime; do not exceed 150 mg daily. Older people: half the dose (MSF).",
 frequency="once daily at bedtime",doses_per_day=[1,1],max_daily_mg=150,duration="at least 9 months; stop gradually over 4 weeks (MSF)",strengths=["25 mg tablet"],
 contraindications=AMI_C,warnings=AMI_W,seek_help=["Thoughts of suicide, or someone may have taken too many: emergency."],sources=[s_ami,s_mh_ami],
 disagreements=["Same use, same measure: daily maximum MSF 150 mg vs WHO mhGAP 300 mg -> main 150 mg (stricter). Usual dose: MSF up to 75 mg; mhGAP 100-150 mg (minimum effective 75 mg). Elderly: MSF half dose; mhGAP max 100 mg. Starting dose 25 mg agrees."],
 status="Provisional",alternative_doses=[A(label="WHO mhGAP",when="adults",fixed_dose="Start 25 mg at bedtime; increase by 25-50 mg per week to 100-150 mg daily (maximum 300 mg). Elderly/medically ill: up to 50-75 mg daily (maximum 100 mg).",
  frequency="once daily at bedtime",max_daily_mg=300,source_url=U["mhgap"],quote="Increase by 25-50 mg per week to 100-150 mg daily (maximum 300 mg)",min_age_years=18)],
 field_notes=["Provisional: sources disagree on maximum. Starting dose verified by both.","MSF: prefer SSRIs for depression (none in this table yet - GAP)."]))
out.append(E(id="amitriptyline_nerve_pain",name="Amitriptyline",alternative_names=["Elavil"],
 indication="nerve pain (neuropathic pain, e.g. shingles pain, diabetic nerve pain): adults",adult_dose_mg=25,
 fixed_dose="Adults: 25 mg at bedtime in week 1, 50 mg in week 2, 75 mg from week 3; do not exceed 150 mg daily. Older people: half the dose (MSF).",
 frequency="once daily at bedtime",doses_per_day=[1,1],max_daily_mg=150,duration="3 to 6 months after pain relief; restart if pain returns (MSF)",strengths=["25 mg tablet"],
 contraindications=AMI_C[:1],warnings=AMI_W,sources=[s_ami],status="Provisional",field_notes=["Single source (MSF). No child dose in any opened source -> adult only."]))
# carbamazepine
s_cbz=S("MSF Essential Drugs, CARBAMAZEPINE oral (last updated Oct 2024)",U["msf_cbz"],
 "Epilepsy, child 1 month to 11 years: start about 5 mg/kg once daily or 2.5 mg/kg twice daily, increase every 3 to 7 days, max 20 mg/kg daily; 12 and over and adults: 100 to 200 mg once daily or 50 to 100 mg twice daily, increase by 100 to 200 mg weekly, max 1800 mg daily (12-17) and 2 g daily (adults); neuropathic pain: 200 mg at bedtime week 1, 200 mg twice daily week 2, then 200 mg 3 times daily; bipolar: 100 mg twice daily, increase by 200 mg weekly, max 1200 mg daily "+FX)
s_mh_cbz=S("WHO mhGAP Intervention Guide version 2.0 (2016), EPI Table 1 p.65 and BPD Table 3 p.43",U["mhgap"],
 "Epilepsy: Children: Start 5 mg/kg daily in 2-3 divided doses. Increase by 5 mg/kg daily each week (max 40mg/kg daily OR 1400mg daily). Adults: Start 100-200 mg daily in 2-3 divided doses. Increase by 200 mg each week (max 1400mg daily). Bipolar: Start 200 mg daily. Increase by 200 mg weekly to 400-600 mg daily in two divided doses (maximum 1200 mg daily) "+FX)
CBZ_C=["Heart block (atrioventricular block); past bone-marrow suppression (MSF)"]
CBZ_W=["Never stop suddenly, even when switching medicines (MSF).","Rash, fever, mouth sores, yellow skin, bruising: stop and get help (serious skin/blood/liver reactions) (MSF). More common in people of Chinese/South-East Asian origin (MSF).",
 "Many interactions: makes hormonal contraceptives fail (MSF: use injection or IUD); erythromycin, isoniazid, fluconazole, valproate raise its toxicity (MSF).",
 "Pregnancy: avoid for epilepsy/bipolar if possible (birth defects); if no other option, lowest dose plus folic acid 5 mg daily in the first trimester (MSF). Breast-feeding: watch the baby for sleepiness, poor feeding (MSF).","No alcohol (MSF)."]
out.append(E(id="carbamazepine_epilepsy_child",name="Carbamazepine",alternative_names=["Tegretol","CBZ"],
 indication="epilepsy (generalised tonic-clonic or focal seizures, long-term prevention): child 1 month to 11 years",
 dose_mg_per_kg=[2.5,2.5],frequency="twice daily STARTING dose (or 5 mg/kg once daily); increase in steps every 3 to 7 days",doses_per_day=[2,2],
 max_daily_mg_per_kg=20,min_age_years=0.083,max_age_years=11.99,duration="long term, as long as needed; never stop suddenly (MSF)",strengths=["100 mg and 200 mg tablets","100 mg/5 ml suspension"],
 contraindications=CBZ_C,warnings=CBZ_W[:3],seek_help=["Seizure lasting over 5 minutes: rectal diazepam (diazepam_rectal_status_child) and get help."],
 sources=[s_cbz,s_mh_cbz],
 disagreements=["Starting dose agrees (5 mg/kg per day: MSF once or 2 doses; mhGAP 2-3 doses). Same use, same measure: daily maximum MSF 20 mg/kg vs mhGAP 40 mg/kg (or 1400 mg) -> main 20 mg/kg (stricter). Steps: MSF every 3-7 days; mhGAP +5 mg/kg/day each week."],
 status="Provisional",alternative_doses=[A(label="WHO mhGAP children",when="children",dose_mg_per_kg=[1.67,2.5],frequency="5 mg/kg daily in 2-3 divided doses (starting dose); increase by 5 mg/kg daily each week",doses_per_day=[2,3],
  max_daily_mg=1400,max_daily_mg_per_kg=40,source_url=U["mhgap"],quote="Start 5 mg/kg daily in 2-3 divided doses. Increase by 5 mg/kg daily each week (max 40mg/kg daily OR 1400mg daily)",min_age_years=0.083,max_age_years=11.99)],
 field_notes=["Calculator shows the STARTING dose only; maintenance is titrated - text in frequency.","mhGAP alt 1.67-2.5 mg/kg per dose = 5 mg/kg/day / 3 or / 2 (writer arithmetic).","Provisional: the maximum differs."]))
out.append(E(id="carbamazepine_epilepsy_12plus",name="Carbamazepine",alternative_names=["Tegretol","CBZ"],
 indication="epilepsy (generalised tonic-clonic or focal seizures, long-term prevention): 12 years and over and adults",min_age_years=12,
 fixed_dose="12 years and over and adults: start 100 to 200 mg a day (once, or split in 2-3 doses); increase by 100 to 200 mg each week until seizures are controlled; maximum 1,400 mg a day (WHO mhGAP; MSF max 1,800 mg for 12-17 and 2,000 mg for adults).",
 frequency="1 to 3 times daily",max_daily_mg=1400,duration="long term; never stop suddenly (MSF)",strengths=["200 mg tablet"],
 contraindications=CBZ_C,warnings=CBZ_W,seek_help=["Seizure lasting over 5 minutes: rectal diazepam and get help."],sources=[s_cbz,s_mh_cbz],
 disagreements=["Starting dose agrees (100-200 mg/day). Daily maximum: mhGAP 1400 mg vs MSF 1800 mg (12-17) / 2000 mg (adults) -> main 1400 mg (stricter, same use)."],
 status="Provisional",alternative_doses=[A(label="MSF maximum",when="12-17 years: max 1800 mg/day; adults: max 2000 mg/day",fixed_dose="100 to 200 mg once daily or 50 to 100 mg twice daily; increase by 100 to 200 mg weekly; max 1800 mg/day (12-17) or 2 g/day (adults)",
  frequency="1 to 2 times daily",max_daily_mg=2000,source_url=U["msf_cbz"],quote="max 1800 mg daily for ages 12 to 17 and 2 g daily for adults [fetch-tool excerpt]",min_age_years=12)]))
out.append(E(id="carbamazepine_bipolar",name="Carbamazepine",alternative_names=["Tegretol","CBZ"],
 indication="bipolar disorder (preventing relapse): adults",adult_dose_mg=100,
 fixed_dose="Adults: start 100 mg twice daily (200 mg a day); increase by 200 mg a week to 400-600 mg a day in 2 doses; maximum 1,200 mg a day (MSF, WHO mhGAP).",
 frequency="twice daily",doses_per_day=[2,2],max_daily_mg=1200,duration="long term; never stop suddenly",strengths=["200 mg tablet"],contraindications=CBZ_C,warnings=CBZ_W,
 sources=[s_cbz,s_mh_cbz],disagreements=["MSF and mhGAP agree: start 200 mg/day, +200 mg weekly, max 1200 mg/day (mhGAP target 400-600 mg/day)."],status="Verified"))
out.append(E(id="carbamazepine_nerve_pain",name="Carbamazepine",alternative_names=["Tegretol","CBZ"],
 indication="nerve pain (neuropathic pain, e.g. trigeminal neuralgia): adults",adult_dose_mg=200,
 fixed_dose="Adults: 200 mg at bedtime for 1 week, then 200 mg twice daily for 1 week, then 200 mg 3 times daily (MSF).",
 frequency="1 to 3 times daily",duration="several months after pain relief, then try to stop (MSF)",strengths=["200 mg tablet"],contraindications=CBZ_C,
 warnings=CBZ_W[:3]+["Pregnancy: not recommended for nerve pain (MSF)."],sources=[s_cbz],status="Provisional",field_notes=["Single source (MSF)."]))
import re as _re
def _fixpar(t):
    return _re.sub(r"\(([^)]*)\)", lambda m: "("+m.group(1).replace(",",";")+")", t)
for e in out: e["indication"]=_fixpar(e["indication"])
json.dump(out,open("/home/claude/homesteadai/tools/data/staging/round4b.json","w"),indent=1,ensure_ascii=False)
print(len(out))
