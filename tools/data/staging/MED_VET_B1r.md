# MED_VET_B1r — vetter B, rebuild_A1 + rebuild_A1b
2026-12-17. Backups: `rebuild_A1.before_vetB.json`, `rebuild_A1b.before_vetB.json`. 12 WebSearches used. Every page fetched from a URL a search returned. Calculator run on a merged temp copy (`/home/claude/scratch/medA1vB`), output in `MED_VET_B1r_calc_run.txt` (7 people × 13 lookups). validate() on merged copy: 0 errors; test_structure test_real_file on merged copy: ok; test_calc_safety: 18 passed. `drug_doses.json` not touched.

## Errors fixed
| # | Entry | Error | Fix | Source re-opened |
|---|---|---|---|---|
| 1 | potassium_iodide_child | max_weight 68 kg also applied under 12 → a 10-year-old of 70 kg got NO dose | child = over 3 to 11.99, no weight limit; new `potassium_iodide_teen` 12-18, max 68 kg (68 kg+ → adult "Large teen" 130 mg) | FDA KI FAQ (2022-03-24) |
| 2 | epinephrine child | newborn got only MSF 0.1-0.15 mg / DBL 0.05 mg fixed doses; per-kg line withheld though FDA labels give weight-based dosing with no minimum age | newborn_ok true | FDA Adrenalin (rev 2026-06) 8.4 |
| 3 | epinephrine child | Provisional because of 0.3 vs 0.5 mg cap | cap never applies under 30 kg (0.01 × 29.9 = 0.299); Adrenalin + BPI (FDA, rev 2024-03) + Aspen agree on 0.01 mg/kg → Verified | FDA BPI label |
| 4 | epinephrine child | UK autoinjector band missing | alt: EpiPen Jr 0.15 mg 7.5-25 kg (UK); disagreement vs FDA 15-30 kg | emc 4290 (rev 2026-07) |
| 5 | activated charcoal | single source; newborns refused though MSF "under 1 year" and EPA "infants up to 1 year" set no minimum age | EPA RMPP ch.3 added (ranges contain every MSF number) → Verified; newborn_ok true; EPA ranges as alternative | MSF, EPA (fetch paraphrased) |
| 6 | ORS Plan B | adult figure was DERIVED; second MSF table missing | MSF Clinical guidelines table added (different bands, same 75 mL/kg; 30 kg+ 2200-4000 mL read) | MSF Appendix 14, MSF CG Dehydration |
| 7 | ORS Plan A | MSF CG per-stool volumes by age missing | added as alternative + disagreement; stays Provisional | same |
| 8 | diazepam clusters | calculator mg is before rounding up (70 kg → 14 mg; label table → 15 mg) | label weight table added as first warning in each band; min_weight 6/10/14 kg = first table row | Diastat 2005 label + Navinta DailyMed (2026-05-28), label text re-read |
| 9 | paracetamol child | MSF malnutrition dose missing | alt 10 mg/kg, max 3 doses/24 h + warning | MSF (Oct 2024) |
| 10 | ibuprofen child/30 kg/adult | NHS not used | NHS age-band doses as alternative; NHS 12-17 max 1200 mg/day noted | MSF, NHS (rev 2026-08-21) |
| 11 | 5 alternatives | frequency read wrongly ("every 4-6 h, max 4 times" → 6/day; "max 3 doses" → 4) | doses_per_day set | — |
| 12 | lidocaine | FDA 300 mg alt single label | Pfizer PI added (4.5 mg/kg, 300 mg, 5-y example match); cap math checked | Pfizer PI |

## Checked, no change
Paracetamol MSF numbers; ibuprofen MSF numbers; KI bands (newborn 16, over 1 mo-3 y 32, over 3 65, adult 130, over-40 rule); zinc 20 mg / 10 mg under 6 months (WHO eLENA, no elemental wording, no upper age — max_age 5 stays CHOSEN); MSF rectal diazepam bands, weight table, neonate ban, 5-min repeat; Diastat bands "2 through 5 / 6 through 11 / 12 and older", under 6 months not recommended, under 2 not established, elderly adjust down. Lidocaine cap math right: min(4.5 mg/kg × kg, 200).
Charcoal main: AGREE with vetter A — MSF stays main (same use, but less charcoal is not clearly safer, and MSF is now the one backed by two Tier 1).
Not re-opened (budget): aspirin (NHS, emc), STM, NC DHHS, Illinois, Aspen, DBL, Xylocaine, Brufen, NZ suspension, Medsafe report, HSE.

## Open — for the coordinator/owner
- CALCULATOR BUG (not fixed, not my file): mg_low/mg_high round to 0.1 mg and give_ml rounds DOWN to 0.1 mL → epinephrine 3 kg shows 0.0 mg, 7.5 kg shows 0.1 mg (true 0.075) and 0 mL. Needs finer rounding for sub-1 mg doses. Data warning added meanwhile.
- KI age exactly 18: adult entry (130 mg) wins; FDA "12 through 18" = 65 mg. Interpretive; not changed.
- ORS Plan A (two MSF tables differ) and ibuprofen 20 vs 30 mg/kg/day: owner "both and notate" candidates.
- MSF rectal diazepam still single source (Provisional); Hesperian (approved) could be a Tier 2 second source.
- EPA charcoal and Diastat 2005 reads were paraphrased by the fetch tool.
