# Round 5c NOTES (drafter), 2026-12-17: long-term medicines

Output: `round5c.json` (31 entries). `drug_doses.json` was not changed. 12 of 12 WebSearches used. All fetched domains are in approved_sites.txt. The fetch tool returned summaries of stored copies, and every quote is marked that way. iris.who.int bitstreams (HEARTS modules, WHO 2021 HTN guideline) failed with client_error, so nothing from them was used.
Calculator: `round5c_calc_run.txt` (merged temp copy 139+31, 6 people each). validate() returned 0 errors. pytest: 25 passed on the repo and 25 passed on the merged copy.

**Status: 1 Verified (amlodipine_bp_adult), 30 Provisional, 0 Unverified.**

## Entries
- Levothyroxine: 7 entries (0-3 m, 3-6 m, 6-12 m, 1-5 y, 6-12 y, 13-17 y, adult). The doses come only from DailyMed. The NHS page prints no numbers.
- Amlodipine: adult (Verified: MSF + DailyMed + WHO HEARTS) and child 6-17 (DailyMed only).
- Enalapril: hypertension (MSF + HEARTS substitute 5/10 mg) and heart failure (MSF).
- Lisinopril: hypertension adult, child 6-17 and heart failure/MI (all from DailyMed).
- Losartan: adult (DailyMed + Nigeria HEARTS-based protocol, tier 2) and child 6-17 (DailyMed).
- Telmisartan: adult, from WHO HEARTS only.
- Hydrochlorothiazide: hypertension (MSF main, max 25; HEARTS Punjab 25 then 50 as an alternative) and oedema (MSF).
- Chlortalidone: HEARTS Maharashtra 6.25 then 12.5 mg (main, stricter); Punjab 12.5 then 25 mg as an alternative.
- Furosemide: adult oedema (MSF main, max 160 mg/day; DailyMed allows up to 600 mg/day for severe oedema; DailyMed also gives 80 mg/day for hypertension) and child (DailyMed 2 mg/kg).
- Potassium chloride: adult SR tablet for diuretic use; syrup for under 45 kg; syrup for 45 kg and over (all MSF).
- Refeeding (NICE CG32, adults): potassium, phosphate, magnesium (oral 0.4 / IV 0.2 mmol/kg/day) and thiamine 200-300 mg.
- Metformin: adult (MSF main, max 2 g; DailyMed max 2550 mg) and child 10-17 (DailyMed).
- avoid_in_pregnancy = true on enalapril, lisinopril, losartan, telmisartan, HCTZ and chlortalidone.

## Conflicts (all shown in the entries)
- Amlodipine in pregnancy: HEARTS says a CCB "can be used". MSF says "no contra-indication" but to use labetalol for hypertension in pregnancy. NHS says "not usually recommended". It is **not** flagged avoid_in_pregnancy, and all statements are in the warnings. **Vetters should decide.** Furosemide in pregnancy is similar: MSF "only if clearly needed", NHS "not usually used". Not flagged.
- Furosemide child: there is no mg cap. A 50 kg teen gets 100 mg, which is above the adult start dose. A warning was added. Vetters may want a max_weight on the entry.
- Levothyroxine for older or heart patients: the label says "less than 1.6 mcg/kg/day" with no number. The calculator still shows 1.6 mcg/kg for an 80-year-old, with a warning.

## Chosen numbers (writer choices; a design of experiment would not help, these are label mapping)
- Band edges: levothyroxine 12.99/13 and 17.99 for under 18; child entries 6-17.99; furosemide child min age 1 month (no newborn quote).
- mcg was converted to mg (divided by 1000) for levothyroxine.
- Potassium, phosphate and magnesium are written as text in mmol. The calculator has no mmol arithmetic.

## Gaps
- No opened source gives a rationing or running-out rule for levothyroxine, metformin, antihypertensives or insulin.
- No child dose for enalapril, HCTZ, chlortalidone or telmisartan. No strengths for telmisartan or chlortalidone. No chlortalidone or telmisartan label was opened.
- Metformin sick-day "pause" rule: MSF and DailyMed list dehydration as a lactic-acidosis risk but give no pause rule.
- Child refeeding electrolyte doses. NICE CG32 covers adults only.
- Bisoprolol, phenobarbital and prednisolone dose entries were not drafted (taper only). Phenobarbital is a controlled substance and is excluded.
- Valproate MSF "sodium valproate" page is a navigation shell. The content is on the valproic-acid page.

## Taper / stopping guidance (verbatim as returned)
- **Beta blockers.** MSF bisoprolol: "Do not stop treatment abruptly, decrease doses gradually." It gives no taper length. MSF chronic heart failure: "stopping abruptly can lead to acute deterioration of the patient's condition". It says to reduce or stop gradually, then restart once stable. The NHS beta-blockers page says nothing about stopping. MSF hypertension (all BP drugs): "Do not stop treatment abruptly (risk of malaise, angina)." NHS amlodipine: "Stopping suddenly can be dangerous."
- **Steroids.** MSF prednisolone: for treatment over 3 weeks, "decrease doses gradually to avoid adrenal suppression". Over 10 days, reduce a high starting dose as quickly as possible to the lowest effective dose. It gives no schedule. No NHS or NICE steroid taper was opened (GAP).
- **SSRIs.**
  - MSF sertraline: at least 9 months for depression, then taper, "e.g. half dose once daily for 2 weeks, then every other day for 2 weeks". If relapse or withdrawal happens, increase the dose, then reduce more slowly. For PTSD, continue 2-3 months after symptoms resolve and taper over at least 2 weeks.
  - MSF fluoxetine: "Discontinue treatment gradually (e.g. half dose once daily for 2 weeks then on alternate days for 2 weeks)". It warns "withdrawal symptoms very frequent if discontinued abruptly: dizziness, paraesthesia, nightmares".
  - NHS antidepressants: "usually over several weeks or months". It says "Do not stop taking an antidepressant suddenly". Symptoms usually "last for a few weeks" but "can be severe for some people, start weeks or months later, and last for months or longer". Doctors may reduce more slowly or go back to a higher dose.
  - NHS sertraline: reduce "over several weeks or months".
- **Antiseizure drugs.**
  - MSF phenytoin and valproate: "Do not stop treatment abruptly, even if changing treatment to another antiseizure medication/medication." Neither page gives a schedule.
  - NHS epilepsy: "If you have not had a seizure for 2 years, your specialist may suggest you try stopping your treatment ... by gradually reducing the dose."
  - Carbamazepine is already in the table: "never stop suddenly" (MSF).
- **Insulin storage (NOTES only).**
  - FDA (09/2026): unopened insulin refrigerated at 36-46°F lasts until expiry. Opened or unopened vials and cartridges are OK at 59-86°F for up to 28 days. Insulin above 86°F may still be used in an emergency. Never use insulin that has been frozen. Diluted insulin: discard within 2 weeks. Pump insulin: discard above 98.6°F.
  - FDA emergency switching: regular and rapid-acting insulin swap unit for unit. Long-acting to NPH: same total, split into half with breakfast and half with dinner. Premixed missing: about 70% as intermediate insulin plus about 30% as regular before meals. All only with close glucose monitoring, and see a doctor ASAP.
  - CDC: keep cool, never freeze. "Realistically, you may have to use insulin that's been stored above 86°F". Monitor blood sugar.
- **Sick-day rules (NOTES only).**
  - NHS DKA: "do not stop taking insulin, even if you're not eating"; "do not skip insulin doses". Blood ketones: under 0.6 normal; 0.6-1.5 retest in 2 h; 1.6-3 is a DKA risk; over 3 (or urine over 2+) is an emergency.
  - CDC DKA: when sick or glucose is 250 mg/dL or more, check every 4-6 hours and test for ketones. Go to the emergency room if glucose stays at 300 or more, with fruity breath, vomiting and unable to keep fluids down, or trouble breathing.

## Sweep 1: new tests that may be needed
1. **Calculator display bug:** `daily_total_mg_at_top_dose` and `max_daily_mg_for_this_person` round to 0.1 mg. Levothyroxine 0.15 mg/dose shows "daily top 0.1 mg". Add a test that the daily total uses `_r_mg`, and fix calc_safety (not done; outside the drafter's job).
2. Add a test for a pregnancy filter on `alternative_doses`. Pregnancy-only alternatives currently show for everyone, so the levothyroxine TSH<10 alternative was removed into the warnings.
3. Add an mmol-unit test or field. Potassium, phosphate and magnesium entries have no arithmetic. Consider a `dose_mmol_per_kg` field.
4. Test that name lookups for "potassium chloride" return a choose-list (the KCl entries plus potassium_refeeding_adult share an alternative name).
5. Test that adult entries carry a warning when the elder dose differs (amlodipine, enalapril, levothyroxine).

## Sweep 2: possible inaccuracies
- All quotes are fetch-tool summaries, not raw page text. The DailyMed levothyroxine pediatric table was summarised as "starting doses". Vetters should re-check the table wording.
- DailyMed metformin label is from 2003 (creatinine cut-offs, not eGFR). The furosemide label is from 2012. Newer labels may differ.
- HEARTS doses are from *example* country protocols (India: Maharashtra and Punjab, 2018 tool), not a WHO-wide fixed schedule.
- The losartan second source is a trial comparator in an EML application (tier 2), not a dosing guideline.
- NICE refeeding values are "likely requirements" that assume blood monitoring. Home use without labs is a writer adaptation risk.
- The MSF potassium syrup split ("x 2") was read from one table example only.

## Sites needing approval
None needed this round. e-lactancia.org (newly approved) could close the breast-feeding conflicts (amlodipine, furosemide, HCTZ) in vetting.
