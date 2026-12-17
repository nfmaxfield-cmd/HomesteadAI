# MED_VET_4b1_A — vetter A, round4b1 (25 entries)
2026-12-17. Backup: `round4b1.before_vetA.json`. 2 WebSearches used (CDC Lyme age; MSF ceftriaxone neonate). Every source URL recorded in the entries was re-opened (all on approved domains), plus MSF doxycycline, MSF metronidazole and CDC Lyme-arthritis pages (approved). The fetch tool still returns model summaries, so quotes stay marked "[fetch-tool excerpt]". Calculator run on merged temp copy `/home/claude/scratch/vet4b1/data` → `MED_VET_4b1_A_calc_run.txt`. validate(): no errors. pytest homestead_tools: 24 passed (live and merged data). `drug_doses.json`, `round4b.json`, `round4b2.json` not touched. Each entry got a `Vetter A 2026-12-17:` field note.

## Errors fixed
| # | Entry | Error | Fix |
|---|---|---|---|
| 1 | ceftriaxone_severe_newborn | Recorded URL (`/en/viewport/...`) serves a copy with NO neonate dose; the 50–80 mg/kg figure could not be read there | URL changed to `medicalguidelines.msf.org/viewport/EssDr/...` (updated July 2026), which prints "Neonate: 50 to 80 mg/kg once daily (up to 100 mg/kg for meningitis)". Dose unchanged |
| 2 | ceftriaxone_severe_newborn | "especially premature" not on page | MSF wording "especially preterm infants"; added MSF remark: other antibiotics may be preferred in newborns (e.g. cefotaxime for severe pneumonia) |
| 3 | doxycycline_lyme_prophylaxis | 30-day bite-watch warning was drafter knowledge; CDC flowchart and AAFP have no such advice | Deleted. Replaced with CDC safety check (allergy, pregnancy, lactation) and AAFP "without all high-risk features, watching is as effective" |
| 4 | doxycycline_lyme_prophylaxis_adult | Pregnancy warning was a cross-reference only | CDC (pregnancy/lactation = check first) and MSF (single dose: no contra-indication) both shown |
| 5 | metronidazole_pelvic | Alcohol warning was drafter knowledge; no contraindications | HSE: no alcohol during and 48 h after; MSF antabuse reaction; MSF nitroimidazole allergy, anticoagulant/lithium/phenytoin/ergometrine caution, severe liver disease |
| 6 | ceftriaxone_severe_adult | High dose said "meningitis" only | MSF: "meningitis and typhoid fever"; stray 0.083 note removed |
| 7 | nitrofurantoin_cystitis_12to15 | Said 3 days for all; NICE pregnancy table (12+) gives 7 days | Pregnant: same dose, 7 days, avoid at term |
| 8 | doxycycline_pelvic | Breast-feeding missing; MSF swaps to erythromycin for pregnancy AND breast-feeding | Added to contraindication |
| 9 | clindamycin ×2 | "Severe or bloody diarrhoea" not MSF wording | MSF list: colitis, rash, jaundice, severe allergy → stop |
| 10 | ceftriaxone severe ×3 | Missing renal cap | MSF: severe renal impairment max 50 mg/kg or 2 g daily IV |
| 11 | ceftriaxone_pelvic | Missing | HSE: no cephalosporins in severe penicillin allergy |
| 12 | 4 pelvic entries | Seek-help timing only MSD 72 h | Added MSF: reassess day 3, return if no better after 48 h; HSE pregnant → emergency department |
| 13 | nitrofurantoin ×3 | Kidney line | NICE: eGFR under 45 not first choice, 30–44 caution; MSF nitrofurantoin allergy; adult: NICE prostate note |
| 14 | doxycycline Lyme ×4, pelvic | No MSF intake/breast-feeding advice | MSF: full glass of water, upright, ≥1 h before bed; breast-feeding avoid or ≤10 days |

## Checked, matches (opened)
CDC EM page (reviewed 27 Mar 2026): all adult/child doxycycline and amoxicillin figures. NICE NG95 Recommendations + PDF: adult 100 mg ×2 or 200 mg ×1, amoxicillin 1 g ×3, 21 days; children 9–12 doxycycline (<45 kg) and amoxicillin 30 mg/kg ×3 (≤33 kg). CDC PEP flowchart and AAFP 2021: 200 mg / 4.4 mg/kg (max 200 mg), 72 h, 36 h attached. MSF penicillin V + NICE NG84: all four bands, 10 d vs 5–10 d. NICE NG109 + MSF nitrofurantoin/fosfomycin: all doses. MSF clindamycin: all doses and capsule bands. MSF ceftriaxone: child, adult, gonorrhoea doses. MSF UGTI, MSD (CDC 2021), HSE (reviewed Apr 2024), AAFP 2026: all PID doses incl. CDC 1 g >150 kg.

## Status after vetting
Verified 11 (doxycycline_lyme_adult, both prophylaxis, amoxicillin_lyme_adult, penicillin V ×4, fosfomycin, ceftriaxone_pelvic, doxycycline_pelvic); Provisional 14. Unchanged from the draft.

## Owner questions — facts only
1. **Doxycycline for Lyme, children.** CDC EM page (current, reviewed 27 Mar 2026): table rows are only "Adults" and "Children"; no "8 years" anywhere; note says regimens "may need to be adjusted depending on a person's age". CDC Lyme-arthritis page (reviewed 10 Dec 2026, 28-day course): doxycycline listed only under "Children ≥8 years old"; "<8" rows list amoxicillin and cefuroxime. CDC PEP flowchart: doxycycline "safe for people of all ages, including young children". MSF: no course over 21 days under 8. NICE: not listed under 9 ("limited by licensing"). Entry currently gives 1-year-olds a dose.
2. **Amoxicillin for Lyme, children.** Same disease stage: CDC "erythema migrans"; NICE "erythema migrans and/or non-focal symptoms". Different daily amount: CDC 50 mg/kg/day in 3 doses (max 500 mg/dose), 14 days; NICE 30 mg/kg per dose 3 times daily = 90 mg/kg/day (vetter arithmetic), ≤33 kg, 21 days, no mg cap. Both are written per day once converted; CDC prints per day, NICE prints per dose.
3. **Metronidazole for PID.** Same use (outpatient PID, with ceftriaxone IM + doxycycline 14 d) and same schedule: MSF 500 mg twice daily 14 d; MSD/CDC 500 mg twice daily 14 d; HSE 400 mg every 12 hours 14 d. Only the per-dose amount differs.

## Still open
- **Calculator gives pregnant adults doxycycline** (Lyme treatment and PID): there is no "not in pregnancy" flag; only the contraindication text warns. Needs a calculator feature (e.g. `pregnancy_refuse`) + test.
- NICE doxycycline 9–12 alternative prints "75 mg ×2 = 150 mg a day" at 30 kg: that is the day-1 (and severe) total; NICE days 2–21 are 2.5 mg/kg per DAY. The frequency text says so, but the arithmetic line can mislead.
- NICE gives no amoxicillin row for children over 33 kg under 12; CDC entry covers them.
- Penicillin allergy contraindication on amoxicillin entries: no amoxicillin page opened this round.
- Retinoid warning on doxycycline Lyme entries is a cross-reference to Medsafe (live doxycycline_general), not re-opened; MSF page doesn't mention retinoids.
- Ceftriaxone: MSF `/en/` and non-`/en/` URLs serve different versions; other ceftriaxone entries still cite `/en/` (their figures match both).
- Dangers for vetter B to consider: doxycycline photosensitivity (MSF); C. difficile after clindamycin in breast-fed babies; ceftriaxone + calcium in newborns.

## Sites needing approval
None.

## New tests that may now be needed
- Pregnant adult + doxycycline_lyme_adult / doxycycline_pelvic → refusal pointing to amoxicillin / erythromycin (once a flag exists).
- 0.02 y on ceftriaxone_severe_child → pointer to newborn entry (works now).

## Possible inaccuracies relied on
- All re-reads are still fetch-tool summaries; several pages were stored copies (Oct–Dec 2026).
- Chosen numbers kept from the draft: 45 kg / 50 kg band edges, 17.99, 0.083, 0.99/5.99/11.99/15.99, 33.01, 16.666 mg/kg, newborn refusals for Lyme and strep.
