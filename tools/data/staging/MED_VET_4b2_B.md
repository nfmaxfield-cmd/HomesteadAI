# MED_VET_4b2_B — vetter B (second, independent), round4b2 (34 entries)
2026-12-17. Backup: `round4b2.before_vetB.json`. 1 WebSearch used (MSF clotrimazole cream). Every source URL re-opened before reading vetter A's report (17 URLs; mhGAP PDF read in 2 parts; NHS clotrimazole opened 3 times for exact wording; nhs.uk/medicines/clotrimazole-old opened from the search). All domains in approved_sites.txt (afro.who.int under who.int). The fetch tool returns summaries of stored copies (Sep–Dec 2026); quotes added by B are marked "vetter B re-opened". Owner rule of 13:06 applied: nothing sourced was dropped; conflicts kept side by side.
`drug_doses.json`, `round4b.json`, `round4b1.json` not touched.

**Status: 2 Verified (clotrimazole_vaginal, carbamazepine_bipolar), 32 Provisional, 0 Unverified.** No status changed. Two MSF books (CG + Essential Drugs) counted as ONE source (rifampicin, doxycycline brucellosis) -> Provisional.
Calculator (merged temp copy 53+34, 7 people each): `MED_VET_4b2_B_calc_run.txt`. validate() 0 errors. pytest 25 passed (repo and merged copy).

## Errors fixed (worst first)
1. **Doxycycline gave a dose to pregnant women** (brucellosis ×2, Q fever ×2). Now `avoid_in_pregnancy: true`, cited: MSF doxycycline "avoid during the 2nd and 3rd trimester"; MSF brucellosis gives rifampicin alone in pregnancy; CDC gives co-trimoxazole in pregnancy. Calculator now refuses at pregnant=True (checked).
2. **Carbamazepine bipolar and nerve pain dosed in pregnancy.** `avoid_in_pregnancy: true`: mhGAP p.38 "avoid carbamazepine, valproate and lithium in pregnancy and breastfeeding"; MSF nerve pain "not recommended". Epilepsy entries NOT flagged (MSF "avoid if possible… lowest effective dose if only option"; mhGAP "use with caution").
3. **Amitriptyline heart disease**: contraindications field now holds BOTH sets, each sourced; mhGAP ("do NOT prescribe in cardiovascular disease"; avoid in seizures, hyperthyroidism, urinary retention, narrow-angle glaucoma, bipolar) labelled stricter. mhGAP serious effects and overdose signs (seizures, arrhythmia, low BP, coma, death) added.
4. Rifampicin strengths: page prints "150 mg tablet, 300 mg capsule" (was "150 and 300 mg capsules/tablets").
5. Vitamin D strengths: page prints 10,000 IU/ml 10 ml vial and 50,000 IU/ml 2 ml ampoule (=100,000 IU); entries said "100,000 IU/2 ml ampoule" only.
6. Iron toxic line completed (">20 mg/kg elemental = 60 mg/kg salt"); dolutegravir and levodopa interactions missing.
7. Clotrimazole: NHS 100 mg "2 pessaries for 3 nights", 10% internal cream, "ever had an STI" exclusion were missing.

## All changes by entry
| Entry | Change |
|---|---|
| clotrimazole_vaginal | NHS 100 mg x2 for 3 nights and 10% internal cream added to dose text; strengths completed; STI 'may not be suitable' added; side effects and breast-feeding added (all NHS/MSF). |
| clotrimazole_skin | Solution/spray regimen, strengths, breast-feeding and nappy-rash note added; fingertip amount confirmed; newborn refusal kept (no source band). |
| doxycycline_brucellosis | avoid_in_pregnancy: true (MSF doxycycline: avoid 2nd/3rd trimester; MSF CG: rifampicin alone in pregnancy); breast-feeding 10-day limit, cycline allergy, how-to-take added (MSF). / MSF alternative partner drugs (gentamicin/streptomycin) and MSD relapse/follow-up added as text (all-information rule). |
| doxycycline_brucellosis_adult | avoid_in_pregnancy: true (MSF doxycycline: avoid 2nd/3rd trimester; MSF CG: rifampicin alone in pregnancy); breast-feeding 10-day limit, cycline allergy, how-to-take added (MSF). / MSF alternative partner drugs (gentamicin/streptomycin) and MSD relapse/follow-up added as text (all-information rule). |
| rifampicin_brucellosis | Strengths fixed to MSF '150 mg tablet, 300 mg capsule' (was '150 and 300 mg capsules/tablets'); side effects and fluconazole/ARV interactions added (MSF). |
| rifampicin_brucellosis_adult | Strengths fixed to MSF '150 mg tablet, 300 mg capsule' (was '150 and 300 mg capsules/tablets'); side effects and fluconazole/ARV interactions added (MSF). |
| doxycycline_q_fever | avoid_in_pregnancy: true (MSF doxycycline: avoid 2nd/3rd trimester; CDC: TMP/SMX in pregnancy); breast-feeding 10-day limit, cycline allergy, how-to-take added (MSF). / CDC high-risk criteria for 14 days in under-8s and the CDC TMP/SMX figures added (all-information rule; 4-20 mg/kg read in vetter A's fetch, max 320 mg confirmed by vetter B). |
| doxycycline_q_fever_adult | avoid_in_pregnancy: true (MSF doxycycline: avoid 2nd/3rd trimester; CDC: TMP/SMX in pregnancy); breast-feeding 10-day limit, cycline allergy, how-to-take added (MSF). |
| vitamin_c_scurvy_child | Glucose-test interference at 2 g/day and breast-feeding line added (MSF). Doses/bands match (1 month to 3 years confirmed). |
| vitamin_c_scurvy_adult | Glucose-test interference at 2 g/day and breast-feeding line added (MSF). Doses/bands match (1 month to 3 years confirmed). |
| vitamin_c_scurvy_prevention | Glucose-test interference at 2 g/day and breast-feeding line added (MSF). Doses/bands match (1 month to 3 years confirmed). |
| vitamin_d_rickets_under3m | Strengths corrected to MSF forms (10,000 IU/ml vial; 50,000 IU/ml 2 ml ampoule = 100,000 IU). All doses/bands match. |
| vitamin_d_rickets_3to11m | Strengths corrected to MSF forms (10,000 IU/ml vial; 50,000 IU/ml 2 ml ampoule = 100,000 IU). All doses/bands match. |
| vitamin_d_rickets_1to11y | Strengths corrected to MSF forms (10,000 IU/ml vial; 50,000 IU/ml 2 ml ampoule = 100,000 IU). All doses/bands match. |
| vitamin_d_rickets_12plus | Strengths corrected to MSF forms (10,000 IU/ml vial; 50,000 IU/ml 2 ml ampoule = 100,000 IU). All doses/bands match. |
| vitamin_d_prevention_infant | Strengths corrected to MSF forms (10,000 IU/ml vial; 50,000 IU/ml 2 ml ampoule = 100,000 IU). All doses/bands match. |
| vitamin_d_prevention_pregnancy | Strengths corrected to MSF forms (10,000 IU/ml vial; 50,000 IU/ml 2 ml ampoule = 100,000 IU). All doses/bands match. |
| thiamine_beriberi | Indication adds MSF 'alcoholic neuritis'; injection-only-while-severe line added. Doses match. |
| thiamine_alcohol | mhGAP p.110 (100 mg daily x5 days, no route) and p.113 (100-500 mg 2-3x daily IV/IM 3-5 days, transfer) match. |
| thiamine_wernicke | mhGAP p.110 (100 mg daily x5 days, no route) and p.113 (100-500 mg 2-3x daily IV/IM 3-5 days, transfer) match. |
| nicotinamide_pellagra | Matches MSF. avoid_in_pregnancy NOT set: MSF says 'avoid, except if clearly needed' (conditional) - owner question. |
| iodized_oil_under1 | Doses/bands/over-45 match MSF; injectable form noted. |
| iodized_oil_1to5 | Doses/bands/over-45 match MSF; injectable form noted. |
| iodized_oil_6to15 | Doses/bands/over-45 match MSF; injectable form noted. |
| iodized_oil_women | Doses/bands/over-45 match MSF; injectable form noted. |
| iron_anaemia_6to11 | Toxic-dose line completed (60 mg/kg salt equivalent); dolutegravir and levodopa interactions, take-with-meals added (MSF). Dose matches. |
| amitriptyline_depression | Coordinator/owner rule applied: BOTH contraindication sets kept in the contraindications field, each sourced, mhGAP labelled stricter; mhGAP serious effects, overdose signs, older-adult and pregnancy lines added. |
| amitriptyline_nerve_pain | Coordinator/owner rule applied: BOTH contraindication sets kept in the contraindications field, each sourced, mhGAP labelled stricter; mhGAP serious effects, overdose signs, older-adult and pregnancy lines added. |
| carbamazepine_epilepsy_child | MSF caution list, mhGAP serious effects, sedation and extra interactions added; doses/maxima match. |
| carbamazepine_epilepsy_12plus | MSF caution list, mhGAP serious effects, sedation and extra interactions added; doses/maxima match. / MSF maintenance targets added to dose text. |
| carbamazepine_bipolar | MSF caution list, mhGAP serious effects, sedation and extra interactions added; doses/maxima match. / avoid_in_pregnancy: true (mhGAP p.38: avoid carbamazepine, valproate and lithium in pregnancy and breastfeeding (birth defects); MSF: avoid if possible in bipolar disorder). |
| carbamazepine_nerve_pain | MSF caution list, mhGAP serious effects, sedation and extra interactions added; doses/maxima match. / avoid_in_pregnancy: true (MSF: neuropathic pain - 'not recommended' in pregnancy). |

## Checked and matches (opened by B)
MSF brucellosis (all doses, bands, max, 6 weeks, 6 wk–4 mo localised); CDC brucellosis (6–8 weeks); MSD (drugs, 4–6 weeks under 8, 5–15% relapse); CDC Q fever (all doses, 32 weeks, chronic); MSF doxycycline (21-day limit under 8, 2 h apart); MSF rifampicin (15–20 mg/kg max 600; 600–900 mg); MSF vitamin C (both options; "1 month to 3 years" confirmed exactly); MSF colecalciferol (all bands, 600,000 IU/year); MSF thiamine; mhGAP thiamine p.110/p.113; MSF nicotinamide; MSF iodized oil (all bands, over 45); MSF ferrous salts (65 mg ×2, 20 to <40 kg); MSF amitriptyline (all doses, 150 mg max); mhGAP amitriptyline (300 mg max, elderly 100 mg, no children); MSF carbamazepine (all doses/maxima); mhGAP carbamazepine EPI p.65 and BPD p.43 (doses/maxima); mhGAP p.63 "If breastfeeding, carbamazepine preferred" (confirmed).

## Disagreements with vetter A and resolution
- **Clotrimazole skin 2% cream**: B's first fetch read "1% or 2% skin cream"; A had removed 2%. Re-opened: NHS ties 2% only to thrush on the vulva; 1% for skin infections. **A was right**; 2% kept as a labelled strength for vulval thrush (all-information rule).
- **Pregnancy blocking (A's Q2)**: resolved with the new field (fix 1).
- **Amitriptyline heart disease (A's Q3)**: A had mhGAP in warnings only; now in contraindications beside MSF (fix 3).
- **Clotrimazole newborns (A's Q5)**: no opened source gives a baby band (NHS current and old pages: nappy rash listed, no age). Refusal kept; note added.
- No other disagreement; every A figure re-read matched.

## Ready to merge
All 34: **yes** (after this vet), statuses as listed. Pregnancy guards: avoid_in_pregnancy on doxycycline_brucellosis, doxycycline_brucellosis_adult, doxycycline_q_fever, doxycycline_q_fever_adult, carbamazepine_bipolar, carbamazepine_nerve_pain; pregnancy_only on cotrimoxazole_q_fever_pregnancy, vitamin_d_prevention_pregnancy.

## Owner questions
**Substantive**
1. Nicotinamide in pregnancy: MSF "avoid, except if clearly needed". Not flagged (pellagra is the clear need). Flag it, or leave as text?
2. Carbamazepine bipolar in pregnancy is now refused. mhGAP p.38 says "avoid"; MSF and the mhGAP table header say "avoid if possible". A woman already on it must not stop suddenly. Keep the refusal?
3. Doxycycline flag is all-trimester; MSF only says avoid in the 2nd and 3rd trimester (CDC and MSF brucellosis just name another drug for pregnancy). Calculator cannot check trimester. Keep?
**Other**
4. Two books from one publisher (MSF CG + ED) = one source? (A's Q1, still open.)
5. Clotrimazole cream for babies/nappy rash: no source band; refusal of newborns kept, 1 month+ get the cream.

## Sites needing approval
None.

## New tests that may now be needed
- avoid_in_pregnancy entries: refuse at pregnant=True, dose at None/False (6 entries).
- Doxycycline child entries with a pregnant teenager under 45 kg.

## Possible inaccuracies relied on
- All page text is fetch-tool summary of stored copies; several MSF pages undated.
- 'Pregnancy = avoid' for doxycycline is a reading across three pages (MSF ED trimester rule + two guidelines that name another drug), not one sentence saying "do not use".
- CDC TMP/SMX "4–20 mg/kg/24 h" read in A's fetch; B's fetch confirmed only the 320 mg TMP max.
- Doxycycline vitamin A/retinoid warning still rests on a live-entry Medsafe quote (not re-opened).
- Chosen limits unchanged: 17.99, 0.2499, 0.99, 3.99, 5.99, 11.99, 15.99, iodized-oil women 16–45, newborn refusals. A design of experiment does not fit these; a source band would.
