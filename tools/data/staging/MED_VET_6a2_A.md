# MED_VET_6a2_A — vetter A (first of two), round6a2 (entries 45-87, 43 entries)
2026-12-17. Backup: `round6a2.before_vetA.json`. **0 of 5 WebSearches used; 20 page fetches** (all 13 source URLs re-opened, 7 of them twice for exact wording). All domains approved (medicalguidelines.msf.org, cdc.gov, moorfields.nhs.uk under nhs.uk). The fetch tool returns summaries. Several pages were stored copies (Oct to Dec 2026).
Calculator: merged temp copy `/home/claude/scratch/vet6a2/data` (live 247 + 43), 7 profiles × 43 → `MED_VET_6a2_A_calc_run.txt`. validate() 0 errors, 0 duplicate ids. pytest 38 passed (live) and 38 passed (merged). round6a1.json, round6a.json and drug_doses.json were not touched. Edit script: `/home/claude/scratch/vet6a2_scripts/edit.py`.

## Errors fixed (worst first)
| # | Entry | Problem (page as read) | Fix |
|---|---|---|---|
| 1 | 4 obstetric entries | The uterine-evacuation warning said "after 24-48 h of antibiotics" for every case. That is MSF 11.4 **postpartum retained placenta** only. For **septic abortion**, MSF 2019 says "Perform uterine evacuation as soon as possible, irrespective of gestational age". | Both shown, each labelled with its situation (plus "immediately if unstable", from 11.4). |
| 2 | cotrimoxazole_typhoid_adult | adult_dose_mg 960 (combined) while the child entry and the live co-trimoxazole entries count only SMX. At 17.99 y the dose showed as 800 and at 18 y as 960 for the same tablet. | 800 (SMX part). The 960 combined figure stays in the text, labelled vetter arithmetic. |
| 3 | chloramphenicol_eye_corneal_abrasion | fixed_dose said "1% ointment … four times a day". The page gives 1% only for the stat dose: "Oc chloramphenicol qds for 5 days…" has no strength. seek_help (white spot, chemical, high-speed injury) was unsourced. | Exact quotes used. The unsourced red flags were removed and replaced with the Moorfields corneal-laceration signs, foreign-body check and eyelid eversion. |
| 4 | mebendazole ×4 | Pregnancy text applied albendazole's limit ("in these campaigns") to mebendazole. CDC gives mebendazole for the 2nd/3rd trimester without that limit. | Exact per-drug CDC wording, plus CDC "not approved … pregnant women or children under 2" and lactation wording (albendazole and mebendazole). |
| 5 | 3 oral obstetric entries | Durations: the septic-abortion step-down is "to complete 5 days" (not 5 days added on). The MSF 11.4 retained placenta 5-day course was missing. There was an injection warning on oral entries. | Durations corrected (10 days if perforation or peritonitis). Retained placenta added. Injection warning removed. |
| 6 | mupirocin_impetigo | "Fever" was listed as a reason for oral treatment (not on the page). The page's actual criteria were missing. | MSF criteria quoted: max 5 lesions in one area; bullous, ecthyma, abscess, immunocompromised; newborn umbilicus → cloxacillin IV. |
| 7 | amoxicillin_dental_abscess ×2 | seek_help (floor of mouth, swallowing/breathing, IV, surgery) is not on the page. The quote was a paraphrase. | MSF cervico-facial wording (ICU, high-dose antibiotics, extraction) and exact quote used. The removed text is kept in field_notes. |
| 8 | leptospirosis ×8 | The J-H symptom list and "breathing trouble" were not on the page. Aspirin wording was not exact. | MSF "monitor 2 hours after first dose", "aspirin is contra-indicated (risk of haemorrhage)" and the severe-form signs, quoted. |
| 9 | typhoid ×6 | The warning said azithromycin is THE first line. MSF lists azithromycin "or" cefixime together under "First-line antibiotics". | Corrected; the amoxicillin and co-trimoxazole "Alternatives … only if" wording is now exact. |
| 10 | gentamicin_obstetric_infection | Contraindication paraphrased. | Exact MSF wording from the live gentamicin_severe_adult. Ototoxicity and kidney warning added (labelled cross-reference). |
| 11 | ivermectin_whipworm | Pregnancy wording incomplete. | Exact CDC sentences added, plus "benefits justify risks", lactation, and WHO "at least 90 cm tall". avoid_in_pregnancy stays off (no page says avoid). |
| 12 | griseofulvin/itraconazole ×4 | Contraindication was limited to "for scalp ringworm". | Exact MSF wording: "In pregnant lactating/breastfeeding women: oral antifungals are contraindicated". avoid_in_pregnancy kept. |
| 13 | metronidazole_tetanus_newborn_0to7d | The day-1 alternative band ran to 0.0829, beyond the entry's 0-7 d band. | 0.0218. |
| 14 | pen/ceph allergy (benzylpenicillin ×2, cefixime ×2) | "Writer adaptation" class rules were unsourced. | Replaced with labelled cross-references to live vetted wording (amoxicillin_mild Medsafe 4.3; MSF ceftriaxone). The same was added to amoxicillin lepto/obstetric and ceftriaxone lepto entries. |
| 15 | Quotes | Trichinellosis (MSF and CDC), dental, leptospirosis alternative and pinworm quotes were paraphrases. | Replaced with verbatim re-reads. Pinworm "repeat" → "a second dose may be given after 2 to 4 weeks". |

## Checked and matches (every dose, frequency, max, band, route, duration)
MSF tetanus (verbatim, Aug 2022); MSF nematode (whipworm, ascariasis, pinworm, trichinellosis, prednisolone); CDC STH (Jun 2024); CDC trichinellosis (Mar 2024); MSF leptospirosis (Oct 2022: all child maxima are printed — azithro 500/250, amox 1 g, ceftriaxone 2 g, benzylpen 1200 mg); MSF typhoid (Mar 2024: cefixime max 200, amox max 1 g, SMX max 800); MSF fungal; MSF impetigo; MSF dental; MSF ONC 11.4; MSF 2019 PDF ch. 2.1.3; CDC hepatitis A (reviewed 27 Oct 2026: vaccine 12 months+, within 2 weeks; GamaSTAN 0.1 mL/kg).

## Task-specific checks
- **Child caps.** In this half, the only drafter cap is amoxicillin_dental_abscess (1000 mg). Asked directly, the page answered "Maximums: not printed". The cap is kept, labelled vetter/drafter adaptation. All other child maxima in 45-87 are printed by the source.
- **Trichinellosis.** SAME USE confirmed: the CDC table row is "Adult and pediatric dose" for trichinellosis, and the MSF row is "Children > 2 years" for trichinellosis, both in mg per dose. MSF stays main as stricter (albendazole 5 mg/kg vs 400 mg; mebendazole 2.5 mg/kg vs 200-500 mg ×3). CDC is shown alongside. The adult duration difference (MSF 10-15 days, CDC 8-14 days) is shown.
- **Ciprofloxacin and tularemia items** are in round6a1, not this file, so they were not touched.
- **Pregnancy.** The 4 pregnancy_only entries are correct (obstetric use only). avoid_in_pregnancy is set only on griseofulvin/itraconazole (MSF: "contraindicated"). Albendazole, mebendazole and ivermectin are not flagged: the sources say "not approved"/category C, not avoid. That wording is in contraindications.
- **No opioids or controlled substances.**

## Status (43): 3 Verified, 40 Provisional (unchanged)
Verified: mebendazole_worms, albendazole_whipworm, albendazole_trichinellosis_adult (MSF + CDC re-opened, dose/frequency/days agree). The lower age limit is MSF-only, with the CDC cautions shown. Vetter B: confirm. Obstetric entries stay Provisional (two MSF books = one source).

## Not re-opened
None of the cited pages. Cross-references not re-opened: MSF EssDr gentamicin (via live gentamicin_severe_adult), Medsafe amoxicillin 4.3 (via live amoxicillin_mild), MSF ceftriaxone allergy (via live ceftriaxone_severe_child).

## Dangers for vetter B to source and add
- Ludwig angina / floor-of-mouth swelling and airway danger (dental): removed as unsourced.
- Eye red flags (worsening pain, white spot, chemical, high-velocity injury): removed as unsourced.
- Co-trimoxazole in pregnancy for typhoid: GAP.
- Ceftriaxone + calcium and the neonatal cautions are not on the leptospirosis page.

## Sites needing approval
None.

## Owner questions (other; policy, carried)
Keep the "child cap = the page's adult dose" rule (amoxicillin_dental_abscess)? Should obstetric pregnancy_only entries start at 12 y?

## Sweep 1: new tests that may now be needed
- A pregnancy_only entry at 15 y with pregnant=True should give the dose (the profiles above do not cover this).
- cotrimoxazole_typhoid at 17.99 y / 40 kg vs _adult at 18 y should both read 800 mg.
- metronidazole_tetanus_newborn_0to7d day-1 alternative should not apply at 10 days.
- Add a doxycycline_leptospirosis entry (MSF prints "Children under 45 kg: 2 to 2.2 mg/kg (max. 100 mg) 2 times daily", 7 days). It is currently text only.

## Sweep 2: possible inaccuracies relied on
- All reads are fetch-tool summaries. The 2019 PDF, CDC STH and MSF fungal pages were partly paraphrased again. The PDF page number is 30 or 31.
- "Oc" read as eye ointment is vetter knowledge (labelled).
- Band edges 0.083/17.99/18, min_age 12 (obstetric), itraconazole child min 1, and the griseofulvin split at 12 are writer choices. A source would settle them; a design of experiment would not help.
- CDC hepatitis A "updated Jan 2025" was not re-read; only "Reviewed: October 27, 2026" was.
