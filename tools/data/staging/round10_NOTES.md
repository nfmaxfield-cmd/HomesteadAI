# Round 10 medicine writer notes (2026-12-23)

Files: `round10.json` (17 entries, NOT merged), built by `round10_build.py`. `round10_live_patch.json` (8 patches, NOT applied). `round10_archived_entries.json` (copies of the 2 merged newborn chlamydia entries the patch retires). Calculator: `round10_calc_run.txt` (temp copy: 450 live + 17 new, patch applied, 2 retired = 465; validate() no errors; no duplicate ids; 17 test people per entry, plus the 3 patched entries and 50 routing checks). `python3 -m pytest -q homestead_tools test_lint.py`: **49 passed**. drug_doses.json not touched. No controlled substances.

Budget: 5 of 10 WebSearches, 15 of 15 page fetches. Every domain was grepped in cards/approved_sites.txt before fetching (cdc.gov, medicalguidelines.msf.org, medicines.org.uk, nhs.uk incl. rightdecisions.scot.nhs.uk, who.int incl. tbksp.who.int). URLs were fetched exactly as search returned them, or as already recorded in live entries (CDC chlamydia, MSF neonatal conjunctivitis, MSF doxycycline, omeprazole/metronidazole/levofloxacin SmPCs). All reads are fetch-tool excerpts. Many came back as stored copies, and the date of each copy is in its source label. The NHS lactulose, NHS macrogol and Movicol SmPC reads are labelled PARAPHRASE. Vetters re-open them.

## Entries (5 Verified, 12 Provisional)
| id | status | sources | flags |
|---|---|---|---|
| erythromycin_chlamydia_eye_newborn | Verified | CDC 2021, MSF | newborn_ok, 0–0.083 y |
| erythromycin_chlamydia_pneumonia_infant | Provisional | CDC 2021 | 0.083–0.25 y |
| azithromycin_chlamydia_eye_newborn | Provisional | MSF (CDC: no dose) | newborn_ok, 0–0.077 y (28 d) |
| azithromycin_chlamydia_pneumonia_infant | Provisional | CDC 2021 | 0.083–0.25 y |
| omeprazole_h_pylori_child_15to30kg | Provisional | omeprazole SmPC (NHS GGC no doses) | confirm (id only); 4–17, 15–<31 kg |
| omeprazole_h_pylori_child_31kg | Provisional | omeprazole SmPC | confirm; 4–17, ≥31 kg |
| metronidazole_h_pylori_child | Provisional | metronidazole SmPC | avoid_in_pregnancy; confirm; 10 mg/kg twice daily, max 500 mg/dose |
| hrze_fdc_tb_intensive_25to29kg | Provisional | WHO handbook 2022 Table 5.7 | 25–<30 kg, 2 tablets |
| hr_fdc_tb_continuation_25to29kg | Provisional | WHO handbook 2022 Table 5.7 | 25–<30 kg, 2 tablets |
| lactulose_constipation_child_1to6 | Provisional | Bristol lactulose SmPC (NHS no doses) | 5–10 ml daily |
| lactulose_constipation_infant_under1 | Provisional | Bristol lactulose SmPC | up to 5 ml daily; newborns refused |
| macrogol_constipation_infant_1to11m | Provisional | NHS (SmPC: not recommended) | half to 1 sachet |
| macrogol_constipation_child_1to5 | Verified | Movicol Paed SmPC, NHS | 1 sachet/day start |
| macrogol_constipation_child_6 | Provisional | SmPC 1/day vs NHS 2/day | both kept |
| macrogol_constipation_child_7to11 | Verified | SmPC, NHS | 2/day, max 4 |
| macrogol_faecal_impaction_child_5to11 | Verified | SmPC, NHS | confirm; 4 → +2/day → max 12 |
| macrogol_faecal_impaction_child_1to4 | Provisional | NHS (SmPC: not under 5) | confirm |

## Live patch (not applied)
- Retire `erythromycin_chlamydia_newborn_infant` and `azithromycin_chlamydia_newborn_infant` (archived copy kept). They are replaced by the 4 split entries. **Coordinator/owner decision:** merge the split entries and remove the merged ones in the same step. Keeping both would give a choose list with overlapping doses.
- `doxycycline_epididymitis_adult`: avoid_in_pregnancy set. Adds the pregnancy, breastfeeding and allergy contraindications (CDC 2021: contraindicated in the 2nd and 3rd trimesters; MSF: avoid in the 2nd and 3rd trimesters, single dose OK, breastfeeding at most 10 days). Adds MSF 2-hour spacing and how to take it, plus sources.
- `levofloxacin_epididymitis_adult`: 3 kidney-function alternatives from the SmPC 500 mg/24 h column (CrCl 50–20: 500 mg, then 250 mg every 24 h; 19–10 and <10: then 125 mg every 24 h). Adds a liver/elderly line and an inference line (choosing a band needs a creatinine clearance lab value).
- `lactulose_constipation_child_7to14`: Bristol maintenance 10–15 ml is added as a disagreement (the live sachet SmPC says 15 ml) and points to the new under-7 entries.
- TB: pointer lines on hrz_fdc_tb_child_16to24_9kg and on the hrze/hr 30–34 kg entries to the new 25–29 kg entries.

## Conflicts kept (none dropped)
- Newborn chlamydia eye: CDC ranks erythromycin as the only regimen. MSF ranks azithromycin first at 8–28 days, with ceftriaxone, and gives ceftriaxone alone at 0–7 days. The erythromycin doses agree. Ages: CDC ≤30 days; MSF 0–28 days.
- Child H. pylori duration: omeprazole SmPC "most commonly 7 days but sometimes up to 14"; metronidazole SmPC 7–14 days; NHS GGC 14 days first line, using omeprazole + high-dose amoxicillin + metronidazole (its dose table is an image and was not read).
- Levofloxacin first dose in the 19–10 and <10 rows: this read says it is printed only in the 50–20 row; vetter B in round 9 read 500 mg for all rows. Both are noted.
- Lactulose 7–14 maintenance: 15 ml (sachet SmPC) vs 10–15 ml (Bristol SmPC).
- Macrogol: under 1 year, NHS half to 1 sachet vs SmPC not recommended. Age 6, SmPC 1 sachet a day (main, stricter) vs NHS 2 a day. Under 2, SmPC max 2 a day vs NHS up to 4 with a doctor. Impaction under 5, NHS schedule vs SmPC not recommended. Impaction duration, SmPC up to 7 days vs NHS usually up to 3.

## Gaps
- Levofloxacin 750 mg (tularemia adult): no 750 mg renal column on the SmPC read.
- Chlamydia pneumonia under 1 month and over 3 months: no source dose.
- Child H. pylori under 4 years / under 15 kg: no partner regimen. NHS GGC dose bands (image) not read. Bismuth regimens still not read.
- TB: WHO Table 5.7's title was not read (see the vetter checks below). The MSF/PIH rows under 30 kg are still garbled.
- Macrogol 12 and over (adult sachets): no entry. Lactulose newborns: refused (writer choice).
- Azithromycin trachoma and other items left over from round 9 are unchanged.

## Design choices / chosen numbers (for vetters)
- Age boundaries: 0.083 (≤30 days, CDC), 0.077 (28 days, MSF), 0.25 (1–3 months, as set by round 9 vetters), 6.99 / 5.99 / 4.99 / 11.99 (band ends as printed), and min_age 4 for "over 4 years". Weight boundaries 31 kg (closing the SmPC gap at 30–31 kg) and 25/30 kg.
- metronidazole_h_pylori_child min_age 4 is a **writer choice**: the SmPC prints no age, and 4 matches the omeprazole partner regimen.
- A design of experiment would not help with any of these. They are source-reading boundaries for a vetter or a second source to settle.

## Calculator weak spots seen (not changed)
- A newborn asking for lactulose is refused with the message "under age 15", because the calculator reports the first matched entry's reason. The refusal is right but the message is wrong.
- When several gated entries match (H. pylori adult + child), the confirm list shows all of them and the AI must pick the right id.

## Sweep 1: tests that may be needed
- Pin the erythromycin eye/pneumonia split at 0.083 years. Pin the macrogol age-6 main of 1 sachet. Pin the metronidazole child cap of 500 mg at 50 kg+. Pin that the TB 25–29.9 kg band gives 2 tablets and 30 kg moves to the MSF entry.
- A routing test: "newborn conjunctivitis" + Erythromycin reaches the eye entry (it failed until the indication comma was removed).

## Sweep 2: possible inaccuracies relied on
- WHO Table 5.7 and the macrogol/lactulose SmPC rows were read as fetch-tool summaries of long pages. The 12.5 mg/kg and 10 mg/kg per-dose figures are writer arithmetic from per-day figures.
- The NHS macrogol page was last reviewed in 2022 and was overdue for review (due Oct 2025).
