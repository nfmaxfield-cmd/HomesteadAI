# Round 8a, first medicine vet (Vetter A), 2026-12-23

File: tools/data/staging/round8a.json (20 entries). Backup: round8a.before_vetA.json. Proposed live patch: round8a_live_patch.json (not applied). Calculator: MED_VET_8a_A_calc_run.txt (merged temp copy: 397 + 20, with the live patch applied; validate() no errors; no duplicate ids). `pytest -q homestead_tools`: 39 passed. drug_doses.json not touched. No controlled substances.
Budget: 10 of 10 WebSearches, 13 of 22 page fetches. Every domain was grepped in cards/approved_sites.txt, and every URL was fetched exactly as a search returned it.

## Errors fixed (worst first)
1. **Cefixime for gonorrhoea: CDC 800 mg is the same use, not "partner only".** CDC 2021 (guideline page and STI app) prints cefixime 800 mg single dose as the alternative when ceftriaxone is not available. MSF prints 400 mg for the same situation. The drafter labelled the 800 mg as AAFP "partner treatment only, different use". The alternative is relabelled as the same use (and EPT), with both CDC sources added. Neither dose is ranked.
2. **Syphilis routing (calculator).** Both benzathine indications started "syphilis,", so their main use was the same. A request with indication "syphilis" silently returned the early single dose, which would under-treat a late latent case (1 injection instead of 3). "late latent syphilis" matched nothing. The indications now start "early syphilis" / "late latent syphilis", and a plain "syphilis" request now returns a choice (checked in the calc run).
3. **Gentamicin open-fracture child, indication wrong.** The UTH re-read shows gentamicin is added for Type II with significant contamination (or ceftriaxone instead), and for Type III only with clindamycin in severe allergy. Type III with contamination adds penicillin. The indication is fixed and the full layout is in the warnings. Vetter B should re-check this, because the page is laid out like a table.
4. **TB child FDC: drafter said continuation counts and 3–3.9 kg 100E were unclear or single-journal.** Clin Infect Dis Table 1 also prints the continuation HR counts 1/2/3/4. Trials Table 2 prints 0.75 in all three columns at 3.0–3.9 kg, including 100E. Field notes are corrected, NOTES gap 3 is closed, and the quotes are replaced with verbatim footnotes.
5. **Missing figures added (include-all):** CID 25.0–36.9 kg adult tablet row (2 HRZE / 2 HR) on the 25 kg pointer; CDC pregnancy caution on gentamicin (different use) on the pyelonephritis entry; CDC chlamydia rows (azithromycin ranked as alternative when not pregnant, amoxicillin and erythromycin options, child rows, doxycycline contraindicated in 2nd/3rd trimester); UTH orthopaedics adult open-fracture regimen as a second publisher; Children's MN clindamycin for other uses and vancomycin; SHINE exclusions (pregnancy, premature babies under 3 months).
6. **Labels:** Children's MN revision is printed "Rev 8/24 | Exp 3/27" (revised 09/03/24), not "rev 9/24". The drafter's NOTES say 6 Verified, but the file has 5.

## Per entry
| id | Result | Status | Checked against |
|---|---|---|---|
| hrz_fdc_tb_child_3to3_9kg | fixed (notes, quotes) | Provisional | Trials T2 (2 reads) |
| hrz_fdc_tb_child_4to7_9kg / 8to11 / 12to15 / 16to24 | fixed (continuation in CID, quotes, 25 kg row) | Provisional ×4 | Trials T2, CID T1 (one trial group = one source) |
| gentamicin_pyelonephritis_pregnancy | pass + CDC caution | Provisional (pregnancy_only ✓) | MSF ONC, CDC gonorrhoea |
| benzathine_benzylpenicillin_syphilis_early | fixed (routing) | Verified | MSF ONC, AAFP |
| benzathine_benzylpenicillin_syphilis_late_latent | fixed (routing); weekly frequency OK | Verified | MSF ONC, AAFP |
| azithromycin_chlamydia_adult | pass + CDC added | Verified | MSF CG, CDC, AAFP |
| doxycycline_chlamydia_adult | pass + CDC added | Verified (avoid_in_pregnancy ✓, CDC CI 2nd/3rd trimester) | MSF CG, CDC, AAFP |
| cefixime_gonorrhoea_adult | **fixed (same-use conflict)** | Provisional | MSF CG, MSF ONC, CDC ×2, AAFP |
| metronidazole_trichomoniasis_adult | pass | Provisional | MSF CG, AAFP |
| metronidazole_bacterial_vaginosis_adult | pass + vaginal wording | Provisional | MSF CG, AAFP |
| cefazolin_open_fracture_child | pass | Verified | Children's MN, UTH |
| cefazolin_open_fracture_adult | pass + 2nd source | Provisional (2 g is two-source; 3 g >120 kg is UNMC only) | UNMC, UTH ortho |
| cefalexin_open_fracture_child | pass | Provisional | Children's MN |
| ceftriaxone_open_fracture_type3_child | pass + text | Provisional | UTH |
| ceftriaxone_open_fracture_type3_adult | pass + 2nd source, duration conflict kept | Provisional | UNMC, UTH ortho |
| gentamicin_open_fracture_contaminated_child | **fixed (indication)** | Provisional | UTH |
| clindamycin_open_fracture_child | pass + text | Provisional | UTH, Children's MN (other uses) |

Status: 5 Verified, 15 Provisional, 0 Unverified (unchanged). Pregnancy flags: checked on all 20. No new flag is needed. The metronidazole entries have no flag because no opened page restricts them, and their pregnancy warning says so. The open-fracture adult entries have no pregnancy data on the opened pages.

## Live patch (round8a_live_patch.json, 12 patches, not applied)
- **All 7 adult HRZE/HR entries:** add a warning and seek_help pointer to the 5 child band ids. In the calc run, a 14 kg and a 22 kg child asking "HRZE fixed-dose combination" with indication "tuberculosis intensive phase" are still refused, but the refusal now carries the pointer (calc run: `child-pointer ... True`).
- **4 of them (30–34 / 35–39 intensive, 30–34 / 35–54 continuation):** add the CID 25.0–36.9 kg row as a disagreement. It agrees with MSF/PIH at 30–34.9 kg and differs at 35–36.9 kg (CID 2, MSF/PIH 2½ intensive and 3 continuation).
- **ceftriaxone_gonorrhoea_adult:** the MSF ONC 250 mg in pregnancy is verified on the page. Proposed additions: an alternative for "MSF ONC: pregnant woman" (250 mg), an alternative for "CDC: 150 kg and over" (1 g), a disagreement listing all four sources (MSF ONC 250; MSF CG/EssDr 500; CDC 500 including pregnancy; AAFP 500 and 1 g at "≥ 331 lb"), 5 sources, and a co-treatment and allergy warning. With 500 mg now from MSF and CDC, the entry is a candidate for Verified after vetter B.

## Pages opened (13)
Trials 2018 Table 2 on PMC (×2), CID 2022 on PMC, MSF ONC 4.2, MSF CG abnormal vaginal discharge, AAFP 2022 p553, CDC chlamydia guideline, CDC gonorrhoea guideline (paraphrase), CDC STI app gonorrhoea (verbatim), UNMC PDF, Children's MN PDF, UTH paediatric consensus, UTH orthopaedics open-fracture guideline.
Copies: both TB journals were read as PMC copies. Their original publishers (BioMed Central trialsjournal; Oxford University Press) are not approved, so the quotes carry "[unverified: copy on library/other site - owner rule pending]".

## Open for vetter B
- Open the CDC syphilis, trichomoniasis and BV pages; no search returned them within budget. The syphilis entries stay Verified on MSF + AAFP, which are different publishers, but AAFP restates CDC.
- Re-check the UTH gentamicin layout (error 3).
- Decide whether to split the cefazolin adult 3 g >120 kg step, so that the 2 g band can be Verified.
- Chlamydia child rows: CDC prints "≥ 8 years: azithromycin 1 g" with no weight, and "< 45 kg: erythromycin". The alternative starts at 45 kg for every age (writer choice). This is kept, and the CDC rows are in the warnings.
- The 25–29.9 kg TB tablet entry could now be drafted from CID (2 HRZE / 2 HR), single source.
- New candidate entries: adult clindamycin 900 mg IV q8h for open fracture (UNMC + UTH ortho, which agree); CDC chlamydia amoxicillin in pregnancy; erythromycin for children under 45 kg.
- Calculator: the "Only covers weight under 4 kg" message at 25–29.9 kg is confusing (code); "syphilis in pregnancy" matches nothing.

## Sites needing approval
None needed. Not approved and not opened: trialsjournal.biomedcentral.com and academic.oup.com (originals of the two PMC copies).

## Sweep 1: new tests that may be needed
A test that a plain "syphilis" request returns `choose`, a test that a child under the HRZE name gets the pointer (after the patch), and a test that ceftriaxone_gonorrhoea_adult at 160 kg shows the 1 g alternative.

## Sweep 2: possible inaccuracies relied on
All reads are fetch-tool summaries. The CDC gonorrhoea guideline page was a paraphrase (the STI app read was verbatim). Several pages came from stored copies (dated 12-05 to 12-23). The UTH pages are table-like layouts read as text. The AAFP "≥ 331 lb" was read without a kg figure; 150 kg comes from CDC.
