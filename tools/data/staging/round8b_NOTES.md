# Round 8b, medicine writer (drafter), 2026-12-23

Files: `round8b.json` (20 entries, NOT merged), built by `round8b_build.py`. Calculator: `round8b_calc_run.txt` (temp copy 417 live + 20 = 437; validate() no errors; no duplicate ids). `pytest -q homestead_tools`: **40 passed** (the brief expected 49; the suite in the repo has 40). drug_doses.json not touched. No controlled substances (validate() checks names).
Budget: 10 of 12 WebSearches, 17 of 20 page fetches. Every domain was grepped in cards/approved_sites.txt before fetching. Every URL was either returned by a search this round or already recorded in the 8a files (UNMC, UTH orthopaedics, CDC chlamydia). All reads are fetch-tool summaries; the fluoxetine SmPC read was a paraphrase (marked PA).

## Entries (20)
| # | id | Status | Sources (opened today) | Flags |
|---|---|---|---|---|
| 1 | cefazolin_open_fracture_adult_over120kg (from round8a_held.json) | Provisional | UNMC (re-read: "3 g if > 120 kg"), UTH ortho (no weight step) | needs both 8b vets |
| 2 | clindamycin_open_fracture_adult | **Verified** | UNMC, UTH ortho (900 mg q8h both) | confirm_condition (allergy) |
| 3 | erythromycin_chlamydia_child_under45kg | Provisional | CDC 2021 | |
| 4 | amoxicillin_chlamydia_pregnancy | Provisional | CDC 2021 | pregnancy_only |
| 5 | lactulose_constipation_adult (15+) | Provisional | SmPC (dose), NHS (no dose) | |
| 6 | lactulose_constipation_child_7to14 | Provisional | SmPC, NHS | |
| 7 | senna_constipation_adult | Provisional | Boots PIL (dose), NHS (no dose) | avoid_in_pregnancy |
| 8 | senna_constipation_child_12to17 | Provisional | Boots PIL, NHS | avoid_in_pregnancy |
| 9 | misoprostol_incomplete_abortion_before13wk | **Verified** | MSF ONC 2.1, WHO abortion care | pregnancy_only |
| 10 | misoprostol_incomplete_abortion_13to22wk | **Verified** | MSF, WHO | pregnancy_only |
| 11 | misoprostol_missed_abortion_before13wk | Provisional (600 vs 800 sublingual) | MSF, WHO | pregnancy_only |
| 12 | misoprostol_missed_abortion_13to22wk | **Verified** | MSF, WHO | pregnancy_only |
| 13 | mifepristone_missed_abortion | **Verified** | MSF, WHO | pregnancy_only |
| 14 | tranexamic_acid_heavy_periods (18+) | Provisional | Evana PIL, NHS | avoid_in_pregnancy |
| 15 | fluoxetine_depression_adult | Provisional | SmPC, WHO mhGAP 2.0, NHS (no dose) | avoid_in_pregnancy |
| 16 | fluoxetine_depression_adolescent (8–17) | Provisional | SmPC, mhGAP, NHS | avoid_in_pregnancy |
| 17 | nicotine_patch_24h_adult | Provisional | DBTH NHS FT (dose), NHS Highland (strengths) | |
| 18 | nicotine_patch_16h_pregnancy | Provisional | DBTH, NHS Highland | none (also postnatal/breastfeeding) |
| 19 | nicotine_lozenge_adult | Provisional | DBTH, NHS Highland | |
| 20 | nicotine_mouth_spray_adult | Provisional | DBTH, NHS Highland | |

That is 6 Verified and 14 Provisional.

## Conflicts kept (none dropped)
- Cefazolin over 120 kg: UNMC 3 g; UTH orthopaedics 2 g with no weight step ("adjusted based on patient weight ... when indicated").
- Clindamycin adult: the trigger is UNMC "Severe cephalosporin allergy" and UTH "penicillin allergic". The duration is 24 h (UNMC) or 3 total doses (UTH).
- Chlamydia children: the CDC under-45 kg erythromycin row overlaps the CDC 8+ years azithromycin/doxycycline row.
- Senna in pregnancy and breastfeeding: the Boots PIL says "do not take"; NHS says it is usually OK.
- Misoprostol missed abortion before 13 weeks: MSF gives 600 mcg sublingual and WHO gives 800 mcg by any route. The gestation cut-offs also differ (MSF 13 weeks LMP, WHO 14 weeks uterine size; MSF 22 weeks, WHO 28 weeks). MSF reduces to 200 mcg every 6 h with 2+ uterine scars; this is shown as an alternative. MSF uses mifepristone only from 13 weeks; WHO also uses it before 14 weeks.
- Tranexamic acid: the PIL gives 1 g three times a day (+1 g at night, max 8 tablets); NHS gives 1–1.5 g three times a day (or 1 g four times a day).
- Fluoxetine adult: the start is SmPC 20 mg or mhGAP 10 mg then 20 mg. The maximum is SmPC 60 mg or mhGAP 80 mg; 60 is used as max_daily_mg and 80 is kept as an alternative. For older adults, mhGAP gives max 40 mg and the SmPC says "generally not over 40, max 60". The taper is ≥1–2 weeks (SmPC) or ≥4 weeks (mhGAP).
- Fluoxetine adolescent: the SmPC steps up at 1–2 weeks (no printed maximum, little experience above 20); mhGAP steps up at 6 weeks (max 40). Both are kept.

## Gaps
- ORS for heat illness: no approved page that printed a volume was found within budget (one MSF-domain search). Not drafted.
- Lactulose under 7 years: the SmPC prints no ml dose. Senna under 12: prescription only, no dose.
- Erythromycin newborns: the CDC neonatal section was not opened. There is no mg cap on the CDC child row (44 kg × 12.5 = 550 mg four times a day).
- Tranexamic acid for heavy periods under 18: no dose. The NHS page review date has passed (due 9 Mar 2026).
- NRT: there are no sources for gum, nasal spray, under-18s or heart disease. Lozenges and spray in pregnancy were not covered. A smoker of exactly 10 cigarettes a day falls between the DBTH rows.
- No pregnancy data on the open-fracture pages. The mhGAP adolescent age band was not read (12–17 is a writer choice).

## Chosen numbers (writer choices, not derived)
These are age and weight edges, all following source wording. A design of experiment would not help; the vetters should check them against the pages.
- Lactulose: adult entry from 15 years, child 7–14.99. The SmPC "over 14" and "7–14" overlap, and 14-year-olds get the lower dose.
- Senna child from 12.
- Erythromycin from 1 month, under 45 kg.
- NRT and tranexamic acid from 18.
- mhGAP adolescent alternative 12–17.
- Writer arithmetic (labelled): erythromycin 12.5 mg/kg per dose; TXA 4000 mg/day; NRT total weeks; spray 64 mg/day.

## Open for vetters
- Re-read the exact CDC sentence on why amoxicillin is an alternative in pregnancy (the fetch summary wording is odd).
- Re-open the fluoxetine SmPC verbatim (the read was a paraphrase).
- Check that the NHS TXA dose sentence is tied to heavy periods.
- Check the MSF misoprostol routes ("PO" vs sublingual) and whether WHO prints repeat dosing for Rec. 31.
- Mifepristone: it is not a controlled substance, but the lead may want to confirm the owner is fine with abortion-care medicines (pregnancy_only, MSF/WHO). These are listed in MEDICINE_NEEDS R12 (H469), so they were drafted.
- The WHO mhGAP read was the afro.who.int copy (a who.int subdomain, so approved). The WHO executive summary prints no year.

## Sites needing approval
None. Not approved and not opened: srhr.org (WHO abortion-care web version) and patient.info.

## Sweep 1: tests that may be needed
- A plain "open fracture" clindamycin request at an adult weight returns confirm (checked in the calc run).
- "incomplete abortion" and "missed abortion" return choose.
- A non-pregnant misoprostol, mifepristone or amoxicillin-chlamydia request is refused.
- A lactulose request for a 14-year-old gets 15 ml.
- Senna, TXA or fluoxetine requested with pregnant=True carry the pregnancy warning.

## Sweep 2: possible inaccuracies relied on
- All reads are model summaries of the pages, several from stored copies dated 10-22 to 12-23.
- The PILs are single-brand leaflets (Boots senna, Evana TXA), and other brands may differ.
- DBTH is a single hospital trust guideline.
- The calculator has no gestation input, so the weeks-of-pregnancy split relies on the indication text and the choose step.
