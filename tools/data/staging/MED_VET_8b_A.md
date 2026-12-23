# Round 8b, first medicine vet (Vetter A), 2026-12-23

File: tools/data/staging/round8b.json (20 entries, NOT merged). Backup: round8b.before_vetA.json. Calculator: MED_VET_8b_A_calc_run.txt (merged temp copy: 417 live + 20 = 437; validate() no errors; no duplicate ids; 20 test people per entry plus 39 routing checks). `python3 -m pytest -q homestead_tools test_lint.py`: **49 passed**. drug_doses.json not touched. No controlled substances. Patch script: /home/claude/scratch/r8b_vetA/patch.py.
Budget: 2 of 10 WebSearches, 20 of 20 page fetches. Every domain was grepped in cards/approved_sites.txt (dbth.nhs.uk, rightdecisions.scot.nhs.uk are nhs.uk subdomains; afro.who.int is a who.int subdomain). URLs were fetched exactly as recorded in the draft (from the drafter's searches) or as today's searches returned them. All reads are fetch-tool excerpts: short exact fragments plus paraphrase. The fetch tool refuses full verbatim text (125-character quote limit), so the fluoxetine SmPC "word for word" read is a set of exact fragments, not the full section.

## Errors fixed (worst first)
1. **Tranexamic acid: the NHS dose is not a heavy-period dose.** NHS prints "For adults the usual dose is 2 or 3 tablets, taken 3 times a day" under "Dosage" for every use. Only the duration ("for 4 days for heavy periods") is tied to heavy periods. The drafter called it "same use". It is relabelled as the general adult dose, a different scope. Note: NHS 3 tablets 3 times a day = 4.5 g/day, above the PIL cap of 8 tablets (4 g). max_daily_mg 4000 follows the PIL. Contraindications added from the PIL: warfarin or other clot-preventing medicines, DIC, blood in the urine, periods that are not heavy, allergy. Also added: "reduce to 2 tablets twice a day" when bleeding eases.
2. **Senna (both entries): 8 PIL "do not take" items were missing.** These were blockage or narrowing of the bowel, atony, IBD, undiagnosed pain/nausea/vomiting, rectal bleeding or blood in stools, already took a laxative, bowel change over 2 weeks, and severe dehydration. The NHS "who can and cannot take" page was cited but not in the sources. It is now opened and added, and it supports min_age 12 ("children aged 12 years and over").
3. **Misoprostol incomplete abortion 13–22 weeks: the MSF uterine-scar reduction was missing.** MSF says incomplete abortion takes the "same precautions as for missed abortion". It is added as an alternative: 200 micrograms every 6 hours after mifepristone, with close watch for rupture. Vetter B: confirm the sentence sits in this section.
4. **Misoprostol missed abortion before 13 weeks: WHO cut-off mislabelled.** WHO Rec 31 is "< 14 weeks" gestational age. Only Rec 36 (incomplete abortion) says "uterine size". WHO "at ≥ 9 weeks repeat dosing ... is more efficacious" was added, along with "we do not provide a maximum number of doses". The GAP is narrowed: no repeat interval is printed.
5. **Clindamycin adult: UNMC penicillin-allergy statement added as a disagreement.** UNMC says cefazolin is a safe option with documented penicillin allergy. UTH gives clindamycin for any penicillin allergy. Both are kept.
6. **Erythromycin child: the CDC neonatal rows were on the opened page.** These are ophthalmia/pneumonia: 50 mg/kg/day in 4 doses for 14 days, and azithromycin 20 mg/kg/day for 3 days for pneumonia. They are added as a different use and are a candidate entry. The IHPS footnote age (infants under 6 weeks) is added. **Cap search: no printed mg cap for this use** on CDC or on MSF Essential drugs (opened). MSF caps for other uses are added as labelled notes: diphtheria under 40 kg "max. 500 mg" per dose; adult 500 mg 4 times daily; severe renal impairment max 1.5 g/day. No cap was set: at 44 kg the calculator still gives 550 mg 4 times a day (2.2 g/day).
7. **Lactulose (both): SmPC label wrong.** The marketing authorisation holder read is Fresenius Kabi Austria GmbH (product text "Laevolac"), not "Esteve Pharmaceuticals". The NHS fluid wording read today is "drink plenty of fluid to stay hydrated – being hydrated also helps with constipation". The drafter's "to avoid dehydration" quote was not seen. Both are kept.
8. **Fluoxetine (both).** The SmPC is re-read in two fetches, and every dose figure matches. Exact fragments: "The recommended dose is 20 mg daily"; "Dosage should be reviewed and adjusted if necessary within 3 to 4 weeks of initiation of therapy"; "the daily dose should generally not exceed 40mg" (elderly); "The starting dose is 10 mg"; "After one to two weeks, the dose may be increased to 20 mg/day"; "Clinical trial experience with daily doses greater than 20 mg is minimal"; "Abrupt discontinuation should be avoided". Added: NHS taper "over several weeks or months"; SmPC hypersensitivity contraindication; child 9-week review; mhGAP cautions (tamoxifen, codeine, tramadol, tricyclics, antipsychotics, beta-blockers). The SmPC-only claims (epilepsy "avoid if unstable", serotonin syndrome, the tamoxifen SmPC wording) were not re-read and are marked [unverified]. The mhGAP adolescent band "12 years of age or older" is now sourced.
9. **NRT (4).** Added a lozenge mouth-ulcer contraindication (DBTH). Exactly 20 cigarettes a day falls between the lozenge rows (GAP). On the 24-hour patch, pregnant users are pointed to the 16-hour entry. DBTH prints no version number ("v1" comes from the file name). The NHS Highland "sprays ... heavy smokers" line may belong to the nasal spray row and is marked [unverified].
10. **Amoxicillin in pregnancy.** The CDC reason sentence is confirmed: "concerns regarding chlamydia persistence after exposure to penicillin-class antibiotics" (animal and in vitro studies). Added from CDC: doxycycline is contraindicated in the 2nd and 3rd trimesters, and erythromycin is no longer recommended.
11. **NOTES count.** The drafter's NOTES say 6 Verified, but the file has 5.

## Per entry
| id | Result | Status | Checked against |
|---|---|---|---|
| cefazolin_open_fracture_adult_over120kg | pass (+UNMC allergy note) | Provisional | UNMC, UTH ortho |
| clindamycin_open_fracture_adult | fixed (allergy disagreement) | Verified; confirm_condition ✓ | UNMC, UTH ortho |
| erythromycin_chlamydia_child_under45kg | fixed (neonatal rows, IHPS age, other-use caps; no cap GAP) | Provisional | CDC, MSF EssDr |
| amoxicillin_chlamydia_pregnancy | pass + CDC additions | Provisional; pregnancy_only ✓ | CDC |
| lactulose_constipation_adult | fixed (label) | Provisional | SmPC, NHS |
| lactulose_constipation_child_7to14 | fixed (label) | Provisional | SmPC, NHS |
| senna_constipation_adult | fixed (contraindications, source) | Provisional; avoid_in_pregnancy ✓ | Boots PIL, NHS ×2 |
| senna_constipation_child_12to17 | fixed (same) | Provisional; avoid_in_pregnancy ✓ | Boots PIL, NHS ×2 |
| misoprostol_incomplete_abortion_before13wk | pass | Verified; pregnancy_only ✓ | MSF ONC 2.1, WHO 36a |
| misoprostol_incomplete_abortion_13to22wk | fixed (scar alternative, WHO no-max) | Verified; pregnancy_only ✓ | MSF, WHO 36b |
| misoprostol_missed_abortion_before13wk | fixed (WHO label, repeat) | Provisional (600 vs 800 sublingual); pregnancy_only ✓ | MSF, WHO 31 |
| misoprostol_missed_abortion_13to22wk | pass (+WHO >28 wk footnote) | Verified; pregnancy_only ✓ | MSF, WHO 32 (≥14 to ≤28 wk) |
| mifepristone_missed_abortion | pass | Verified; pregnancy_only ✓ | MSF, WHO 31/32 |
| tranexamic_acid_heavy_periods | **fixed (NHS scope, contraindications)** | Provisional; avoid_in_pregnancy ✓ | Evana PIL, NHS |
| fluoxetine_depression_adult | fixed (taper, unverified marks) | Provisional; avoid_in_pregnancy ✓ | SmPC ×2, mhGAP, NHS |
| fluoxetine_depression_adolescent | fixed (12+ sourced, 9 weeks) | Provisional; avoid_in_pregnancy ✓ | SmPC ×2, mhGAP, NHS |
| nicotine_patch_24h_adult | fixed (pointer, label) | Provisional | DBTH, NHS Highland |
| nicotine_patch_16h_pregnancy | pass (label) | Provisional (no flag: also postnatal) | DBTH, NHS Highland |
| nicotine_lozenge_adult | fixed (mouth ulcers, 20/day gap) | Provisional | DBTH, NHS Highland |
| nicotine_mouth_spray_adult | fixed (Highland quote marked) | Provisional | DBTH, NHS Highland |

Status: 5 Verified, 15 Provisional, 0 Unverified (unchanged from the file). Pregnancy flags and confirm_condition were checked on all 20. All 5 miscarriage entries and amoxicillin-chlamydia are pregnancy_only. A non-pregnant request is refused (calc run).

## Pages opened (20)
Fluoxetine SmPC ×2, CDC chlamydia, NHS TXA, Evana PIL, MSF ONC 2.1, WHO abortion-care executive summary ×2, UNMC open-fracture PDF, UTH orthopaedics, lactulose SmPC, Boots senna PIL, NHS lactulose, NHS senna how-and-when, NHS senna who-can (URL from today's search), NHS fluoxetine, DBTH NRT, NHS Highland F105, mhGAP 2.0 (afro.who.int, first 100k characters), MSF Essential drugs erythromycin oral (URL from today's search). Several are stored copies dated 10-20 to 12-23.

## Open for vetter B
- Erythromycin over about 40 kg: 550 mg 4 times a day (2.2 g/day) has no printed cap. Decide whether to show the MSF adult figure as a ceiling, or keep it as a GAP. The owner rule bars a number not read for this use.
- Confirm MSF "same precautions as for missed abortion" applies to incomplete abortion 13–22 weeks (error 3).
- Re-read SmPC 4.4/4.5 for the fluoxetine items marked [unverified] (epilepsy, serotonin syndrome, tamoxifen).
- NHS Highland: check whether "Sprays are fast-acting ..." refers to the nasal or the mouth spray.
- Lactulose: the SmPC label (Fresenius Kabi/Laevolac) differs from the drafter's (Esteve). Re-check the page header.
- TXA: NHS review date passed (due 9 Mar 2026). The heavy-period dose is single-source (PIL) and stays Provisional.
- Candidate new entries: CDC neonatal chlamydia (ophthalmia/pneumonia, erythromycin and azithromycin).
- Dangers to add if sources allow: nicotine overdose signs in children (patch/lozenge kept away from children), and misoprostol in a pregnancy that may be wanted (only after confirmed fetal death or incomplete abortion).

## Sites needing approval
None. All domains used are approved.

## Sweep 1: tests that may be needed
- Erythromycin at 44 kg returns 550 mg ×4. Add a test that pins this so any cap change is deliberate.
- "incomplete abortion at 13 to 22 weeks" shows the MSF scar alternative.
- "heavy periods" with pregnant=True carries the pregnancy warning (checked in the calc run).

## Sweep 2: possible inaccuracies relied on
- Every read is a fetch-tool excerpt, and none is the full verbatim text. mhGAP was read as a paraphrase.
- The WHO executive summary prints no year, and the full guideline was not opened.
- The TXA and senna doses each come from one brand leaflet.
- The 12.5 mg/kg-per-dose erythromycin and the 4 g TXA cap are arithmetic from printed figures.
