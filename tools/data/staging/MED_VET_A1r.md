# MED_VET_A1r — vetter A, rebuild_A1 (+ new A1b rectal diazepam)
2026-12-17. Backup: `rebuild_A1.before_vetA.json`. 15 WebSearches used. Calculator run on a merged temp copy (`/home/claude/scratch/medA1vA`); output in `MED_VET_A1r_calc_run.txt`. test_structure.py on that copy: 3 tests passed. `drug_doses.json` not touched (it holds 0 entries).

## Errors fixed (A1)
| # | Entry | Error | Fix |
|---|---|---|---|
| 1 | all | `name` was a display name ("Paracetamol (child)"); the calculator matches on name/alternative_names, so "paracetamol", "epinephrine", "zinc" etc. found nothing | generic lower-case names + alternative names |
| 2 | all | source `date` not YYYY-MM-DD → test_structure fails | date = opened date; page date moved into source text |
| 3 | paracetamol, ibuprofen | child and adult entries had different main uses ("Fever…" vs "Pain…") → calculator asked to choose | one main use "Pain and fever" |
| 4 | ibuprofen_oral_child | 30 kg+ child under 12 got NO dose (child max 30 kg, adult min 12) | new `ibuprofen_oral_child_30kg` (no 500 mg cap; 400 mg single cap CHOSEN from MSF adult max) |
| 5 | ibuprofen adult, paracetamol, aspirin pain | frequency text parsed wrongly ("3 to 4 times daily" → once; "every 4 h" → 6) | `doses_per_day` set from source |
| 6 | epinephrine | child cap 0.5 mg; FDA Adrenalin label caps under 30 kg at 0.3 mg (same use) | split: child <30 kg 0.01 mg/kg max 0.3 (Aspen 0.5 alt, Provisional); 30 kg+ 0.3-0.5 mg (FDA+DBL, Verified) |
| 7 | epinephrine, paracetamol | newborn alternatives never applied (no min_age) | min_age 0 |
| 8 | epinephrine | EpiPen source was a Medsafe paraphrase | FDA EpiPen label (accessdata.fda.gov, Mar 2026) |
| 9 | aspirin heart attack | Provisional (HSE + Tier 2) | NHS heart-attack page (300 mg) opened → Verified. FDA 21 CFR 343.80 is on ecfr.gov (not approved) — logged |
| 10 | lidocaine | adult showed 315 mg (4.5 mg/kg × 70) — the 200 mg cap was in max_single_dose_mg, which the calculator ignores for non-weight doses | max_daily_mg 200 (alts 300/400); warning that the limit is per procedure |
| 11 | lidocaine, paracetamol | alternatives had no dose text → test fails | fixed_dose text added |
| 12 | activated charcoal | STM labelled as a separate table; MSF repeat regimen buried in text | STM labelled SAME use (smaller total split ×3 at 20 min — not repeated dosing); MSF half/quarter dose every 4-6 h for 24 h now its own alternative |
| 13 | potassium_iodide_baby | newborn got the 32 mg line; newborn alt unreachable (calculator only checks the first matched entry's alternatives); age 3.0 got 65 mg | newborn split into `potassium_iodide_newborn` (16 mg, one dose, Verified); baby from 1 month; baby placed before child |
| 14 | zinc | under-6-month babies got the 20 mg main dose | main from 6 months; 10 mg and STM newborn alternatives cover under 6 months. "Elemental" confirmed on WHO/UNICEF annex |
| 15 | paracetamol | 500 mg tablet marked derived | read on Pacimol |

## Checked, no change
Paracetamol (MSF Oct 2024, Pacimol), ibuprofen (MSF, Brufen, NZ suspension), aspirin pain (NHS, emc 8627), KI (FDA FAQ 2022-03-24), ORS A/B (MSF App. 14), lidocaine (DailyMed rev 2026-04, MSF), charcoal (MSF, DailyMed Actidose). Not re-opened (budget): STM, Medsafe MARC 181, Aspen, Xylocaine, NC DHHS, Illinois, HSE child paracetamol, StatPearls, poison.org, IFRC.

## A1b — rectal diazepam (new, `rebuild_A1b.json`, 6 entries)
- MSF (seizure that will not stop): 1 month-11 y 0.5 mg/kg max 10 mg; 12-64 10-20 mg; 65+ 10 mg (65 CHOSEN for MSF "older patients"); repeat once after 5 min. Provisional (single source).
- FDA (seizure clusters, known epilepsy): 2-5 y 0.5, 6-11 y 0.3, 12+ 0.2 mg/kg, round up to unit dose, max 20 mg, 2nd dose 4-12 h. Verified (Diastat 2005 label + DailyMed generic 2026). Both fetches paraphrased by the fetch tool.
- Different uses → separate main uses, not ranked.

## Open (needs a second vetter / owner)
- Charcoal child 1-12: MSF 25 g vs STM 3-19.5 g total — same use; lower is not clearly safer. Owner "both and notate" candidate. Adult MSF 50 g vs FDA 20-30 g same question.
- Ibuprofen limits (see NOTES).
- Activated charcoal, lidocaine: newborns still a GAP.
