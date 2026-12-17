# MED_VET_4b2_A — vetter A, round4b2 (34 entries)
2026-12-17. Backup: `round4b2.before_vetA.json`. 1 WebSearch used (to find the MSF rifampicin page). Every source URL in the entries was re-opened (fetch tool served stored copies, Sep–Dec 2026; it returns summaries, so quotes are marked as such). All domains approved (afro.who.int is under who.int). Calculator run on a merged temp copy (53 + 34): `MED_VET_4b2_A_calc_run.txt`. validate(): 0 errors. pytest: 24 passed, on the repo and on the merged copy. `drug_doses.json`, `round4b.json` and `round4b1.json` not touched.

**Status: 2 Verified (clotrimazole_vaginal, carbamazepine_bipolar), 32 Provisional.** No status changed.

## Errors fixed
| # | Entry | Error | Fix (source) |
|---|---|---|---|
| 1 | clotrimazole ×2 | Condoms/diaphragms "up to 5 days after" | "at least 5 days after finishing" (NHS) |
| 2 | clotrimazole_skin | "Cream 1% (or 2%)" for skin | 1% only. NHS gives 2% for thrush on the vulva, not for skin infections |
| 3 | clotrimazole ×2 | "Fever or pelvic pain", "scalp/nail" get-help lines had no source | labelled writer adaptation; NHS "thrush more than 2 times in 6 months" added |
| 4 | rifampicin ×2 | Orange-urine and contraceptive warnings were writer knowledge | sourced from the MSF rifampicin page: body fluids turn orange-red (harmless); use injection or IUD; weakens warfarin, phenytoin, diabetes medicines, steroids |
| 5 | rifampicin ×2 | No contraindications | jaundice, rifamycin allergy, past severe blood disorder on a rifamycin (MSF); liver warning; empty stomach |
| 6 | rifampicin_brucellosis_adult | Pregnancy use with no late-pregnancy warning | MSF: bleeding risk; vitamin K to mother and newborn (no dose on the page: get help) |
| 7 | doxycycline_brucellosis ×2 | Interaction with its partner drug missing | MSF doxycycline page: rifampicin lowers doxycycline's effect ("monitor combination") |
| 8 | cotrimoxazole_q_fever_pregnancy | Not flagged as pregnancy-only; "contraindicated beyond 32 weeks" | `pregnancy_only: true`; CDC: after 32 weeks consult an ID specialist |
| 9 | doxycycline_q_fever | CDC step for under-8s still feverish after 5 days was missing | added (TMP/SMX, not in table: get help) |
| 10 | vitamin_c ×3 | Strengths "50 mg and 250 mg tablets" | MSF: 250 mg chewable and 500 mg tablet. No 50 mg strength exists for the prevention dose (noted) |
| 11 | vitamin_d_prevention_pregnancy | Not flagged | `pregnancy_only: true` |
| 12 | vitamin_d rickets ×4 | Missing a monitoring line | MSF: check calcium in blood and urine during treatment if possible |
| 13 | thiamine_beriberi | "Infantile beriberi (breast-fed baby)" | "(breast-fed baby)" is not on the page; removed |
| 14 | thiamine_alcohol, thiamine_wernicke | "100 mg tablet" and "100 mg/ml ampoule" not read on any page | removed; MSF strengths 50, 25 and 10 mg |
| 15 | thiamine_wernicke | — | mhGAP: transfer to hospital |
| 16 | nicotinamide_pellagra | "flushing"; strength "50 mg or 100 mg" | MSF: "vasodilation"; 100 mg tablet |
| 17 | iron_anaemia_6to11 | "200 mg = 65 mg" was writer knowledge; "ferrous fumarate 140 mg = 45 mg" | sourced (MSF: 200 mg fumarate or sulfate ≈ 65 mg); 140 mg is per 5 ml of syrup. Added interactions (2 h apart) and contraindication (other anaemias) |
| 18 | amitriptyline ×2 | Overdose warning was writer knowledge | mhGAP: TCA overdose may be fatal; give a limited supply (e.g. 1 week) and have a carer keep the rest |
| 19 | amitriptyline ×2 | Contraindications from MSF only | mhGAP's stricter list added and shown beside MSF's (do NOT prescribe in heart disease; avoid in seizures, hyperthyroidism, urinary retention, bipolar) |
| 20 | amitriptyline ×2 | Missing interactions and newborn watch | MSF: sedatives/opioids, serotonergic drugs (SSRIs, tramadol, ondansetron), mefloquine; watch the newborn after 3rd-trimester use |
| 21 | amitriptyline_nerve_pain | "shingles pain; diabetic nerve pain" | not on the page; removed |
| 22 | carbamazepine_epilepsy_12plus | "increase by 100–200 mg (WHO mhGAP)"; "MSF 1,800 mg for 12–17" | mhGAP: +200 mg; MSF: +100–200 mg; MSF max 1,800 mg is for "child 12 years and over" |
| 23 | carbamazepine ×4 | Strengths "100 mg tablets" | MSF: 200 mg tablet and 100 mg/5 ml solution |
| 24 | carbamazepine ×4 | No blood-test warning | MSF: blood count, liver tests and sodium at baseline, then regularly; mhGAP agrees |
| 25 | carbamazepine ×4 | Incomplete interactions | rifampicin and mefloquine weaken it; fluoxetine and omeprazole added; it weakens doxycycline, diazepam, warfarin and others |
| 26 | carbamazepine 12plus, bipolar | Pregnancy and breast-feeding shown from MSF only | MSF: levetiracetam preferred in epilepsy. mhGAP: epilepsy "use with caution", bipolar "avoid"; folate 5 mg for all women who could become pregnant. Breast-feeding differs by use (both shown) |
| 27 | carbamazepine epilepsy ×2 | — | MSF: not for absence, myoclonic or atonic seizures |
| 28 | carbamazepine_nerve_pain | "trigeminal neuralgia" | not on the MSF page; removed |
| 29 | carbamazepine ×4 | — | overdose: no opened page covers it (GAP line) |
| 30 | all 34 | Quotes were writer-time summaries | replaced with re-opened text, marked "vetter A re-opened 2026-12-17" |

## Checked, matches (opened)
- **MSF Brucellosis CG:** all doses, bands, durations and regimens.
- **CDC brucellosis:** 6–8 weeks. **MSD:** drugs, 4–6 weeks under 8, 3 antibiotics for endocarditis/neuro.
- **CDC Q fever:** all doses, the 32-week limit and the chronic regimen.
- **MSF doxycycline:** under 8 for no more than 21 days; 2 h apart from minerals.
- **MSF vitamin C:** both options; "1 month to 3 years" confirmed.
- **MSF colecalciferol:** every band, the 600,000 IU/year limit, contraindications and the thiazide warning.
- **MSF thiamine, nicotinamide, iodized oil:** every dose, the over-45 rule and the allergy/hyperthyroid contraindications.
- **MSF ferrous salts:** 65 mg twice daily; 20 mg/kg toxic.
- **MSF amitriptyline:** all doses; max 150 mg.
- **mhGAP amitriptyline:** 300 mg max; older adults 100 mg; "do not use" in children.
- **MSF and mhGAP carbamazepine:** all doses and maxima.
- **mhGAP thiamine:** p.110 and p.113.
- **MSF and NHS clotrimazole:** pessary regimens; NHS "15 or younger, over 60".

Calculator: all 34 entries × 7 people gave a dose, a sibling pointer, or a refusal with "get help". The two pregnancy-only entries refuse unless pregnant=True.

## Owner questions (facts only)
1. **Rifampicin dose, second source.** The same dose now comes from two MSF books (the Clinical Guidelines and the Essential Drugs page). They are one publisher. Left Provisional. Should two books from one publisher count for Verified?
2. **Doxycycline in pregnancy.** With pregnant=True, the calculator still gives doxycycline for Q fever (adult) and brucellosis (45 kg+). The "not in pregnancy" note is text only. CDC: use co-trimoxazole in pregnancy. MSF brucellosis: rifampicin only. MSF doxycycline page: avoid in the 2nd and 3rd trimester. The table has no field that blocks a dose in pregnancy.
3. **Amitriptyline and heart disease.** MSF contraindicates only recent heart attack and arrhythmia. WHO mhGAP: "Do NOT prescribe" in cardiovascular disease. Both are shown as warnings; the contraindication field holds MSF only.
4. **Carbamazepine and breast-feeding.** mhGAP epilepsy: carbamazepine is preferred if breastfeeding. mhGAP bipolar: avoid. MSF: use with caution. Shown as different uses.
5. **Clotrimazole cream for newborns.** Newborns are refused. NHS lists nappy rash as a use and gives no age limit.

## Still open
- **Vitamin A/retinoid warning** on the doxycycline entries rests on the Medsafe quote in the live entry doxycycline_general. Not re-opened. The MSF doxycycline page does not mention it.
- **No opened page gives:** a vitamin K dose (rifampicin in late pregnancy); folic acid with co-trimoxazole in pregnancy; carbamazepine or amitriptyline overdose signs; a route for mhGAP's thiamine 100 mg in withdrawal (oral is the writer's reading).
- **Iodized oil "women" entry** still gives a dose to men aged 16–45. Pregnancy-only and adult-prefixed entries refuse pregnant under-18s.

### New tests that may now be needed
- doxycycline_q_fever_adult and doxycycline_brucellosis_adult with pregnant=True (whether this should refuse).
- Both pregnancy_only entries: refusal at pregnant=None and False, dose at True.

### Possible inaccuracies relied on
- All re-opened text is a fetch-tool summary of stored copies, some dated Sep–Oct 2026. Several MSF pages show no update date.
- **Chosen limits:** max_age 17.99, 0.2499, 0.99, 15.99 and 3.99, plus the newborn refusals.
- thiamine_wernicke main dose of 100 mg is the low end of mhGAP's range.
