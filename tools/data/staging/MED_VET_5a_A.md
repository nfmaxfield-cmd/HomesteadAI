# MED_VET_5a_A — vetter A (first of two), round5a (52 entries)
2026-12-17. Backup: `round5a.before_vetA.json`. **1 of 8 WebSearches used. 0 pages re-opened:** the first fetch (18:31 UTC) hit the hourly fetch limit. As the task instructs, I stopped fetching. Every check below is internal only: I compared each entry's fields with the writer's recorded quotes and with the live table. None of it is a re-verification against the pages.
Calculator: merged temp copy `/home/claude/scratch/vet5aA/data` (live table + 52 entries). Run covers 8 people × 52 entries → `MED_VET_5a_A_calc_run.txt`. validate() 0 errors; 0 duplicate ids. `pytest homestead_tools`: 27 passed on live data and 27 passed on merged data. `drug_doses.json` and the other staging files were not touched.

## Errors fixed (worst first)
| # | Entry | Problem | Fix |
|---|---|---|---|
| 1 | benzyl_benzoate_scabies_adult | When this id is named, a pregnant person gets the 24 h × 2 undiluted regimen with no pregnancy line | Added contraindication: pregnant women get MSF's 12 h, one-application regimen (benzyl_benzoate_scabies_pregnancy). With no indication given, the calculator already picks the pregnancy entry |
| 2 | ciprofloxacin_shigellosis (child to 17.99), ciprofloxacin_cholera | No pregnancy flag; the sibling entries have one | `avoid_in_pregnancy: true`. Basis: the writer's recorded MSF shigellosis wording "Ciprofloxacin should be avoided in pregnant women". The calculator warns and still gives the dose |
| 3 | doxycycline_cholera, _adult | Pregnancy warning showed only the sources that hold back. MSF's single-dose statement was missing | Added a cross-reference to the vetted live entry doxycycline_general (MSF: avoid in 2nd/3rd trimester; single dose OK) |
| 4 | tinidazole_amoebic | Alcohol warning came from writer knowledge | Deleted; GAP noted |
| 5 | benzyl_benzoate_scabies_2to12, _adult | Not in the recorded excerpt: "e.g. 24 hours apart" for both entries, and "TWO applications" for ages 2–12 | Marked `[unverified]` |
| 6 | 9 WHO neonatal alternatives (ampicillin ×2, gentamicin ×2, cefotaxime ×2, cloxacillin ×2, gentamicin LBW) | Garbled table not re-checked | Label now ends "(not re-verified)". Each quote now names the clean NCBI HTML copy that search found, so vetter B can use it |

## Status (52): 0 Verified, 52 Provisional
I downgraded the writer's 16 Verified entries to Provisional, because the task rule requires sources the vetter opened. The writer did record two agreeing sources from different publishers for each of them, and none rests on MSF alone. **Vetter B may restore Verified after re-opening the sources.** The 16 are:
- ciprofloxacin_shigellosis
- cholera ×6
- gentamicin_severe_child
- cloxacillin_iv_child
- flucloxacillin_mastitis and clindamycin_mastitis
- nystatin ×2
- tetracycline_eye_newborn
- permethrin_scabies
- ivermectin_scabies

## Not re-opened (all 52 entries, all 27 URLs)
Every source URL in round5a.json. Highest priority for vetter B: the WHO Pocket Book neonatal table. Use the clean HTML at `https://https.ncbi.nlm.nih.gov/books/n/whohosch/ch3` (Ch.3 drug table) and `.../annex2` (cholera ciprofloxacin and erythromycin doses). Both were returned by search; ncbi.nlm.nih.gov is approved. Check ampicillin q12h/q8h, gentamicin 3/5/7.5 mg/kg, cefotaxime q12h (preterm)/q8h/q6h, cloxacillin 25–50 q12h/q8h, and how WHO defines "low birth weight". The writer mapped it to under 2 kg; WHO usually uses under 2.5 kg.

## Open issues for vetter B
1. **gentamicin pregnancy flag is inconsistent.** It is set on the adult entry but not on the child entry, which covers pregnant teens. The recorded MSF wording is "only if clearly needed – risk of deafness", not "avoid". Read the exact wording, then set the flag on both or neither.
2. **tetracycline_cholera_adult and doxycycline_cholera_adult:** the flag rests on CDC leaving these drugs out for pregnancy, not on any "avoid" wording. Merck gives doxycycline "including pregnant patients". Kept, because the calculator only warns; decide on re-open.
3. **tinidazole: pregnancy not covered.** Open the MSF tinidazole EssDr page.
4. **ciprofloxacin_typhoid has no maximum dose:** a 15 y / 50 kg child gets 750 mg per dose, 1500 mg a day. No opened source gives a cap for this use. MSF's shigellosis cap is 500 mg per dose; that is a different use and is not applied. Vetter B: look for a typhoid cap.
5. **Ambiguous band edges:** cloxacillin_impetigo starts at 10 where MSF says "over 10". Benzyl benzoate puts 12.x in the 2–12 band, but "over 12" in MSF could also include 12.x. Both are writer readings.
6. **Calculator wording:** a refusal can read "under age 0.02 years (person is 0.02)" because 0.0219 is shown rounded. Suggest 3 decimals, or days, for newborn bands.
7. **Unsourced writer additions still in place:** the brand and alternative names (Fasigyn, Tindamax, Nix, Ascabiol, Garamycin, Lyclear).
8. **Owner questions carried from the writer (policy, not sources):** mastitis entries start at 12 y; newborns are refused for cholera.

## Sites needing approval
None.

## New tests that may now be needed
- Benzyl benzoate: adult id with pregnant=True should show the pregnancy line. Pregnant with no indication should pick the pregnancy entry (both work now; add a test).
- Newborn sibling pointer at 3 days and 1.8 kg, for each *_8to28d entry. It now works (see run); add one test per medicine.
- Refusal text precision at the 0.0218/0.0219 edges.

## Possible inaccuracies relied on
- Every figure is the writer's fetch-tool summary. Nothing was re-read this round.
- The doxycycline single-dose pregnancy line is a cross-reference to a live entry. It was not re-read.
- Vetter A's own recollection of the WHO table agrees with the writer's cells. That is memory, not a page read, so the cells are not counted as verified.
