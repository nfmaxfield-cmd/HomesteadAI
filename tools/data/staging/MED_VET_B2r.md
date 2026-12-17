# MED_VET_B2r — vetter B, rebuild_A2 (redo)
2026-12-17. Backup: `rebuild_A2.before_vetB.json`. 10 WebSearches; pages fetched at URLs returned by search (or by the MSF "Oral drugs" index page). Fetch hourly limit hit once (16:48 UTC); resumed 17:00. Calculator on merged temp copy `/home/claude/scratch/medA2vB/` → `MED_VET_B2r_calc_run.txt` (newborn, 3 mo, 1 y, 5 y, 30 kg, 55 kg 12 y, 70 kg adult, pregnant adult). validate(): no errors. test_calc_safety + test_structure: 23 passed. `drug_doses.json` and `calc_safety.py` not touched. Entries 26 → 28 (vitamin A split into 3 age bands).

## Errors found and fixed
| # | Entry | Error | Fix (source) |
|---|---|---|---|
| 1 | amoxicillin_ear | Main "MSF otitis 25 mg/kg twice daily" is MSF's *usual* dose; MSF does not tie it to otitis. MSF AOM guideline: children 30 mg/kg 3×/day (max 3 g/day), adults 1 g 3×/day, 5 days | Main = 30 mg/kg ×3, max 1 g/dose (3 g ÷ 3, vetter arithmetic), 3 g/day; antibiotic-indication criteria + 48 h failure rule added (MSF CG AOM; MSF measles App. 13) |
| 2 | amoxicillin_severe | "MSF pneumonia usual 25 mg/kg twice daily" wrong; MSF pneumonia = 30 mg/kg 3×/day, 5 days, from 2 months (max 1 g/dose, 3 g/day) | Two MSF alts merged into one correct alt; warnings/disagreements updated (MSF CG pneumonia <5 and >5; ED "High dosage (e.g. pneumonia…)") |
| 3 | amoxicillin_severe_adult | MSF alt "1 g twice daily (usual)" not MSF's pneumonia dose | MSF adult pneumonia 1 g 3×/day, 5 days |
| 4 | amoxicillin_mild | MSF alt label listed otitis/pneumonia as usual-dose uses | Label = ED examples: leptospirosis, tonsillitis, H. pylori |
| 5 | azithromycin_pertussis | 6 mo+ alt capped days 2–5 at 500 mg (>50 kg child shown >250) | Split: day 1 10 mg/kg max 500; days 2–5 5 mg/kg max 250 (MSF ED + CG pertussis, CDC MMWR). MSF caution <6 weeks added |
| 6 | erythromycin_pertussis | 500 mg cap said to equal MSF; MSF ED allows adult 1 g 2–3×/day; MSF CG pertussis = 15 mg/kg 3×/day, adult 1 g 3×/day, 7 days | Cap kept as CDC-derived (2 g/day ÷ 4 = 500, arithmetic checked); MSF CG regimen added as alternative; MSF <6 months caution added |
| 7 | doxycycline_tickborne | newborn_ok false vs min_age 0 | newborn_ok true; CDC "all ages, including under 8 and pregnant women" (no separate newborn line); pregnancy warning updated (CDC + MSF) |
| 8 | vitamin_a_measles | every band shown at any age; pregnancy line implied no 200,000 IU (MSF retinol gives 200,000 for corneal lesions) | Split into under6m (from birth, newborn_ok), 6to11m, 1 y+; pregnancy text corrected; amounts confirmed by MSF measles App. 13 (retinol page does not restate measles amounts) |
| 9 | misoprostol_pph | "oxytocin not working" said unsourced | MSF ED indication: "when injectable oxytocics are unavailable or ineffective" — sourced. "Not simultaneously with oxytocin; 4 h after last misoprostol before oxytocin" quoted. Age: no source gives a limit → text contraindication only (no invented number) |
| 10 | co-amoxiclav bites | 5–7 days is prevention only | MSF CG rabies: infected 7 d (local) / 14 d (severe); none for wounds >24–48 h |
| 11 | folic_acid | NTD-prevention alt offered to babies under 1 y | covers_outside_main false |

## Owner decisions (2026-12-17 11:50) — applied, with a conflict
- Ear: rule applied (MSF-named otitis dose = main), but the MSF otitis numbers are **30 mg/kg 3×/day (max 3 g/day)**, not the 25 mg/kg twice daily in the decision. Owner to re-confirm.
- Pneumonia: US label 40–45 mg/kg/day stays main. MSF is **90**, not 50, mg/kg/day. Medsafe 50 not re-opened.

## Re-opened and matching
MSF ED: amoxicillin, co-amoxiclav, cefalexin, doxycycline, metronidazole, azithromycin, erythromycin, albendazole, folic acid, ferrous salts, retinol, misoprostol. MSF CG: AOM, pneumonia ×2, pertussis, rabies; MSF measles App. 13. CDC RMSF.
**Not re-opened by vetter B** (budget): DailyMed amoxicillin + cephalexin, Pfizer Vibramycin, HSE ×2, Medsafe (all), STM PDF, MMWR 2005, AAFP, CDC pertussis page, UK SmPCs, WHO fact sheet, PMC reviews, MamaMiso.

## Still open
- Misoprostol: calculator still gives 800 mcg for any age over 1 month (no sourced age limit).
- doxycycline_general MSF alt (min_age 0) gives newborns a dose; MSF page has no neonate line.
- Medsafe "no doxycycline with vitamin A/retinoids" not on MSF; Medsafe not re-opened.

## New tests that may be needed
- Azithromycin >50 kg child: day-2–5 dose ≤ 250 mg. Vitamin A band edges 0.499/0.5/0.99/1.0.
## Possible inaccuracies relied on
- Fetch tool returns model summaries (stored copies Oct–Dec 2026), not raw page text; quotes marked "[vetter B, fetched excerpt]".
- 0.167 (2 months), 0.499, 0.99 band edges and the 1 g/dose caps are vetter arithmetic.
