# MED_VET_5c_furosemide: second look at the two furosemide entries (round5c)
Date: 2026-12-17. Backup: `round5c.before_furo.json`. 1 of 3 WebSearches used; 4 pages opened (all domains grep-checked in approved_sites.txt: medicines.org.uk, dailymed.nlm.nih.gov). Re-reads are fetch-tool summaries, not raw page text. drug_doses.json not touched.

## Ready to merge
- **furosemide_oedema_adult: YES**
- **furosemide_oedema_child: YES**

Both stay **Provisional** (the main dose of each still rests on one source type; child min_age 1 month is still the drafter's choice).

## Pages opened
1. emc 4576, Furosemide 20 mg/5 ml Oral Solution SmPC (rev. 25/11/2024)
2. emc 107, Frusol 20mg/5ml Oral Solution SmPC, print view (rev. 22/02/2024). New, found by the search; a second UK SmPC
3. emc 12129, Furosemide 40 mg tablets SmPC (rev. 26/05/2025)
4. DailyMed furosemide tablets label, setid 79d9aef8… (updated 28 Aug 2012)

## Figures confirmed (vetter B's figures, now seen by a second vetter)
| Figure | Page | Result |
|---|---|---|
| Child oral 1 to 3 mg/kg daily, max 40 mg/day | 4576 verbatim; **Frusol 107 says the same** | Matches. Now two UK SmPCs agree |
| Children over 12 use adult scheme: 40 mg start, maintenance 20 mg daily or 40 mg alternate days, resistant oedema 80 mg daily | 12129 verbatim | Matches |
| Under 12: "A more suitable dosage form should be used" | 12129 | Matches |
| Adult start 40 mg; severe cases up to 600 mg daily; max 1500 mg/day | 4576 verbatim | Matches |
| Hypertension 20-40 mg twice daily | 12129 | Matches |
| Concomitant potassium supplements or potassium-sparing diuretics contraindicated | 12129 verbatim; Frusol 107 | Matches for tablets and Frusol. **4576 does NOT list it** (now noted) |
| Pregnancy "must not be given … unless compelling medical reasons"; "Women must not breastfeed…" | 12129 verbatim | Matches |
| DailyMed 20-80 mg start; +20/40 mg after 6-8 h; 600 mg/day severe; 2-4 consecutive days a week; over 80 mg/day prolonged needs monitoring; child 2 mg/kg, +1-2 mg/kg after 6-8 h, over 6 mg/kg not recommended; HTN 80 mg as 40 mg twice daily; anuria; Category C rabbit wording; nursing "caution"; tablets 20/40/80 mg | DailyMed | All match |

Vetter A's DailyMed mapping (80 mg/dose, 160 mg/day, 6 mg/kg/day) stays as the labelled alternative; the 80/160 caps are still vetter adaptations, not printed for children.

## Fixes (log)
1. Both | PREGNANCY lines said "avoid_in_pregnancy stays false" but the flag is TRUE. Reworded to say the coordinator set it true because of the UK SmPC wording.
2. Both | **Calculator `pregnancy_cautions` came back EMPTY** for a pregnant adult, because it reads only `contraindications`. Added a pregnancy contraindication line with all source wordings (SmPCs, MSF, DailyMed, NHS). Re-run now shows it.
3. Both | Potassium-supplement contraindication: recorded which SmPCs list it (12129, Frusol 107) and that 4576 does not; 4576 also lists porphyria.
4. Both | Added 4576 wording: resistant oedema "daily doses of 80mg and above may be used as one or two dose daily, or intermittently"; elderly "generally eliminated more slowly"; breast-feeding "contraindicated as it passes into breast milk and may inhibit lactation"; pregnancy "should not be given … unless there are compelling". Added the tablets sentence "Treatment during pregnancy requires monitoring of fetal growth" and the third-trimester safety wording.
5. Both | Added Frusol 107 as a source (Tier 2).
6. Child | Recorded that the 40 mg/day cap is printed in two UK SmPCs; added DailyMed child maintenance "adjusted to the minimum effective level".

No figure needed changing.

## Calculator (merged temp copy: drug_doses.json + 2 entries; validate() 0 errors). Full run: `MED_VET_5c_furosemide_calc_run.txt`
| Person | Main | Alternatives | Makes sense? |
|---|---|---|---|
| 5 y 18 kg | 18-40 mg/day (cap 40) | DailyMed 36 mg, max 108 mg/day | Yes, matches SmPC 1-3 mg/kg, max 40 |
| 10 y 30 kg | 30-40 mg/day | DailyMed 60 mg, max 160 | Yes |
| 13 y 45 kg | 40 mg/day | DailyMed 80 mg; SmPC tablets over-12 40 mg, up to 80 | Yes, both shown |
| 15 y 50 kg | 40 mg/day | same as 13 y | Yes |
| Adult 70 kg | MSF 20 mg start, max 160 | DailyMed 600; SmPC tablets 80; SmPC solution 1500; HTN lines | Yes |
| Elder 80 y 60 kg | same as adult | same | Yes (elderly wording in warnings) |
| Pregnant adult | same + PREGNANCY WARNING | cautions list now filled | Yes, after fix 2 |

pytest: 38 passed on the repo and 38 passed with HOMESTEAD_TOOLDATA on the merged copy.

## For the coordinator
- Adult main shows "20 mg x 2 doses a day = 40 mg a day". That is the start dose × the upper frequency; it's how the calculator reads it, and the full MSF scheme is in fixed_dose. It's not wrong, but it could be read as a recommended total.
- The DailyMed geriatric sentence on the entry ("usually starting at the low end of the dosing range") wasn't in my summary (I only saw the first geriatric sentence). It's kept unchanged.
- The adult main stays MSF 160 mg; the UK tablets 80 mg is labelled as the stricter figure for the same use (unchanged).

## Sweep 1: tests that may now be needed
1. Every entry with avoid_in_pregnancy=true returns a non-empty pregnancy_cautions (furosemide failed this before fix 2; other entries may too).
2. The child main dose never goes over 40 mg/day at any weight.

## Sweep 2: possible inaccuracies relied on
- All reads are fetch-tool summaries; Frusol 107 came back as a paraphrase, not verbatim.
- The SmPCs don't say whether the child daily dose is given once or split; the calculator assumes once.
- Child min_age 1 month is the drafter's choice; no opened source covers newborns.
- The `max_single_dose_mg` of 40 for children is vetter arithmetic (one dose can't exceed the daily max).
