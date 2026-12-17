# Card lint report

Made by tools/lint_cards.py. 324 card files checked. Full list: tools/data/lint_report.psv.

Card statuses: Provisional 261, Unverified 61, Verified 2

| Issue | Severity | Count |
|---|---|---|
| overlong | info | 302 |
| possible_dose | info | 18 |
| src_uncited | info | 8 |
| ref_H_dead | info | 1 |
| ref_K_dead | info | 1 |
| overlong | warn | 245 |
| cite_no_src | warn | 3 |

Severity: error = breaks format or a rule; warn = writer/vetter should fix; info = report only (VET/VET2/SRC long lines are allowed; possible_dose may be a false positive).

## By batch

| Batch | cite_no_src | overlong | possible_dose | ref_H_dead | ref_K_dead | src_uncited |
|---|---|---|---|---|---|---|
| batchR1 | 0 | 89 | 2 | 1 | 0 | 0 |
| batchR2 | 0 | 163 | 5 | 0 | 0 | 1 |
| batchR3 | 1 | 83 | 0 | 0 | 0 | 0 |
| batchR4 | 0 | 73 | 1 | 0 | 0 | 1 |
| batchR5 | 0 | 55 | 0 | 0 | 1 | 0 |
| batchR6 | 1 | 24 | 2 | 0 | 0 | 1 |
| batchR7 | 0 | 37 | 8 | 0 | 0 | 1 |
| batchR8 | 1 | 23 | 0 | 0 | 0 | 4 |

## Errors and warnings (first 400)

- H001 (batchR1) line 32, overlong: TOOL 308 chars: TOOL / drug_dose / amitriptyline (id: amitriptyline_nerve_pain) / nerve pain (neuropathic pain), adu
- H003 (batchR1) line 17, overlong: FACT 308 chars: FACT / risk groups / WHO high-risk groups for preventive treatment: preschool and school-age childre
- H004 (batchR1) line 10, overlong: STEP 375 chars: STEP / PRIMARY bear/walrus/seal / Cook thoroughly with a meat thermometer. [1] Alaska: "Cook meats u
- H009 (batchR1) line 61, overlong: TOOL 346 chars: TOOL / drug_dose / doxycycline (id: doxycycline_general, doxycycline_general_adult) / general dosing
- H010 (batchR1) line 2, overlong: WHY 310 chars: WHY / split rule / Split 2026-12-17 (owner approved): H010 = building the spring collection (with or
- H010 (batchR1) line 8, overlong: STEP 313 chars: STEP / primary / PRIMARY (WEDC method): where the flow meets peak demand and the water carries littl
- H010 (batchR1) line 10, overlong: FACT 302 chars: FACT / backup / BACKUP if no materials for a box: protect the spring with a clay-sealed, backfilled 
- H010 (batchR1) line 12, overlong: FACT 327 chars: FACT / box-jobs / WEDC: a spring box can be "A sedimentation chamber where particles of sand carried
- H010 (batchR1) line 41, overlong: STEP 318 chars: STEP / dig / Build the capture directly over the spring pool after digging down to the impermeable l
- H015 (batchR1) line 18, overlong: STEP 330 chars: STEP / shingle-1 / Asphalt shingle: break the seal of the shingle above with a putty knife, pull the
- H017 (batchR1) line 2, overlong: WHY 431 chars: WHY / split rule / Split 2026-12-17 (owner approved): H017 = hazards of PLACES on the farm and to th
- H023 (batchR1) line 31, overlong: DECIDE 322 chars: DECIDE / container choice / Dry, low-oil food in small lots: jar, can, PETE or pouch with absorber. 
- H023 (batchR1) line 33, overlong: EXAMPLE 308 chars: EXAMPLE / Gulf Coast pantry (cont.) / Writer adaptation: move bulk buckets to the coolest interior o
- H026 (batchR1) line 28, overlong: EXAMPLE 304 chars: EXAMPLE / Yukon winter / Writer adaptation: a family lifts chicory roots in November, stores them in
- H028 (batchR1) line 31, overlong: EXAMPLE 306 chars: EXAMPLE / -40 morning / Writer adaptation: plug block and pan heaters into the solar/battery bank be
- H029 (batchR1) line 35, overlong: TOOL 344 chars: TOOL / drug_dose / tetanus immune globulin (id: tetanus_immune_globulin_wound) / tetanus prevention 
- H033 (batchR1) line 2, overlong: WHY 309 chars: WHY / split rule / Split 2026-12-17 (owner approved): H033 = protecting any water source (spring or 
- H034 (batchR1) line 2, overlong: WHY 392 chars: WHY / split rule / Split 2026-12-17 (owner approved): H034 = operator safety with MACHINES and GAS S
- H034 (batchR1) line 50, overlong: DECIDE 311 chars: DECIDE / silo-wait / Two figures for the same use (days to stay out of a silo after filling): NIOSH 
- H040 (batchR1) line 41, overlong: EXAMPLE 321 chars: EXAMPLE / big-for-dates / Mother at 30 weeks measures large, urine strip shows sugar twice. Writer a
- H042 (batchR1) line 22, overlong: FACT 305 chars: FACT / forgot-pass / If the device is still open (mapped) and no passphrase is known, the FAQ (secti
- H043 (batchR1) line 36, overlong: WHY 316 chars: WHY / eer-two-versions / Two EER versions are on this card: [1][2] (NAP 2002/2005, uses PA coefficie
- H043 (batchR1) line 45, overlong: EXAMPLE 303 chars: EXAMPLE / kcal-per-lb / Writer arithmetic from [7][9], kcal per lb (453.6 g) of food as weighed in t
- H043 (batchR1) line 48, overlong: GAP 353 chars: GAP / kcal-values / Food energy and protein per kg for each crop and animal product (USDA FoodData C
- H046 (batchR1) line 13, overlong: STOP 302 chars: STOP / kidney_flags / Urgent (kidney infection, can lead to sepsis): high temperature or feeling hot
- H046 (batchR1) line 20, overlong: TOOL 310 chars: TOOL / drug_dose / paracetamol (id: paracetamol_oral_child, paracetamol_oral_adult) / pain and fever
- H046 (batchR1) line 23, overlong: TOOL 386 chars: TOOL / drug_dose / nitrofurantoin (id: nitrofurantoin_cystitis_child, nitrofurantoin_cystitis_12to15
- H046 (batchR1) line 27, overlong: TOOL 443 chars: TOOL / drug_dose / amoxicillin (id: amoxicillin_mild, amoxicillin_mild_adult) / mild infections (ear
- H046 (batchR1) line 30, overlong: WARN 326 chars: WARN / nitro_cautions / Nitrofurantoin is not suitable for some people: check first with allergy to 
- H046 (batchR1) line 33, overlong: TOOL 341 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H048 (batchR1) line 36, overlong: SEE 342 chars: SEE / related / H442 (lost person search, overdue triggers), H139 (newcomer screening and quarantine
- H050 (batchR2) line 43, overlong: GAP 332 chars: GAP / bad-air / No opened source gave a way to test well air without a gas meter, a ventilation meth
- H051 (batchR2) line 18, overlong: WHY 316 chars: WHY / bleach-differ / 8.25% bleach, per gallon: CDC 8 drops [1] (one figure for all 5-9% bleach) vs 
- H059 (batchR2) line 26, overlong: EXAMPLE 335 chars: EXAMPLE / late-winter wood shortage / Writer adaptation: a family of four with a quarter cord left m
- H060 (batchR2) line 23, overlong: STEP 587 chars: STEP / conversion (writer: the family's job when no help is coming) / Expose the wound, pack it with
- H060 (batchR2) line 35, overlong: TOOL 362 chars: TOOL / drug_dose / tranexamic acid (id: tranexamic_acid_trauma_child, tranexamic_acid_trauma_adult) 
- H061 (batchR2) line 17, overlong: FACT 309 chars: FACT / closure time limit (main) / Hesperian (home/lay setting): a wound more than 12 h old should b
- H061 (batchR2) line 33, overlong: TOOL 413 chars: TOOL / drug_dose / amoxicillin-clavulanate (id: amoxicillin_clavulanate_bites, amoxicillin_clavulana
- H061 (batchR2) line 36, overlong: TOOL 304 chars: TOOL / drug_dose / tetanus immune globulin (id: tetanus_immune_globulin_wound) / tetanus prevention 
- H061 (batchR2) line 38, overlong: EXAMPLE 322 chars: EXAMPLE / forearm cut, 20 h old / Writer adaptation: 4 cm clean forearm cut at 20 h: past Hesperian 
- H061 (batchR2) line 52, overlong: WARN 404 chars: WARN / deep wounds: sources differ by setting / Hesperian (home): any deep wound should be left open
- H062 (batchR2) line 22, overlong: TOOL 327 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H062 (batchR2) line 32, overlong: STOP 313 chars: STOP / do not reduce / Signs of fracture or other injury, posterior or inferior shoulder dislocation
- H062 (batchR2) line 34, overlong: FACT 448 chars: FACT / numb or pulseless arm / Sources differ (different users): J Athl Train: neurovascular comprom
- H062 (batchR2) line 58, overlong: FACT 395 chars: FACT / straightening an angled limb / Sources differ by section, both IFRC: Fractures: in a remote o
- H063 (batchR2) line 21, overlong: WARN 408 chars: WARN / severe burn / MSF: over 10% (children) or 15% (adults) [2]; Hesperian: a large burn is 10% or
- H063 (batchR2) line 26, overlong: FACT 494 chars: FACT / silver sulfadiazine: MSF (clinic care) / Applies to ongoing burn dressings in clinical care, 
- H063 (batchR2) line 37, overlong: TOOL 307 chars: TOOL / drug_dose / paracetamol (id: paracetamol_oral_child, paracetamol_oral_adult) / pain and fever
- H064 (batchR2) line 16, overlong: STEP 303 chars: STEP / heatstroke CDC / CDC first aid: call for help, stay with the person, move to a cool shaded ar
- H065 (batchR2) line 32, overlong: TOOL 323 chars: TOOL / drug_dose / epinephrine (id: epinephrine_im_anaphylaxis_child, epinephrine_im_anaphylaxis_30k
- H065 (batchR2) line 33, overlong: TOOL 393 chars: TOOL / drug_dose / chlorphenamine (id: chlorphenamine_allergy_child, chlorphenamine_allergy_adult) /
- H065 (batchR2) line 34, overlong: TOOL 357 chars: TOOL / drug_dose / loratadine (id: loratadine_allergy_child, loratadine_allergy_30kg) / mild allergi
- H065 (batchR2) line 54, overlong: TOOL 307 chars: TOOL / drug_dose / activated charcoal (id: activated_charcoal_oral) / poisoning by swallowed substan
- H066 (batchR2) line 51, overlong: VARIANT 449 chars: VARIANT / UK method (NHS) / Different guideline system, both shown: child and baby: 5 initial rescue
- H070 (batchR2) line 24, overlong: TOOL 378 chars: TOOL / drug_dose / amoxicillin-clavulanate (id: amoxicillin_clavulanate_bites, amoxicillin_clavulana
- H071 (batchR2) line 21, overlong: TOOL 340 chars: TOOL / drug_dose / oral rehydration salts (id: ors_plan_a_no_dehydration, ors_plan_b_some_dehydratio
- H071 (batchR2) line 33, overlong: GAP 344 chars: GAP / dysentery and cholera antibiotics / The dose table has no entries for cholera (CDC names doxyc
- H072 (batchR2) line 8, overlong: STEP 305 chars: STEP / PRIMARY how / Wet hands; apply soap and scrub all surfaces for 20 seconds (palms, backs, betw
- H073 (batchR2) line 45, overlong: DONT 328 chars: DONT / wrong jars / Mayonnaise-type jars, two views: USask: do not reuse them at all, "not robust en
- H073 (batchR2) line 58, overlong: NEED 318 chars: NEED / gear / Weighted-gauge pressure canner holding at least 4 quart jars, spare gaskets and weight
- H073 (batchR2) line 60, overlong: EXAMPLE 311 chars: EXAMPLE / deer at 2,500 ft / A family cans venison cubes in quarts at 2,500 ft with a weighted-gauge
- H073b (batchR2) line 27, overlong: DECIDE 342 chars: DECIDE / juice-packed times conflict / Same use, same quantity: UMN 40 min vs Guide 3 85-100 min (an
- H074 (batchR2) line 27, overlong: STEP 309 chars: STEP / PRIMARY cellar / Writer adaptation: run two zones: a cold, damp zone near 32-40 °F for roots,
- H080 (batchR2) line 13, overlong: TOOL 303 chars: TOOL / drug_dose / paracetamol (id: paracetamol_oral_child, paracetamol_oral_adult) / pain and fever
- H080 (batchR2) line 14, overlong: TOOL 352 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H082 (batchR2) line 32, overlong: TOOL 372 chars: TOOL / drug_dose / diazepam (id: diazepam_rectal_status_child, diazepam_rectal_status_adult, diazepa
- H082 (batchR2) line 39, overlong: DECIDE 319 chars: DECIDE / taper-or-run-out / Rule (writer adaptation): for a medicine with a sudden-stop danger [1], 
- H083 (batchR2) line 35, overlong: TOOL 347 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H083 (batchR2) line 41, overlong: NEED 312 chars: NEED / kit / Electronic digital thermometer plus a spare and batteries (or a glass/chemical dot ther
- H084 (batchR2) line 11, overlong: FACT 304 chars: FACT / sources-differ / Not the same use: WHO [1] classifies pneumonia in a child with cough or diff
- H085 (batchR2) line 25, overlong: TOOL 332 chars: TOOL / drug_dose / Ringer lactate (id: ringer_lactate_severe_dehydration_infant, ringer_lactate_seve
- H085 (batchR2) line 34, overlong: TOOL 349 chars: TOOL / drug_dose / glucose (id: glucose_low_sugar_newborn, glucose_low_sugar_child, glucose_low_suga
- H086 (batchR2) line 18, overlong: DECIDE 302 chars: DECIDE / expired stock / Writer adaptation: use in-date stock first; if only expired stock remains f
- H086 (batchR2) line 25, overlong: TOOL 307 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H086 (batchR2) line 26, overlong: TOOL 329 chars: TOOL / drug_dose / amoxicillin (id: amoxicillin_mild, amoxicillin_mild_adult) / mild infections (ear
- H086 (batchR2) line 27, overlong: TOOL 340 chars: TOOL / drug_dose / oral rehydration salts (id: ors_plan_a_no_dehydration, ors_plan_b_some_dehydratio
- H086 (batchR2) line 29, overlong: TOOL 309 chars: TOOL / drug_dose / epinephrine (id: epinephrine_im_anaphylaxis_child, epinephrine_im_anaphylaxis_30k
- H086 (batchR2) line 31, overlong: DECIDE 314 chars: DECIDE / what first / Writer adaptation rule: first stock what treats the commonest killers the fami
- H086 (batchR2) line 53, overlong: TOOL 326 chars: TOOL / drug_dose / vitamin K (id: vitamin_k_newborn_term, vitamin_k_newborn_preterm) / prevention of
- H086 (batchR2) line 54, overlong: TOOL 332 chars: TOOL / drug_dose / Ringer lactate (id: ringer_lactate_severe_dehydration_infant, ringer_lactate_seve
- H087 (batchR2) line 10, overlong: FACT 350 chars: FACT / AWaRe / Access: narrow spectrum, fewer side effects, lower resistance potential, lower cost [
- H087 (batchR2) line 23, overlong: TOOL 378 chars: TOOL / drug_dose / amoxicillin-clavulanate (id: amoxicillin_clavulanate_bites, amoxicillin_clavulana
- H087 (batchR2) line 24, overlong: TOOL 381 chars: TOOL / drug_dose / amoxicillin-clavulanate (id: amoxicillin_clavulanate_ear_sinus, amoxicillin_clavu
- H087 (batchR2) line 26, overlong: TOOL 312 chars: TOOL / drug_dose / doxycycline (id: doxycycline_tickborne, doxycycline_tickborne_adult) / tick-borne
- H087 (batchR2) line 27, overlong: TOOL 316 chars: TOOL / drug_dose / doxycycline (id: doxycycline_general, doxycycline_general_adult) / general dosing
- H087 (batchR2) line 35, overlong: TOOL 309 chars: TOOL / drug_dose / epinephrine (id: epinephrine_im_anaphylaxis_child, epinephrine_im_anaphylaxis_30k
- H087 (batchR2) line 60, overlong: TOOL 336 chars: TOOL / drug_dose / penicillin V (id: penicillin_v_strep_under1, penicillin_v_strep_1to5, penicillin_
- H087 (batchR2) line 61, overlong: TOOL 361 chars: TOOL / drug_dose / nitrofurantoin (id: nitrofurantoin_cystitis_child, nitrofurantoin_cystitis_12to15
- H087 (batchR2) line 64, overlong: TOOL 370 chars: TOOL / drug_dose / ceftriaxone (id: ceftriaxone_severe_newborn, ceftriaxone_severe_child, ceftriaxon
- H089 (batchR2) line 16, overlong: WARN 311 chars: WARN / recipes differ / Both use about half a small spoon/teaspoon of salt and 8 small spoons/teaspo
- H089 (batchR2) line 27, overlong: TOOL 443 chars: TOOL / drug_dose / oral rehydration salts (id: ors_plan_a_no_dehydration, ors_plan_b_some_dehydratio
- H089 (batchR2) line 35, overlong: TOOL 430 chars: TOOL / drug_dose / Ringer lactate (id: ringer_lactate_severe_dehydration_infant, ringer_lactate_seve
- H091 (batchR2) line 18, overlong: STEP 365 chars: STEP / massage how / Hesperian: put a hand on top of the womb and squeeze while moving the hand in a
- H091 (batchR2) line 40, overlong: TOOL 368 chars: TOOL / drug_dose / iron (id: iron_anaemia, iron_anaemia_6to11, iron_anaemia_adult) / iron-deficiency
- H093 (batchR2) line 26, overlong: WARN 381 chars: WARN / sources differ: oxygen / WHO [2] says ventilation of term babies and babies over 32 weeks is 
- H094 (batchR2) line 27, overlong: TOOL 326 chars: TOOL / drug_dose / vitamin K (id: vitamin_k_newborn_term, vitamin_k_newborn_preterm) / prevention of
- H095 (batchR2) line 12, overlong: FACT 327 chars: FACT / severe pneumonia / Any general danger sign, chest in-drawing or "Stridor in calm child" = SEV
- H095 (batchR2) line 18, overlong: TOOL 416 chars: TOOL / drug_dose / ceftriaxone (id: ceftriaxone_severe_child, ceftriaxone_severe_newborn) / severe b
- H095 (batchR2) line 27, overlong: TOOL 332 chars: TOOL / drug_dose / Ringer lactate (id: ringer_lactate_severe_dehydration_infant, ringer_lactate_seve
- H095 (batchR2) line 31, overlong: TOOL 398 chars: TOOL / drug_dose / oral rehydration salts (id: ors_plan_a_no_dehydration, ors_plan_b_some_dehydratio
- H095 (batchR2) line 41, overlong: TOOL 306 chars: TOOL / drug_dose / paracetamol (id: paracetamol_oral_child, paracetamol_oral_adult) / pain and fever
- H098 (batchR2) line 16, overlong: FACT 305 chars: FACT / hand-farm yields / Older homestead estimates (Tier 3, lead only): wheat at least 15-20 bu/acr
- H098 (batchR2) line 36, overlong: STEP 320 chars: STEP / grain harvest / Wheat: cut when straw is just turning yellow and a kernel dents under a thumb
- H099 (batchR3) line 25, overlong: STEP 317 chars: STEP / cuke-beetle / Striped cucumber beetle: wilt-resistant varieties, straw or plastic mulch, tran
- H099 (batchR3) line 27, overlong: STEP 316 chars: STEP / vine-borer / Squash vine borer: plant summer squash in July (Minnesota) to miss it, yellow so
- H099 (batchR3) line 28, overlong: STEP 314 chars: STEP / cabbage-maggot / Cabbage maggot: transplant large plants, late May/early June planting, cover
- H106 (batchR3) line 8, cite_no_src: [7] cited on line(s) 8; no SRC [7]
- H109 (batchR3) line 53, overlong: WHY 335 chars: WHY / milk-differ / Merck: "milk should not be withheld" [2]. PSU lists three ways: stop milk and fe
- H118 (batchR3) line 25, overlong: STEP 304 chars: STEP / what / What to back up (writer adaptation): cards and dose table, tools and MCP server, Kiwix
- H119 (batchR3) line 8, overlong: STEP 301 chars: STEP / tier1 / Print first (writer adaptation): emergencies where there is no time to boot a compute
- H130 (batchR3) line 17, overlong: FACT 314 chars: FACT / collar harms / [3]: immobilisation practices can "increase intracranial pressure, compromise 
- H130 (batchR3) line 59, overlong: TOOL 396 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H132 (batchR3) line 51, overlong: TOOL 380 chars: TOOL / drug_dose / hydrocortisone (id: hydrocortisone_severe_allergic_child, hydrocortisone_severe_a
- H132 (batchR3) line 52, overlong: TOOL 415 chars: TOOL / drug_dose / chlorphenamine (id: chlorphenamine_allergy_child, chlorphenamine_allergy_adult) /
- H132 (batchR3) line 53, overlong: TOOL 379 chars: TOOL / drug_dose / loratadine (id: loratadine_allergy_child, loratadine_allergy_30kg) / mild allergi
- H133 (batchR3) line 50, overlong: TOOL 351 chars: TOOL / drug_dose / epinephrine (id: epinephrine_im_anaphylaxis_child, epinephrine_im_anaphylaxis_30k
- H133 (batchR3) line 51, overlong: TOOL 376 chars: TOOL / drug_dose / chlorphenamine (id: chlorphenamine_allergy_child, chlorphenamine_allergy_adult) /
- H133 (batchR3) line 52, overlong: TOOL 340 chars: TOOL / drug_dose / loratadine (id: loratadine_allergy_child, loratadine_allergy_30kg) / mild allergi
- H133 (batchR3) line 53, overlong: TOOL 333 chars: TOOL / drug_dose / glucose (id: glucose_low_sugar_newborn, glucose_low_sugar_child, glucose_low_suga
- H135 (batchR3) line 27, overlong: TOOL 440 chars: TOOL / drug_dose / amoxicillin-clavulanate (id: amoxicillin_clavulanate_bites, amoxicillin_clavulana
- H135 (batchR3) line 51, overlong: FACT 317 chars: FACT / low-risk animals / ACIP 2008: "Rodents are not reservoirs of rabies virus"; small rodents and
- H138 (batchR3) line 33, overlong: TOOL 388 chars: TOOL / drug_dose / tetanus immune globulin (id: tetanus_immune_globulin_wound) / tetanus prevention 
- H139 (batchR3) line 8, overlong: FACT 303 chars: FACT / temperature alone / IASC: "do not depend on temperature measurement alone"; WHO: "Temperature
- H141 (batchR3) line 13, overlong: TOOL 321 chars: TOOL / drug_dose / doxycycline (id: doxycycline_brucellosis, doxycycline_brucellosis_adult) / brucel
- H141 (batchR3) line 14, overlong: TOOL 316 chars: TOOL / drug_dose / rifampicin (id: rifampicin_brucellosis, rifampicin_brucellosis_adult) / brucellos
- H141 (batchR3) line 21, overlong: TOOL 355 chars: TOOL / drug_dose / doxycycline (id: doxycycline_q_fever, doxycycline_q_fever_adult) / Q fever (acute
- H141 (batchR3) line 56, overlong: TOOL 369 chars: TOOL / drug_dose / doxycycline (id: doxycycline_general, doxycycline_general_adult) / general dosing
- H142 (batchR3) line 27, overlong: TOOL 338 chars: TOOL / drug_dose / vitamin A (id: vitamin_a_measles_under6m, vitamin_a_measles_6to11m, vitamin_a_mea
- H145 (batchR3) line 19, overlong: WARN 307 chars: WARN / sources disagree / Body-fluid strength: [1] 5 Tbsp (1/3 cup)/gal for 5-9% bleach (general use
- H145 (batchR3) line 36, overlong: EXAMPLE 321 chars: EXAMPLE / stomach bug / Child vomits on the floor. Adult in gloves, apron, mask covers it in kitty l
- H146 (batchR3) line 26, overlong: WARN 301 chars: WARN / sources disagree jerky / Drying heat: NCHFP and PSU dry at 140ºF after or before a 160ºF heat
- H147 (batchR3) line 51, overlong: WARN 337 chars: WARN / MSU vs others / [8] uses pure sodium nitrate and nitrite, unlike the premixed Prague cures in
- H153 (batchR4) line 28, overlong: NEED 315 chars: NEED / grab-and-go / BC list: water, high-calorie food, hand-crank or battery flashlight and radio, 
- H156 (batchR4) line 28, overlong: TOOL 316 chars: TOOL / drug_dose / vitamin A (id: vitamin_a_measles_under6m, vitamin_a_measles_6to11m, vitamin_a_mea
- H156 (batchR4) line 54, overlong: TOOL 341 chars: TOOL / drug_dose / vitamin D (id: vitamin_d_rickets_under3m, vitamin_d_rickets_3to11m, vitamin_d_ric
- H156 (batchR4) line 59, overlong: TOOL 331 chars: TOOL / drug_dose / iodized oil (id: iodized_oil_under1, iodized_oil_1to5, iodized_oil_6to15, iodized
- H158 (batchR4) line 46, overlong: TOOL 358 chars: TOOL / drug_dose / iodized oil (id: iodized_oil_under1, iodized_oil_1to5, iodized_oil_6to15, iodized
- H160 (batchR4) line 34, overlong: TOOL 323 chars: TOOL / drug_dose / cefalexin (id: cefalexin_skin, cefalexin_skin_adult) / skin infection (impetigo, 
- H162 (batchR4) line 55, overlong: TOOL 340 chars: TOOL / drug_dose / clotrimazole (id: clotrimazole_skin) / fungal skin infection (ringworm, athlete's
- H163 (batchR4) line 10, overlong: FACT 302 chars: FACT / abx-not-needed / MSF treats a single boil with local care only (no antibiotic), and gives ant
- H163 (batchR4) line 25, overlong: STOP 302 chars: STOP / sepsis-signs-child / STOP - NHS 999 signs, child under 5: fast or difficult breathing (grunti
- H163 (batchR4) line 29, overlong: TOOL 340 chars: TOOL / drug_dose / oral rehydration salts (id: ors_plan_a_no_dehydration, ors_plan_b_some_dehydratio
- H164 (batchR4) line 30, overlong: DECIDE 322 chars: DECIDE / abx-essential-b / any sepsis or septic-shock sign, spreading cellulitis with fever, suspect
- H164 (batchR4) line 32, overlong: TOOL 402 chars: TOOL / drug_dose / ceftriaxone (id: ceftriaxone_severe_newborn, ceftriaxone_severe_child, ceftriaxon
- H165 (batchR4) line 17, overlong: TOOL 399 chars: TOOL / drug_dose / diazepam (id: diazepam_rectal_status_child, diazepam_rectal_status_adult, diazepa
- H165 (batchR4) line 18, overlong: TOOL 355 chars: TOOL / drug_dose / diazepam (id: diazepam_rectal_cluster_2_5, diazepam_rectal_cluster_6_11, diazepam
- H165 (batchR4) line 28, overlong: TOOL 301 chars: TOOL / drug_dose / paracetamol (id: paracetamol_oral_child, paracetamol_oral_adult) / pain and fever
- H165 (batchR4) line 29, overlong: FACT 315 chars: FACT / causes / Causes to look for (MSF): fever in young children (usually a viral chest or gut infe
- H165 (batchR4) line 37, overlong: TOOL 331 chars: TOOL / drug_dose / carbamazepine (id: carbamazepine_epilepsy_child, carbamazepine_epilepsy_12plus) /
- H166 (batchR4) line 38, overlong: TOOL 307 chars: TOOL / drug_dose / aspirin (id: aspirin_oral_heart_attack) / suspected heart attack, adults, single 
- H168 (batchR4) line 22, overlong: TOOL 340 chars: TOOL / drug_dose / oral rehydration salts (id: ors_plan_a_no_dehydration, ors_plan_b_some_dehydratio
- H168 (batchR4) line 32, overlong: EXAMPLE 306 chars: EXAMPLE / flu-week-a / Influenza-like illness: 4 of 6 family members ill. Mother (well) is the carer
- H168 (batchR4) line 39, overlong: STOP 304 chars: STOP / cdc-danger-adult / STOP - CDC flu emergency signs, adults: difficulty breathing or shortness 
- H169 (batchR4) line 25, overlong: STEP 301 chars: STEP / form contents / The form asks for: name, age, sex, location, main problem, when and how it be
- H170 (batchR4) line 18, overlong: TOOL 331 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H170 (batchR4) line 19, overlong: TOOL 304 chars: TOOL / drug_dose / lidocaine (id: lidocaine_local_infiltration) / local anaesthesia by infiltration 
- H170 (batchR4) line 21, overlong: TOOL 338 chars: TOOL / drug_dose / carbamazepine (id: carbamazepine_nerve_pain) / nerve pain (neuropathic pain), adu
- H173 (batchR4) line 21, overlong: TOOL 310 chars: TOOL / drug_dose / paracetamol (id: paracetamol_oral_child, paracetamol_oral_adult) / pain and fever
- H173 (batchR4) line 26, overlong: TOOL 340 chars: TOOL / drug_dose / oral rehydration salts (id: ors_plan_a_no_dehydration, ors_plan_b_some_dehydratio
- H173 (batchR4) line 29, overlong: TOOL 310 chars: TOOL / drug_dose / diazepam (id: diazepam_rectal_cluster_2_5, diazepam_rectal_cluster_6_11) / seizur
- H175 (batchR4) line 14, overlong: TOOL 336 chars: TOOL / drug_dose / iron (id: iron_folic_acid_pregnancy) / iron and folic acid supplement in pregnanc
- H175 (batchR4) line 15, overlong: TOOL 339 chars: TOOL / drug_dose / aspirin (id: aspirin_preeclampsia_prevention) / prevention of pre-eclampsia, high
- H176 (batchR5) line 40, overlong: FACT 317 chars: FACT / antibiotics named (cont.) / cephalexin, amoxicillin/clavulanate, ciprofloxacin, clindamycin, 
- H177 (batchR5) line 25, overlong: STEP 320 chars: STEP / per-birth list / Writer adaptation from [1],[3],[4]: per birth = soap, plastic sheet 90x180 c
- H179 (batchR5) line 30, overlong: FACT 304 chars: FACT / compost disagree / Penn State tells home composters not to compost plant material with visibl
- H182 (batchR5) line 16, overlong: FACT 301 chars: FACT / definitions differ / Thresholds and risk levels differ by source: NWS 36°F frost / 32°F freez
- H188 (batchR5) line 34, overlong: NEED 308 chars: NEED / gear / Seed (H189), rake, fine seedbed, board or burlap to keep carrot rows moist (writer ada
- H189 (batchR5) line 11, overlong: STEP 320 chars: STEP / primary / PRIMARY (writer adaptation): buy open-pollinated seed for every crop you plan to gr
- H192 (batchR5) line 13, overlong: STOP 331 chars: STOP / fill-usu / USU: "Never fill the cooker more than one-third full to allow for expansion of the
- H192 (batchR5) line 21, overlong: STOP 335 chars: STOP / kidney-hc / Health Canada (dry red kidney beans): soak at least 5 hours in 2-3 times their vo
- H192 (batchR5) line 27, overlong: GAP 305 chars: GAP / kidney-pressure / Whether pressure cooking alone destroys PHA: no opened page says (NDSU FN193
- H192 (batchR5) line 33, overlong: EXAMPLE 310 chars: EXAMPLE / week / Family of 4, 1 lb dry pinto: no soak, add 1 Tbsp oil and salt, fill no more than on
- H198 (batchR5) line 23, overlong: DECIDE 310 chars: DECIDE / order / Writer adaptation: buy in this order - (1) laying hens and/or meat chicks in spring
- H199 (batchR5) line 9, overlong: FACT 309 chars: FACT / vetdose-goat / Veterinary, not in dose table (UNL [2], undated, goats, oral, per 100 lb, sing
- H199 (batchR5) line 10, overlong: FACT 328 chars: FACT / vetdose-goat-2 / Veterinary, not in dose table. UNL [2] extra-label (needs a vet-client-patie
- H200 (batchR5) line 31, overlong: EXAMPLE 327 chars: EXAMPLE / wire-cut / Goat with a dirty 6 cm wire cut on the leg, found the next morning: pressure to
- H201 (batchR5) line 21, overlong: FACT 307 chars: FACT / drench-diff / Difference: K-State says never drench a bloated animal [3]; Merck lists poloxal
- H201 (batchR5) line 23, overlong: FACT 343 chars: FACT / vetdose-bloat-prev / Veterinary, not in dose table (Merck [1], cattle): prevention oils 60-12
- H203 (batchR5) line 9, overlong: FACT 321 chars: FACT / finpack-livestock / University of Minnesota FINPACK labour estimates (hours per head, 2022-20
- H203 (batchR5) line 15, overlong: STEP 324 chars: STEP / budget / Steps (writer adaptation): 1) list jobs by month; 2) hours per unit (from [1] as a f
- H204 (batchR5) line 10, overlong: FACT 301 chars: FACT / why-two-years / Why two years (writer adaptation, no opened source sets the length): one bad 
- H204 (batchR5) line 14, overlong: FACT 316 chars: FACT / shelf / Dry staples sealed airtight with low oxygen keep for decades (wheat and white rice 30
- H204 (batchR5) line 17, overlong: DECIDE 337 chars: DECIDE / trigger / Rule for declaring a crop failure (writer adaptation): by midsummer, if the expec
- H204 (batchR5) line 22, overlong: WARN 310 chars: WARN / frost / Warm-season vegetables (UF examples: tomatoes, peppers; beans and squash are writer e
- H204 (batchR5) line 38, overlong: EXAMPLE 324 chars: EXAMPLE / late-blight / Writer example: late blight kills potato tops in July. Dig what tubers exist
- H209 (batchR5) line 13, overlong: FACT 417 chars: FACT / ca35 / Canada s.35 (property): no offence if you reasonably believe you are in peaceable poss
- H209 (batchR5) line 16, overlong: FACT 302 chars: FACT / ca494-2 / s.494(2): the owner or lawful possessor of property, or someone they authorise, may
- H209 (batchR5) line 19, overlong: FACT 313 chars: FACT / hi-self / US example, Hawaii HRS 703-304(1): force is justifiable "when the actor believes" i
- H209 (batchR5) line 25, overlong: FACT 330 chars: FACT / hi-property-deadly / HRS 703-306: deadly force for property only against someone taking the d
- H215 (batchR6) line 8, cite_no_src: [6] cited on line(s) 8,9; no SRC [6]
- H223 (batchR6) line 40, overlong: FACT 325 chars: FACT / sources differ / CDC [2] (power-outage CO list): never use a lantern inside a home. Health Ca
- H228 (batchR6) line 21, overlong: STEP 313 chars: STEP / 2 meeting places / Name 3 places: (a) in the house/yard; (b) a neighbourhood spot; (c) a plac
- H233 (batchR6) line 35, overlong: GAP 313 chars: GAP / sphere-1-6 / [unsupported: unapproved site] First vetter removed figures taken from an unappro
- H235 (batchR6) line 13, overlong: FACT 315 chars: FACT / angles / Top-plate angle is chain-specific: Husqvarna lists 30 deg (C85/S85), 25 deg (H57), 3
- H241 (batchR6) line 12, overlong: WARN 326 chars: WARN / sources differ on depth / Alaska private-property burial: "a minimum of 3.5 to 4 feet below t
- H241 (batchR6) line 18, overlong: WARN 336 chars: WARN / sources differ on water distance / Alaska: "a minimum of 200 feet from any stream, lake, or p
- H245 (batchR6) line 21, overlong: STOP 347 chars: STOP / wild carrot vs poison hemlock: height / Sources differ: wild carrot "rarely reaches more than
- H245 (batchR6) line 44, overlong: TOOL 457 chars: TOOL / drug_dose / activated charcoal (id: activated_charcoal_oral) / poisoning by swallowed substan
- H247 (batchR6) line 25, overlong: TOOL 321 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H247 (batchR6) line 29, overlong: WARN 376 chars: WARN / before extraction / Take special care with heavy bleeders, heart disease (ask about blood thi
- H253 (batchR7) line 77, overlong: FACT 330 chars: FACT / EMS TOR rule / AHA 2025 BLS termination rule (for EMS; not specific to drowning or cold; no m
- H254 (batchR7) line 21, overlong: FACT 340 chars: FACT / choking signs / Mayo: hands clutched to the throat; look of panic, shock or confusion; inabil
- H254 (batchR7) line 37, overlong: NEED 301 chars: NEED / gear / Vented chest seals (2 per wound kit: chosen number, no printed figure found; a DOE is 
- H254 (batchR7) line 49, overlong: FACT 323 chars: FACT / 3-sided dressing / Sources differ on the dressing (same use, open chest wound; all shown, not
- H255 (batchR7) line 18, overlong: DONT 339 chars: DONT / string / Improvised tourniquets: sources differ (all shown). Hesperian: "Never use a string o
- H255 (batchR7) line 35, overlong: FACT 347 chars: FACT / degloving skin / Skin from a preserved part "can sometimes be used as a biological dressing o
- H255 (batchR7) line 42, overlong: TOOL 328 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H255 (batchR7) line 59, overlong: TOOL 322 chars: TOOL / drug_dose / tranexamic acid (id: tranexamic_acid_trauma_child, tranexamic_acid_trauma_adult) 
- H256 (batchR7) line 25, overlong: TOOL 328 chars: TOOL / drug_dose / ibuprofen (id: ibuprofen_oral_child, ibuprofen_oral_child_30kg, ibuprofen_oral_ad
- H256 (batchR7) line 44, overlong: TOOL 332 chars: TOOL / drug_dose / tetanus immune globulin (id: tetanus_immune_globulin_wound) / tetanus prevention 
- H257 (batchR7) line 15, overlong: FACT 319 chars: FACT / pressure sources / Hesperian, wrapped tools: 121°C, 20 minutes [2],[3]. CDC Table 7, gravity 
- H258 (batchR7) line 10, overlong: FACT 374 chars: FACT / weight rings / Cornell: pressure is typically set at "5, 10, or 15 pounds"; it is raised to 1
- H258 (batchR7) line 27, overlong: STEP 314 chars: STEP / overpressure plug / PSU: the overpressure plug usually comes with a new gasket; press the new
- H258 (batchR7) line 34, overlong: WARN 417 chars: WARN / mismatched lid / Cornell: "the cover and body were mismatched"; the Presto representative sai
- H259 (batchR7) line 39, overlong: STOP 334 chars: STOP / inpatient / Hospital care for: pitting oedema extending above the lower limbs, no appetite on
- H259 (batchR7) line 54, overlong: TOOL 378 chars: TOOL / drug_dose / ceftriaxone (id: ceftriaxone_severe_child) / severe bacterial infection (sepsis, 
- H259 (batchR7) line 55, overlong: TOOL 329 chars: TOOL / drug_dose / albendazole (id: albendazole_worms) / intestinal worms (roundworm, hookworm, pinw
- H259 (batchR7) line 56, overlong: TOOL 336 chars: TOOL / drug_dose / paracetamol (id: paracetamol_oral_child) / pain and fever, children 1 month to 11
- H260 (batchR7) line 29, overlong: WARN 346 chars: WARN / class note / Sources differ on class: MSD prints "third-generation" [3]; MedlinePlus: cefoxit
- H265 (batchR7) line 16, overlong: STEP 305 chars: STEP / equid adjuncts / Where carcass must be pentobarbital-free: after anaesthesia with xylazine an
- H265 (batchR7) line 74, overlong: STOP 349 chars: STOP / muzzle distances / Distances differ by source and use; all kept, not ranked: AVMA handguns "w
- H265 (batchR7) line 84, overlong: FACT 311 chars: FACT / death timing / Times differ by source and species, all kept: AABP no heartbeat or breathing 3
- H270 (batchR7) line 30, overlong: STEP 305 chars: STEP / log / Writer adaptation: log date, time, pressure, trend since last reading, cloud types (cir
- H271 (batchR7) line 52, overlong: FACT 344 chars: FACT / US permits / Vetter adaptation: in the US, homeowner electrical permit rules are set by each 
- H272 (batchR7) line 28, overlong: TOOL 445 chars: TOOL / drug_dose / oral rehydration salts (id: ors_plan_a_no_dehydration, ors_plan_b_some_dehydratio
- H274 (batchR8) line 12, overlong: STOP 317 chars: STOP / downed line distance / High-voltage current such as power lines: do not approach within 20 fe
- H274 (batchR8) line 18, overlong: DONT 334 chars: DONT / burn dressings / Sources differ (both shown). MedlinePlus: do not apply ice, butter, ointment
- H274 (batchR8) line 20, overlong: WARN 303 chars: WARN / hidden injury / Symptoms can include altered alertness, broken bones, heart-attack-like pain,
- H274 (batchR8) line 23, overlong: DECIDE 347 chars: DECIDE / no EMS / Writer adaptation from [1],[2]: with no EMS, treat any of the warning signs [2] as
- H274 (batchR8) line 30, overlong: EXAMPLE 346 chars: EXAMPLE / generator lead / Writer adaptation: a teenager grabs a frayed extension cord running from 
- H280 (batchR8) line 11, overlong: GAP 420 chars: GAP / botulism / Signs, onset, home-canned low-acid foods, fermented foods, no home treatment: no op
- H282 (batchR8) line 7, overlong: FACT 307 chars: FACT / primary/backup / PRIMARY: keep skin and mouth away from water or soil that may hold animal ur
- H282 (batchR8) line 11, overlong: FACT 332 chars: FACT / timing / CDC About page: "It generally takes 2-30 days to get sick after having contact with 
- H282 (batchR8) line 33, overlong: DECIDE 317 chars: DECIDE / who gets watched / Writer adaptation from [1],[2]: anyone who waded, worked in flood mud, c
- H282 (batchR8) line 35, overlong: EXAMPLE 331 chars: EXAMPLE / creek flood / Writer adaptation: creek floods the lower barn. Adults wear boots and waterp
- H283 (batchR8) line 12, overlong: STOP 316 chars: STOP / food handlers / Writer adaptation from [1]: a person who has had typhoid, or is sick with fev
- H285 (batchR8) line 17, overlong: DONT 344 chars: DONT / drinking water / Conflict between CDC documents (both shown): flipbook: "DO NOT add larvicide
- H286 (batchR8) line 7, overlong: GAP 470 chars: GAP / Alaska / Personal use dip net and fish wheel rules: leads returned by search (adfg.alaska.gov,
- H294 (batchR8) line 12, overlong: GAP 359 chars: GAP / carcasses / Burial depth, distance from wells and water, composting, burning: candidates UNL "
- H297 (batchR8) line 32, overlong: EXAMPLE 333 chars: EXAMPLE / homestead / Writer adaptation: fallout warning; family moves to the basement within the "1
- H298 (batchR8) line 7, overlong: FACT 312 chars: FACT / primary/backup / PRIMARY: if told to leave, or the release is close and you can move away, go
- H298 (batchR8) line 21, overlong: GAP 318 chars: GAP / distances / Evacuation distances by chemical (e.g. ERG tables), pipeline gas behaviour, igniti
- H300 (batchR8) line 7, overlong: GAP 326 chars: GAP / everything / No source opened (fetch limit). Main candidate: FEMA CERT Basic Training (Unit 5 
- H302 (batchR8) line 7, cite_no_src: [7] cited on line(s) 7; no SRC [7]
- H316 (batchR8) line 7, overlong: GAP 494 chars: GAP / candidates / Main source found, chapters not opened: FAO Frost Protection: fundamentals, pract
- H317 (batchR8) line 8, overlong: GAP 369 chars: GAP / candidates / One search made; no extension fertilizer source opened. Found: UMaine Extension R
- H320 (batchR8) line 6, overlong: GAP 606 chars: GAP / candidates / Crop Rotation on Organic Farms: A Planning Manual (Mohler, Johnson; SARE/NRAES; 2
- H321 (batchR8) line 7, overlong: GAP 325 chars: GAP / candidates / No search made yet. Next: extension pages on cold frames, low tunnels, high tunne

## Cleanup pass 2026-12-17 (R1-R7; notes added by hand, lost on the next lint run)

- R7 medicine-link pass: tool_dose_no_id 8 -> 0 (15 TOOL records relinked in R7, 2 turned into GAPs). Needs appended to tools/data/MEDICINE_NEEDS.md.
- Hand splits: 279 overlong records split (WARN/STOP/DONT/STEP/FACT/DECIDE/EXAMPLE/GAP/NEED), labels `<label>-2` etc. 121 in-scope records left long on purpose, with the reason for each: tools/data/cleanup_unsplit.psv (57 no clean boundary, 30 conflict framing, 25 vetter/[unverified] marks, 7 other).
- cite_no_src H106 [7] and H215 [6]: no SRC found in git history, writer logs or backups; citing records marked `[unsupported: cited source missing]` (the warning stays until a vetter finds a source or removes the citation).
- Every change: tools/data/cleanup_log.psv.
