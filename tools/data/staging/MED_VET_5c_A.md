# MED_VET_5c_A — vetter A (first of two), round5c (31 long-term medicine entries)
2026-12-17. Backup: `round5c.before_vetA.json`. 4 of 8 WebSearches used. All 22 source URLs re-opened (all domains in approved_sites.txt); lisinopril DailyMed opened twice for exact 80 mg / lactation wording. The fetch tool returns summaries of stored copies (Sep–Dec 2026); every source quote now carries "[vetter A re-opened 2026-12-17]". **Fetch limit hit** after the source pass: e-lactancia (amlodipine, furosemide, HCTZ) and medicines.org.uk furosemide SmPC (child cap) were found by search but NOT opened — nothing from them is used.
`drug_doses.json` and other staging files not touched. Owner rule 12-17 applied: every source's wording kept side by side; nothing sourced dropped; own-knowledge records marked `[unsupported: ...]` (first vetter never deletes).

**Status: 1 Verified (amlodipine_bp_adult: MSF + DailyMed + WHO HEARTS re-opened and agree), 30 Provisional, 0 Unverified.** No status changed. losartan_bp_adult stays Provisional (25 mg dehydrated/liver start is DailyMed only).
Calculator (merged temp copy 139+31, 6 people each): `MED_VET_5c_A_calc_run.txt`. validate() 0 errors. pytest 27 passed (repo and merged copy). Daily-total rounding fix confirmed: levothyroxine 10 y 30 kg now "daily top 0.15 mg", 5 y 18 kg "0.108 mg". Pregnancy WARNING shown on all 9 avoid_in_pregnancy entries at pregnant=True.

## Errors fixed (worst first)
1. **Furosemide child had no mg cap** (15 y 50 kg got 100 mg). Now max 80 mg/dose (top of DailyMed ADULT usual initial single dose 20–80 mg), max 160 mg/day (MSF adult daily max), 6 mg/kg/day (DailyMed "Doses greater than 6 mg/kg body weight are not recommended", stored as daily = stricter reading). **All three are vetter adaptations, labelled in warnings and field_notes.** Run: 50 kg teen now 80 mg. Vetter B: try medicines.org.uk furosemide SmPC 4.2 for a printed child cap.
2. **Furosemide (adult + child) missing MSF "Diuretics are not indicated for nutritional oedema or pre-eclampsia oedema"** — added (famine swelling / pregnancy).
3. **Lisinopril breast-feeding conflict missing**: DailyMed "advise women not to breastfeed during treatment with lisinopril" vs NHS "may be taken… check first". Both shown, not ranked.
4. **Potassium syrup under 45 kg frequency wrong**: said "split into 2 doses"; MSF table gives ×3 from 25 kg. Full MSF table now in fixed_dose; frequency "2 or 3 times daily".
5. **Levothyroxine child per-kg figures are STARTING doses** (DailyMed Table 2 column "Starting Daily Dosage Per Kg Body Weight") — now stated. Duration "TSH every 4 to 8 weeks" merged two intervals: now 12.5–25 mcg every 4–6 weeks (adult), 6–8 weeks (older/heart).
6. Metformin: DailyMed breast-feeding ("decision… discontinue nursing or… the drug") vs MSF "no contra-indication" added; "age 80+" corrected to DailyMed "should not be initiated in patients ≥80 years".
7. Amlodipine: MSF "4 weeks" was a recheck interval in the entry; MSF actually says add a 2nd drug if no improvement after 4 weeks, visits every 3 then 6 months; HEARTS Punjab 15-day titration added. DailyMed milk data (median RID 4.2%) added to breast-feeding conflict; NHS pregnancy exception ("may still be used if other medicines don't work") added.
8. Telmisartan own-knowledge class warning re-sourced (MSF hypertension: potassium + creatinine every 6–12 months). EML trial triple-pill doses (TRIUMPH, VERONICA, GMRx2) added to telmisartan and chlortalidone as a DIFFERENT use, not ranked.
9. Smaller: lisinopril renal table per use and MI 2.5 mg start at systolic 100–120; exact "Doses up to 80 mg have been used but do not appear to give greater effect"; enalapril hypoglycaemia/hyponatraemia + HF usual dose and breast-feeding; losartan lactation "not known" and not dialysable; HCTZ potassium diet / nutritional oedema; levothyroxine breast-feeding (DailyMed + NHS agree) and overdose (3.6 mg seizure in a 3-year-old); KCl syrup long-term use = SR only; MSF stop-abruptly quote completed ("particularly if taking beta blockers").

Full per-entry log (99 lines): see table below.

## Pregnancy decisions (known issue b)
- Amlodipine: HEARTS "CCB can be used"; MSF "no contra-indication" (use labetalol for pregnancy hypertension); NHS "not usually recommended… may still be used if other medicines don't work"; DailyMed data "not sufficient". No source says avoid → `avoid_in_pregnancy` false.
- Furosemide: MSF "administer only if clearly needed"; DailyMed Category C, "only if the potential benefit justifies the potential risk", rabbit maternal deaths/abortions; NHS "not usually used". No "avoid" → false.
- Metformin: MSF insulin is drug of choice, metformin not contra-indicated; DailyMed "should not be used during pregnancy unless clearly needed" → false.
- Flags kept true (sources say contra-indicated / do not give / discontinue): enalapril ×2, lisinopril adult + HF (child entry also true), losartan ×2, telmisartan, HCTZ ×2, chlortalidone.

## Marked [unsupported] (no opened page prints them; kept per first-vetter rule)
Levothyroxine child "growth and development checks"; losartan "salt substitutes" (from lisinopril label); chlortalidone class side effects (from MSF HCTZ); furosemide "weigh daily"; KCl "swallow SR whole", "can stop the heart"; refeeding "kidney failure" contraindication, "watch urine and pulse", seek_help list; several seek_help lines (amlodipine, lisinopril, losartan, HCTZ, KCl). Vetter B decides.

## Open issues
- Breast-feeding conflicts (amlodipine, furosemide, HCTZ) not checked against e-lactancia — fetch limit. URLs found: e-lactancia.org/breastfeeding/c08ca01/writing/ (amlodipine), /furosemide/product/, /hydrochlorothiazide/product/.
- No printed child mg cap for furosemide (see fix 1).
- Levothyroxine older/heart: no mcg starting figure on the label; calculator still gives 1.6 mcg/kg at 80 y (warning present).
- NHS levothyroxine interaction list: re-open summary confirmed carbamazepine, calcium/iron, St John's wort, antacids "among others"; omeprazole, sertraline, beta blockers, digoxin, biotin are drafter's quote, not re-seen.
- Metformin DailyMed label is 2003 (creatinine cut-offs, not eGFR).
- Thiamine/refeeding: NICE only (single source).

## Sites needing approval
None.

## Sweep 1 — tests that may now be needed
1. Test that furosemide_oedema_child never exceeds the adult entry's max at any weight (cap regression).
2. Test that entries with a breast-feeding "sources differ" line keep every source named (string check).
3. A per-kg single-dose max field (`max_single_dose_mg_per_kg`) so labels like "doses greater than 6 mg/kg" need not be forced into a daily limit.

## Sweep 2 — possible inaccuracies relied on
- All re-reads are fetch-tool summaries of stored copies, not raw text (e.g. the "Starting Daily Dosage" heading, 80 mg sentence).
- Furosemide caps 80 / 160 / 6 mg/kg/day are vetter adaptations (chosen mapping; a design of experiment would not help — this is label mapping, the fix is a printed paediatric cap).
- MSF KCl SR "15 to 25 mmol daily" vs 1 tablet (8 mmol) 2–3 times = 16–24 mmol (vetter arithmetic; small mismatch on the page itself).

## Change log (entry | change)
- levothyroxine_0to3m | duration: 'every 4 to 8 weeks' merged two different DailyMed intervals; now 4-6 weeks (adult) and 6-8 weeks (older/heart), as printed
- levothyroxine_0to3m | added warnings: Breast-feeding: DailyMed 'No adverse effects on the breastfed infant have been reported' (
- levothyroxine_0to3m | added warnings: Overdose: DailyMed boxed 'Larger doses may produce serious or even life-threatening manife
- levothyroxine_0to3m | added: DailyMed Table 2 is a STARTING daily dose (column heading re-read); entry did not say so
- levothyroxine_0to3m | marked unsupported (warnings): Growth and development need regular checks
- levothyroxine_3to6m | duration: 'every 4 to 8 weeks' merged two different DailyMed intervals; now 4-6 weeks (adult) and 6-8 weeks (older/heart), as printed
- levothyroxine_3to6m | added warnings: Breast-feeding: DailyMed 'No adverse effects on the breastfed infant have been reported' (
- levothyroxine_3to6m | added warnings: Overdose: DailyMed boxed 'Larger doses may produce serious or even life-threatening manife
- levothyroxine_3to6m | added: DailyMed Table 2 is a STARTING daily dose (column heading re-read); entry did not say so
- levothyroxine_3to6m | marked unsupported (warnings): Growth and development need regular checks
- levothyroxine_6to12m | duration: 'every 4 to 8 weeks' merged two different DailyMed intervals; now 4-6 weeks (adult) and 6-8 weeks (older/heart), as printed
- levothyroxine_6to12m | added warnings: Breast-feeding: DailyMed 'No adverse effects on the breastfed infant have been reported' (
- levothyroxine_6to12m | added warnings: Overdose: DailyMed boxed 'Larger doses may produce serious or even life-threatening manife
- levothyroxine_6to12m | added: DailyMed Table 2 is a STARTING daily dose (column heading re-read); entry did not say so
- levothyroxine_6to12m | marked unsupported (warnings): Growth and development need regular checks
- levothyroxine_1to5y | duration: 'every 4 to 8 weeks' merged two different DailyMed intervals; now 4-6 weeks (adult) and 6-8 weeks (older/heart), as printed
- levothyroxine_1to5y | added warnings: Breast-feeding: DailyMed 'No adverse effects on the breastfed infant have been reported' (
- levothyroxine_1to5y | added warnings: Overdose: DailyMed boxed 'Larger doses may produce serious or even life-threatening manife
- levothyroxine_1to5y | added: DailyMed Table 2 is a STARTING daily dose (column heading re-read); entry did not say so
- levothyroxine_1to5y | marked unsupported (warnings): Growth and development need regular checks
- levothyroxine_6to12y | duration: 'every 4 to 8 weeks' merged two different DailyMed intervals; now 4-6 weeks (adult) and 6-8 weeks (older/heart), as printed
- levothyroxine_6to12y | added warnings: Breast-feeding: DailyMed 'No adverse effects on the breastfed infant have been reported' (
- levothyroxine_6to12y | added warnings: Overdose: DailyMed boxed 'Larger doses may produce serious or even life-threatening manife
- levothyroxine_6to12y | added: DailyMed Table 2 is a STARTING daily dose (column heading re-read); entry did not say so
- levothyroxine_6to12y | marked unsupported (warnings): Growth and development need regular checks
- levothyroxine_13to17y | duration: 'every 4 to 8 weeks' merged two different DailyMed intervals; now 4-6 weeks (adult) and 6-8 weeks (older/heart), as printed
- levothyroxine_13to17y | added warnings: Breast-feeding: DailyMed 'No adverse effects on the breastfed infant have been reported' (
- levothyroxine_13to17y | added warnings: Overdose: DailyMed boxed 'Larger doses may produce serious or even life-threatening manife
- levothyroxine_13to17y | added: DailyMed Table 2 is a STARTING daily dose (column heading re-read); entry did not say so
- levothyroxine_13to17y | marked unsupported (warnings): Growth and development need regular checks
- levothyroxine_adult | duration: 'every 4 to 8 weeks' merged two different DailyMed intervals; now 4-6 weeks (adult) and 6-8 weeks (older/heart), as printed
- levothyroxine_adult | added warnings: Breast-feeding: DailyMed 'No adverse effects on the breastfed infant have been reported' (
- levothyroxine_adult | added warnings: Overdose: DailyMed boxed 'Larger doses may produce serious or even life-threatening manife
- amlodipine_bp_adult | pregnancy: NHS exception added; breast-feeding: DailyMed milk data (RID 4.2%) added; MSF stop-abruptly quote completed
- amlodipine_bp_adult | duration: MSF does not say 'recheck BP every 4 weeks' - it says add a 2nd drug if no improvement after 4 weeks, visits every 3 then 6 months; HEARTS Punjab 15-day titration added
- amlodipine_bp_child | pregnancy: NHS exception added; breast-feeding: DailyMed milk data (RID 4.2%) added; MSF stop-abruptly quote completed
- amlodipine_bp_child | duration: MSF does not say 'recheck BP every 4 weeks' - it says add a 2nd drug if no improvement after 4 weeks, visits every 3 then 6 months; HEARTS Punjab 15-day titration added
- enalapril_bp_adult | added warnings: Other effects (MSF): low sodium (hyponatraemia), low blood sugar (hypoglycaemia), blood di
- enalapril_heart_failure | added warnings: Other effects (MSF): low sodium (hyponatraemia), low blood sugar (hypoglycaemia), blood di
- enalapril_heart_failure | added warnings: Breast-feeding: no contra-indication at recommended doses (MSF).
- enalapril_heart_failure | added warnings: MSF heart failure: usual effective dose 20 mg once daily (or 10 mg twice daily); some pati
- lisinopril_bp_adult | breast-feeding: DailyMed 'advise women not to breastfeed' was missing (conflict with NHS) - added; renal table completed per use; NHS angioedema note
- lisinopril_bp_child | breast-feeding: DailyMed 'advise women not to breastfeed' was missing (conflict with NHS) - added; renal table completed per use; NHS angioedema note
- lisinopril_heart_failure | breast-feeding: DailyMed 'advise women not to breastfeed' was missing (conflict with NHS) - added; renal table completed per use; NHS angioedema note
- lisinopril_heart_failure | added DailyMed MI 2.5 mg start when systolic 100-120
- lisinopril_bp_adult | 80 mg wording replaced with the exact printed sentence
- losartan_bp_adult | added warnings: Breast-feeding: DailyMed 'It is not known whether losartan is excreted in human milk' (no 
- losartan_bp_adult | marked unsupported (warnings): salt substitutes
- losartan_bp_child | added warnings: Breast-feeding: DailyMed 'It is not known whether losartan is excreted in human milk' (no 
- losartan_bp_child | marked unsupported (warnings): salt substitutes
- losartan_bp_adult | EML protocol steps and monthly interval quoted exactly
- telmisartan_bp_adult | own-knowledge class warning re-sourced to MSF hypertension follow-up blood tests
- chlortalidone_bp_adult | marked unsupported (warnings): Thiazide-like diuretic
- chlortalidone_bp_adult | EML triple-pill dose added as a different use
- hydrochlorothiazide_bp_adult | added warnings: MSF: recommend a potassium-rich diet; if potassium is below 3.5 mmol/litre give a sustaine
- hydrochlorothiazide_bp_adult | added warnings: Breast-feeding: MSF 'contra-indicated' is the only opened source; e-lactancia not opened (
- hydrochlorothiazide_oedema_adult | added warnings: MSF: recommend a potassium-rich diet; if potassium is below 3.5 mmol/litre give a sustaine
- hydrochlorothiazide_oedema_adult | added warnings: Breast-feeding: MSF 'contra-indicated' is the only opened source; e-lactancia not opened (
- furosemide_oedema_adult | added MSF 'not for nutritional or pre-eclampsia oedema' (missing; important in famine/pregnancy)
- furosemide_oedema_adult | added warnings: Breast-feeding - sources differ: MSF 'CONTRA-INDICATED' (excreted in milk and reduces milk
- furosemide_oedema_adult | marked unsupported (warnings): Weigh daily
- furosemide_oedema_child | added MSF 'not for nutritional or pre-eclampsia oedema' (missing; important in famine/pregnancy)
- furosemide_oedema_child | added warnings: Breast-feeding - sources differ: MSF 'CONTRA-INDICATED' (excreted in milk and reduces milk
- furosemide_oedema_child | marked unsupported (warnings): Weigh daily
- furosemide_oedema_adult | added warnings: Older people: DailyMed 'usually starting at the low end of the dosing range'. Contraindica
- furosemide_oedema_child | KNOWN ISSUE (a): 50 kg teen got 100 mg. Added max 80 mg/dose (DailyMed adult initial top), 160 mg/day (MSF adult max), 6 mg/kg/day (DailyMed sentence, stricter reading); all labelled vetter adaptation
- potassium_chloride_diuretic_adult | marked unsupported (warnings): Swallow SR tablets whole
- potassium_chloride_diuretic_adult | marked unsupported (warnings): Too much potassium can stop the heart
- potassium_chloride_syrup_under45kg | marked unsupported (warnings): Swallow SR tablets whole
- potassium_chloride_syrup_under45kg | marked unsupported (warnings): Too much potassium can stop the heart
- potassium_chloride_syrup_45kg | marked unsupported (warnings): Swallow SR tablets whole
- potassium_chloride_syrup_45kg | marked unsupported (warnings): Too much potassium can stop the heart
- potassium_chloride_diuretic_adult | added field_notes: Vetter arithmetic: 1 tablet (8 mmol) 2 to 3 times daily = 16 to 24 mmol a day, inside MSF'
- potassium_chloride_syrup_under45kg | frequency said 'split into 2 doses' - MSF table gives x 3 from 25 kg; full table now in fixed_dose
- potassium_chloride_syrup_under45kg | added warnings: MSF syrup page: for moderate low potassium; 'For long-term use, such as with potassium-dep
- potassium_chloride_syrup_45kg | added warnings: MSF syrup page: for moderate low potassium; 'For long-term use, such as with potassium-dep
- potassium_refeeding_adult | marked unsupported (contraindications): Kidney failure: writer adaptation
- potassium_refeeding_adult | marked unsupported (warnings): NICE assumes blood tests
- potassium_refeeding_adult | marked unsupported (seek_help): Swelling, breathlessness
- phosphate_refeeding_adult | marked unsupported (contraindications): Kidney failure: writer adaptation
- phosphate_refeeding_adult | marked unsupported (warnings): NICE assumes blood tests
- phosphate_refeeding_adult | marked unsupported (seek_help): Swelling, breathlessness
- magnesium_refeeding_adult | marked unsupported (contraindications): Kidney failure: writer adaptation
- magnesium_refeeding_adult | marked unsupported (warnings): NICE assumes blood tests
- magnesium_refeeding_adult | marked unsupported (seek_help): Swelling, breathlessness
- metformin_adult | breast-feeding conflict (DailyMed 'discontinue nursing or drug') was missing; age-80 wording corrected to DailyMed 'should not be initiated'
- metformin_child | breast-feeding conflict (DailyMed 'discontinue nursing or drug') was missing; age-80 wording corrected to DailyMed 'should not be initiated'
- amlodipine_bp_adult | marked unsupported (seek_help): writer adaptation from contraindications
- amlodipine_bp_child | marked unsupported (seek_help): writer adaptation from contraindications
- lisinopril_bp_adult | marked unsupported seek_help
- lisinopril_bp_child | marked unsupported seek_help
- lisinopril_heart_failure | marked unsupported seek_help
- losartan_bp_adult | marked unsupported seek_help
- losartan_bp_child | marked unsupported seek_help
- hydrochlorothiazide_bp_adult | marked unsupported seek_help
- hydrochlorothiazide_oedema_adult | marked unsupported seek_help
- potassium_chloride_diuretic_adult | marked unsupported seek_help
- potassium_chloride_syrup_under45kg | marked unsupported seek_help
- potassium_chloride_syrup_45kg | marked unsupported seek_help