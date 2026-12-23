# Round 9, second medicine vet (Vetter B), 2026-12-23

Files: tools/data/staging/round9.json (18 entries) and round9_live_patch.json (3 patches). Backups: round9.before_vetB.json, round9_live_patch.before_vetB.json. Edit script: /home/claude/scratch/r9vB/edit.py. Calculator: MED_VET_9_B_calc_run.txt (temp copy 432 live + 18 with the live patch applied; validate() no errors; no duplicate ids; 27 test people per entry, including new 31.0 kg and 150.0 kg edge cases, plus 50 routing checks). `python3 -m pytest -q homestead_tools test_lint.py`: 49 passed. drug_doses.json not touched. **Not merged.** No controlled substances.
Budget: 0 of 10 WebSearches and 20 of 20 page fetches. Every domain was grepped in cards/approved_sites.txt (medicines.org.uk, nice.org.uk, nhs.uk, cdc.gov, who.int, medicalguidelines.msf.org). URLs were fetched exactly as already recorded in the entries, the live table or the patch. All reads are fetch-tool excerpts; mostly short exact quotes, and paraphrase is marked where it occurred: Zentiva second read and MSF neonatal conjunctivitis, both number-keeping.

## Errors fixed (worst first)
1. **Epididymitis torsion gate (3 entries).** The gate said "a surgical emergency needing help within hours (CDC)". CDC prints no hour figure. It prints "a surgical emergency" and "immediate referral to a urologist for evaluation for testicular torsion is vital". All three gates are reworded to the printed text.
2. **Loperamide pregnancy wording (both entries).** The re-read SmPC 4.6 prints "it is not advisable to administer loperamide 2 mg Capsules in pregnancy." The writer's "Safety in human pregnancy has not been established" and "especially the first trimester" were not in the re-read, so they are now marked [unverified]. The verbatim line is added. avoid_in_pregnancy is unchanged (true).
3. **Chronic loperamide still carried the writer's unverified breast-milk quote.** Vetter A had fixed this only on the 12+ entry. The quote is removed from both entries after it was absent from two re-reads, and the verbatim "not recommended during breast-feeding" takes its place. The Flamingo SmPC is now listed as a caution-only source on the chronic entry, with its 4.4 warning "should not be used for prolonged periods until the underlying cause of the diarrhoea has been investigated". The SmPC prints no chronic dose, so 16 mg remains from NHS only.
4. **Loperamide "some fatal" is resolved as supported.** SmPC 4.4 prints "Some cases had a fatal outcome" and 4.9 prints "Fatal cases have also been reported". This is on both entries.
5. **Calcium carbonate "between meals for heartburn".** This was not in the re-read, which says "preferably to be taken one hour after meals and before going to bed". It is marked [unverified] in frequency and fixed_dose and was not removed. All the numbers agree.
6. Ceftriaxone ≥150 kg quote corrected to the printed wording: "For persons weighing ≥150 kg, 1 g of ceftriaxone should be administered."
7. Omeprazole ×3:
   - "Swallow capsules whole (writer note, not read)" is now NHS-supported: "do not chew or crush capsules or tablets labelled 'enteric coated' or 'gastro resistant'".
   - The SmPC fracture figure "10–40%" is added.
   - The B&B regimen note is now verbatim.
8. Amoxicillin: the clarithromycin SmPC is added as a source. It is the second publisher for the dose and was not listed. The single-source parts of fixed_dose are labelled: regimen c for amoxicillin, the 250 mg regimen b for clarithromycin.

## Status changes
- **amoxicillin_h_pylori_adult: Provisional → Verified.** Brown & Burk clarithromycin SmPC 4.2, read verbatim, prints "Clarithromycin (500mg) twice daily and omeprazole 20mg daily should be given with amoxicillin 1000mg twice daily". This agrees with Zentiva omeprazole SmPC regimen a (amoxicillin 1,000 mg + clarithromycin 500 mg twice daily). Duration: Zentiva "one week" and NICE "7-day". B&B "6 to 14 days" contains 7.
- **clarithromycin_h_pylori_adult: Provisional → Verified**, on the same two publishers.
- **Conflict kept:** B&B pairs these doses with omeprazole "40mg daily" or "20mg daily", and also prints lansoprazole regimens. Zentiva and NICE give a twice-daily PPI. This is the same use with a different PPI frequency, and both are kept in disagreements.

Totals: **8 Verified, 10 Provisional, 0 Unverified.**

## Per entry
| id | Result | Status | Opened (vetter B) | Fit to merge |
|---|---|---|---|---|
| loperamide_diarrhoea_12plus | fixed (2, 4) | Verified | NHS how/when, NHS who-can, Flamingo SmPC | yes |
| loperamide_chronic_diarrhoea_adult | fixed (2, 3, 4) | Provisional | same | yes |
| calcium_carbonate_antacid_12plus | fixed (5) | Provisional | Rennie SmPC, NICE recs | yes |
| omeprazole_heartburn_reflux_adult | fixed (7) | Verified | Zentiva SmPC ×2, NICE App A, NICE recs, NHS omeprazole | yes |
| omeprazole_peptic_ulcer_adult | fixed (7) | Verified | same | yes |
| omeprazole_h_pylori_adult | fixed (7) | Verified | same + B&B SmPC | yes |
| amoxicillin_h_pylori_adult | fixed (8), upgraded | Verified | Zentiva, B&B, NICE recs | yes |
| clarithromycin_h_pylori_adult | upgraded | Verified | Zentiva, B&B, NICE recs | yes |
| metronidazole_h_pylori_adult | pass | Provisional | Zentiva, Milpharm SmPC, NICE recs | yes |
| erythromycin_chlamydia_newborn_infant | pass | Provisional | CDC chlamydia, MSF neonatal conj. | yes |
| azithromycin_chlamydia_newborn_infant | pass | Provisional | same | yes |
| ceftriaxone_neonatal_conjunctivitis | pass | Provisional | MSF neonatal conj. | yes |
| azithromycin_trachoma | pass | Verified | WHO Q&A, MSF trachoma | yes |
| tetracycline_eye_trachoma | pass | Verified | same | yes |
| erythromycin_trachoma | pass | Provisional | MSF trachoma | yes |
| ceftriaxone_epididymitis_adult | fixed (1, 6) | Provisional | CDC epididymitis | yes |
| doxycycline_epididymitis_adult | fixed (1) | Provisional | CDC epididymitis | yes |
| levofloxacin_epididymitis_adult | fixed (1) | Provisional | CDC epididymitis, Ipca SmPC | yes |

## Gates, flags and edges
- **Pregnancy flags, all checked against what I read:**
  - Set on loperamide ×2, clarithromycin ("not advised without carefully weighing the benefits against risk"), metronidazole ("should not be given during pregnancy ... unless the physician considers it essential") and levofloxacin (4.3 "during pregnancy", "in breast-feeding women"). The calculator prints PREGNANCY WARNING on all five.
  - Not set on omeprazole ("can be used during pregnancy"), calcium carbonate (SmPC allows it for up to 2 weeks), the newborn entries and trachoma (no wording on either page; GAP).
  - Not set on doxycycline_epididymitis: the use is male-only, but most live doxycycline entries set the flag. Set it for consistency when a doxycycline pregnancy page is re-opened; I had no fetch budget left.
  - Amoxicillin: no opened page speaks to pregnancy (GAP).
- **confirm_condition gates:**
  - The H. pylori, epididymitis and loperamide 12+ entries return CONFIRM without the id.
  - Chronic loperamide passes by keyword ("long-lasting diarrhoea"), so its question is not shown. This is calculator design and was noted by A.
  - "H. pylori tested positive" refuses every H. pylori medicine. This is a known calculator limitation.
- **Edges.** In the calculator, max_weight is exclusive and min_weight inclusive:
  - Omeprazole child: 20.0 kg gets 10 mg.
  - Amoxicillin: 31.0 kg and 40.0 kg get 750 mg; 40.5 kg gets 1 g.
  - Ceftriaxone: 150.0 kg gets 1 g (matches "≥150"), 149.9 kg gets 500 mg.
  - The 30–31 kg band inside 15–30 is a writer adaptation: 25 mg/kg at 30.9 kg is about 773 mg, against 750 mg in the next band.
  - Newborn max_age 0.25 matches CDC "1–3 months"; 0.077 matches MSF's "first 28 days".
  - Epididymitis 18+ is a writer choice. CDC says "men", and the levofloxacin SmPC excludes "growing adolescents".

## Live patch (round9_live_patch.json): all 3 pass, fit to merge: yes
- iron_anaemia_adult: I re-opened MSF ferrous salts and the Fersamal 140mg/5ml SmPC (Mercury Pharmaceuticals, rev. 23/07/2026).
  - MSF agrees word for word: the drug list, "Administer each drug at least 2 hours apart", the meals line and vitamin C.
  - Fersamal agrees: the 4.5 lists, the 2-hour gap printed only for levothyroxine, tetracycline, and the cholestyramine/tea/eggs/milk line.
  - The calculator shows the warnings on the entry.
- ciprofloxacin_cholera and ciprofloxacin_cholera_adult: I re-opened MSF ciprofloxacin oral (September 2023). It prints "2 hours before or 4 hours after antacids", "iron salts, calcium, zinc sulfate: take 2 hours apart", the crystalluria line, and the pregnancy and breast-feeding lines. They agree.

## Pages opened (20)
| Page | Fetches |
|---|---|
| Zentiva omeprazole SmPC 15127 | 2 |
| B&B clarithromycin SmPC 10641 | 1 |
| Milpharm metronidazole SmPC 12817 | 1 |
| Ipca levofloxacin SmPC 12153 | 1 |
| NHS loperamide how/when | 1 |
| NHS loperamide who-can | 1 |
| Flamingo loperamide SmPC 13500 | 1 |
| Rennie SmPC 13863 | 1 |
| CDC chlamydia | 1 |
| MSF neonatal conjunctivitis | 1 |
| CDC epididymitis | 1 |
| WHO trachoma Q&A | 1 |
| MSF trachoma | 1 |
| MSF ferrous salts | 1 |
| Fersamal SmPC 2822 | 1 |
| MSF ciprofloxacin oral | 1 |
| NICE CG184 App A | 1 |
| NICE CG184 recs | 1 |
| NHS omeprazole how/when | 1 |

## Candidates (not added: no new entries this round)
- Split erythromycin newborn into an eye entry and a pneumonia entry:
  - The eye dose has two agreeing publishers, CDC (50 mg/kg/day ÷ 4, 14 days) and MSF (12.5 mg/kg × 4, 14 days), and could be Verified.
  - Pneumonia stays CDC only.
- Metronidazole child H. pylori: "20 mg/kg/day not to exceed 500 mg twice daily for 7 – 14 days" (Milpharm, single source).
- Levofloxacin renal bands. The 500 mg/24 h column reads: CrCl 50–20, 500 mg then 250 mg/24 h; 19–10 and <10, 500 mg then 125 mg/24 h. The table text was garbled, so these need a clean re-read before entry.
- Child omeprazole H. pylori band (SmPC 15–30 kg 10 mg; 31–40 and >40 kg 20 mg).

## Not re-read by me
- loperamide 4.9 text beyond the fatal and Brugada lines
- CDC "followed for IHPS signs" quote
- clarithromycin 4.4 "first three months" and the miscarriage lines (the page has miscarriage sentences; I did not get them verbatim)
- Rennie sugar-intolerance line

## Sites needing approval
None.

## Sweep 1: new tests that may be needed
- Pin ceftriaxone_epididymitis at 150.0 kg → 1 g, and at 149.9 kg → 500 mg.
- Pin amoxicillin at 31.0 kg → 750 mg.
- Pin the epididymitis gate text so it contains "immediate referral" and not "within hours".
- Pin loperamide_chronic_diarrhoea_adult listing the SmPC source.

## Sweep 2: possible inaccuracies relied on
- **Fetch-tool excerpts, not raw text.**
  - Zentiva's second read, MSF neonatal conjunctivitis and Fersamal's 4.5 list were paraphrases that kept the numbers.
  - The Verified upgrades rest on B&B lines that came back as exact short quotes.
- **Stored copies.** Several pages were served as stored copies dated Oct–Dec 2026. Labels were updated where the date was given.
- **Chosen numbers, unchanged.** max_age 0.25 and 0.077, weight edges 20.01 / 31 / 40.01 / 150, and min_age 18. These are source-reading boundaries; a design of experiment would not help.
