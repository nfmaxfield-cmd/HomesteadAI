# Medicine vetter A, round 10 (2026-12-23)

I vetted this on my own and did not read any MED_VET_10_B file. I fixed things in `round10_build.py` and rebuilt from it (`round10.json`, `round10_live_patch.json`; the archive came out unchanged). Backups: `round10.before_vetA.json`, `round10_live_patch.before_vetA.json`. drug_doses.json was not touched.

**Web:** 13 of 14 page fetches, 0 of 6 searches. Every URL was one already recorded on the entries. Every domain was grepped in cards/approved_sites.txt first: cdc.gov, medicalguidelines.msf.org, medicines.org.uk, nhs.uk (including rightdecisions.scot.nhs.uk) and who.int (including tbksp.who.int). All reads were fetch-tool summaries, and many came back as stored copies.

**Checks:** I re-ran the writer's method (`/home/claude/scratch/r10vA/run.py`). The merged temp copy has 465 entries, `validate()` gave no errors and there are no duplicate ids. I added 25 band-edge checks and the two patched TB 30-34 kg entries (`MED_VET_10_A_calc_run.txt`). `python3 -m pytest -q homestead_tools test_lint.py`: **49 passed**.

## Priority checks
- **WHO Table 5.7.** I read the title twice: "Recommended dosage by weight for children and adolescents weighing over 25 kg using adult fixed-dose combinations". It leaves out the short intensive TBM regimen, and it sits in section 5.2.7.4, "Dosing of first-line medicines in older children and adolescents over 25 kg". So it is the drug-susceptible first-line table. Table 5.6 is the TBM table. 25 to under 30 kg = 2 tablets in each phase (confirmed). **New finding:** the table prints **3** tablets at 30 to under 35 kg. The writer's note said the count matched MSF/PIH (2), which is wrong. The rows from 35 kg up also differ from MSF/PIH (35-<50 kg 4, 50-<65 kg 4, 65 kg and over 5).
- **Levofloxacin kidney column.** The flattened page text shows "first dose: 500 mg" only in the 50-20 row, in all three regimen columns. There is no merge markup, so a cell spanning all rows can't be ruled out. Both readings stay. The later doses (250 mg every 24 h; 125 mg every 24 h; 125 mg every 24 h) match. So do the lines on dialysis, liver and older adults.
- **Macrogol, Movicol Paediatric SmPC vs NHS.** Every number matches both pages: start doses, maximums (2 a day under 2 years, normally 4 at 2-11 years), the impaction schedule from 4 up to 12 sachets, 62.5 ml of water per sachet, 93.4 mg sodium, and the NHS bands, including 12 months to 4 years and 1 to 11 months. NHS review dates: 21 Oct 2022, next due 21 Oct 2025, so the page is overdue.
- **Metronidazole start age 4 (writer choice).** I kept it, but the reason the writer gave was wrong (see below).
- **Band edges.** 0.083 years includes up to 30 days, and the pneumonia entry starts at 0.083. 0.077 years includes 28 days and refuses 0.078. 0.25 years includes 3 months and refuses 0.26. 31 kg goes to the 31 kg entry and 30.9 kg to the 15-30 kg entry. 30 kg TB goes to the 30-34 kg entry. Every edge behaves as intended.

## New entries
| id | verdict | notes |
|---|---|---|
| erythromycin_chlamydia_eye_newborn | fit | CDC 50 mg/kg/day in 4 doses for 14 days and MSF 12.5 mg/kg 4 times a day for 14 days agree, so Verified stands. Days 29-30 rest on CDC alone (MSF stops at 28 days). Minor, noted only. |
| erythromycin_chlamydia_pneumonia_infant | fit | CDC only, so Provisional. |
| azithromycin_chlamydia_eye_newborn | fit | MSF 20 mg/kg once daily for 3 days (8-28 days, with ceftriaxone; at 0-7 days only if symptoms persist after 48 h). CDC gives no eye dose. Provisional. |
| azithromycin_chlamydia_pneumonia_infant | fit | CDC alternative 20 mg/kg/day for 3 days. Provisional. |
| omeprazole_h_pylori_child_15to30kg | fit | SmPC bands, partner doses, "two times daily for one week", "most commonly 7 days but sometimes up to 14" (printed in the paediatric section) and specialist supervision all match. NHS GGC lines match. |
| omeprazole_h_pylori_child_31kg | fit | 31-40 kg and over 40 kg bands match. |
| metronidazole_h_pylori_child | **fixed** | The dose "20 mg/kg/day not to exceed 500 mg twice daily for 7 – 14 days" matches, so 10 mg/kg twice a day, max 500 mg a dose, 1000 mg a day. The 4.3, 4.4, 4.5 and 4.6 lines match. The field note claimed the omeprazole SmPC regimen was the "sourced partner regimen", but that regimen is omeprazole + amoxicillin + clarithromycin, **with no metronidazole**. I corrected the note and added a warning that no opened source prints a full child regimen containing metronidazole with all its doses; the high-dose amoxicillin is a GAP. Age 4 still holds as an inference, because every regimen needs omeprazole and the only sourced child H. pylori omeprazole dose starts over 4 years and 15 kg. |
| hrze_fdc_tb_intensive_25to29kg | **fixed** | The dose is right (see above). The seek_help copied from the live entries said "25 to under 30 kg: no tablet entry", which this entry now contradicts. I rewrote it as routing only (no dose changed). I added the WHO 30-<35 kg = 3 vs MSF 2 disagreement and the scope of WHO Table 5.7 (4-month regimen under 16, 6-month regimen over 25 kg). I recorded the title in the source quote and corrected the "same count" field note. Provisional. |
| hr_fdc_tb_continuation_25to29kg | **fixed** | Same fixes as the HRZE entry. |
| lactulose_constipation_child_1to6 | fit | Bristol 5-10 ml (3-7 g), the bottle line, supervision and 4.3 match. NHS paraphrase confirmed, review 8 Sep 2026. |
| lactulose_constipation_infant_under1 | fit | Up to 5 ml (up to 3 g) matches. Refusing newborns is a writer choice and I kept it: the SmPC says "infants" and gives no lower age. |
| macrogol_constipation_infant_1to11m | fit | NHS half to 1 sachet vs SmPC "not recommended under 1 year". Both kept. Provisional. |
| macrogol_constipation_child_1to5 | **fixed** | **Verified → Provisional.** The maximum is a critical fact, and the sources disagree for 1-year-olds (SmPC 2 a day under 2 years; NHS up to 4 with a doctor). |
| macrogol_constipation_child_6 | fit | SmPC 1 a day as main vs NHS 1 twice a day as the alternative. Same use, both kept. |
| macrogol_constipation_child_7to11 | fit | Verified: 2 a day, max 4, from two sources. |
| macrogol_faecal_impaction_child_5to11 | **fixed** (wording) | Verified stands: the day-by-day schedule and the maximum of 12 agree. SmPC "up to 7 days" and NHS "usually up to 3 days" do not contradict each other (one is a limit, the other is typical). I added the SmPC 4.4 line that impaction should be confirmed by physical or X-ray examination. |
| macrogol_faecal_impaction_child_1to4 | **fixed** (wording) | NHS schedule 2 → 4×2 days → 6×2 days → 8 matches. Added the same SmPC 4.4 line. Provisional. |

## Live patch
| patch | verdict | notes |
|---|---|---|
| retire the merged erythromycin/azithromycin newborn entries | fit | The archive copy exists. Remove them only in the same step that merges the four split entries. |
| doxycycline_epididymitis_adult | **fixed** (added) | CDC and MSF quotes match. I added MSF's photosensitivity line. |
| levofloxacin_epididymitis_adult | **fixed** | "first dose see note" pointed to a note the reader would not see. Both first-dose readings are now written into the 19-10 and <10 alternatives. |
| lactulose_constipation_child_7to14 | **fixed** (added) | Bristol figures confirmed. I added Bristol's "If the maintenance dose is below 15 ml, lactulose in bottles should be used". |
| hrz_fdc_tb_child_16to24_9kg pointer | fit | |
| hrze_fdc_tb_intensive_30to34kg, hr_fdc_tb_continuation_30to34kg | **fixed** | Added the WHO Table 5.7 disagreement (3 tablets at 30-<35 kg vs MSF/PIH 2 and SHINE 2), not ranked. Added WHO as an alternative dose (30-<35 kg, labelled for children and adolescents) and the WHO source. The calculator shows it as "applies" at 30-34.9 kg. |

## Holds
None. Everything is fit or fixed.

## Open for vetter B, coordinator and next round
- WHO Table 5.7 for 35 kg and over (35-<50 kg 4, 50-<65 kg 4, 65 kg and over 5 tablets) disagrees with the live MSF/PIH bands for children and adolescents. I did not patch these, because they come only from fetch-tool summaries. The next round should do a clean re-read and add them as alternatives.
- The levofloxacin first-dose layout is still unsettled (a cell in one row, or one cell spanning all rows).
- All reads were fetch-tool summaries (the WHO rows were read twice, consistently). The NHS macrogol page is past its review date.

## Merge recommendation
Merge after vetter B, provided B agrees. Do it all in one step: add the 17 entries, apply the patch, and remove the two archived merged entries.
