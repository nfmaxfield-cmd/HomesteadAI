# MED_VET_6a2_lepto — second medicine check, doxycycline_leptospirosis / _adult

2026-12-17. Second independent check of the two entries vetter B added (MED_VET_6a2_B.md). Backup: /home/claude/scratch/lepto/round6a2.before_lepto2.json (old version is also in git history). Edit script: /home/claude/scratch/v2f_scripts/lepto_edit.py. drug_doses.json not touched.

## Ready to merge
| Entry | Ready to merge | Status |
|---|---|---|
| doxycycline_leptospirosis (child under 45 kg) | **yes** | Provisional (MSF and CDC child doses differ) |
| doxycycline_leptospirosis_adult (45 kg and over, adults) | **yes** | Verified (MSF + CDC agree for adults; the 45 kg+ child band is MSF only) |

## Pages re-opened (all approved domains)
- MSF Clinical guidelines, Leptospirosis (medicalguidelines.msf.org)
- CDC Clinical Overview of Leptospirosis (cdc.gov; stored copy 2026-12-17 06:22 UTC)
- MSF Essential drugs, Doxycycline oral (medicalguidelines.msf.org)
The fetch tool returns quoted fragments plus summary, not the full page.

## Figures checked against the pages
| Figure | Entry says | Page says | Match |
|---|---|---|---|
| MSF child | 2-2.2 mg/kg (max 100 mg) 2 times daily, 7 days, under 45 kg | "2 to 2.2 mg/kg (max. 100 mg) 2 times daily"; "doxycycline PO for 7 days" | yes |
| MSF 45 kg+/adult | 100 mg 2 times daily, 7 days | "100 mg 2 times daily" | yes |
| CDC adult | 100 mg twice daily, 7 days | "Adults should receive 100 mg orally twice daily for 7 days" | yes |
| CDC child | 2 mg/kg per day in 2 doses, max 200 mg daily, 7 days | "children should receive 2 mg/kg per day in two equally divided doses (not to exceed 200 mg daily) for 7 days" | yes, word for word |
| CDC drug of choice | "if not contraindicated" | "Doxycycline is the drug of choice, if not contraindicated." | yes |
| EssDr | allergy to cyclines; under 8 no course over 21 days; avoid 2nd-3rd trimester; breast-feeding max 10 days; 100 mg tablet; leptospirosis 7 days | same | yes |
| MSF J-H / aspirin | monitor 2 h after first dose; aspirin contra-indicated | same | yes |

No figure errors found.

## CDC child dose (possible wording error)
CDC prints "2 mg/kg per day", which is 1 mg/kg per dose. MSF gives 2-2.2 mg/kg per dose. CDC's own 200 mg daily cap would only be reached at 100 kg, which suggests "per day" may be a page error, but no opened page settles it. Both kept, same use: MSF is the main dose, and CDC is an alternative labelled "lower; CDC wording - possible page error". I added a disagreement note saying a lower antibiotic dose is not automatically the safer choice.

## Added
- MSF EssDr text that vetter B left out (paraphrase of the fetch summary): pregnancy use only for severe infection where benefit outweighs risk; caution in liver or kidney impairment; stomach upset, allergy, photosensitivity; risk of oesophageal ulcer (take with a full glass of water, upright, with a meal, at least 1 h before bed); iron, zinc, calcium or antacids 2 h apart; enzyme inducers lower the effect.
- Re-check notes on each source quote, a field note and the alternative's label.

## Calculator (merged temp copy /home/claude/scratch/lepto/data = live 370 + these 2 = 372)
Full output: MED_VET_6a2_lepto_calc_run.txt. validate(): no errors, no duplicate ids. indication "leptospirosis, mild":
| Profile | Entry | Main dose | CDC alternative shown |
|---|---|---|---|
| 5 y 18 kg | child | 36-39.6 mg 2x daily, 7 d | yes, 18 mg 2x daily |
| 10 y 30 kg | child | 60-66 mg 2x daily | yes, 30 mg 2x daily |
| 15 y 50 kg | adult | 100 mg 2x daily (Verified) | n/a |
| adult 70 kg | adult | 100 mg 2x daily | n/a |
| pregnant adult 70 kg | adult | 100 mg 2x daily + PREGNANCY WARNING + 2nd/3rd-trimester caution | n/a |
| extra: 14 y 44.9 kg | child | 89.8-98.8 mg, below the 100 mg cap | yes |
A plain "leptospirosis" query returns a choice between doxycycline_general (its indication also names leptospirosis, age 8+) and these entries. That is correct behaviour, not an error.

## Tests
`cd tools && python3 -m pytest -q homestead_tools`: 38 passed on live data, and 38 passed with HOMESTEAD_TOOLDATA set to the merged copy.

## Sweep 1: tests that may now be needed
- A test that "leptospirosis" gives a choice between doxycycline_general and doxycycline_leptospirosis, and does not pick one silently.
- Band edges at 44.9 kg and 45 kg, and a pregnant 30 kg teen (the warning must show).

## Sweep 2: possible inaccuracies relied on
- Fetch summaries: the EssDr additions are paraphrase, not verbatim.
- The CDC child "per day" wording may be a page error, and it is unresolved.
- The child min_age of 0.083 (1 month) is a writer choice; neither page gives a lower age. A source would settle it, and a design of experiment would not help.
- The CDC page was served from a stored copy.
