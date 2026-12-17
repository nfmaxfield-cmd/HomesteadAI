# MED_VET_A2r — vetter A, rebuild_A2 (redo)
2026-12-17. Backup: `rebuild_A2.before_vetA.json`. 1 WebSearch used; the other pages were fetched at the URLs already recorded in the entries (fetch tool served stored copies, Oct–Dec 2026). Calculator run on merged temp copy `/home/claude/scratch/medA2vA` → `MED_VET_A2r_calc_run.txt`. validate() on merged copy: no errors. test_calc_safety + test_structure: 22 passed. `drug_doses.json` not touched (0 entries). Entries 17 → 26.

## Errors fixed
| # | Entry | Error | Fix |
|---|---|---|---|
| 1 | erythromycin_pertussis | MMWR and AAFP "quotes" were the azithromycin text | erythromycin text from MMWR / AAFP table |
| 2 | erythromycin_pertussis | adult 70 kg got 700–875 mg per dose (only a daily-limit note) | max_single_dose_mg 500 (= CDC 2 g/day ÷ 4, vetter arithmetic; = MSF adult 500 mg ×4) |
| 3 | erythromycin_pertussis | note said "CDC gives no duration under 1 month" | AAFP table: 40–50 mg/kg/day ×14 days if azithromycin unavailable; note corrected |
| 4 | amoxicillin mild/severe, co-amoxiclav ×2, cefalexin, doxycycline ×2, iron, azithromycin | adults (70 kg) got "No vetted dose covers this person" (child max weight/age); azithromycin adult got 350–500 mg and lost the 250 mg day 2–5 cap | 9 adult/heavier-band entries (`*_adult`), numbers from quotes already opened. Status: Verified except co-amoxiclav adult (MSF only) and iron adult (MSF 65 mg vs Fersamal ~90 mg) = Provisional |
| 5 | metronidazole_giardia | adult got 400 mg ×3 ×7 days from a children's manual with no adult line | max_age 17.99; adults get MSF 2 g ×3 days |
| 6 | co-amoxiclav Medsafe alternatives | max_single 500 mg not on the label (writer cap; would under-dose children over 25 kg) | removed |
| 7 | cefalexin HSE alternative | max_age 11 cut off 11-year-olds ("5–11 years") | 11.99 |
| 8 | amoxicillin_severe STM alternative | STM dose is for children 2 months and over | min_age 0.167 |
| 9 | albendazole | pregnancy not read | MSF: avoid in 1st trimester; pinworm 2nd dose after 2–4 weeks |
| 10 | misoprostol | text implied 800 mcg rectally | MSF names the rectal route but gives no rectal dose |
| 11 | cefalexin adult wording | US label adult band is 15+ not 12+ | reworded |
| 12 | indications | base use had to match for adult entries | child entries reworded "use: band" |

## Checked, matches (opened)
MSF amoxicillin, co-amoxiclav, cefalexin, doxycycline, metronidazole, azithromycin, erythromycin, albendazole, folic acid, ferrous salts, retinol, misoprostol. DailyMed amoxicillin + cephalexin. Pfizer Vibramycin. HSE doxycycline + cefalexin. CDC RMSF, MMWR 2005. AAFP 2006. WHO measles. Medsafe Alphamox, Augmentin, cefalexin, Flagyl, Doxine, E-Mycin. UK folic (Flamingo, Wockhardt), Fersamal. PMC4973720, PMC3833941. STM (all 7 doses; printed page numbers differ by 2–5 from those cited).
Not re-opened: Medsafe Zithromax, folic Mylan, Galfer, CDC pertussis clinical-care page, MamaMiso.

## Owner questions — facts only
1. US label Table 1 has one row "ear/nose/throat, skin/skin structure, genitourinary": mild/moderate 25 mg/kg/day ÷12 h or 20 ÷8 h; severe 45 ÷12 h or 40 ÷8 h. It never names otitis media. MSF names otitis media: 25 mg/kg twice daily, 5 days. STM otitis: 40 mg/kg twice daily (max 1 g). Medsafe does not mention otitis media; it says amoxicillin is unsuitable for severe ENT infections unless the germ is known.
2. Pneumonia, child mg/kg/day: US label lower respiratory 40 (÷3) or 45 (÷2), same for mild and severe; Medsafe under 20 kg 50 (÷3); MSF usual 50 (÷2, 5 days for pneumonia), high 90 (÷3, not tied to one disease); STM mild pneumonia ≥2 months 80 (÷2, max 1 g, 7 days).

## Still open (not changed)
- doxycycline_tickborne: newborn_ok false but min_age 0 → calculator gives newborns a dose (CDC: "children of all ages").
- Misoprostol and vitamin A show their dose for any age/weight (no age limit set; none sourced).
- Azithromycin 6-months+ alternative: children over 50 kg see more than 250 mg for days 2–5.
- MSF misoprostol: "Do not administer simultaneously with oxytocin" (read as an induction precaution); the entry's "oxytocin not working" use isn't covered.
- When the main dose is withheld, the calculator prints "sources disagree on limit" even for plain age bands (writer's note).
