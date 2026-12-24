# Medicine needs for dose-table round 6

Built by the medicine-link pass 2026-12-17 from cards/batchR1-R6 only (R7 and H073/H073b not scanned). Each line is a medicine and use that a card asks for and that has no live entry in tools/data/drug_doses.json (139 entries). Items marked *drafting in round 5a/5b/5c* have entries in tools/data/staging/round5*.json (not yet vetted or merged); check those first. "Different use" means a live or staged entry exists for the medicine but not for the use the card needs.

## Infections: antibiotics

- ciprofloxacin, shigellosis / childhood dysentery — cards: H071, H095 — **drafting in round 5a (ciprofloxacin_shigellosis*)**
- azithromycin, cefixime or ceftriaxone, shigellosis (alternatives named by MSF) — cards: H071 — azithromycin/cefixime not drafted for shigellosis; ceftriaxone_severe_* is live for shigellosis as a severe infection
- doxycycline / azithromycin, cholera — cards: H071 — **drafting in round 5a (doxycycline_cholera*, azithromycin_cholera*)**
- metronidazole or tinidazole, amoebic dysentery — cards: H071 — **drafting in round 5a (metronidazole_amoebic*, tinidazole_amoebic*)**
- ciprofloxacin, cefotaxime, ampicillin, gentamicin (general severe-infection list) — cards: H087 — **drafting in round 5a (ampicillin/gentamicin/cefotaxime severe infection incl. newborn bands; ciprofloxacin only for shigellosis, typhoid, cholera)**
- ciprofloxacin, kidney infection (pyelonephritis) — cards: H046
- trimethoprim or trimethoprim-sulfamethoxazole, cystitis — cards: H046
- cefalexin, cystitis or kidney infection (incl. pregnancy) — cards: H046
- amoxicillin-clavulanate, cystitis or kidney infection — cards: H046
- antibiotic for infected pressure sore or catheter (urinary) infection — cards: H161
- amoxicillin-clavulanate, cellulitis by mouth — cards: H162
- antibiotic for cellulitis with pseudomonas cover (non-freezing cold injury) — cards: H001
- clindamycin, bite prophylaxis in penicillin allergy — cards: H061
- cloxacillin / clindamycin / cefalexin, gunshot wound infection (Hesperian) — cards: H061 — round 5a staging covers cloxacillin for severe staphylococcal infection only (cloxacillin_iv_*): different use
- antibiotics for open wounds / war wounds (TCCC prophylaxis; cefazolin, gentamicin, metronidazole after surgery) — cards: H134, H137
- cefazolin plus ciprofloxacin, systemic burn infection (MSF empiric) — cards: H063
- tularemia antibiotic, adult and child — cards: H035
- antibiotics for complicated / septic abortion (first dose before referral) — cards: H092
- postpartum endometritis regimen — cards: H091
- mastitis: dicloxacillin, cloxacillin, cefalexin, clindamycin, erythromycin — cards: H091, H176 — **drafting in round 5a (flucloxacillin, dicloxacillin, cefalexin, clindamycin, clarithromycin _mastitis; erythromycin and cloxacillin for mastitis not drafted)**
- amoxicillin, dental abscess (after drainage) — cards: H247
- erythromycin, dental abscess with penicillin allergy — cards: H247
- amoxicillin, infected sinus (first line) — cards: H247 — amoxicillin_clavulanate_ear_sinus is live for second-line only
- Ludwig angina: clindamycin, ampicillin/sulbactam, high-dose penicillin (IV, hospital) — cards: H247
- TB treatment regimen — cards: H138
- metronidazole for tetanus — cards: H138
- antibiotic eye ointment, corneal scratch — cards: H131
- oral/IV antibiotic and anti-vomiting medicine, open globe eye injury — cards: H131

## Infections: worms, skin, fungal

- mebendazole, soil-transmitted worms — cards: H003
- ivermectin, whipworm (with albendazole) — cards: H003
- albendazole, trichinellosis — cards: H035
- permethrin 5% cream, scabies — cards: H140 — **drafting in round 5a (permethrin_scabies)**
- oral ivermectin, scabies and crusted scabies — cards: H140 — **drafting in round 5a (ivermectin_scabies)**
- pediculicide, body lice — cards: H140 — round 5a staging has permethrin for head lice only: different use
- mupirocin 2% ointment, localised impetigo — cards: H162
- miconazole 2% cream, fungal skin infection — cards: H162 — clotrimazole_skin is live for the same use
- griseofulvin or itraconazole, scalp ringworm — cards: H162
- nystatin, oral thrush (and nipple thrush in a breastfeeding pair) — cards: H176, H247 — **drafting in round 5a (nystatin_thrush_infant, nystatin_thrush; nipple use not drafted)**

## Vaccines and immune globulins

- tetanus vaccine (toxoid / Td / Tdap), wound prophylaxis and burns — cards: H009, H061, H063, H138 — **drafting in round 5b (tetanus_vaccine_wound_*)**
- vitamin A, routine supplementation 6-59 months (not measles) — cards: H139

## Pregnancy and birth

- hydralazine (or any antihypertensive for pregnancy), diastolic BP over 110 mmHg — cards: H092
- ergometrine, heavy bleeding in early pregnancy — cards: H092 — round 5b staging has ergometrine for postpartum haemorrhage only: different use
- methylergometrine / ergometrine, postpartum haemorrhage — cards: H086, H091 — **drafting in round 5b (methylergometrine_pph, ergometrine_pph)**
- carbetocin, postpartum haemorrhage prevention — cards: H086, H091 — **drafting in round 5b (carbetocin_pph_prevention)**
- misoprostol, prevention of postpartum haemorrhage — cards: H177
- misoprostol, induction of labour — cards: H040
- calcium gluconate, magnesium sulphate toxicity antidote — cards: H092
- insulin / metformin, gestational diabetes — cards: H040 — round 5c staging has metformin for type 2 diabetes only: different use; insulin doses are individual

## Newborn

- tetracycline eye ointment (eye antimicrobial), newborn eye prophylaxis — cards: H094, H177 — **drafting in round 5a (tetracycline_eye_newborn)**
- chlorhexidine 7.1% gel, newborn cord care (and povidone iodine) — cards: H094, H177
- infant micronutrient supplement with home-modified animal milk (IFE Annex 7) — cards: H096

## Fluids and electrolytes

- Ringer lactate, other uses: haemorrhagic shock, burn resuscitation, anaphylactic shock, septic shock — cards: H060, H063, H132, H164
- furosemide, fluid overload during IV fluids / shock — cards: H085, H089, H164 — round 5c staging has furosemide for oedema (furosemide_oedema_*): check it fits fluid overload
- potassium chloride, low potassium after diarrhoea — cards: H085, H089 — **drafting in round 5c (potassium_chloride_syrup_*)**
- oral rehydration salts, heat exhaustion / heat cramps — cards: H064
- oral rehydration salts, fluids by mouth in sepsis with dehydration — cards: H164
- subcutaneous fluid rates — cards: H085
- amendment: IMCI Plan A age bands (under 2 / 2 years and over) for ors_plan_a_no_dehydration — cards: H095 — amendment to a live entry

## Allergy, breathing, emergencies

- H1 antihistamine (diphenhydramine, cetirizine), scombroid fish poisoning — cards: H006 — round 5b staging has cetirizine and diphenhydramine for allergy symptoms only: different use
- salbutamol, wheeze in a child with severe pneumonia — cards: H095 — round 5b staging has salbutamol for asthma attack only: different use
- nebulised epinephrine, stridor in anaphylaxis — cards: H132
- hydrocortisone cream / topical corticosteroid (first-aid kit; chilblain itch and swelling) — cards: H001, H133
- honey, button battery ingestion — cards: H067 — **drafting in round 5b (honey_button_battery)**
- naloxone, opioid overdose — cards: H242
- vitamin K1 (phytonadione), anticoagulant rodenticide poisoning — cards: H124

## Chronic disease

- glucagon, severe low blood sugar — cards: H081 — **drafting in round 5b (glucagon_severe_hypo_*)**
- blood pressure medicines (WHO HEARTS protocol) — cards: H081 — **drafting in round 5c (amlodipine, enalapril, lisinopril, losartan, telmisartan, hydrochlorothiazide, chlortalidone)**
- levothyroxine — cards: H081 — **drafting in round 5c (levothyroxine_*)**
- insulin (individual to each prescription) — cards: H082 — owner decision: individual doses, likely never a table entry
- taper schedules: beta-blockers, corticosteroids, gabapentin — cards: H082
- anticoagulants; aspirin for clot prevention — cards: H039 — live aspirin entries are heart attack, pain, pre-eclampsia: different uses
- valproate or levetiracetam, epilepsy — cards: H165
- phenobarbital, epilepsy — cards: H165 — controlled substance: outside library limits unless the owner makes an exception
- diazepam for tetanus spasms — cards: H138 — owner decision: the diazepam exception covers rectal diazepam for seizures only
- medicines for severe agitation or psychosis — cards: H113

## Nutrition

- vitamin B12, riboflavin, pyridoxine — cards: H156
- povidone-iodine drops in water as an iodine supplement (Hesperian) — cards: H156

## Pain and anaesthesia

- digital nerve block (local anaesthetic), nail surgery — cards: H160
- local anaesthetic for dental work (incl. heart-disease cartridge limit) — cards: H247
- silver sulfadiazine, burn dressing amount (layer thickness) — cards: H063

## Veterinary (no animal dose table exists; owner decision needed)

- livestock vaccines and medicines (goats, sheep) — cards: H107, H198
- any animal medicine: antibiotics, wormers, vaccines — cards: H109
- antifoaming agents (oils, poloxalene, dioctyl sodium sulfosuccinate), buffers, magnesium hydroxide, thiamine — cards: H109, H197, H201
- oxytocin, antibiotics, anti-inflammatories, clostridial vaccine at birthing — cards: H110
- dewormers, copper oxide wire particles, lice and mange treatments — cards: H199
- antibiotics, tetanus antitoxin or vaccine, fly-strike dressings, pain relief — cards: H200
- rabies vaccine for animals — cards: H202
- dextrose for hypoglycaemic lambs (oral and injected) — cards: H019

## Counts

- Human medicine/use needs: 80 (17 drafting in round 5, 63 with no draft)
- Veterinary needs: 8

Top 10 by number of cards: tetanus vaccine (toxoid / Td / Tdap), wound prophylaxis and burns (4); Ringer lactate, other uses: haemorrhagic shock, burn resuscitation, anaphylactic shock, septic shock (4); furosemide, fluid overload during IV fluids / shock (3); ciprofloxacin, shigellosis / childhood dysentery (2); antibiotics for open wounds / war wounds (TCCC prophylaxis; cefazolin, gentamicin, metronidazole after surgery) (2); mastitis: dicloxacillin, cloxacillin, cefalexin, clindamycin, erythromycin (2); nystatin, oral thrush (and nipple thrush in a breastfeeding pair) (2); methylergometrine / ergometrine, postpartum haemorrhage (2); carbetocin, postpartum haemorrhage prevention (2); tetracycline eye ointment (eye antimicrobial), newborn eye prophylaxis (2)

## Added by the R7 link pass (cleanup 2026-12-17)

Scanned cards/batchR7 (not R8). Same rules as above; staged ids checked in tools/data/staging/round5a/5b/5c.json.

- salbutamol (albuterol) inhaler, asthma attack — cards: H254 — **drafting in round 5b (salbutamol_inhaler_asthma_attack)**
- Ringer lactate (IV), trauma / blood-loss fluid — cards: H255 — adds to "Ringer lactate, other uses" above; live entries are WHO Plan C dehydration only: different use
- IV fluid (Ringer lactate or 0.9% sodium chloride), acute abdomen — cards: H260 — live Ringer lactate is Plan C only: different use; normal saline has no entry
- antibiotics for open fractures and amputations (ceftriaxone, cloxacillin, clindamycin, cefalexin named by New WTND) — cards: H255, H256 — live ceftriaxone/clindamycin/cefalexin are other uses; round 5a cloxacillin_iv_* is severe staphylococcal infection: different use
- cefoxitin (or another cephalosporin), suspected bowel ischaemia before surgery — cards: H260
- thiamine, refeeding syndrome — cards: H259 — **drafting in round 5c (thiamine_refeeding_adult; adult only)**
- potassium, phosphate, magnesium, refeeding syndrome — cards: H259 — **drafting in round 5c (potassium_refeeding_adult, phosphate_refeeding_adult, magnesium_refeeding_adult; adult only)**
- vitamin B co-strong and multivitamin / trace elements, refeeding — cards: H259
- ReSoMal and ORS for severe acute malnutrition (MSF SAM plans) — cards: H259 — live ORS plan A/B are for children without SAM: different use
- amoxicillin, routine antibiotic in severe acute malnutrition (MSF SAM regimen) — cards: H259 — live amoxicillin entries differ in frequency and per-kg dose: different use
- ampicillin + gentamicin, severe infection in severe acute malnutrition — cards: H259 — **drafting in round 5a (ampicillin_severe_*, gentamicin_severe_*)**
- levonorgestrel, emergency contraception — cards: H262 — **drafting in round 5b (levonorgestrel_emergency_contraception)**
- vitamin D supplement, older adults (bone, muscle and nerve health) — cards: H272 — live vitamin D entries are rickets/osteomalacia treatment and prevention in babies and pregnancy: different use
- Veterinary: pentobarbital (controlled), xylazine, acepromazine, ketamine, intrathecal lidocaine, potassium chloride / magnesium sulfate for animal euthanasia — cards: H265 — owner decision (veterinary; pentobarbital and ketamine are controlled)

R7 counts: 13 human medicine/use needs (5 drafting in round 5), 1 veterinary group.

## Added by R11 writer (H455-H461, 2026-12-23)

- timolol (and other pressure-lowering eye drops), long-term glaucoma — cards: H455
- acetazolamide / pilocarpine, sudden (acute angle-closure) glaucoma attack when no clinic is reachable — cards: H455
- chloramphenicol or tetracycline eye drops/ointment, bacterial conjunctivitis (child and adult) — cards: H455 — live chloramphenicol entry is corneal abrasion, tetracycline eye is newborn prophylaxis: different use
- azithromycin or tetracycline eye ointment, trachoma — cards: H455
- laxatives (senna, bisacodyl, lactulose, macrogol), constipation (palliative and general) — cards: H456, H460
- anti-sickness medicine (e.g. metoclopramide), nausea in palliative care — cards: H456 — live haloperidol entries are psychosis/delirium: different use
- lidocaine, hip nerve block (fascia iliaca block) for hip fracture pain — cards: H457 — live lidocaine entry is local infiltration: different use
- omeprazole (or other acid reducer) and antacids, indigestion / reflux / stomach ulcer; H. pylori eradication regimen — cards: H460

## R11 writer needs (H448-H454, 2026-12-23)

- laxatives (bulk-forming ispaghula/psyllium, osmotic lactulose or macrogol, stimulant senna), constipation and piles — cards: H448
- haemorrhoid creams/ointments (local anaesthetic, soothing, steroid) and glyceryl trinitrate ointment for anal fissure — cards: H448
- lidocaine, opening a clotted (thrombosed) pile — cards: H448 — lidocaine_local_infiltration is for wound cleaning/suturing: different use
- antibiotic for perianal or pilonidal abscess — cards: H448
- salbutamol, COPD breathlessness — cards: H450 — live salbutamol entries are asthma attacks: different use
- prednisolone, COPD flare-up (5-day course, NHS) — cards: H450 — live prednisolone entries are asthma/croup/allergic: different use
- antibiotics, COPD flare-up with chest infection — cards: H450
- phosphate binders (calcium acetate, calcium carbonate) and vitamin D in chronic kidney disease; kidney dose reductions — cards: H450
- vitamin D and calcium for older adults / osteoporosis; osteoporosis medicines — cards: H450 (also H272)
- aspirin, arthritis and severe arthritis (Hesperian schedules) — cards: H451 — aspirin_oral_pain_adult is pain and fever: different use
- antibiotic for an infected (septic) joint (Hesperian names penicillin) — cards: H451
- nerve-pain medicine for sciatica — cards: H451 — amitriptyline_nerve_pain / carbamazepine_nerve_pain exist but no opened source links them to sciatica
- antibiotics for epididymitis/orchitis — cards: H452
- antibiotic for prostate infection with fever (Hesperian names ampicillin, tetracycline) — cards: H452 — ampicillin entries are IV severe infection: different use
- alpha-blocker (e.g. tamsulosin) for enlarged prostate — cards: H452
- phenytoin, epilepsy (long-term) — cards: H453
- ergotamine with caffeine (Cafergot) and other migraine medicines — cards: H453 — not in pregnancy (Hesperian)
- aspirin after stroke (only once bleeding excluded) — cards: H453 — needs a source first
- levodopa (Parkinson's disease) — cards: H453
- Not added (controlled, excluded on purpose): buccal/intranasal midazolam and phenobarbital for seizures; codeine combinations for migraine or pain — cards: H448, H453

## R11 writer needs (H462-H468, 2026-12-23)

- antihistamine (promethazine or diphenhydramine) as pre-treatment before high-risk antitoxin, and doubled antihistamine after allergic shock (Hesperian WTND ch. 9 p. 70) — cards: H462
- subcutaneous fluids (hypodermoclysis): normal saline and other fluids, per-site rate, per-site and total daily volume, 2-hour maximum, potassium addition, hyaluronidase (AAFP 2001) — cards: H462
- antibiotics for septic arthritis and osteomyelitis (by-mouth step-down, course length, penicillin allergy); only IV cloxacillin is in the table — cards: H463 — needs a source first
- steroid nasal sprays, allergic rhinitis (NHS) — cards: H464
- long-term immune medicines (methotrexate, hydroxychloroquine, azathioprine) and long-term steroid plans — cards: H464 — needs a source first; doctor-started only
- tenofovir (chronic hepatitis B) and sofosbuvir-based regimens (hepatitis C; not in pregnancy or breastfeeding) (MSF viral hepatitis) — cards: H465
- hepatitis B vaccine: birth dose, catch-up and post-exposure schedules (MSF viral hepatitis) — cards: H465
- contraceptive injection (DMPA), implants (levonorgestrel/etonogestrel), copper and hormonal IUDs — cards: H466, H262 — needs a source (FPH chapters on these not opened)
- gentamicin for severe kidney infection in pregnancy (MSF ONC 4.2) — cards: H467
- benzathine benzylpenicillin IM for syphilis, and erythromycin for syphilis with penicillin allergy (MSF ONC 4.2) — cards: H467
- chlamydia: azithromycin (pregnancy, with ceftriaxone for gonorrhoea), doxycycline, erythromycin (pregnancy) (MSF ONC 4.2; MSF CG abnormal vaginal discharge) — cards: H467, H468
- cefixime by mouth for gonorrhoea when ceftriaxone unavailable (MSF CG) — cards: H468
- tinidazole or metronidazole single dose (and longer course for failure) for bacterial vaginosis and trichomoniasis (MSF CG) — cards: H468
- clindamycin IV with gentamicin, infection after birth/abortion with penicillin allergy (MSF CG UGTI) — cards: H468
- chickenpox and rubella exposure in pregnancy (immune globulin, antivirals) — cards: H467 — needs a source first

## R11 first vetter group e needs (H462-H468, 2026-12-23)

- bone and joint infection in children: IV cefazolin or IV flucloxacillin (uncomplicated), vancomycin if MRSA suspected (RCH Bone and joint infection, Nov 2026) — cards: H463 — table cefazolin entries are burn infection only: different use
- osteomyelitis: nafcillin/oxacillin, vancomycin, ceftazidime, cefepime (acute); ampicillin-sulbactam or piperacillin-tazobactam (chronic); by-mouth step-down options fluoroquinolones, linezolid, clindamycin, co-trimoxazole, doxycycline, metronidazole; rifampicin only in combination (Merck Manual Professional) — cards: H463
- septic arthritis: vancomycin, nafcillin or cefazolin, ceftazidime/cefepime/piperacillin-tazobactam; gonococcal arthritis ceftriaxone then cefixime; doxycycline if chlamydia not excluded (Merck Manual Professional) — cards: H463 — course length is on the card (2 to 4 weeks oral after IV; osteomyelitis 4 to 6 weeks)
- cefixime by mouth for pelvic infection (outpatient UGTI, in place of ceftriaxone) (MSF CG UGTI) — cards: H468
- FPH prints ibuprofen and paracetamol amounts for pain after vasectomy and female sterilisation (FPH ch. 11 p. 177, ch. 12 p. 192): compare with ibuprofen_oral_adult / paracetamol_oral_adult and add as a source if they agree — cards: H466

## R12 writer needs (H469-H475, 2026-12-23)

- misoprostol for incomplete abortion and missed abortion (before 13 weeks and 13-22 weeks), and mifepristone + misoprostol for missed abortion 13-22 weeks (MSF ONC 2.1 prints doses; table misoprostol_pph is a different use) — cards: H469
- ergometrine for incomplete abortion (Hesperian A Book for Midwives, post-abortion emergency page; table ergometrine_pph is a different use) — cards: H469
- tranexamic acid for heavy periods; mefenamic acid; naproxen; progestogen tablets (NHS heavy periods) — cards: H470 — table tranexamic acid entries are PPH/trauma only
- aspirin for period pain, 16 and over only (NHS period problems) — cards: H470
- vaginal oestrogen cream after menopause for prolapse prevention (Better Health) — cards: H473 — needs a source with doses
- emergency contraception for girls under 16 from menarche (WHO/UNFPA/UNHCR 2020 CMR protocol; table levonorgestrel starts at 16), ulipristal acetate, combined-pill (Yuzpe) EC, double-dose levonorgestrel with enzyme inducers (rifampicin, efavirenz) — cards: H472
- HIV post-exposure prophylaxis after sexual assault: 28-day regimen, adult and child by weight (WHO CMR 2020 Annex 9, not opened) — cards: H472
- presumptive chlamydia and syphilis treatment after sexual assault (WHO CMR 2020; same medicines as R11 chlamydia/syphilis needs, new use) — cards: H472
- escalating oxytocin infusion to restart contractions before the second twin (MSF ONC 7.4, not opened) — cards: H474
- single-dose IV cefazolin or ampicillin after internal manoeuvres at twin birth; clindamycin + gentamicin with penicillin allergy (MSF ONC 6.2) — cards: H474
- steroid sick-day dose increases (fever, injury) and the high-dose threshold for a steroid emergency card (UHS NHS factsheet Oct 2025, opened; kept off card) — cards: H464
- HIV post-exposure prophylaxis and hepatitis B vaccine/immune globulin after a needlestick (no opened source with regimen or time window) — cards: H462
- intrapartum antibiotics for group B strep (NHS says midwife decides; no regimen opened) — cards: H467
- varicella-zoster immune globulin or aciclovir after chickenpox contact in pregnancy (no opened source) — cards: H467

## R12 writer needs (H490-H496, 2026-12-23)

- fluoxetine for moderate-severe depression in adults, first choice with suicidal thoughts (mhGAP-HIG 2015 names it; doses not copied) — cards: H491
- antidepressant (SSRI such as fluoxetine, or TCA) for adult PTSD when therapy fails or is unavailable (mhGAP-HIG 2015; NHS PTSD); table amitriptyline_depression is a different use — cards: H490
- nicotine replacement for stopping smoking (no source opened) — cards: H493
- alcohol withdrawal medicine: mhGAP uses diazepam (3-4 days, max 7) — controlled substance, kept out of the library by EXCLUDED_TOPICS; listed so the owner can see the gap, NOT a request to add — cards: H493

## R12 writer needs (H497-H503, 2026-12-23)

- antipsychotic for severe agitation, aggression or psychosis in dementia (BPSD): NHS says short-term only, consultant-psychiatrist prescribing only, after other strategies fail (no dose opened); table has haloperidol_agitation_psychosis_adult, a different use (not dementia-specific) — cards: H497

## R12 second vetter A needs (2026-12-23)

- anti-D (Rh) immunoglobulin after miscarriage: NHS offers it at 12 weeks or more if D-negative (no dose opened; MSF and Hesperian silent) — cards: H469

## R12 second vetter B needs (2026-12-23)

- cyanide antidote for acute cyanide poisoning (e.g. from badly processed cassava): CDC says cyanide is treated with specific antidotes, given as soon as possible, but names none on the opened page (no dose opened) — cards: H510
- antibiotics for toxic shock syndrome: NHS says urgent hospital treatment with antibiotics, IV fluids, blood-pressure medicine and oxygen (no drug or dose opened) — cards: H470
- mastitis antibiotics outside breastfeeding: table entries are labelled "while breastfeeding"; NHS says mastitis can happen at other times (no dose opened) — cards: H471

## R13 writer needs (H525-H531, 2026-12-23)

- routine childhood and adult vaccine schedules (tetanus/diphtheria boosters without a wound, MMR, polio, hepatitis B, pertussis): no table entries and no opened source; table has only wound tetanus, rabies PEP and hepatitis A PEP — cards: H531
- lidocaine toxicity: signs and treatment now on H528 from the DailyMed lidocaine label and UK SmPC (2nd vetter 2026-12-23); the table entries could add them to warnings — cards: H528
- home-made ORS recipe amounts were not re-opened in R13 (H089 holds the sourced recipe); no new entry needed unless H089 lacks it — cards: H529

## R13 writer needs (H532-H538, 2026-12-23)

- loperamide for short-term watery diarrhoea, 12 and over (NHS who-can/cannot page opened; no dose or maximum on it) — cards: H536. Lead (2nd vetter 2026-12-23): FDA Safety Announcement 30 Jan 2018 (https://fda.gov/media/110861/download) prints adult maximum daily doses for OTC and prescription use and the heart-rhythm warning; a second source is needed before a table entry
- antacid (e.g. calcium carbonate or aluminium/magnesium) and acid reducer for heartburn or indigestion (no dose opened) — cards: H536
- wound antiseptic (povidone-iodine, chlorhexidine for skin/wounds) strengths for wound cleaning; the table chlorhexidine entry is newborn cord care only (no source opened) — cards: H532, H534
- antibiotic ointment for minor wounds (e.g. bacitracin, triple-antibiotic; CDC wound sheet does not cover it) — cards: H534
- owner rule pending: how cream/ointment amounts appear on cards (mupirocin, miconazole, clotrimazole, hydrocortisone, permethrin entries exist) — cards: H534
- pyelonephritis in pregnancy: total course length after IV, and suppressive therapy (cephalexin or nitrofurantoin) through pregnancy to 4-6 weeks after birth (Merck Professional UTI in Pregnancy, opened 2026-12-24) — cards: H467
- varicella-zoster immune globulin after chickenpox exposure in a non-immune pregnant woman: product, dose and time window (Mayo Clinic FAQ opened 2026-12-24 gives a window, no dose) — cards: H467
- zinc for child diarrhoea: course length differs, WHO fact sheet 10-14 days vs MSF Acute diarrhoea a different length (both opened 2026-12-24); check zinc_oral_diarrhoea_child duration field carries both — cards: H536
