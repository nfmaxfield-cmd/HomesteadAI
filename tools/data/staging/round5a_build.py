import json, re
D="2026-12-17"
def S(source,url,quote,tier=1): return {"source":source,"url":url,"quote":quote,"tier":tier,"date":D}
def E(**k):
    base=dict(id=None,name=None,alternative_names=[],route="oral",indication=None,dose_mg_per_kg=None,
      frequency=None,max_single_dose_mg=None,max_daily_mg=None,max_daily_mg_per_kg=None,min_age_years=None,
      max_age_years=None,min_weight_kg=None,max_weight_kg=None,newborn_ok=False,adult_dose_mg=None,adult_dose=None,
      fixed_dose=None,duration=None,strengths=[],contraindications=[],warnings=[],seek_help=[],sources=[],
      disagreements=[],status="Provisional",alternative_doses=[],field_notes=[])
    for x in k: assert x in base or x in ("doses_per_day","avoid_in_pregnancy","pregnancy_only"), x
    base.update(k); return base
def A(**k):
    base=dict(label=None,when=None,dose_mg_per_kg=None,frequency=None,max_single_dose_mg=None,max_daily_mg=None,
      max_daily_mg_per_kg=None,duration=None,fixed_dose=None,source_url=None,quote=None,min_age_years=None,
      max_age_years=None,min_weight_kg=None,max_weight_kg=None,covers_outside_main=False)
    for x in k: assert x in base or x=="doses_per_day", x
    base.update(k); return base
FX="[fetch-tool excerpt; fetch tool returns a model summary, not raw page text]"
GARB="[fetch tool said the WHO neonatal table text was GARBLED and read the cells 'from the layout' - vetter must re-check against the printed table, pp. 69-72]"
U=dict(
 msf_cipro="https://medicalguidelines.msf.org/en/viewport/EssDr/english/ciprofloxacin-oral-16683360.html",
 msf_shig="https://medicalguidelines.msf.org/en/viewport/CG/english/shigellosis-16689596.html",
 msf_typh="https://medicalguidelines.msf.org/en/viewport/CG/english/enteric-typhoid-and-paratyphoid-fevers-16689926.html",
 cdc_typh="https://www.cdc.gov/typhoid-fever/hcp/clinical-guidance/",
 who_pb="https://www.ncbi.nlm.nih.gov/books/NBK154447/pdf/Bookshelf_NBK154447.pdf",
 msf_chol="https://medicalguidelines.msf.org/sites/default/files/pdf/guideline-800-en.pdf",
 cdc_chol="https://stacks.cdc.gov/view/cdc/21854/cdc_21854_DS1.pdf",
 merck_chol="https://www.merckmanuals.com/professional/infectious-diseases/gram-negative-bacilli/cholera",
 msf_amp="https://medicalguidelines.msf.org/en/viewport/EssDr/english/ampicillin-injectable-16682442.html",
 msf_gent="https://medicalguidelines.msf.org/en/viewport/EssDr/english/gentamicin-injectable-16682735.html",
 msf_cefo="https://medicalguidelines.msf.org/en/viewport/EssDr/english/cefotaxime-injectable-16682521.html",
 msf_cloxiv="https://medicalguidelines.msf.org/en/viewport/EssDr/english/cloxacillin-injectable-16682609.html",
 msf_cloxpo="https://medicalguidelines.msf.org/en/viewport/EssDr/english/cloxacillin-oral-16683395.html",
 msf_ery="https://medicalguidelines.msf.org/en/viewport/EssDr/english/erythromycin-oral-16683551.html",
 hse_mast="https://www.hse.ie/eng/services/list/2/gp/antibiotic-prescribing/conditions-and-treatments/pregnancy-infections/mastitis",
 nhsfv_mast="https://www.rightdecisions.scot.nhs.uk/antimicrobial-prescribing-nhs-forth-valley/primary-care-guidance/skin-infections/mastitis",
 aafp_mast="https://www.aafp.org/pubs/afp/2008/0915/p727.html",
 msf_nys="https://medicalguidelines.msf.org/en/viewport/EssDr/english/nystatin-oral-16684364.html",
 dm_nys="https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=28b4e26e-206a-4e8a-abfe-774b780e91c3",
 emc_nys="https://www.medicines.org.uk/emc/product/408/smpc",
 msf_tet="https://medicalguidelines.msf.org/en/viewport/EssDr/english/tetracycline-eye-ointment-16687976.html",
 msf_perm5="https://medicalguidelines.msf.org/en/viewport/EssDr/english/permethrin-5-cream-16687201.html",
 msf_perm1="https://medicalguidelines.msf.org/en/viewport/EssDr/english/permethrin-1-lotion-16687190.html",
 cdc_scab="https://www.cdc.gov/scabies/hcp/clinical-care/index.html",
 msf_bb="https://medicalguidelines.msf.org/en/viewport/EssDr/english/benzyl-benzoate-lotion-16687167.html",
 msf_iver="https://medicalguidelines.msf.org/en/viewport/EssDr/english/ivermectin-oral-16683965.html",
 msf_amoeb="https://medicalguidelines.msf.org/viewport/CG/english/amoebiasis-16689599.html",
 msf_metro="https://medicalguidelines.msf.org/en/viewport/EssDr/english/metronidazole-oral-16684146.html",
)
# ---------------- sources
s_msf_cipro=S("MSF Essential Drugs, CIPROFLOXACIN oral (last updated Sept 2023)",U["msf_cipro"],
 "Shigellosis: Child 1 month and over: 15 mg/kg (max. 500 mg) 2 times daily; Adult: 500 mg 2 times daily; 3 days. Pregnancy: reserved for severe infections when there is no therapeutic alternative. Breast-feeding: no contra-indication "+FX)
s_msf_shig=S("MSF Clinical guidelines, Shigellosis (page undated, (c) 2026)",U["msf_shig"],
 "ciprofloxacin PO for 3 days: Children: 15 mg/kg 2 times daily (max. 1 g daily); Adults: 500 mg 2 times daily. Ciprofloxacin should be avoided in pregnant women ... including ciprofloxacin if necessary "+FX)
s_who_dys=S("WHO Pocket Book of Hospital Care for Children, 2nd ed. 2013 (NCBI Bookshelf PDF), p.144 dysentery",U["who_pb"],
 "Give ciprofloxacin at 15 mg/kg twice a day for 3 days if antibiotic sensitivity is unknown. "+FX)
s_who_typh=S("WHO Pocket Book of Hospital Care for Children, 2nd ed. 2013, p.181 typhoid",U["who_pb"],
 "Treat with oral ciprofloxacin at 15 mg/kg twice a day or any other fluoroquinolone ... for 7-10 days "+FX)
s_msf_typh=S("MSF Clinical guidelines, Enteric (typhoid and paratyphoid) fevers (last updated Mar 2024)",U["msf_typh"],
 "azithromycin PO for 7 days (including for MDR and XDR cases, and pregnant women): Children: 10 to 20 mg/kg (max. 1 g) once daily; Adults: 500 mg to 1 g once daily or 1 g on D1 then 500 mg once daily. Ciprofloxacin is used as first-line treatment in some countries, however fluoroquinolone resistance is endemic in Asia "+FX)
s_cdc_typh=S("CDC, Clinical Guidance for Typhoid Fever and Paratyphoid Fever (last reviewed 16 Dec 2026)",U["cdc_typh"],
 "Most typhoid/paratyphoid infections diagnosed in the US are caused by strains not susceptible to fluoroquinolones; do not use them for empiric treatment [paraphrase] "+FX)
s_msf_chol=S("MSF, Management of a Cholera Epidemic (2018 ed.), Table 5.4 p.94, p.97, p.108",U["msf_chol"],
 "doxycycline PO 4 mg/kg single dose 300 mg single dose; azithromycin PO 20 mg/kg single dose 1 g single dose; ciprofloxacin PO 20 mg/kg single dose 1 g single dose. Ciprofloxacin should not be used unless there is resistance to doxycycline and azithromycin. Pregnancy: Azithromycin PO (1 g single dose) is the antibiotic of choice "+FX)
s_cdc_chol=S("CDC, Defeating Cholera: Clinical Presentation and Management for Haiti Cholera Outbreak (Dec 2010)",U["cdc_chol"],
 "Adults: Doxycycline: 300 mg by mouth in one dose; Azithromycin: 1 gram in a single dose; Tetracycline: 500 mg 4 times a day for 3 days; Erythromycin: 500 mg 4 times a day for 3 days. Pregnant women: Azithromycin 1 gram in one dose; Erythromycin 500 mg 4 times a day for 3 days. Children: Azithromycin 20 mg/kg in one dose; Erythromycin 12.5 mg/kg 4 times a day for 3 days; Doxycycline 2-4 mg/kg in one dose; Tetracycline 12.5 mg/kg 4 times a day for 3 days "+FX)
s_merck_chol=S("Merck Manual Professional, Cholera (full review Jun 2024)",U["merck_chol"],
 "Doxycycline is recommended as first-line treatment for adults (including pregnant patients) and children. >= 12 years incl. pregnant: 1 single dose of 300 mg; children < 12: 1 single dose of 2 to 4 mg/kg. Azithromycin / ciprofloxacin (if doxycycline resistance): >= 12 incl. pregnant 1 single dose of 1 g; < 12: 1 single dose of 20 mg/kg (maximum 1 g) "+FX, tier=2)
s_msf_amp=S("MSF Essential Drugs, AMPICILLIN injectable (content updated Jul 2026)",U["msf_amp"],
 "Neonate: 0 to 7 days: 50 to 100 mg/kg every 12 hours; 8 days to < 1 month: 50 to 100 mg/kg every 8 hours; Child 1 month and over: 50 to 100 mg/kg (max. 2 g) every 8 hours; Adult: 1 to 2 g every 6 to 8 hours (2 g every 4 hours in meningitis) "+FX)
s_who_neo=S("WHO Pocket Book of Hospital Care for Children 2013, Ch.3 neonatal drug table pp.69-72",U["who_pb"],
 "ampicillin 50 mg/kg IM/IV every 12 h first week, every 8 h weeks 2-4; gentamicin 3 mg/kg (low birth weight) or 5 mg/kg (normal weight) once daily first week, 7.5 mg/kg once daily weeks 2-4; cefotaxime 50 mg/kg every 12 h preterm, every 8 h first week, every 6 h weeks 2-4; cloxacillin 25-50 mg/kg every 12 h first week, every 8 h weeks 2-4 "+GARB)
s_who_sbi=S("WHO Pocket Book 2013, p.55 serious bacterial infection in newborns",U["who_pb"],
 "give ampicillin (or penicillin) and gentamicin as first-line antibiotic treatment ... The most serious bacterial infections in newborns should be treated with antibiotics for at least 7-10 days "+FX)
s_who_sept=S("WHO Pocket Book 2013, p.180 septicaemia (children)",U["who_pb"],
 "Give IV ampicillin at 50 mg/kg every 6 h plus IV gentamicin 7.5 mg/kg once a day for 7-10 days; ... When staphylococcal infection is strongly suspected, give flucloxacillin at 50 mg/kg every 6 h IV plus IV gentamicin at 7.5 mg/kg once a day "+FX)
s_who_men=S("WHO Pocket Book 2013, p.169 meningitis",U["who_pb"],
 "Cefotaxime: 50 mg/kg per dose IM or IV every 6 h for 7-10 days. Chloramphenicol: 25 mg/kg IM or IV every 6 h plus ampicillin: 50 mg/kg IM or IV every 6 h for 10 days "+FX)
s_msf_gent=S("MSF Essential Drugs, GENTAMICIN injectable (content updated Jul 2026)",U["msf_gent"],
 "Neonates < 2 kg 0-7 days: 5 mg/kg every 36 hours by IV injection or infusion; 0-7 days >= 2 kg and 8 days to < 1 month: 5 mg/kg once daily. Meningitis 1-3 months: 2.5 mg/kg every 8 hours. Other severe infections: children from 1 month 4.5-7.5 mg/kg once daily; adults 5-6 mg/kg once daily [paraphrase] "+FX)
s_msf_cefo=S("MSF Essential Drugs, CEFOTAXIME injectable (content updated Jul 2026)",U["msf_cefo"],
 "0 to 7 days: 50 mg/kg every 12 hours; 8 days to < 1 month: 50 mg/kg every 8 hours; Child 1 month and over, and adults: 50 mg/kg (max. 2 g) every 8 hours. Gonococcal conjunctivitis: 100 mg/kg IM single dose "+FX)
s_msf_cloxiv=S("MSF Essential Drugs, CLOXACILLIN injectable (last updated Sept 2023)",U["msf_cloxiv"],
 "Neonate 0-7 days < 2 kg: 50 mg/kg every 12 hours; 0-7 days >= 2 kg: 50 mg/kg every 8 hours; 8 days to < 1 month < 2 kg: 50 mg/kg every 8 hours; >= 2 kg: 50 mg/kg every 6 hours; Child 1 month and over: 25 to 50 mg/kg (max. 2 g) every 6 hours; Adult: 2 g every 6 hours. Erysipelas and cellulitis: half the above dose "+FX)
s_who_clox=S("WHO Pocket Book 2013, p.182 mastoiditis and p.187 septic arthritis/osteomyelitis",U["who_pb"],
 "Give IV or IM cloxacillin or flucloxacillin at 50 mg/kg every 6 h ... for a total course of 10 days. Treat with IM or IV cloxacillin or flucloxacillin (50 mg/kg every 6 h) for children aged > 3 years "+FX)
s_msf_cloxpo=S("MSF Essential Drugs, CLOXACILLIN oral (page undated, (c) 2026)",U["msf_cloxpo"],
 "Impetigo (preferably use cefalexin for this indication). Child over 10 years: 15 mg/kg 3 times daily for 7 days (max. 3 g daily). Adult: 1 g 3 times daily for 7 days "+FX)
s_hse=S("HSE Ireland, Lactational mastitis antibiotic guidance (reviewed May 2022, minor update Apr 2024)",U["hse_mast"],
 "Flucloxacillin 500mg-1g every 6 hours, 5 to 10 days. Penicillin allergy: clindamycin 300mg-450mg every 6 hours, 5 to 10 days "+FX)
s_nhsfv=S("NHS Forth Valley antimicrobial guidance (Right Decisions, NHS Scotland), Mastitis (undated, (c) 2026)",U["nhsfv_mast"],
 "Flucoxacillin [sic] 500mg QDS 7 days; Non severe penicillin allergy: Cefalexin 1g TDS 7 days; Severe penicillin allergy: Clarithromycin 500mg BD 7 days. Patient should continue breastfeeding if possible, including from infected breast "+FX)
s_aafp=S("AAFP, Management of Mastitis in Breastfeeding Women, Am Fam Physician 2008;78(6):727 (Table 2)",U["aafp_mast"],
 "Cephalexin (Keflex), 500 mg four times daily; Clindamycin (Cleocin), 300 mg four times daily; Dicloxacillin, 500 mg four times daily. Usual courses 10 to 14 days "+FX, tier=2)
s_msf_nys=S("MSF Essential Drugs, NYSTATIN oral (page undated, (c) 2026)",U["msf_nys"],
 "Mild oropharyngeal candidiasis: Child and adult: 100 000 IU 4 times daily (1 ml of the oral suspension 4 times daily) for 7 days. Pregnancy: no contra-indication. Breast-feeding: no contra-indication "+FX)
s_who_nys=S("WHO Pocket Book 2013, p.246 oral thrush (HIV chapter) and p.252",U["who_pb"],
 "Treat oral thrush with nystatin (100 000 U/ml) suspension. Give 1-2 ml into the mouth four times a day for 7 days. (palliative care p.252: 1 ml nystatin suspension four times a day for 7 days) "+FX)
s_dm_nys=S("DailyMed, Nystatin oral suspension (PAI Pharma, updated Jul 2026)",U["dm_nys"],
 "INFANTS: 2 mL (200,000 units) four times daily ... Limited clinical studies in premature and low birth weight infants indicate that 1 mL four times daily is effective. Children and adults: 4 to 6 mL (400,000 to 600,000 units) four times daily. Continue treatment for at least 48 hours after perioral symptoms have disappeared "+FX)
s_emc_nys=S("emc SmPC, Nystan 100,000 units/ml Oral Suspension (Vygoris; SmPC rev. Jul 2023; product marked discontinued)",U["emc_nys"],
 "Adults: 1 ml of the suspension should be dropped into the mouth four times daily. Children: 1 ml should be dropped into the mouth four times a day. For prophylaxis in the newborn the suggested dose is 1 ml once daily. Continue for at least 48 hours after symptoms have disappeared "+FX, tier=2)
s_msf_tet=S("MSF Essential Drugs, TETRACYCLINE eye ointment (page undated, (c) 2026)",U["msf_tet"],
 "Prevention of neonatal conjunctivitis: one single application immediately after birth. Apply tetracycline 1% into the conjunctival sac of both eyes. Neonatal conjunctivitis must be treated with systemic antibiotic therapy "+FX)
s_who_eye=S("WHO Pocket Book 2013, p.50 newborn care",U["who_pb"],
 "Apply antiseptic eye drops or ointment (e.g. tetracycline ointment) to both eyes once, according to national guidelines "+FX)
s_msf_perm5=S("MSF Essential Drugs, PERMETHRIN 5% cream (page undated)",U["msf_perm5"],
 "Leave on for at least 8 hours (e.g. overnight) ... Repeat the application after 7 days. Do not use in children under 2 months. Pregnancy: no contra-indication; breast-feeding: no contra-indication (do not apply to the breasts) "+FX)
s_cdc_scab=S("CDC, Clinical Care of Scabies (last reviewed 18 Dec 2023)",U["cdc_scab"],
 "Permethrin 5% cream: FDA-approved for people at least 2 months old; apply from the neck down and wash off after 8-14 hours; two or more applications about a week apart may be needed. Oral ivermectin: two doses of 200 ug/kg, with food, 7-14 days apart; safety not established in children under 15 kg or pregnant women [paraphrase] "+FX)
s_msf_perm1=S("MSF Essential Drugs, PERMETHRIN 1% lotion (page undated)",U["msf_perm1"],
 "Head lice: children 2 months and over and adults (under 6 months: only with caution and under medical supervision). Leave on for 10 minutes, then rinse. Reapply after 7 days. Pregnancy and breast-feeding: use dimeticone instead [paraphrase] "+FX)
s_msf_bb=S("MSF Essential Drugs, BENZYL BENZOATE lotion (page undated)",U["msf_bb"],
 "Under 2 years: 1 part of 25% lotion + 3 parts of water, 12 hours (6 hours under 6 months), one application. 2 to 12 years: 1 part of 25% lotion + 1 part of water, 24 hours. Over 12 years and adults: undiluted 25% lotion, 24 hours, two applications. Pregnant women: undiluted 25% lotion, 12 hours, one application only "+FX)
s_msf_iver=S("MSF Essential Drugs, IVERMECTIN oral (page undated)",U["msf_iver"],
 "Ordinary scabies: Child over 15 kg and adult: 200 micrograms/kg single dose; a 2nd dose one week later reduces the risk of treatment failure. Crusted scabies: 2 doses of 200 micrograms/kg one week apart. Pregnancy: avoid (safety is not established). Breast-feeding: no contra-indication "+FX)
s_msf_amoeb=S("MSF Clinical guidelines, Amoebiasis (page undated, (c) 2026)",U["msf_amoeb"],
 "Metronidazole: Children: 15 mg/kg 3 times daily for 5 days; Adults: 500 mg 3 times daily for 5 days. Tinidazole: Children: 50 mg/kg once daily for 3 days (max. 2 g daily); Adults: 2 g once daily for 3 days. Liver abscess: tinidazole same for 5 days; metronidazole same for 5 to 10 days "+FX)
s_msf_metro=S("MSF Essential Drugs, METRONIDAZOLE oral (page undated) - same publisher as the MSF amoebiasis page",U["msf_metro"],
 "Amoebiasis: Child: 15 mg/kg 3 times daily; Adult: 500 mg 3 times daily. The treatment lasts 5 days in intestinal amoebiasis and 5 to 10 days in hepatic amoebiasis. Pregnancy: no contra-indication; divide into smaller doses, avoid prolonged use "+FX)
s_who_amoeb=S("WHO Pocket Book 2013, p.139 and p.145",U["who_pb"],
 "Give oral metronidazole at 10 mg/kg three times a day for 5 days only if ... If amoebiasis is possible, give metronidazole at 10 mg/kg three times a day for 5 days "+FX)

out=[]
NB0=dict(min_age_years=0,max_age_years=0.0218)          # 0-7 days
NB8=dict(min_age_years=0.0219,max_age_years=0.0829)     # 8 days to <1 month
NBNOTE="Band edges (writer arithmetic): 7 days = 0.0192 y, 8 days = 0.0219 y; band 0-7 days ends 0.0218; 8 days-<1 month = 0.0219-0.0829; child band starts 0.083 (1 month, live convention)."
INJ="An injection needs someone trained, sterile equipment and ideally hospital care; a sick newborn needs hospital care if at all possible."

# ---------- CIPROFLOXACIN
CIP_C=["Previous allergy or serious side effect (e.g. tendon inflammation or rupture) from any fluoroquinolone (MSF).",
 "Pregnancy: MSF EssDr - reserved for severe infections when there is no alternative; MSF shigellosis page - avoid in pregnant women, but may be used if ceftriaxone is not available; Merck (cholera) - single 1 g dose given 'including pregnant patients'."]
CIP_W=["Caution: epilepsy, older people, high blood pressure, heart disease; halve the dose in kidney impairment (MSF).",
 "Do not combine with QT-prolonging medicines (amiodarone, chloroquine, co-artemether, fluconazole, haloperidol, mefloquine, ondansetron, pentamidine, quinine) (MSF).",
 "Take 2 h before or 4 h after antacids; 2 h apart from iron, calcium, zinc (MSF). Drink plenty of fluid (MSF).",
 "Stop if allergic reaction, severe nerve effects, joint/muscle pain or tendon pain (MSF).","Breast-feeding: no contra-indication (MSF)."]
out.append(E(id="ciprofloxacin_shigellosis",name="Ciprofloxacin",alternative_names=["Cipro","Ciproxin"],
 indication="shigellosis (bloody diarrhoea; bacillary dysentery): child 1 month to 17 years",
 dose_mg_per_kg=[15,15],frequency="2 times daily",doses_per_day=[2,2],max_single_dose_mg=500,max_daily_mg=1000,
 min_age_years=0.083,max_age_years=17.99,duration="3 days",strengths=["250 mg and 500 mg tablets","oral suspension"],
 contraindications=CIP_C,warnings=CIP_W+["Severe illness or cannot swallow: ceftriaxone IM 3 days instead (MSF; see ceftriaxone_severe_child). No better after 48 h: MSF second line azithromycin or cefixime 5 days; no better 48 h after that: treat for amoebiasis (metronidazole_amoebic).",
  "Never give loperamide or other anti-diarrhoeal medicines; opioid painkillers are contra-indicated (MSF). Give ORS; zinc for children under 5 (MSF)."],
 seek_help=["Very ill, unable to drink, signs of severe dehydration, or no better after 48 hours: get help."],
 sources=[s_msf_cipro,s_msf_shig,s_who_dys],
 disagreements=["Dose agrees: MSF and WHO 15 mg/kg twice daily for 3 days. Maximum: MSF EssDr 500 mg per dose, MSF CG 1 g daily (consistent); WHO gives no maximum."],
 status="Verified",field_notes=["Verified: 15 mg/kg x2 x3 days from MSF and WHO (two publishers). Max 500 mg/1 g is MSF only.",
  "max_age 17.99 is a writer choice (MSF says 'children'/'adults' without an age); adult entry starts at 18. A design of experiment would not help; a source age would.",
  "MSF ciprofloxacin oral page came from a stored copy dated 2026-10-26."]))
out.append(E(id="ciprofloxacin_shigellosis_adult",name="Ciprofloxacin",alternative_names=["Cipro","Ciproxin"],
 indication="shigellosis (bloody diarrhoea; bacillary dysentery): adults",min_age_years=18,adult_dose_mg=500,
 fixed_dose="Adults: 500 mg 2 times daily for 3 days (MSF).",frequency="2 times daily",doses_per_day=[2,2],duration="3 days",
 strengths=["250 mg and 500 mg tablets"],contraindications=CIP_C,warnings=CIP_W+["Severe illness or cannot swallow: ceftriaxone 1-2 g once daily for 3 days (MSF; see ceftriaxone_severe_adult). Never give loperamide or anti-diarrhoeals (MSF)."],
 seek_help=["Very ill or no better after 48 hours: get help."],sources=[s_msf_cipro,s_msf_shig],avoid_in_pregnancy=True,
 status="Provisional",field_notes=["Single publisher (two MSF books = one source) -> Provisional."]))
out.append(E(id="ciprofloxacin_typhoid",name="Ciprofloxacin",alternative_names=["Cipro","Ciproxin"],
 indication="typhoid fever (enteric fever): child 1 month to 17 years, ONLY where typhoid is known to be fluoroquinolone-sensitive",
 dose_mg_per_kg=[15,15],frequency="twice a day",doses_per_day=[2,2],min_age_years=0.083,max_age_years=17.99,duration="7-10 days (WHO)",
 strengths=["250 mg and 500 mg tablets"],contraindications=CIP_C,
 warnings=CIP_W+["RESISTANCE: MSF - fluoroquinolone resistance is endemic in Asia; MSF first line is azithromycin 7 days (azithromycin_typhoid) or cefixime. CDC - most US typhoid strains are not fluoroquinolone-susceptible; do not use fluoroquinolones for empiric treatment.",
  "No maximum dose is given by WHO for typhoid. MSF's ciprofloxacin page caps shigellosis at 500 mg per dose and gives septicaemia (other use) 15-20 mg/kg, max 750 mg twice daily."],
 seek_help=["Severe typhoid (confusion, bowel bleeding, severe belly pain, shock): MSF gives ceftriaxone IV - get help."],
 sources=[s_who_typh,s_msf_typh,s_cdc_typh],avoid_in_pregnancy=True,
 disagreements=["Use itself is disputed: WHO 2013 gives ciprofloxacin first line; MSF 2024 uses azithromycin/cefixime first line because of resistance; CDC says no fluoroquinolones for empiric treatment."],
 status="Provisional",field_notes=["Dose from one source (WHO) -> Provisional. MSF and CDC give no ciprofloxacin typhoid dose.","No max_single_dose set: no source gives one for this use (at 50 kg the dose is 750 mg)."]))
# ---------- AZITHROMYCIN typhoid
out.append(E(id="azithromycin_typhoid",name="Azithromycin",alternative_names=["Zithromax"],
 indication="typhoid fever (enteric fever), uncomplicated: child 1 month to 17 years",dose_mg_per_kg=[10,20],frequency="once daily",doses_per_day=[1,1],
 max_single_dose_mg=1000,min_age_years=0.083,max_age_years=17.99,duration="7 days",strengths=["250 mg and 500 mg tablets","200 mg/5 ml suspension"],
 warnings=["MSF: used for MDR and XDR typhoid and in pregnant women.","Severe typhoid: start ceftriaxone IV then change to azithromycin to complete at least 7 days (MSF)."],
 seek_help=["Confusion, bowel bleeding, severe belly pain or shock: get help."],sources=[s_msf_typh],status="Provisional",
 field_notes=["Single source (MSF). min_age 0.083 and max_age 17.99 are writer choices: MSF says 'Children' without an age."]))
out.append(E(id="azithromycin_typhoid_adult",name="Azithromycin",alternative_names=["Zithromax"],
 indication="typhoid fever (enteric fever), uncomplicated: adults incl. pregnancy",min_age_years=18,adult_dose_mg=500,
 fixed_dose="Adults (also pregnant women): 500 mg to 1 g once daily, or 1 g on day 1 then 500 mg once daily, for 7 days (MSF).",
 frequency="once daily",doses_per_day=[1,1],duration="7 days",sources=[s_msf_typh],status="Provisional",
 warnings=["In pregnant women severe infection may cause miscarriage, preterm delivery or stillbirth (MSF)."],field_notes=["Single source (MSF)."]))
# ---------- CHOLERA
CHOL_W=["Rehydration (ORS, IV fluids) is the main treatment; antibiotics only shorten it. MSF: for some or severe dehydration, within the first 4 hours. CDC 2010: moderately and severely ill, all hospitalised; not for people without symptoms."]
out.append(E(id="doxycycline_cholera",name="Doxycycline",alternative_names=["Vibramycin","Doxy"],
 indication="cholera: child under 12 years, single dose",dose_mg_per_kg=[2,4],frequency="single dose",doses_per_day=[1,1],
 max_age_years=11.99,duration="one dose",strengths=["100 mg tablet","oral suspension"],warnings=CHOL_W+["MSF: tooth-staining risk in children is a relative contra-indication only, especially for a single dose."],
 contraindications=["Pregnancy: CDC 2010 lists only azithromycin or erythromycin for pregnant women; MSF prefers azithromycin; Merck says doxycycline is first line 'including pregnant patients'."],
 sources=[s_cdc_chol,s_merck_chol,s_msf_chol],
 disagreements=["CDC 2010 and Merck: 2-4 mg/kg single dose; MSF: 4 mg/kg single dose (top of the same range)."],
 status="Verified",alternative_doses=[A(label="MSF cholera guideline",when="children",dose_mg_per_kg=[4,4],frequency="single dose",doses_per_day=[1,1],source_url=U["msf_chol"],quote="doxycycline PO 4 mg/kg single dose",max_age_years=11.99)],
 field_notes=["Verified: CDC + Merck agree 2-4 mg/kg; MSF 4 mg/kg is inside the range.","Newborns: CDC covers children <12 months with no lower limit, but no source names newborns; newborn_ok false for main and MSF alt - vetter to decide."]))
out.append(E(id="doxycycline_cholera_adult",name="Doxycycline",alternative_names=["Vibramycin","Doxy"],
 indication="cholera: 12 years and over and adults, single dose",min_age_years=12,adult_dose_mg=300,
 fixed_dose="12 years and over and adults: 300 mg as one single dose (CDC, Merck, MSF).",frequency="single dose",doses_per_day=[1,1],duration="one dose",strengths=["100 mg tablet"],
 warnings=CHOL_W,contraindications=["Pregnancy: CDC 2010 lists only azithromycin or erythromycin; MSF: azithromycin is the antibiotic of choice in pregnancy; Merck: doxycycline 300 mg 'including pregnant patients'."],
 sources=[s_cdc_chol,s_merck_chol,s_msf_chol],avoid_in_pregnancy=True,status="Verified",field_notes=["Three sources agree on 300 mg single dose. min_age 12 from Merck (CDC: 'adults'; MSF: 'adults')."]))
out.append(E(id="azithromycin_cholera",name="Azithromycin",alternative_names=["Zithromax"],
 indication="cholera: child under 12 years, single dose",dose_mg_per_kg=[20,20],frequency="single dose",doses_per_day=[1,1],max_single_dose_mg=1000,
 max_age_years=11.99,duration="one dose",strengths=["250 mg tablet","200 mg/5 ml suspension"],warnings=CHOL_W,
 sources=[s_cdc_chol,s_merck_chol,s_msf_chol],disagreements=["Max 1 g from Merck only; CDC and MSF give 20 mg/kg without a stated max."],status="Verified",
 field_notes=["Newborns: CDC covers '<12 months' with no lower limit; newborn_ok false - vetter to decide."]))
out.append(E(id="azithromycin_cholera_adult",name="Azithromycin",alternative_names=["Zithromax"],
 indication="cholera: 12 years and over and adults incl. pregnancy, single dose",min_age_years=12,adult_dose_mg=1000,
 fixed_dose="12 years and over, adults and pregnant women: 1 g as one single dose (CDC, Merck, MSF; MSF: antibiotic of choice in pregnancy).",
 frequency="single dose",doses_per_day=[1,1],duration="one dose",warnings=CHOL_W,sources=[s_cdc_chol,s_merck_chol,s_msf_chol],status="Verified"))
out.append(E(id="ciprofloxacin_cholera",name="Ciprofloxacin",alternative_names=["Cipro","Ciproxin"],
 indication="cholera: child under 12 years, single dose, ONLY if resistant to doxycycline and azithromycin",dose_mg_per_kg=[20,20],frequency="single dose",doses_per_day=[1,1],
 max_single_dose_mg=1000,max_age_years=11.99,duration="one dose",warnings=CHOL_W+["MSF: do not use ciprofloxacin unless there is resistance to doxycycline and azithromycin. Merck: alternative if doxycycline resistance is documented."]+CIP_W[:2],
 contraindications=CIP_C,sources=[s_msf_chol,s_merck_chol],disagreements=["Max 1 g from Merck; MSF gives none for children."],status="Verified",
 field_notes=["MSF + Merck agree on 20 mg/kg single dose. CDC 2010 does not list ciprofloxacin."]))
out.append(E(id="ciprofloxacin_cholera_adult",name="Ciprofloxacin",alternative_names=["Cipro","Ciproxin"],
 indication="cholera: 12 years and over and adults, single dose, ONLY if resistant to doxycycline and azithromycin",min_age_years=12,adult_dose_mg=1000,
 fixed_dose="12 years and over and adults: 1 g as one single dose (MSF, Merck; Merck: 'including pregnant patients').",frequency="single dose",doses_per_day=[1,1],duration="one dose",
 warnings=CHOL_W+["MSF: only if resistance to doxycycline and azithromycin."],contraindications=CIP_C,sources=[s_msf_chol,s_merck_chol],avoid_in_pregnancy=True,status="Verified"))
out.append(E(id="erythromycin_cholera",name="Erythromycin",alternative_names=["Erythrocin","Ery-Tab"],
 indication="cholera: child (CDC 2010)",dose_mg_per_kg=[12.5,12.5],frequency="4 times a day",doses_per_day=[4,4],max_age_years=11.99,duration="3 days",
 strengths=["250 mg tablet","oral suspension"],warnings=CHOL_W+["MSF erythromycin page: avoid or give with caution under 6 months, particularly neonates under 2 weeks.","Avoid with QT-prolonging medicines (MSF)."],
 sources=[s_cdc_chol],status="Provisional",field_notes=["Single source (CDC 2010). max_age 11.99 is a writer choice so that 12+ get the adult entry (CDC says 'children')."]))
out.append(E(id="erythromycin_cholera_adult",name="Erythromycin",alternative_names=["Erythrocin","Ery-Tab"],
 indication="cholera: adults incl. pregnant women (CDC 2010)",min_age_years=12,adult_dose_mg=500,
 fixed_dose="12 years and over, adults and pregnant women: 500 mg 4 times a day for 3 days (CDC 2010).",frequency="4 times a day",doses_per_day=[4,4],duration="3 days",
 warnings=CHOL_W,sources=[s_cdc_chol],status="Provisional",field_notes=["Single source. Band start 12 years is a writer choice matching the other cholera entries."]))
out.append(E(id="tetracycline_cholera",name="Tetracycline",alternative_names=["tetracycline hydrochloride"],
 indication="cholera: child (CDC 2010)",dose_mg_per_kg=[12.5,12.5],frequency="4 times a day",doses_per_day=[4,4],max_age_years=11.99,duration="3 days",
 warnings=CHOL_W,contraindications=["CDC 2010 does not list tetracycline for pregnant women."],sources=[s_cdc_chol],status="Provisional",field_notes=["Single source (CDC 2010)."]))
out.append(E(id="tetracycline_cholera_adult",name="Tetracycline",alternative_names=["tetracycline hydrochloride"],
 indication="cholera: adults, not pregnant (CDC 2010)",min_age_years=12,adult_dose_mg=500,
 fixed_dose="12 years and over and adults (not pregnant): 500 mg 4 times a day for 3 days (CDC 2010).",frequency="4 times a day",doses_per_day=[4,4],duration="3 days",
 warnings=CHOL_W,contraindications=["CDC 2010 lists tetracycline for non-pregnant adults only."],avoid_in_pregnancy=True,sources=[s_cdc_chol],status="Provisional"))
# ---------- AMPICILLIN
AMP_C=["Penicillin allergy; infectious mononucleosis (rash) (MSF).","Caution: cephalosporin allergy (cross-sensitivity); severe kidney impairment - reduce dose (MSF)."]
AMP_W=["Given with gentamicin for severe infection in newborns and children (WHO, MSF). Do not mix with another drug in the same syringe or infusion (MSF).",
 "Change to oral amoxicillin as soon as possible (MSF). Do not combine with methotrexate (MSF).","Pregnancy and breast-feeding: no contra-indication (MSF)."]
for bid,band,freq,dpd,wfreq,wdpd,lab in [("ampicillin_severe_newborn_0to7d",NB0,"every 12 hours",[2,2],"every 12 h",[2,2],"newborn 0 to 7 days"),
                                         ("ampicillin_severe_newborn_8to28d",NB8,"every 8 hours",[3,3],"every 8 h",[3,3],"newborn 8 days to under 1 month")]:
    out.append(E(id=bid,name="Ampicillin",alternative_names=["Penbritin"],route="IV or IM",
     indication="severe bacterial infection (sepsis; meningitis; pneumonia): "+lab,dose_mg_per_kg=[50,100],frequency=freq,doses_per_day=dpd,newborn_ok=True,**band,
     duration="WHO: at least 7-10 days for the most serious newborn infections; MSF: by indication and response",strengths=["500 mg and 1 g powder vials"],
     contraindications=AMP_C,warnings=AMP_W,seek_help=[INJ],sources=[s_msf_amp,s_who_neo,s_who_sbi],
     disagreements=["MSF 50-100 mg/kg; WHO table 50 mg/kg (same frequency). Main shows MSF range; WHO 50 mg/kg is its low end. MSF notes some protocols dose newborns in week 1 by gestational age/weight."],
     alternative_doses=[A(label="WHO Pocket Book neonatal table",when=lab,dose_mg_per_kg=[50,50],frequency=wfreq,doses_per_day=wdpd,source_url=U["who_pb"],quote="ampicillin 50 mg/kg IM/IV "+wfreq+" "+GARB,**band)],
     status="Provisional",field_notes=[NBNOTE,"Provisional: WHO cells read from a garbled table extraction; MSF upper limit 100 mg/kg is MSF only."]))
out.append(E(id="ampicillin_severe_child",name="Ampicillin",alternative_names=["Penbritin"],route="IV or IM",
 indication="severe bacterial infection (sepsis; meningitis; pneumonia): child 1 month to 17 years",dose_mg_per_kg=[50,100],frequency="every 8 hours",doses_per_day=[3,3],
 max_single_dose_mg=2000,min_age_years=0.083,max_age_years=17.99,duration="WHO septicaemia: 7-10 days; meningitis 10 days; MSF: by indication and response",strengths=["500 mg and 1 g powder vials"],
 contraindications=AMP_C,warnings=AMP_W,seek_help=[INJ],sources=[s_msf_amp,s_who_sept,s_who_men],
 disagreements=["Same use, different schedule, NOT ranked: MSF 50-100 mg/kg (max 2 g) every 8 h (150-300 mg/kg/day); WHO 50 mg/kg every 6 h IV (200 mg/kg/day) with gentamicin for septicaemia, and with chloramphenicol for meningitis. MSF sits in the main slot only because the calculator needs one."],
 alternative_doses=[A(label="WHO Pocket Book septicaemia/meningitis",when="children",dose_mg_per_kg=[50,50],frequency="every 6 h",doses_per_day=[4,4],duration="7-10 days (septicaemia); 10 days (meningitis)",source_url=U["who_pb"],quote="Give IV ampicillin at 50 mg/kg every 6 h plus IV gentamicin 7.5 mg/kg once a day for 7-10 days",min_age_years=0.083,max_age_years=17.99)],
 status="Provisional",field_notes=["max_age 17.99: writer choice (MSF 'child' vs 'adult' with no age). WHO gives no max per dose."]))
out.append(E(id="ampicillin_severe_adult",name="Ampicillin",alternative_names=["Penbritin"],route="IV or IM",
 indication="severe bacterial infection (sepsis; meningitis; pneumonia): adults",min_age_years=18,adult_dose_mg=1000,
 fixed_dose="Adults: 1 to 2 g every 6 to 8 hours; meningitis 2 g every 4 hours (MSF).",frequency="every 6 to 8 hours",doses_per_day=[3,4],
 duration="by indication and response; change to oral as soon as possible (MSF)",contraindications=AMP_C,warnings=AMP_W,seek_help=[INJ],sources=[s_msf_amp],status="Provisional",field_notes=["Single source (MSF)."]))
# ---------- GENTAMICIN
GEN_C=["Allergy to aminoglycosides (MSF).","Pregnancy: only if clearly needed - risk of deafness in the baby (MSF)."]
GEN_W=["Can cause permanent deafness/dizziness and kidney damage; stop if dizziness, ringing in the ears or hearing loss (MSF). Caution and lower dose in kidney problems (MSF).",
 "Do not combine with another aminoglycoside; avoid or monitor with furosemide, amphotericin B, vancomycin (MSF).",
 "Do not mix in the same syringe; penicillins and cephalosporins inactivate it - flush the line between drugs (MSF).","Breast-feeding: no contra-indication; watch the baby for diarrhoea or blood in stool (MSF)."]
out.append(E(id="gentamicin_severe_newborn_0to7d",name="Gentamicin",alternative_names=["Garamycin"],route="IV or IM",
 indication="severe bacterial infection (sepsis; meningitis; pneumonia) with ampicillin: newborn 0 to 7 days, 2 kg and over",dose_mg_per_kg=[5,5],frequency="once daily",doses_per_day=[1,1],
 newborn_ok=True,min_weight_kg=2,**NB0,duration="WHO: at least 7-10 days (serious newborn infection)",contraindications=GEN_C,warnings=GEN_W,seek_help=[INJ],
 sources=[s_msf_gent,s_who_neo,s_who_sbi],
 disagreements=["Normal weight: MSF and WHO table agree 5 mg/kg once daily. Under 2 kg: MSF 5 mg/kg every 36 h; WHO table 3 mg/kg once daily (low birth weight) - different schedules, both shown, not ranked."],
 alternative_doses=[A(label="MSF under 2 kg",when="0-7 days, under 2 kg",dose_mg_per_kg=[5,5],frequency="every 36 hours",doses_per_day=[0.667,0.667],source_url=U["msf_gent"],quote="Neonates < 2 kg 0-7 days: 5 mg/kg every 36 hours by IV injection or infusion",max_weight_kg=2,covers_outside_main=True,**NB0),
  A(label="WHO table low birth weight",when="first week, low birth weight",dose_mg_per_kg=[3,3],frequency="once daily",doses_per_day=[1,1],source_url=U["who_pb"],quote="gentamicin 3 mg/kg (low birth weight) once daily first week "+GARB,max_weight_kg=2,covers_outside_main=True,**NB0)],
 status="Provisional",field_notes=[NBNOTE,"WHO 'low birth weight' taken as under 2 kg to match MSF (WHO LBW is usually under 2.5 kg - not read on the page; vetter to check)."]))
out.append(E(id="gentamicin_severe_newborn_8to28d",name="Gentamicin",alternative_names=["Garamycin"],route="IV or IM",
 indication="severe bacterial infection (sepsis; meningitis; pneumonia) with ampicillin: newborn 8 days to under 1 month",dose_mg_per_kg=[5,5],frequency="once daily",doses_per_day=[1,1],
 newborn_ok=True,**NB8,duration="WHO: at least 7-10 days",contraindications=GEN_C,warnings=GEN_W,seek_help=[INJ],sources=[s_msf_gent,s_who_neo],
 disagreements=["Same use, same quantity: MSF 5 mg/kg once daily vs WHO table 7.5 mg/kg once daily (weeks 2-4) -> main MSF 5 mg/kg (stricter); WHO shown."],
 alternative_doses=[A(label="WHO table weeks 2-4",when="weeks 2-4 of life",dose_mg_per_kg=[7.5,7.5],frequency="once daily",doses_per_day=[1,1],source_url=U["who_pb"],quote="gentamicin 7.5 mg/kg once daily weeks 2-4 "+GARB,**NB8)],
 status="Provisional",field_notes=[NBNOTE]))
out.append(E(id="gentamicin_severe_child",name="Gentamicin",alternative_names=["Garamycin"],route="IV or IM",
 indication="severe bacterial infection (sepsis; meningitis; pneumonia) with ampicillin: child 1 month to 17 years",dose_mg_per_kg=[4.5,7.5],frequency="once daily",doses_per_day=[1,1],
 min_age_years=0.083,max_age_years=17.99,duration="WHO septicaemia 7-10 days; malnutrition 7 days; MSF by indication",contraindications=GEN_C,
 warnings=GEN_W+["MSF meningitis in infants 1-3 months: 2.5 mg/kg every 8 hours (with ampicillin or cloxacillin)."],seek_help=[INJ],sources=[s_msf_gent,s_who_sept],
 disagreements=["MSF 4.5-7.5 mg/kg once daily; WHO 7.5 mg/kg once daily (top of the MSF range)."],
 alternative_doses=[A(label="WHO Pocket Book septicaemia",when="children",dose_mg_per_kg=[7.5,7.5],frequency="once a day",doses_per_day=[1,1],duration="7-10 days",source_url=U["who_pb"],quote="IV gentamicin 7.5 mg/kg once a day for 7-10 days",min_age_years=0.083,max_age_years=17.99)],
 status="Verified",field_notes=["Verified on 7.5 mg/kg once daily (MSF upper end = WHO). Lower 4.5 is MSF only.","max_age 17.99 writer choice."]))
out.append(E(id="gentamicin_severe_adult",name="Gentamicin",alternative_names=["Garamycin"],route="IV or IM",
 indication="severe bacterial infection (sepsis; meningitis; pneumonia) with ampicillin: adults",dose_mg_per_kg=[5,6],frequency="once daily",doses_per_day=[1,1],min_age_years=18,
 duration="by indication and response (MSF)",contraindications=GEN_C,warnings=GEN_W,seek_help=[INJ],sources=[s_msf_gent],avoid_in_pregnancy=True,status="Provisional",field_notes=["Single source (MSF)."]))
# ---------- CEFOTAXIME
CEF_C=["Allergy to cephalosporins or penicillins (MSF)."]
CEF_W=["Reduce dose in kidney impairment; caution with amphotericin B, aminoglycosides, pentamidine (MSF).","Heart rhythm problems if given IV too fast (MSF). Do not mix with other drugs (MSF).","Pregnancy and breast-feeding: no contra-indication (MSF)."]
for bid,band,freq,dpd,wfreq,wdpd,lab in [("cefotaxime_severe_newborn_0to7d",NB0,"every 12 hours",[2,2],"every 8 h (every 12 h if preterm)",[2,3],"newborn 0 to 7 days"),
                                         ("cefotaxime_severe_newborn_8to28d",NB8,"every 8 hours",[3,3],"every 6 h",[4,4],"newborn 8 days to under 1 month")]:
    out.append(E(id=bid,name="Cefotaxime",alternative_names=["Claforan"],route="IV or IM",
     indication="severe bacterial infection (meningitis; pneumonia; urinary infection): "+lab,dose_mg_per_kg=[50,50],frequency=freq,doses_per_day=dpd,newborn_ok=True,**band,
     duration="by indication and response (MSF)",contraindications=CEF_C,warnings=CEF_W,seek_help=[INJ],sources=[s_msf_cefo,s_who_neo],
     disagreements=["Same dose (50 mg/kg), different frequency: MSF "+freq+"; WHO table "+wfreq+". Same use and quantity -> MSF (fewer doses) main as stricter; WHO shown."],
     alternative_doses=[A(label="WHO Pocket Book neonatal table",when=lab,dose_mg_per_kg=[50,50],frequency=wfreq,doses_per_day=wdpd,source_url=U["who_pb"],quote="cefotaxime 50 mg/kg "+wfreq+" "+GARB,**band)],
     status="Provisional",field_notes=[NBNOTE]))
out.append(E(id="cefotaxime_severe",name="Cefotaxime",alternative_names=["Claforan"],route="IV or IM",
 indication="severe bacterial infection (meningitis; pneumonia; urinary infection): child 1 month and over and adults",dose_mg_per_kg=[50,50],frequency="every 8 hours",doses_per_day=[3,3],
 max_single_dose_mg=2000,min_age_years=0.083,duration="WHO meningitis 7-10 days; MSF by indication and response",contraindications=CEF_C,warnings=CEF_W,seek_help=[INJ],
 sources=[s_msf_cefo,s_who_men],disagreements=["Meningitis: WHO 50 mg/kg every 6 h; MSF 50 mg/kg (max 2 g) every 8 h. Same use and quantity -> MSF main (stricter); WHO shown."],
 alternative_doses=[A(label="WHO Pocket Book meningitis (children)",when="children with meningitis",dose_mg_per_kg=[50,50],frequency="every 6 h",doses_per_day=[4,4],duration="7-10 days",source_url=U["who_pb"],quote="Cefotaxime: 50 mg/kg per dose IM or IV every 6 h for 7-10 days",min_age_years=0.083,max_age_years=17.99)],
 status="Provisional",field_notes=["MSF gives one formula for child 1 month+ AND adults (max 2 g per dose = 6 g/day)."]))
out.append(E(id="cefotaxime_newborn_eye",name="Cefotaxime",alternative_names=["Claforan"],route="IM",
 indication="gonococcal eye infection in a newborn (pus from the eyes in the first weeks), if ceftriaxone is unavailable or contra-indicated",dose_mg_per_kg=[100,100],frequency="single dose",doses_per_day=[1,1],
 newborn_ok=True,min_age_years=0,max_age_years=0.0829,duration="one dose",contraindications=CEF_C,warnings=["Also wash the eyes and apply tetracycline eye ointment every hour until systemic treatment is available (MSF tetracycline page)."],
 seek_help=[INJ],sources=[s_msf_cefo],status="Provisional",field_notes=["Single source (MSF)."]))
# ---------- CLOXACILLIN IV
CLX_C=["Penicillin allergy (MSF).","Caution: cephalosporin allergy; reduce dose in severe kidney impairment (MSF)."]
CLX_W=["Erysipelas and cellulitis: HALF the dose (MSF).","Give IV over 60 minutes; dilute (MSF). Switch to oral (co-amoxiclav or cefalexin) as soon as possible (MSF).","Pregnancy and breast-feeding: no contra-indication listed (MSF)."]
for bid,band,f2,d2,fl,dl,lab,wq,wd in [("cloxacillin_iv_newborn_0to7d",NB0,"every 8 hours",[3,3],"every 12 hours",[2,2],"newborn 0 to 7 days","every 12 h",[2,2]),
                                        ("cloxacillin_iv_newborn_8to28d",NB8,"every 6 hours",[4,4],"every 8 hours",[3,3],"newborn 8 days to under 1 month","every 8 h",[3,3])]:
    out.append(E(id=bid,name="Cloxacillin",alternative_names=["Orbenin","flucloxacillin (WHO gives the same dose for either)"],route="IV",
     indication="severe staphylococcal infection (skin; bone; joint; septicaemia): "+lab+", 2 kg and over",dose_mg_per_kg=[50,50],frequency=f2,doses_per_day=d2,newborn_ok=True,min_weight_kg=2,**band,
     duration="by indication; switch to oral as soon as possible (MSF)",contraindications=CLX_C,warnings=CLX_W,seek_help=[INJ],sources=[s_msf_cloxiv,s_who_neo],
     disagreements=["MSF 50 mg/kg "+f2+" (2 kg+) or "+fl+" (under 2 kg); WHO table 25-50 mg/kg "+wq+" (no weight split). Different weight bands -> both shown, not ranked."],
     alternative_doses=[A(label="MSF under 2 kg",when=lab+", under 2 kg",dose_mg_per_kg=[50,50],frequency=fl,doses_per_day=dl,source_url=U["msf_cloxiv"],quote="50 mg/kg "+fl+" (under 2 kg)",max_weight_kg=2,covers_outside_main=True,**band),
      A(label="WHO Pocket Book neonatal table",when=lab,dose_mg_per_kg=[25,50],frequency=wq,doses_per_day=wd,source_url=U["who_pb"],quote="cloxacillin 25-50 mg/kg "+wq+" "+GARB,covers_outside_main=True,**band)],
     status="Provisional",field_notes=[NBNOTE]))
out.append(E(id="cloxacillin_iv_child",name="Cloxacillin",alternative_names=["Orbenin","flucloxacillin (WHO gives the same dose for either)"],route="IV",
 indication="severe staphylococcal infection (skin; bone; joint; septicaemia): child 1 month to 17 years",dose_mg_per_kg=[25,50],frequency="every 6 hours",doses_per_day=[4,4],max_single_dose_mg=2000,
 min_age_years=0.083,max_age_years=17.99,duration="WHO mastoiditis 10 days total; by indication (MSF)",contraindications=CLX_C,warnings=CLX_W,seek_help=[INJ],sources=[s_msf_cloxiv,s_who_clox,s_who_sept],
 disagreements=["MSF 25-50 mg/kg (max 2 g) every 6 h; WHO 50 mg/kg every 6 h (top of MSF range). Agree on 50 mg/kg every 6 h."],status="Verified",
 field_notes=["Verified on 50 mg/kg every 6 h (MSF + WHO). Max 2 g MSF only. MSF weight table: 12 years/38 kg and over = adult 2 g dose."]))
out.append(E(id="cloxacillin_iv_adult",name="Cloxacillin",alternative_names=["Orbenin"],route="IV",
 indication="severe staphylococcal infection (skin; bone; joint; septicaemia): adults",min_age_years=18,adult_dose_mg=2000,fixed_dose="Adults: 2 g every 6 hours IV (MSF); cellulitis: half (1 g every 6 hours).",
 frequency="every 6 hours",doses_per_day=[4,4],contraindications=CLX_C,warnings=CLX_W,seek_help=[INJ],sources=[s_msf_cloxiv],status="Provisional",field_notes=["Single source (MSF)."]))
# ---------- CLOXACILLIN oral impetigo
out.append(E(id="cloxacillin_impetigo",name="Cloxacillin",alternative_names=["Orbenin"],
 indication="impetigo (crusted skin sores): child over 10 years (MSF prefers cefalexin)",dose_mg_per_kg=[15,15],frequency="3 times daily",doses_per_day=[3,3],max_daily_mg=3000,
 min_age_years=10,max_age_years=17.99,duration="7 days",strengths=["250 mg and 500 mg capsules","125 mg/5 ml powder for oral solution"],contraindications=CLX_C[:1],
 warnings=["MSF prefers cefalexin for impetigo (cefalexin_skin).","Take between meals (MSF). Diarrhoea is common (MSF).","Pregnancy and breast-feeding: no contra-indication (MSF)."],
 sources=[s_msf_cloxpo],status="Provisional",field_notes=["Single source. MSF gives no oral cloxacillin dose under 10 years."]))
out.append(E(id="cloxacillin_impetigo_adult",name="Cloxacillin",alternative_names=["Orbenin"],indication="impetigo (crusted skin sores): adults",min_age_years=18,adult_dose_mg=1000,
 fixed_dose="Adults: 1 g 3 times daily for 7 days (MSF).",frequency="3 times daily",doses_per_day=[3,3],duration="7 days",contraindications=CLX_C[:1],sources=[s_msf_cloxpo],status="Provisional"))
# ---------- MASTITIS
MW=["Keep breastfeeding or expressing from the affected breast (HSE, NHS Forth Valley, AAFP); safe for the baby.","Reassess after 5 days (HSE). A painful fluctuant lump = abscess: needs drainage or needle aspiration (AAFP)."]
MS=["High fever, spreading redness, a lump that does not settle, or no better in 48-72 h: get help."]
out.append(E(id="flucloxacillin_mastitis",name="Flucloxacillin",alternative_names=["Floxapen"],indication="mastitis (breast infection while breastfeeding): adult women",min_age_years=12,adult_dose_mg=500,
 fixed_dose="Breastfeeding women: 500 mg every 6 hours (4 times daily) for 7 days (NHS Forth Valley); HSE: 500 mg to 1 g every 6 hours for 5 to 10 days.",
 frequency="4 times daily",doses_per_day=[4,4],duration="7 days (NHS FV); 5-10 days (HSE)",warnings=MW,seek_help=MS,sources=[s_nhsfv,s_hse],
 disagreements=["Same use: NHS FV 500 mg x4/day; HSE 500 mg-1 g x4/day -> main 500 mg (stricter; both include it); HSE upper 1 g shown."],
 alternative_doses=[A(label="HSE upper dose",when="mastitis",fixed_dose="500 mg to 1 g every 6 hours for 5 to 10 days",frequency="every 6 hours",doses_per_day=[4,4],source_url=U["hse_mast"],quote="500mg-1g every 6 hours, 5 to 10 days",min_age_years=12)],
 contraindications=["Penicillin allergy - use cefalexin (non-severe allergy) or clarithromycin/clindamycin (NHS FV, HSE)."],status="Verified",
 field_notes=["min_age 12 is a writer choice so a breastfeeding teenager is not refused; no source gives an age."]))
out.append(E(id="dicloxacillin_mastitis",name="Dicloxacillin",alternative_names=["Dynapen"],indication="mastitis (breast infection while breastfeeding): adult women",min_age_years=12,adult_dose_mg=500,
 fixed_dose="Breastfeeding women: 500 mg four times daily; usual course 10 to 14 days (AAFP 2008).",frequency="four times daily",doses_per_day=[4,4],duration="10-14 days",warnings=MW,seek_help=MS,
 contraindications=["Penicillin allergy."],sources=[s_aafp],status="Provisional",field_notes=["Single source (AAFP, Tier 2). Same drug class as flucloxacillin/cloxacillin."]))
out.append(E(id="cefalexin_mastitis",name="Cefalexin",alternative_names=["cephalexin","Keflex"],indication="mastitis (breast infection while breastfeeding): adult women",min_age_years=12,adult_dose_mg=500,
 fixed_dose="Breastfeeding women: 500 mg four times daily (AAFP 2008); NHS Forth Valley (non-severe penicillin allergy): 1 g three times daily for 7 days.",
 frequency="four times daily",doses_per_day=[4,4],duration="10-14 days (AAFP); 7 days (NHS FV)",warnings=MW,seek_help=MS,
 contraindications=["Severe penicillin allergy (anaphylaxis): NHS FV uses clarithromycin instead."],sources=[s_aafp,s_nhsfv],
 disagreements=["Same use: AAFP 500 mg x4 (2 g/day) vs NHS FV 1 g x3 (3 g/day) -> main AAFP (stricter); NHS FV shown."],
 alternative_doses=[A(label="NHS Forth Valley",when="non-severe penicillin allergy",fixed_dose="1 g three times daily for 7 days",frequency="three times daily",doses_per_day=[3,3],source_url=U["nhsfv_mast"],quote="Cefalexin 1g TDS 7 days",min_age_years=12)],
 status="Provisional",field_notes=["Sources disagree -> Provisional."]))
out.append(E(id="clindamycin_mastitis",name="Clindamycin",alternative_names=["Cleocin","Dalacin C"],indication="mastitis (breast infection while breastfeeding), penicillin allergy: adult women",min_age_years=12,adult_dose_mg=300,
 fixed_dose="Breastfeeding women: 300 mg four times daily (AAFP; HSE 300-450 mg every 6 hours for 5 to 10 days).",frequency="four times daily",doses_per_day=[4,4],duration="5-10 days (HSE); 10-14 days (AAFP)",
 warnings=MW,seek_help=MS,sources=[s_hse,s_aafp],disagreements=["Same use: AAFP 300 mg x4; HSE 300-450 mg x4 -> main 300 mg (stricter; both include it); HSE 450 shown."],
 alternative_doses=[A(label="HSE upper dose",when="penicillin allergy",fixed_dose="300 mg to 450 mg every 6 hours for 5 to 10 days",frequency="every 6 hours",doses_per_day=[4,4],source_url=U["hse_mast"],quote="clindamycin 300mg-450mg every 6 hours, 5 to 10 days",min_age_years=12)],
 status="Verified"))
out.append(E(id="clarithromycin_mastitis",name="Clarithromycin",alternative_names=["Klacid","Biaxin"],indication="mastitis (breast infection while breastfeeding), severe penicillin allergy: adult women",min_age_years=12,adult_dose_mg=500,
 fixed_dose="Breastfeeding women with severe penicillin allergy: 500 mg twice daily for 7 days (NHS Forth Valley).",frequency="twice daily",doses_per_day=[2,2],duration="7 days",warnings=MW,seek_help=MS,
 sources=[s_nhsfv],status="Provisional",field_notes=["Single source. Erythromycin for mastitis was asked for but no opened source gives it (gap)."]))
# ---------- NYSTATIN
NW=["Keep in the mouth as long as possible before swallowing; in babies put half in each side of the mouth / on the tongue and inside the cheeks; no feeding for 5-10 minutes (DailyMed, MSF).",
 "Continue at least 48 hours after symptoms go (DailyMed, SmPC); MSF/WHO: 7 days. Worse or not better after 14 days: reassess (SmPC). Moderate-severe or oesophageal thrush: MSF uses fluconazole.",
 "Pregnancy: MSF no contra-indication; DailyMed/SmPC - only if clearly needed. Breast-feeding: MSF no contra-indication; labels - caution, excretion unknown."]
out.append(E(id="nystatin_thrush_infant",name="Nystatin",alternative_names=["Mycostatin","Nystan"],route="oral (into the mouth)",
 indication="oral thrush (white patches in the mouth; candidiasis): baby under 1 year including newborns",fixed_dose="1 ml (100,000 units) of 100,000 units/ml suspension into the mouth 4 times a day for 7 days (MSF child dose; SmPC children; DailyMed premature/low-birth-weight infants; WHO 1-2 ml).",
 frequency="4 times a day",doses_per_day=[4,4],newborn_ok=True,min_age_years=0,max_age_years=0.99,duration="7 days (MSF, WHO); at least 48 h after symptoms go (labels)",strengths=["100,000 units/ml oral suspension"],
 contraindications=["Allergy to any ingredient (labels)."],warnings=NW,sources=[s_msf_nys,s_emc_nys,s_who_nys,s_dm_nys],
 disagreements=["Same use, same measure: MSF/SmPC 1 ml x4; WHO 1-2 ml x4; DailyMed infants 2 ml x4 (premature/LBW 1 ml x4) -> main 1 ml (stricter). SmPC newborn PREVENTION: 1 ml once daily (different use)."],
 alternative_doses=[A(label="DailyMed US label, infants",when="infants",fixed_dose="2 ml (200,000 units) four times daily",frequency="four times daily",doses_per_day=[4,4],source_url=U["dm_nys"],quote="INFANTS: 2 mL (200,000 units) four times daily",min_age_years=0,max_age_years=0.99),
  A(label="WHO Pocket Book",when="children",fixed_dose="1-2 ml four times a day for 7 days",frequency="four times a day",doses_per_day=[4,4],duration="7 days",source_url=U["who_pb"],quote="Give 1-2 ml into the mouth four times a day for 7 days",min_age_years=0,max_age_years=0.99)],
 status="Verified",field_notes=["Verified on 1 ml x4 (MSF + SmPC + DailyMed preterm). Units, not mg: calculator returns text.","MSF does not name newborns; SmPC and DailyMed (premature infants) do -> newborn_ok true."]))
out.append(E(id="nystatin_thrush",name="Nystatin",alternative_names=["Mycostatin","Nystan"],route="oral (into the mouth)",
 indication="oral thrush (white patches in the mouth; candidiasis): child 1 year and over and adults",fixed_dose="1 ml (100,000 units) of 100,000 units/ml suspension into the mouth 4 times a day for 7 days (MSF child and adult; SmPC adults and children).",
 frequency="4 times a day",doses_per_day=[4,4],min_age_years=1,duration="7 days (MSF); at least 48 h after symptoms go (labels)",strengths=["100,000 units/ml oral suspension","100,000 IU lozenges (MSF)"],
 contraindications=["Allergy to any ingredient (labels)."],warnings=NW,sources=[s_msf_nys,s_emc_nys,s_dm_nys,s_who_nys],
 disagreements=["Same use, same measure: MSF/SmPC 1 ml x4; WHO 1-2 ml x4 (children); DailyMed children and adults 4-6 ml x4 -> main 1 ml (stricter); others shown."],
 alternative_doses=[A(label="DailyMed US label",when="children and adults",fixed_dose="4 to 6 ml (400,000 to 600,000 units) four times daily",frequency="four times daily",doses_per_day=[4,4],source_url=U["dm_nys"],quote="4 to 6 mL (400,000 to 600,000 units) four times daily",min_age_years=1),
  A(label="WHO Pocket Book",when="children",fixed_dose="1-2 ml four times a day for 7 days",frequency="four times a day",doses_per_day=[4,4],duration="7 days",source_url=U["who_pb"],quote="Give 1-2 ml into the mouth four times a day for 7 days",min_age_years=1,max_age_years=17.99)],
 status="Verified",field_notes=["Verified on 1 ml x4 (MSF + SmPC). DailyMed 4-6 ml is 4-6x higher for the same use.","min_age 1: writer split at 1 year to separate DailyMed 'infants' from 'children'."]))
# ---------- TETRACYCLINE EYE
out.append(E(id="tetracycline_eye_newborn",name="Tetracycline eye ointment",alternative_names=["tetracycline 1% eye ointment","tetracycline ophthalmic"],route="eye (ointment)",
 indication="newborn eye infection prevention: single application right after birth",fixed_dose="Newborn: one application of tetracycline 1% EYE ointment into both eyes, once, immediately after birth (MSF; WHO: once, e.g. tetracycline ointment).",
 frequency="once",doses_per_day=[1,1],newborn_ok=True,min_age_years=0,max_age_years=0.0829,duration="one application",strengths=["1% eye ointment"],
 contraindications=["Allergy to tetracyclines (MSF)."],warnings=["Only EYE ointment - skin (dermal) ointment must never go in the eyes (MSF).","This is prevention only. A newborn with pus or swollen eyelids needs systemic antibiotics (MSF): see cefotaxime_newborn_eye / ceftriaxone; apply tetracycline eye ointment every hour until they are available (MSF)."],
 seek_help=["Red, swollen, pus-filled eyes in a newborn: urgent - get help."],sources=[s_msf_tet,s_who_eye],status="Verified",
 field_notes=["MSF + WHO agree: single application, both eyes, at birth. Strength 1% from MSF; WHO says 'e.g. tetracycline ointment ... according to national guidelines'.","Not mg-based: text only."]))
# ---------- PERMETHRIN
SW=["Treat all close contacts at the same time; wash clothes and bedding at 60 C or more and dry in the sun, or seal in a plastic bag for 72 hours (MSF).","Itching can last up to 4 weeks after treatment; do not re-treat in that time unless burrows remain (MSF)."]
out.append(E(id="permethrin_scabies",name="Permethrin",alternative_names=["permethrin 5% cream","Lyclear","Elimite"],route="topical (skin)",
 indication="scabies: 2 months and over",fixed_dose="Permethrin 5% cream over the whole body (MSF: including scalp, not the face; CDC: neck down), especially skin creases; leave on at least 8 hours (MSF; CDC 8-14 hours), then wash off. Repeat after 7 days (MSF; CDC: 2 or more applications about a week apart may be needed).",
 frequency="once, repeated after 7 days",doses_per_day=[1,1],min_age_years=0.167,duration="2 applications 7 days apart",strengths=["5% cream"],
 contraindications=["Under 2 months (MSF, CDC). CDC: sulfur 5-10% ointment is considered safe under 2 months."],
 warnings=["Not on face, mucous membranes or broken skin; children under 2: wrap the hands (MSF).","Pregnancy and breast-feeding: no contra-indication; do not apply to the breasts when breast-feeding (MSF)."]+SW,
 sources=[s_msf_perm5,s_cdc_scab],disagreements=["Contact time: MSF at least 8 h; CDC 8-14 h. Body area: MSF includes scalp; CDC neck down."],status="Verified",
 field_notes=["min_age 0.167 = 2 months (writer arithmetic 2/12)."]))
out.append(E(id="permethrin_head_lice",name="Permethrin",alternative_names=["permethrin 1% lotion","Nix"],route="topical (scalp)",
 indication="head lice: 2 months and over",fixed_dose="Permethrin 1% lotion on the scalp and whole hair length (behind ears, nape); leave 10 minutes, rinse; repeat after 7 days (MSF). Under 6 months: only with caution and medical supervision (MSF).",
 frequency="once, repeated after 7 days",doses_per_day=[1,1],min_age_years=0.167,duration="2 applications 7 days apart",strengths=["1% lotion"],
 contraindications=["Pregnancy and breast-feeding: MSF recommends dimeticone instead."],avoid_in_pregnancy=True,
 warnings=["Treat only people with live lice or nits (MSF). Wash combs; wash headwear and bedding at 60 C, or seal in a bag for 2 weeks (MSF). Lotion is preferred over shampoo (MSF)."],
 sources=[s_msf_perm1],status="Provisional",field_notes=["Single source (MSF). MSF page covers head lice only (not body or pubic lice)."]))
# ---------- BENZYL BENZOATE
BBC=["Not on broken skin, face or mucous membranes (MSF)."]
BBW=["Prefer permethrin 5% cream (MSF). Shake well; make dilutions in glass (MSF). Can burn; repeated use can cause dermatitis; seizures if much is absorbed (MSF). Children under 2: wrap the hands (MSF).","Breast-feeding: do not apply to the breasts (MSF)."]+SW
out.append(E(id="benzyl_benzoate_scabies_pregnancy",name="Benzyl benzoate",alternative_names=["benzyl benzoate 25% lotion","Ascabiol"],route="topical (skin)",
 indication="scabies: pregnant women",fixed_dose="Pregnant women: UNDILUTED 25% lotion over the whole body including scalp; leave 12 hours, then rinse; ONE application only (MSF).",
 frequency="once",doses_per_day=[1,1],pregnancy_only=True,min_age_years=12,duration="one application",contraindications=BBC,warnings=BBW,sources=[s_msf_bb],status="Provisional",
 field_notes=["Single source. min_age 12 is a writer choice (MSF gives no age for pregnant women)."]))
for bid,lab,band,txt in [("benzyl_benzoate_scabies_under2","child under 2 years",dict(min_age_years=0,max_age_years=1.99,newborn_ok=True),"Under 2 years: 1 part 25% lotion + 3 parts water; leave 12 hours (6 hours under 6 months), then rinse; ONE application only (MSF)."),
                         ("benzyl_benzoate_scabies_2to12","child 2 to 12 years",dict(min_age_years=2,max_age_years=12.99),"2 to 12 years: 1 part 25% lotion + 1 part water; leave 24 hours, rinse; TWO applications (e.g. 24 hours apart with a rinse between) (MSF)."),
                         ("benzyl_benzoate_scabies_adult","over 12 years and adults",dict(min_age_years=13),"Over 12 years and adults: UNDILUTED 25% lotion; leave 24 hours, rinse; TWO applications (e.g. 24 hours apart) (MSF). Pregnant: one application of 12 hours only (benzyl_benzoate_scabies_pregnancy).")]:
    out.append(E(id=bid,name="Benzyl benzoate",alternative_names=["benzyl benzoate 25% lotion","Ascabiol"],route="topical (skin)",indication="scabies: "+lab,fixed_dose=txt,
     frequency="once or twice (see dose)",doses_per_day=[1,1],duration="see dose",contraindications=BBC,warnings=BBW,sources=[s_msf_bb],status="Provisional",**band,
     field_notes=["Single source (MSF). Band edges 1.99/12.99/13 are writer readings of MSF '2 to 12 years' / 'over 12 years'."]+(["newborn_ok true: MSF gives a contact time for under 6 months and no lower age limit; CDC prefers sulfur under 2 months - vetter to decide."] if "under2" in bid else [])))
# ---------- IVERMECTIN
out.append(E(id="ivermectin_scabies",name="Ivermectin",alternative_names=["Stromectol"],
 indication="scabies (ordinary; crusted): 15 kg and over",dose_mg_per_kg=[0.2,0.2],frequency="single dose, repeated after 7 days (CDC 7-14 days)",doses_per_day=[1,1],min_weight_kg=15,
 duration="2 doses one week apart (CDC: 7-14 days apart; MSF: 2nd dose reduces failure)",strengths=["3 mg tablet"],
 contraindications=["Under 15 kg (MSF gives no dose; CDC: safety not established).","Pregnancy: MSF - avoid (safety not established); CDC - safety not established."],avoid_in_pregnancy=True,
 warnings=["MSF: take on an empty stomach; CDC: experts advise with a meal to improve absorption.","Where Loa loa (African eye worm) is common: risk of severe brain reaction (MSF).","Crusted scabies: MSF 2 doses 1 week apart plus a skin scabicide and keratolytic; CDC 3, 5 or 7 doses (days 1,2,8 / +9,15 / +22,29) by severity, with permethrin.",
  "May increase itching (MSF). Breast-feeding: no contra-indication (MSF)."]+SW,sources=[s_msf_iver,s_cdc_scab],
 disagreements=["Dose agrees: 200 micrograms/kg (0.2 mg/kg). Timing of 2nd dose: MSF one week; CDC 7-14 days. Food: MSF empty stomach; CDC with food."],status="Verified",
 field_notes=["200 micrograms/kg = 0.2 mg/kg (unit conversion)."]))
# ---------- METRONIDAZOLE / TINIDAZOLE amoebiasis
MET_W=["No alcohol (antabuse-like reaction) (MSF).","Pregnancy: no contra-indication; divide into smaller doses, avoid prolonged use (MSF). Breast-feeding: passes into milk; divide doses, avoid prolonged use (MSF)."]
out.append(E(id="metronidazole_amoebic",name="Metronidazole",alternative_names=["Flagyl"],
 indication="amoebic dysentery (intestinal amoebiasis; also amoebic liver abscess): child 1 month to 17 years",dose_mg_per_kg=[10,10],frequency="three times a day",doses_per_day=[3,3],
 min_age_years=0.083,max_age_years=17.99,duration="5 days (intestinal); liver: 5-10 days (MSF)",strengths=["250 mg tablet","200 mg/5 ml suspension"],
 contraindications=["Allergy to metronidazole or another nitroimidazole (tinidazole, secnidazole) (MSF)."],warnings=MET_W,
 seek_help=["Fever with pain or tenderness under the right ribs (possible liver abscess): get help."],sources=[s_who_amoeb,s_msf_amoeb,s_msf_metro],
 disagreements=["Same use, same measure: WHO 10 mg/kg x3/day for 5 days vs MSF 15 mg/kg x3/day for 5 days -> main WHO 10 mg/kg (stricter); MSF shown."],
 alternative_doses=[A(label="MSF amoebiasis",when="children",dose_mg_per_kg=[15,15],frequency="3 times daily",doses_per_day=[3,3],duration="5 days (liver: 5-10 days)",source_url=U["msf_amoeb"],quote="Children: 15 mg/kg 3 times daily for 5 days",min_age_years=0.083,max_age_years=17.99)],
 status="Provisional",field_notes=["Sources disagree -> Provisional. No source gives a child max dose; at 50 kg WHO gives 500 mg (= MSF adult). min_age 0.083 writer choice (live metronidazole convention)."]))
out.append(E(id="metronidazole_amoebic_adult",name="Metronidazole",alternative_names=["Flagyl"],
 indication="amoebic dysentery (intestinal amoebiasis; also amoebic liver abscess): adults",min_age_years=18,adult_dose_mg=500,
 fixed_dose="Adults: 500 mg 3 times daily for 5 days; liver abscess 5 to 10 days (MSF).",frequency="3 times daily",doses_per_day=[3,3],duration="5 days; liver 5-10 days",
 contraindications=["Allergy to nitroimidazoles (MSF)."],warnings=MET_W,sources=[s_msf_amoeb,s_msf_metro],status="Provisional",field_notes=["Two MSF books = one source -> Provisional."]))
out.append(E(id="tinidazole_amoebic",name="Tinidazole",alternative_names=["Fasigyn","Tindamax"],
 indication="amoebic dysentery (intestinal amoebiasis; also amoebic liver abscess): child 1 month to 17 years",dose_mg_per_kg=[50,50],frequency="once daily",doses_per_day=[1,1],max_daily_mg=2000,max_single_dose_mg=2000,
 min_age_years=0.083,max_age_years=17.99,duration="3 days (liver abscess 5 days)",contraindications=["Allergy to nitroimidazoles."],warnings=["No alcohol (same class as metronidazole) - writer knowledge, not read on the page; vetter to source or delete."],
 sources=[s_msf_amoeb],status="Provisional",field_notes=["Single source (MSF CG). MSF tinidazole EssDr page not opened. min_age 0.083 writer choice."]))
out.append(E(id="tinidazole_amoebic_adult",name="Tinidazole",alternative_names=["Fasigyn","Tindamax"],
 indication="amoebic dysentery (intestinal amoebiasis; also amoebic liver abscess): adults",min_age_years=18,adult_dose_mg=2000,fixed_dose="Adults: 2 g once daily for 3 days; liver abscess 5 days (MSF).",
 frequency="once daily",doses_per_day=[1,1],duration="3 days; liver 5 days",contraindications=["Allergy to nitroimidazoles."],sources=[s_msf_amoeb],status="Provisional",field_notes=["Single source (MSF CG)."]))

def _fixpar(t): return re.sub(r"\(([^)]*)\)", lambda m: "("+m.group(1).replace(",",";")+")", t)
for e in out: e["indication"]=_fixpar(e["indication"])
json.dump(out,open("/home/claude/homesteadai/tools/data/staging/round5a.json","w"),indent=1,ensure_ascii=False)
print(len(out))
