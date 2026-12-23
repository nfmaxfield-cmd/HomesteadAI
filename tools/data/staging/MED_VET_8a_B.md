# Round 8a, second medicine vet (Vetter B), 2026-12-23

Files: tools/data/staging/round8a.json (now 21 entries, after one split), backup round8a.before_vetB.json. round8a_live_patch.json (12 patches, edited), backup round8a_live_patch.before_vetB.json. Calculator: MED_VET_8a_B_calc_run.txt (temp copy: 397 live + 21, patch applied; validate() no errors; no duplicate ids). `pytest -q homestead_tools`: 39 passed. drug_doses.json not touched. No controlled substances.
Budget: 4 of 12 WebSearches, 22 of 22 page fetch attempts (2 were rate-limited and 1 answer was dropped). Every domain was grepped in cards/approved_sites.txt, and every URL was either returned by a search or already recorded in the files.

## Errors fixed (worst first)
1. **Gentamicin open fracture, child: the indication was still wrong after Vetter A.** I re-read UTH twice, the second time asking only about the column layout. Gentamicin 2.5 mg/kg every 8 hours ("or ceftriaxone") is printed only in the **second-line (severe penicillin/cephalosporin allergy) column**, after clindamycin. It applies to Type II with significant contamination and to all Type III. Vetter A's indication made it look like a first-line add-on for contaminated Type II. First-line for contamination is penicillin. The indication now reads "...in severe penicillin or cephalosporin allergy, added to clindamycin: type II with significant contamination, or type III". The drafter's quote ("Type II or III with significant contamination") is annotated as wrong. I added a note that "or ceftriaxone" sits inside a cephalosporin-allergy column, plus a pregnancy caution. The clindamycin entry now points to gentamicin.
2. **Azithromycin for chlamydia in children: a printed CDC row had been dropped.** CDC prints "≥45 kg and <8 years" and, separately, "≥8 years" with no weight. The single alternative used a 45 kg floor for every age, which was a writer choice. It is now split into (a) under 8 years and 45 kg or more, and (b) 8–17 years at any weight. Option (b) carries the arithmetic that 1 g is 40 mg/kg at 25 kg and points to the CDC under-45 kg erythromycin row. The overlap between those two CDC rows is recorded as a disagreement.
3. **Metronidazole and alcohol: the sources conflict, and only one side was shown.** The cards said "no alcohol for 48 h" (live cross-reference). The CDC BV page says refraining is unnecessary. Both are now shown with a note.
4. **Metronidazole in pregnancy and breastfeeding:** "no opened page addresses it" was out of date. CDC trichomoniasis and BV pages say low risk, treat symptomatic pregnant women, avoid tinidazole, and defer breastfeeding 12–24 h (72 h after tinidazole). Added a CDC alternative for BV in pregnancy: 250 mg three times a day. Its course length was not printed, so it is marked as a GAP.
5. **Include-all additions:** CDC trichomoniasis failure regimens (women not re-exposed: 2 g once daily for 7 days; men: 500 mg 2 times daily for 7 days); the fact that CDC prints no 2 g single dose for BV, as a disagreement with MSF; other CDC BV options; CDC gentamicin-in-pregnancy line now verbatim (it was a paraphrase); CDC doxycycline line verbatim (2nd/3rd trimester) plus levofloxacin; TB child band note that the MSF/PIH child table read as garbled (4 tablets at 16–22 kg in MSF vs 16.0–24.9 kg in Trials/CID).
6. **Cefazolin adult split (Vetter A open item, resolved).** The new entry `cefazolin_open_fracture_adult_over120kg` holds 3 g every 8 hours (UNMC only, Provisional). The main entry is now under 120 kg, 2 g every 8 hours (UNMC + UTH orthopaedics, two publishers, both opened), status **Verified**. Boundary choice: exactly 120.0 kg routes to the 3 g entry, because the calculator treats the maximum as "under". UNMC prints ">120 kg", so the literal reading at exactly 120 kg is 2 g. This is logged on both entries.

## Per entry
| id | Result | Status | Pages I opened |
|---|---|---|---|
| hrz_fdc_tb_child_3to3_9kg | pass (+MSF garbled note) | Provisional | Trials T2, Trials article (exclusions), MSF/PIH node/1205 |
| hrz_fdc_tb_child_4to7_9kg / 8to11 / 12to15 / 16to24 | pass (+MSF note, 16–22 vs 16–24.9) | Provisional ×4 | Trials T2, CID T1, Trials article, MSF/PIH |
| gentamicin_pyelonephritis_pregnancy | pass; CDC caution now verbatim; pregnancy_only ✓ | Provisional | MSF ONC 4.2, CDC gonorrhoea |
| benzathine_…_syphilis_early | pass; CDC pocket guide added | Verified (MSF + CDC opened) | MSF ONC, CDC pocket guide, AAFP |
| benzathine_…_syphilis_late_latent | pass; CDC "7.2 MU as 3 × 2.4 MU at 1-week intervals" | Verified | same |
| azithromycin_chlamydia_adult | **fixed** (child rows) | Verified (adult) | MSF CG, MSF ONC, CDC chlamydia, CDC pocket, AAFP |
| doxycycline_chlamydia_adult | pass; avoid_in_pregnancy ✓ | Verified | MSF CG, CDC chlamydia, CDC pocket, AAFP |
| cefixime_gonorrhoea_adult | pass (A's same-use fix confirmed: CDC 800 verbatim) | Provisional | MSF CG, MSF ONC, CDC gonorrhoea, CDC pocket, AAFP |
| metronidazole_trichomoniasis_adult | **fixed** (pregnancy, alcohol, failure regimens) | Provisional | MSF CG, CDC trichomoniasis, CDC pocket, AAFP |
| metronidazole_bacterial_vaginosis_adult | **fixed** (pregnancy, alcohol, no-2-g disagreement) | Provisional | MSF CG, CDC BV, CDC pocket, AAFP |
| cefazolin_open_fracture_child | pass | Verified | Children's MN, UTH paeds |
| cefazolin_open_fracture_adult | **split**, 2 g under 120 kg | **Verified** (was Provisional) | UNMC, UTH ortho |
| cefazolin_open_fracture_adult_over120kg (new) | new from split | Provisional | UNMC |
| cefalexin_open_fracture_child | pass | Provisional | Children's MN |
| ceftriaxone_open_fracture_type3_child | pass | Provisional | UTH paeds |
| ceftriaxone_open_fracture_type3_adult | pass (number of doses differs, kept) | Provisional | UNMC, UTH ortho |
| gentamicin_open_fracture_contaminated_child | **fixed** (indication, quote, pregnancy caution) | Provisional | UTH paeds ×2 |
| clindamycin_open_fracture_child | pass (+gentamicin pointer) | Provisional | UTH paeds, Children's MN |

Status: 6 Verified, 15 Provisional, 0 Unverified (21 entries). Pregnancy flags were checked on all 21. pregnancy_only (gentamicin pyelonephritis) and avoid_in_pregnancy (doxycycline) are correct. Metronidazole gets no flag (CDC: low risk, treat). Gentamicin child gets a caution warning, not a flag. The adult fracture pages have no pregnancy data (GAP).
**Fit to merge (entries): yes.** The lead should add the new id `cefazolin_open_fracture_adult_over120kg` (21 entries, not 20).

## Live patch (12 patches)
| patch | Result |
|---|---|
| Child pointer on 7 adult HRZE/HR entries | **fixed**: "use the single-drug child entries listed above" referred back to text that may not exist. It now names isoniazid_tb_child_under30kg, rifampicin_tb_child_under30kg, pyrazinamide_tb_child_under30kg and ethambutol_tb (all live) plus the CID 25.0–36.9 kg row. Calc: pointer present for 14 kg and 22 kg children. |
| CID 25.0–36.9 kg disagreement on 4 entries | pass. CID row re-read (2/2) matches. MSF/PIH intensive 30–34: 2, 35–39: 2½ match. The MSF continuation 30–34/35–39 rows read as poorly aligned, which is noted; the live values stand. |
| ceftriaxone_gonorrhoea_adult include-all | pass. MSF ONC 250 mg, MSF CG 500, MSF EssDr 500 at 45 kg+ ("Pregnancy: no contra-indication", added), CDC 500 <150 kg / 1 g ≥150 kg / 500 in pregnancy (quote now verbatim, replacing the paraphrase), AAFP 331 lb/150 kg all match. The 45 kg floor on the MSF ONC pregnancy alternative is carried over from the live band (writer choice, noted). **Status stays Provisional:** there is a same-use pregnancy conflict (250 vs 500), and the 250 mg and 1 g alternatives each have one publisher. |
**Fit to merge (patch): yes.** Apply it with the entries.

## Pages opened (19 read, 3 failed)
CDC: trichomoniasis, BV, pocket guide PDF, gonorrhoea adults, chlamydia. MSF: ONC 4.2, CG abnormal vaginal discharge, EssDr ceftriaxone, TB guideline node/1205. AAFP 2022 p553. PMC: Trials T2, Trials article, CID (1 answer dropped, then read). Children's MN PDF. UTH paediatric consensus (×2). UNMC PDF. UTH orthopaedics. Failed: NCBI Bookshelf WHO NBK579377 (rate-limited twice by the fetch service, not the site).

## Open for the lead
- The TB child bands could become Verified from a clean WHO table. WHO consolidated guideline on NCBI Bookshelf, NBK579377 (returned by search; ncbi.nlm.nih.gov is approved) is the next try.
- Candidate entries still undrafted: adult clindamycin 900 mg IV q8h for open fracture (UNMC + UTH ortho agree, so it would be Verified); erythromycin for chlamydia in children under 45 kg (CDC); amoxicillin for chlamydia in pregnancy (CDC); 25–29.9 kg TB adult-tablet entry (CID only).
- ceftriaxone_gonorrhoea_adult can only become Verified if the 1 g ≥150 kg step and the pregnancy row are split out (lead decision).
- Calculator: a plain "gentamicin, open fracture" request returns the allergy add-on dose without asking about allergy (the indication text says so, but there is no choose step).

## Sites needing approval
None.

## Sweep 1: new tests that may be needed
120.0 kg cefazolin routing (goes to 3 g); azithromycin for a 10 y 30 kg child returns the 8+ alternative; "syphilis" returns choose; HRZE-name child request carries the pointer.

## Sweep 2: possible inaccuracies relied on
All reads are fetch-tool summaries (stored copies dated 10-26 to 12-23). The UTH layout comes from a model's description of a table. MSF/PIH TB tables are garbled in text. The CDC pocket guide's 150 kg footnote sits under the epididymitis table (the gonorrhoea page states it clearly). The 120 kg boundary and the 45 kg floor on the pregnancy row are chosen numbers, not derived. A design of experiment would not help with either; they follow the source wording.
