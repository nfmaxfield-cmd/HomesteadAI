# MED_VET_6a2_B — vetter B (second, independent), round6a2

2026-12-17. Backup: `round6a2.before_vetB.json`. Edit script: `/home/claude/scratch/vet6a2B_scripts/edit.py`. I used **4 of 4 WebSearches and opened 25 pages**. All 13 cited source URLs were re-opened, plus 7 new pages. Every domain I opened is approved: medicalguidelines.msf.org, cdc.gov, msdmanuals.com, aafp.org, cuh.nhs.uk and moorfields.nhs.uk (both under nhs.uk). ncbi.nlm.nih.gov (StatPearls Ludwig angina) returned a reCAPTCHA page, so nothing from it was used. The fetch tool returns summaries, and several pages were stored copies from Oct to Dec 2026.

I did my own check first and only then read MED_VET_6a2_A.md.

## Errors fixed (worst first)
| # | Entry | Problem | Fix |
|---|---|---|---|
| 1 | cotrimoxazole_typhoid | min_age 0.083 (1 month). MSF Essential Drugs says do not give it "to children under 6 weeks (risk of neonatal hyperbilirubinemia and haemolysis)". Babies aged 4 to 6 weeks would have been given a dose. | min_age 0.115 (6 weeks = 42/365, vetter arithmetic). Indication now reads "6 weeks to 17 years". |
| 2 | cotrimoxazole_typhoid ×2 | Pregnancy was marked as a GAP, and there were no contraindications. | MSF EssDr added (Tier 1). Pregnancy: risk of malformations in the 1st trimester and newborn haemolysis/jaundice after 36 weeks; for uses other than pneumocystosis, "avoid if possible" (paraphrase). Also added: breast-feeding, under 6 weeks, sulfa allergy, severe kidney/liver impairment, G6PD, and stop at once for SJS/DRESS signs. **avoid_in_pregnancy set.** |
| 3 | cotrimoxazole_typhoid_adult | It did not say explicitly what the 800 mg is, or which tablet to use. | fixed_dose: "800 mg sulfamethoxazole (SMX) + 160 mg trimethoprim (TMP)… ONE 800/160 tablet, or two 400/80 tablets" (strengths printed by MSF EssDr; tablet count is vetter arithmetic). adult_dose_mg 800 = the SMX part. The child entry lists the 100/20, 400/80 and 800/160 strengths. |
| 4 | amoxicillin_dental_abscess ×2 | No airway danger. | MSD Manual Professional, Submandibular Space Infection (Tier 2, June 2026) added to seek_help: swelling under the chin and tongue, hard floor of the mouth, drooling, trismus, trouble swallowing, stridor; "can block the airway within hours"; airway "of the highest priority", then drainage and antibiotics (no doses printed). "Ludwig angina" is my label: the term was not confirmed on the opened page. "(start first if the procedure must wait)" is not on the MSF page, so it is now labelled writer adaptation. |
| 5 | chloramphenicol_eye_corneal_abrasion | Eye red flags were missing. | Added AAFP 2013 (Tier 1) urgent referral list: vision worse than 20/40, penetrating injury, hyphema/hypopyon, infiltrate/ulcer, dendritic pattern, chemical (irrigate 20-30 min), irremovable foreign body, rust ring, not healed after 3-4 days, worsening. Also AAFP recheck at 24 h and CUH NHS "not started to improve after 48 hours". **Conflict kept, not ranked:** Moorfields pads the eye for 12-24 h; AAFP says "Patching is not recommended". Contact lens wearers: AAFP says antipseudomonal cover (GAP: no dose) and no patch. |
| 6 | amoxicillin_ / metronidazole_obstetric_infection_oral | The indication listed "postpartum endometritis". On MSF 2019 and 11.4, amoxicillin + metronidazole PO is the septic-abortion step-down and the retained-placenta course only. Endometritis gets amoxicillin-clavulanate. | Indication corrected. |
| 7 | 8 leptospirosis entries | CDC was not cited. | CDC clinical overview added. Adult CDC regimens added as alternatives with difference notes: azithromycin 500 mg daily ×3 d; amoxicillin 500 mg every 6 h ×7 d; ceftriaxone 1 g IV every 24 h (lower than MSF 2 g); penicillin 1.5 million units every 6 h (units only, no mg written). CDC ampicillin is in text. CDC prints no child doses for these four drugs. The amoxicillin indication now reads "if doxycycline or azithromycin is not available". |
| 8 | 4 trichinellosis entries | The bone-marrow warning was paraphrased. | Exact CDC sentences, including "discontinue treatment". |

## New entries (task item 3)
- **doxycycline_leptospirosis** (child under 45 kg). The main dose is MSF: 2 to 2.2 mg/kg (max 100 mg) twice daily for 7 days. The alternative is CDC: "2 mg/kg per day in two equally divided doses (not to exceed 200 mg daily)", which is 1 mg/kg per dose (vetter arithmetic). For the same use, CDC is lower. Both are kept. MSF is main because CDC's 200 mg/day cap only bites at 100 kg, so the CDC wording may be an error (vetter note). **Provisional.**
- **doxycycline_leptospirosis_adult** (45 kg and over, and adults): 100 mg twice daily for 7 days. MSF and CDC agree for adults, so it is **Verified**. The 45 kg+ child band is MSF only.
- Both entries: avoid_in_pregnancy is set. MSF EssDr doxycycline says "avoid during the 2nd and 3rd trimester". The entries also carry allergy to cyclines, breast-feeding (no more than 10 days), and the under-8 limit (no course over 21 days; this course is 7 days).
- Prophylaxis: no opened page prints a dose. CDC says there is no standard post-exposure prophylaxis and it is decided case by case. No prophylaxis entry was made.

## Checked and matches (re-opened)
- **MSF tetanus:** all 4 bands, the day-1 dose, 1500 mg/day max, infusion times, clindamycin note.
- **MSF 2019 p.30 and ONC 11.4:** all IV and PO regimens, the 5 / 10 / 5-7 day durations, evacuation timing.
- **MSF dental:** 25 mg/kg twice daily, 1 g twice daily, 5 days. No maximum printed; the 1000 mg child cap stays as a labelled adaptation.
- **MSF nematode and CDC STH:** mebendazole 100 mg twice daily ×3 d, 50 mg under 10 kg, pinworm; albendazole 400/200 mg once daily ×3 d; ivermectin 200 mcg/kg/day ×3 d, 15 kg limit and 90 cm; all pregnancy, lactation and child cautions.
- **CDC trichinellosis:** 400 mg twice daily 8-14 d; mebendazole 200-400 then 400-500 mg three times daily; no steroid dose.
- **MSF trichinellosis:** 5 mg/kg and 2.5 mg/kg over 2 years, 400 and 200 mg, 10-15 d, prednisolone 0.5-1 mg/kg.
- **MSF impetigo:** 2% ointment 3 times daily ×7 d, reassess at 3 d, criteria.
- **MSF fungal:** griseofulvin 10-20 mg/kg (max 500), 500 mg-1 g, 6 weeks (up to 8-12); itraconazole 3-5 mg/kg (max 200), 4-6 wk, adults 200 mg 2-4 wk; miconazole durations; "contraindicated" in pregnancy and breast-feeding.
- **MSF leptospirosis:** all child maxima, monitor 2 h, aspirin contra-indicated, severe signs, water for injection only.
- **MSF typhoid:** cefixime, amoxicillin and co-trimoxazole figures.
- **CDC hepatitis A:** 12 months and over, within 2 weeks, GamaSTAN 0.1 mL/kg, pregnancy sentences, Twinrix.
- **Moorfields:** 1% stat, qds 5 days, pad, contact-lens ulcer, laceration signs.

## Disagreements with vetter A, and how I resolved them
- **Co-trimoxazole lower age.** Vetter A kept 0.083. I resolved it from MSF EssDr, which says not under 6 weeks, and raised it to 0.115. Vetter A had not opened that page.
- **Co-trimoxazole pregnancy.** Vetter A left it as a GAP. It is now sourced, and avoid_in_pregnancy is set.
- **Obstetric oral indications.** Vetter A's text still listed endometritis for amoxicillin + metronidazole. I corrected it against both MSF pages.
- **Everything else in A's 15 fixes I confirmed against the pages.** That includes A's statuses: mebendazole_worms, albendazole_whipworm and albendazole_trichinellosis_adult stay Verified.

## Status: 45 entries = 4 Verified, 41 Provisional
Verified: mebendazole_worms, albendazole_whipworm, albendazole_trichinellosis_adult, doxycycline_leptospirosis_adult.

## Ready to merge
- **Yes:** all 43 original entries.
- **No:** doxycycline_leptospirosis and doxycycline_leptospirosis_adult. They are new, and so far only one vetter (me) has checked them. Medicine entries need a second independent vetter before merge.

## Calculator and tests
- MED_VET_6a2_B_calc_run.txt: 45 entries × 7 profiles on the merged temp copy `/home/claude/scratch/vet6a2B/data` (live 247 + 45 = 292).
- validate(): 0 errors, 0 duplicate ids, 0 exceptions.
- Pregnancy warning shows with the dose on co-trimoxazole, doxycycline, griseofulvin and itraconazole. pregnancy_only entries refuse unless pregnant=True.
- Co-trimoxazole: refuses newborns; reads 800 mg (capped) at 15 y / 50 kg.
- pytest: 38 passed on live data and 38 passed on the merged copy.
- drug_doses.json and the other staging files were not touched.
- No opioids or controlled substances.

## Sites needing approval
None.

## Sweep 1: new tests that may now be needed
- doxycycline_leptospirosis at 44.9 kg vs _adult at 45 kg. Also a 30 kg pregnant teen: the warning should show with the dose.
- cotrimoxazole_typhoid at 0.10 y should refuse; at 0.12 y it should give a dose.
- Alternatives with max_daily_mg (CDC doxycycline 200 mg/day) should show the daily cap.

## Sweep 2: possible inaccuracies relied on
- **Fetch summaries.** The co-trimoxazole pregnancy and breast-feeding text, the MSD airway text and the AAFP list are paraphrases.
- **CDC child doxycycline.** The wording may be a page error.
- **"Ludwig angina".** This name is mine; the MSD page title is "Submandibular Space Infection".
- **min_age choices.** 0.083 for doxycycline is a writer choice, and so are the sibling age edges. A source would settle them; a design of experiment would not help.
- **Moorfields.** The page dates from 2017.
- **Stored copies.** CDC leptospirosis was served from a stored copy dated 2026-12-17.
