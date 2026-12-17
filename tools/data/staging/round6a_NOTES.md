# round6a — staging notes (drafter, 2026-12-17)

Staging only, not merged. **87 entries: 3 Verified, 84 Provisional.** They need two independent vetters before merge. Searches used: 10 of 10. Pages opened: 24 (all on approved domains: medicalguidelines.msf.org, cdc.gov, nice.org.uk, nhs.uk via moorfields.nhs.uk, who.int via tbksp.who.int). The fetch tool returns a model summary, not raw text. Quotes are tagged `[fetch-tool excerpt]` (the summary quoted the page) or `[fetch-tool PARAPHRASE]` (the summary paraphrased it: pyelonephritis, NICE NG109, CDC tularemia, CDC trichinellosis, MSF nematode, MSF dental, MSF leptospirosis, CDC hepatitis A). **Vetters: re-open every quote; the paraphrased pages come first.** Several MSF and CDC pages were served from stored copies dated Oct to Dec 2026.

Validation ran on a merged temp copy (`/home/claude/scratch/m6a/data`, 247 live + 87 = 334): validate() gave 0 errors and found 0 duplicate ids. pytest passed 38/38, both on live data and on the merged copy. The calculator run is in `round6a_calc_run.txt` (7 profiles per entry). The build script is `round6a_build.py`. drug_doses.json was not touched. No controlled substances are included.

## Entries
| Group | ids (child / adult) | Status | Source |
|---|---|---|---|
| Shigellosis, second line | azithromycin_shigellosis(_adult), cefixime_shigellosis(_adult) | P | MSF CG |
| Shigellosis, severe | ceftriaxone_shigellosis(_adult) (max 1 g daily for children; adults incl. pregnancy) | P | MSF CG |
| Kidney infection | ceftriaxone_pyelonephritis(_adult), amoxicillin_clavulanate_pyelonephritis / _40kg, ciprofloxacin_pyelonephritis_adult, cefixime_pyelonephritis_adult | P | MSF CG |
| Cystitis | trimethoprim_cystitis_child/_12to15/_adult; cefalexin_cystitis/_12to15/_pregnancy; amoxicillin_cystitis_pregnancy; ciprofloxacin_cystitis_adult; cefixime_cystitis(/_pregnancy); amoxicillin_clavulanate_cystitis | P | NICE NG109; MSF CG |
| Cellulitis | amoxicillin_clavulanate_cellulitis / _40kg | P | MSF CG |
| Bites, penicillin allergy | doxycycline_ and metronidazole_bites_penicillin_allergy (12+); cotrimoxazole_bites_child | P | NICE NG184 |
| Burn, systemic infection | cefazolin_burn_infection(_adult), ciprofloxacin_burn_infection(_adult) | P | MSF CG |
| Tularemia | ciprofloxacin, levofloxacin (<5, 5–17, adult), gentamicin, doxycycline | P | CDC 2026 |
| Septic abortion / postpartum endometritis (pregnancy_only) | IV: amoxicillin_clavulanate_iv_, ampicillin_, metronidazole_iv_, gentamicin_obstetric_infection; oral: amoxicillin_clavulanate_, amoxicillin_, metronidazole_obstetric_infection_oral | P | MSF EONC 2019 + ONC 11.4 (one publisher) |
| Dental abscess | amoxicillin_dental_abscess(_adult) | P | MSF CG |
| Tetanus | metronidazole_tetanus_newborn_0to7d / _8to28d / _child / _adult | P | MSF CG |
| Corneal scratch | chloramphenicol_eye_corneal_abrasion | P | Moorfields (NHS) |
| Worms | mebendazole_worms (**V**), albendazole_whipworm (**V**), and under-10 kg versions of each; ivermectin_whipworm | V/P | MSF CG + CDC |
| Trichinellosis | albendazole (child P, adult **V**), mebendazole (child, adult), prednisolone_trichinellosis | | MSF CG + CDC |
| Skin and fungal | mupirocin_impetigo, miconazole_skin, griseofulvin_scalp_ringworm / _12plus, itraconazole_scalp_ringworm(_adult) | P | MSF CG |
| Leptospirosis | azithromycin (also pregnancy), amoxicillin, ceftriaxone (severe), benzylpenicillin (severe) | P | MSF CG |
| Typhoid, oral alternatives | cefixime, amoxicillin, cotrimoxazole _typhoid(_adult) | P | MSF CG |
| Hepatitis A post-exposure | hepatitis_a_vaccine_pep (12 months and over), hepatitis_a_immune_globulin_pep (0.1 mL/kg, text only) | P | CDC |

## Conflicts (all figures kept)
- **Trichinellosis, albendazole in children.** MSF gives 5 mg/kg twice daily (over 2 years); CDC gives 400 mg twice daily for adults and children. For the same use and quantity MSF is lower, so it is main and labelled stricter; CDC is shown as an alternative. **Adults:** the dose agrees (400 mg twice daily), but the duration differs: MSF 10–15 days, CDC 8–14 days. Both are shown.
- **Trichinellosis, mebendazole.** MSF gives 2.5 mg/kg twice daily for children and 200 mg twice daily for adults. CDC gives 200–400 mg three times daily for 3 days, then 400–500 mg three times daily for 10 days. MSF is main and stricter; CDC is shown.
- **Worms, lower age.** Mebendazole: MSF says over 6 months, CDC says "limited data under 2". Albendazole: CDC says "safety under 6 not certain". The MSF limits are used and the CDC cautions are shown.
- **Ciprofloxacin, adult frequency.** For burns MSF gives 500 mg three times daily; for shigellosis and pyelonephritis it gives twice daily. These are different uses and are labelled that way.
- **Ciprofloxacin, tularemia caps.** CDC gives max 500 mg per dose at every 8 h and max 750 mg per dose at every 12 h. Both are shown and not ranked, because the schedules differ.
- **Gentamicin, tularemia.** The CDC child range is 5–7.5 mg/kg, which at 50 kg is more than the adult 6 mg/kg. Both are printed by CDC. The CDC option of going up to 9.5 mg/kg with blood levels is in the warning text only.
- **Cystitis in pregnancy.** NICE gives cefalexin 500 mg twice daily for 7 days, and amoxicillin 500 mg three times daily for 7 days only if a culture shows susceptibility. MSF gives cefixime 200 mg twice daily for 5 days for pregnant or breastfeeding women. These come from different sources and are all entered, not ranked.

## Chosen numbers (writer adaptations; a source would settle these, a design of experiment would not help)
- **Child maximum = the same page's adult dose**, because the page prints no child maximum. Applies to ceftriaxone_pyelonephritis (1 g), amoxicillin_dental_abscess (1 g), ciprofloxacin_burn_infection (500 mg), cefazolin_burn_infection (2 g) and azithromycin_shigellosis day 1 (500 mg). Without the cap, a 50 kg teenager would get 2.5 g of ceftriaxone, 1.25 g of amoxicillin, or 750 mg of ciprofloxacin.
- **Age limits:** 0.083 / 17.99 / 18 where MSF says only "children" or "adults". min_age 12 for pregnancy-only and pregnant/breastfeeding entries. min_age 16 for adult cystitis. cotrimoxazole 0.115 (6 weeks). Cellulitis min_age 0.25 (MSF hospitalises under 3 months). itraconazole child min_age 1 (copied from griseofulvin). Griseofulvin split at 12, where the MSF bands overlap.
- **Newborn band edges** 0.0218 / 0.0219 / 0.0829 (the round 5a convention).
- **ivermectin 0.2 mg/kg** is a unit conversion of 200 mcg/kg. **Co-trimoxazole typhoid** mg/kg is the SMX part. The adult value of 960 mg is 800 + 160 (writer arithmetic).
- **cefixime_cystitis_pregnancy** does not have pregnancy_only set, because MSF's group includes breastfeeding women.
- **avoid_in_pregnancy:** set on ciprofloxacin (MSF shigellosis page: "should be avoided in pregnant women"), trimethoprim (NICE: contraindicated), doxycycline (NICE: tetracyclines not in pregnancy or breastfeeding), and griseofulvin/itraconazole (MSF: oral antifungals contraindicated). It is NOT set on ivermectin (CDC only says WHO excludes pregnant women from mass campaigns) or on albendazole/mebendazole (category C; WHO allows them in the 2nd and 3rd trimesters). That text is in contraindications instead.

## Gaps (not entered)
- **TB standard regimen by weight band.** The MSF Appendix 13 table came back garbled: the 23–29 kg row could not be assigned, and the drug labels in the mg/kg table were inferred by the fetch model. The WHO handbook table (tbksp node 2147) is an image only. No TB numbers were entered. Next step: open the WHO consolidated guidelines PDF or the MSF TB guide PDF (guideline-1063-en.pdf, already returned by search).
- **Clindamycin for bite prophylaxis in penicillin allergy.** It is not in NICE NG184 and no MSF bite page was opened. NICE's penicillin-allergy options were entered instead.
- **Open fractures and war wounds** (TCCC, cefazolin, gentamicin, metronidazole after surgery). No page was opened. Candidates: the WHO wound-infection PDF (URL already in the repo) and MSF war-surgery guidance. TCCC sites are not on the approved list.
- **Co-trimoxazole and cefalexin for kidney infection.** Not on the opened pages. MSF also gives gentamicin 5 mg/kg IM as a single outpatient pyelonephritis dose, which is in the text only.
- **Erythromycin for dental abscess in penicillin allergy, and Ludwig angina.** Not on the MSF dental page.
- **Fluconazole (any use).** Not on the MSF fungal page.
- **Doxycycline as leptospirosis prophylaxis.** MSF lists no prophylaxis, and the CDC leptospirosis page was not opened.
- **Ivermectin + albendazole combination for whipworm.** Not on CDC or MSF. Ivermectin alone (CDC) was entered.
- **Hepatitis A.** The vaccine dose volume and the age bands for IG versus vaccine (MMWR 2020) were not opened.
- **Not entered: other drugs the opened pages print.** Pivmecillinam (NICE), amoxicillin for children's cystitis (NICE, culture-guided), and pyrantel (CDC). MSF CG drugs left out: IV amoxicillin-clavulanate and cloxacillin for cellulitis, the clindamycin MRSA regimen, cefalexin/cloxacillin/azithromycin for impetigo, meropenem for typhoid, and levofloxacin IV notes. These can go in round 6b.

## Owner questions
Substantive: none. All conflicts are shown under the 12-17 rule.
Other (policy that sources cannot settle):
1. Should the "child maximum = the page's adult dose" cap stay as a standing writer rule? If not, the 50 kg teenager doses above stand as printed.
2. Should pregnancy-only obstetric-infection entries start at 12 years (the same rule as mastitis)?

## Sites needing approval
None needed. Search also returned (not opened, not logged) vdh.virginia.gov, dhhs.ne.gov, msdmanuals (already approved), eyes.nhs.scot / formulary.nhs.scot (nhs.scot is not nhs.uk, so check), cgo.mod.uk (UK MoD ophthalmology), epid.gov.lk and maine.gov (approved).

## Sweep 1: new tests that may now be needed
- Calling pregnancy_only entries with pregnant=True for a 15-year-old should give the dose; without it, they should refuse. Also check that the non-pregnant sibling pointer does not send people to a pregnancy-only entry: the calc run shows cefixime_cystitis pointing adults to cefixime_cystitis_pregnancy, which is correct for breastfeeding women but may confuse others.
- Fixed-dose text entries in mL/kg (hepatitis A IG). The calculator should not imply mg.
- Loading-dose entries where the main dose is day 1 (azithromycin shigellosis and leptospirosis, metronidazole tetanus newborn). Check that the output makes "days 2+" clear.
- Capped child entries at 40/50/70 kg should show "[capped]".
- Calling medicines without an indication now returns many uses (ciprofloxacin has 8+, ceftriaxone 10+). Check the choose list stays readable.
- The ceftriaxone route "IM" vs "IM or slow IV" vs "IV". A route filter "IV" should still find the leptospirosis and pyelonephritis entries.
- Newborn display rounding: "Not covered above age 0.02" shows for max 0.0218. The text is misleading (cosmetic _fmt issue).

## Sweep 2: possible inaccuracies relied on
- All quotes are fetch-tool summaries. Eight pages were paraphrased rather than quoted, including the full NICE NG109 and NG184 tables. Several MSF pages show no update date.
- The NICE NG184 co-trimoxazole doses (120/240/480 mg) were read as combined co-trimoxazole mg. That reading is writer knowledge, not page text.
- The MSF pyelonephritis amoxicillin-clavulanate 40 kg+ daily totals were paraphrased. The per-tablet split is taken from the cellulitis page.
- CDC tularemia gentamicin "dose set by age" bands within 5–7.5 mg/kg were not read. The whole range is entered.
- Moorfields guidance is from 2017. Tier 2 was chosen for it (an NHS trust's clinician page).
- Cephalosporin/penicillin allergy contraindications and fluoroquinolone class cautions for levofloxacin are writer adaptations (standard class rules), labelled as such. alternative_names are writer knowledge.
- The septic abortion "first dose before referral" relies on MSF 2019 p.30. The regimen MSF gives "before uterine evacuation" was cut off in the extract.
