# Dose-table round 8a: drafter notes (2026-12-23)

Output: tools/data/staging/round8a.json (20 entries, built by round8a_build.py). Calculator run on a merged temp copy (live 397 + 20 = 417; 13 test people + name-routing checks): round8a_calc_run.txt. validate(): no errors; no duplicate ids. `pytest -q homestead_tools`: 38 passed. drug_doses.json not touched. No controlled substances.
Budget: 7 of 12 WebSearches; 12 of 20 page fetches (one redirect and one dropped answer counted). Every domain grepped in cards/approved_sites.txt before fetching; every URL fetched as returned by a search. Every read is a fetch-tool summary with short quotes, not raw text.

## Pages opened
| Key | Page | Tier |
|---|---|---|
| trials | PMC5909210 Table 2 (Trials 2018;19:237, SHINE protocol), 2 reads | 1 |
| cid | PMC9155615 (Clin Infect Dis 2021/2022, SHINE PK), Table 1 - paraphrase only | 1 |
| (no use) | tbksp.who.int node/3053 Annex 4 - DS-TB table is an image | - |
| onc | MSF Essential obstetric and newborn care 4.2 Bacterial infections | 1 |
| cgvd | MSF Clinical guidelines, Abnormal vaginal discharge | 1 |
| aafp | AAFP 2022, STIs: Updated Guideline From the CDC | 2 |
| unmc | UNMC/Nebraska Medicine, Antibiotic Prophylaxis in Open Fractures | 2 |
| cmn | Children's Minnesota, Antibiotic Prophylaxis in Patients with Open Fractures (rev 9/24) | 2 |
| uth | UTHealth Houston, Consensus on antibiotics in paediatric orthopaedic trauma | 2 |

## Entries (6 Verified, 14 Provisional)
| id | Status | Note |
|---|---|---|
| hrz_fdc_tb_child_3to3_9kg / _4to7_9kg / _8to11_9kg / _12to15_9kg / _16to24_9kg | Provisional | 0.75 / 1 / 2 / 3 / 4 tablets, both phases (H50/R75/Z150 intensive + E100 where used; H50/R75 continuation). The 4–24.9 kg intensive counts are in both journals, but both come from the SHINE group. Continuation counts and 3–3.9 kg are from Trials only. |
| gentamicin_pyelonephritis_pregnancy (pregnancy_only) | Provisional | MSF ONC: 5 mg/kg once daily for the first 3 days, with ceftriaxone 1 g. Full regimen in warnings. One source. |
| benzathine_benzylpenicillin_syphilis_early | Verified | 2.4 MIU IM once (MSF ONC + AAFP/CDC) |
| benzathine_benzylpenicillin_syphilis_late_latent | Verified | 2.4 MIU IM weekly × 3 (MSF ONC + AAFP/CDC) |
| azithromycin_chlamydia_adult | Verified | 1 g once, including pregnancy (MSF CG + AAFP). Child ≥45 kg alternative covers_outside_main (AAFP only). |
| doxycycline_chlamydia_adult (avoid_in_pregnancy) | Verified | 100 mg twice daily × 7 days (MSF CG + AAFP). Child ≥8 y alternative (AAFP only). |
| cefixime_gonorrhoea_adult | Provisional | MSF 400 mg once (CG + ONC = one publisher). AAFP 800 mg is for partner treatment only (a different use; kept). |
| metronidazole_trichomoniasis_adult | Provisional | MSF 2 g once vs AAFP women 500 mg twice daily × 7 days (men 2 g). Both kept. |
| metronidazole_bacterial_vaginosis_adult | Provisional | MSF 2 g once vs AAFP 500 mg twice daily × 7 days. Both kept, plus the vaginal options (text only). |
| cefazolin_open_fracture_child | Verified | 30 mg/kg every 8 h, max 2000 mg, 24 h (Children's MN + UTH) |
| cefazolin_open_fracture_adult | Provisional | 2 g every 8 h (3 g >120 kg), 24 h (UNMC) |
| cefalexin_open_fracture_child (oral) | Provisional | 30 mg/kg every 8 h, max 1250 mg (Children's MN) |
| ceftriaxone_open_fracture_type3_child | Provisional | 50 mg/kg every 12 h, max 2000 mg (UTH) |
| ceftriaxone_open_fracture_type3_adult | Provisional | 2 g every 24 h (+ metronidazole 500 mg every 8 h if soil/faecal) (UNMC) |
| gentamicin_open_fracture_contaminated_child | Provisional | 2.5 mg/kg every 8 h, no max printed (UTH) |
| clindamycin_open_fracture_child | Provisional | 10 mg/kg every 8 h, max 900 mg (UTH). Children's MN prints the same dose for a different use. |

The Verified marks are writer judgement: two different publishers, both opened, printing the same dose. Vetters re-check them. The AAFP page is a summary of CDC, and the "two" open-fracture sources are hospital and medical-school guidelines (Tier 2).

## Conflicts kept (none dropped)
- **Metronidazole, trichomoniasis and BV:** MSF 2 g once vs AAFP/CDC 500 mg twice daily × 7 days. Same use. Neither is ranked: 2 g against 7 g in total is not a stricter/looser pair.
- **Cefixime:** MSF 400 mg for the patient vs AAFP 800 mg for partners. Labelled as different uses.
- **Ceftriaxone for gonorrhoea, for the LIVE entry:** MSF ONC prints 250 mg in pregnancy, MSF CG and AAFP print 500 mg, and AAFP prints 1 g at 150 kg or more. Flagged as an amendment to ceftriaxone_gonorrhoea_adult; not changed here.
- **Clindamycin vs vancomycin** as the severe-allergy choice (UTH vs Children's MN): both shown.
- **Cefazolin 3 g weight step:** UNMC >120 kg (adult open fracture) vs UTH >100 kg (child closed fracture). Labelled as different uses.
- **UNMC standing-water duration:** the text and Table 1 differ. Both shown.
- **CID tablet label:** 50/75/150 in the table vs 75/50/150 in the text. This is letter order (R/H/Z), so vetters check.

## Calculator findings for the lead/vetters
- A child request under the name "HRZE fixed-dose combination" or "HR fixed-dose combination", with no indication, returns `choose`, which lists the adult tablet ids and the new child entries. That works. With indication "tuberculosis intensive phase", the live 30 kg+ entries win the match. The child is then refused with "No vetted dose covers this person" (the sibling pointer needs the same name), so the text pointer in the live warnings is the only route. A code fix, or adding the child ids to the live warnings, would help.
- 25–29.9 kg: there is no tablet entry, by design (see gaps). The refusal names the first entry's limit ("under 4 kg"), which is confusing. Its warnings carry the pointer to the single-drug entries.
- "once a week" (late latent syphilis) is read as once a day by the frequency parser. The dose is text only, so no arithmetic goes wrong, but the parser should learn "week".
- At 3.5 kg, 2 months: 0.75 tablet works. A newborn is refused (newborn_ok false, a writer choice).

## Gaps
1. **TB 25 to under 30 kg tablets.** The sources say only "adult formulation and doses", and no count was read. Use the single-drug entries.
2. **WHO TB child table.** tbksp node/2145 and node/3053 are images, and MSF Appendix 13 is still garbled. A second, independent source for the continuation phase and the 3–3.9 kg band is still needed.
3. **Ethambutol at 3–3.9 kg:** the read says "0.75 in each phase". Whether the 100E column prints 0.75 is not clear.
4. **Pregnancy BV/trichomoniasis:** neither page gives a pregnancy-specific schedule.
5. **Newborn syphilis:** MSF ONC defers this to chapter 10, which was not opened.
6. **Adolescent STI doses:** adults are 18+ by writer choice. Children are covered only through the AAFP alternatives.
7. **Open fractures:** there is no adult oral option, no adult clindamycin entry (UNMC 900 mg every 8 h is text only), and vancomycin, piperacillin-tazobactam, penicillin and levofloxacin were not drafted. No MSF/ICRC page was opened (budget).
8. **Not reached (entry cap of 20):** ORS for heat illness, the IMCI Plan A amendment, riboflavin, tinidazole for trichomoniasis/BV, erythromycin for chlamydia and syphilis in pregnancy, and ceftriaxone/cefixime/amoxicillin-clavulanate for pyelonephritis in pregnancy. MSF ONC doses for the last group are quoted in the gentamicin entry's warnings and source.

## Chosen numbers (a source would settle each; a design of experiment would not help)
- The STI entries use min_age 18, and the pregnancy-only entry uses min_age 12 (the convention).
- The open-fracture child entries use age edges 0.083 / 17.99.
- The azithromycin child alternative is set at 45 kg for all ages. This is stricter than the AAFP "8 years and over" line.
- TB newborn_ok is false.
- The TB entries merge both phases into one entry per band.

## Sites needing approval
None new. trialsjournal.biomedcentral.com (the Trials journal copy of the same table) is not approved. The PMC copy was used instead.

## Sweep 1: new tests that may now be needed
- TB weight edges: 3.99 / 4.0, 7.99 / 8.0, 24.99 / 25 kg (the last should refuse with a pointer).
- A child request for the HRZE name, with indication "intensive phase", should reach the child entry once the pointer is fixed.
- The parser should read "once a week" as weekly.
- Gentamicin in pregnancy at 100 kg gives 500 mg, with no cap printed.

## Sweep 2: possible inaccuracies relied on
- Every quote is a fetch-tool summary. The CID read is a paraphrase.
- The two TB journals are not independent (same trial group).
- AAFP is a secondary summary of CDC. The CDC pages themselves were not opened.
- The cross-references to live entries (gentamicin toxicity, metronidazole alcohol and pregnancy lines, MSF TB regimen text) were not re-opened this round.
