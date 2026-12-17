# MED_VET_6a1_B — vetter B (second, independent), round6a1 (44 infection entries)
2026-12-17. Backup: `round6a1.before_vetB.json`. Edit script: `/home/claude/scratch/vet6a1B/edit.py` (36 logged changes, `/home/claude/scratch/vet6a1B/editlog.txt`). **4 of 4 WebSearches; 17 page fetches.** Every domain was checked against `cards/approved_sites.txt` before fetching: medicalguidelines.msf.org, nice.org.uk, cdc.gov, medicines.org.uk, and rightdecisions.scot.nhs.uk (a subdomain of the approved nhs.uk). The fetch tool returns summaries with short quotes. MSF Essential drugs, CDC and NICE were stored copies (Oct–Dec 2026).
Calculator: merged temp copy `/home/claude/scratch/vet6a1B/data` (live table + 44). 7 people × 44 → `MED_VET_6a1_B_calc_run.txt`. validate() gave 0 errors and found 0 duplicate ids. `pytest -q homestead_tools` passed 38/38. drug_doses.json and the other staging files were not touched. No controlled substances.

## Errors fixed (worst first)
| # | Entry | Problem (page as printed) | Fix |
|---|---|---|---|
| 1 | ceftriaxone_pyelonephritis | The 1 g child cap was a writer/vetter-A adaptation. It cut the printed 50 mg/kg dose for every child over 20 kg (30 kg: 1.5 g printed, 1 g given). NICE NG111 (same use) prints "50 mg/kg to 80 mg/kg once a day (maximum 4 g per day)" up to 50 kg, and "1 g to 2 g once a day" at 50 kg and over and at 12–15 years. MSF Essential drugs prints the same 50 kg edge. | Cap removed. Max set to 4 g (printed) and the main entry limited to under 50 kg. Added three alternatives: 50 kg and over, 1–2 g, covering (NICE + MSF ED); NICE 50–80 mg/kg (3 months–11 years); NICE 12–15 years, 1–2 g. MSF 50 mg/kg stays main because it is the lower dose for the same use. |
| 2 | cotrimoxazole_bites_child | The "combined mg" reading was writer knowledge, and "120 mg = 100 + 20" was not read on any page. There was no warning that the live co-trimoxazole entries count the **SMX part only**. | The reading is now evidenced. A UK SmPC says the tablet contains "80 mg of trimethoprim and 400 mg of sulfamethoxazole" and is marked "COT 480". The NHS Highland formulary lists "Tablets 480mg" and "Oral suspension 240mg/5mL, 480mg/5mL". Splits are labelled vetter arithmetic. Strengths added. A loud warning says to give the calculator the combined strength and not to mix with the SMX-only entries. Contraindications from the SmPC added: not in the first 6 weeks, first trimester, thrombocytopenia, porphyria. avoid_in_pregnancy is set. The SmPC general child dose (6 mg TMP + 30 mg SMX per kg per day) is kept as a different-use disagreement. |
| 3 | doxycycline ×3 | "NICE: no tetracyclines under 12" was a paraphrase. The exact text (NG184, citing BNF) is: "Tetracyclines (for example, doxycycline) can deposit in growing bone and teeth"; use under 12 "is either contraindicated" or "there is a caution for use only in severe or life-threatening infections when there are no alternatives". | Exact wording entered. The tularemia conflict is rewritten. NICE's under-12 exception is *severe, no alternatives*. CDC keeps doxycycline alone for *non-severe* disease, where alternatives exist. Both are kept and not ranked. |
| 4 | cefazolin ×2 | The contraindication was a writer-adaptation class rule. No pregnancy statement was given. | Replaced with UK SmPC text: beta-lactam anaphylaxis, the lidocaine solvent, and not under 1 month. Pregnancy: "preferable to avoid … unless it is absolutely necessary", so avoid_in_pregnancy is set. Breastfeeding line added. SmPC dose ranges are shown as a different use. |
| 5 | burns ×4 | The warning glossed systemic infection as "(fever, spreading infection, sepsis)". MSF prints: at least 2 of 4 signs (temperature >38.5 °C or <36 °C, tachycardia, tachypnoea, white cell count up >100% or a large fall). | Replaced with the printed definition. The silver sulfadiazine "Not to be applied to children under 2 months" is now quoted. |
| 6 | ciprofloxacin ×6 | Printed MSF ED precautions were missing: halve the dose in kidney impairment; antacids 2 h before or 4 h after; 2 h apart from iron, calcium or zinc; avoid QT drugs; caution in epilepsy. | Added as printed. |
| 7 | ciprofloxacin_pyelonephritis_adult | MSF ED prints 10–14 days for pyelonephritis, beside the MSF CG 7 days. | Both kept. NICE NG111 added: "500 mg twice a day" for "7 days", avoid in pregnancy, not for growing children. |
| 8 | gentamicin_tularemia | The alternatives were labelled "one cited reference". CDC prints "Some references suggest…". | Labels and quote fixed. |
| 9 | bites ×3 | The entries said "either can be extended to 7 days". NICE prints the 7-day extension for treatment ("can be increased to 7 days (with review)"), not for prophylaxis. | Wording fixed. |
| 10 | Additions | | Ceftriaxone ×4: split IM doses over 1 g; give doses over 2 g by IV only; no calcium or Ringer lactate. Azithromycin ×2: caution under 6 weeks (pyloric stenosis), QT, digoxin. Cellulitis ×2: printed clindamycin and cefalexin text. Obstetric ×3: tetanus booster or immune globulin and foreign-body removal (MSF 2019 p.31); both readings of the "48 hours" IV phrase noted. Co-amoxiclav pyelonephritis ×2: NICE three-times-daily, culture-only regimen as a disagreement. Ceftriaxone pyelonephritis adult: NICE 1–2 g IV, 7 days total. |

## Checked and match (re-opened)
- **MSF shigellosis:** azithromycin, cefixime (max 400 mg daily) and ceftriaxone (max 1 g daily) child and adult doses, and "Ciprofloxacin should be avoided in pregnant women".
- **MSF pyelonephritis:** every dose; no child max printed.
- **MSF cystitis:** cefixime 8 mg/kg, co-amoxiclav 12.5 mg/kg, ciprofloxacin 500 mg ×2 for 3 days, cefixime 200 mg ×2 for 5 days.
- **MSF cellulitis:** every dose and ratio, and admission under 3 months.
- **MSF burns:** all 4 doses; no max and no duration.
- **MSF Essential drugs:** ciprofloxacin, ceftriaxone and azithromycin, every line used.
- **NICE NG109:** every trimethoprim and cefalexin band, the 200 mg max, the adult and pregnancy rows, the culture rule, and haemolysis at term.
- **NICE NG184:** doxycycline, metronidazole and the co-trimoxazole bands.
- **CDC tularemia:** every row, maximum, interval and duration, the 9.5 mg/kg/AUC note, and off-label status.
- **MSF 2019 pp.30–31 and ONC 11.4:** all IV/IM doses, intervals and evacuation timing.

## Disagreements with vetter A and resolution
1. **Ceftriaxone child max.** Vetter A said no pyelonephritis max is printed and kept the 1 g cap. That is true of MSF, but NICE NG111 prints one for the same use. Resolved to the printed maximum (row 1).
2. **Co-trimoxazole.** Vetter A left it unresolved (BNFC is not approved). Resolved from the approved UK SmPC and NHS formulary pages (row 2).
3. **Tetracyclines under 12.** Vetter A's "no tetracyclines under 12" overstated NICE. Resolved to the exact sentence (row 3).
4. **Cefazolin.** Vetter A found no approved page. The UK SmPC (approved) prints no child cap either, so I agree the 2 g cap stays a labelled adaptation. It only applies at 80 kg and over.
5. **Bites extension, gentamicin "one reference", burns gloss.** Vetter A marked these as checked. Each differs from the page and is fixed (rows 5, 8, 9).
6. **Status.** Vetter A gave 0 Verified. ciprofloxacin_pyelonephritis_adult is now **Verified**: MSF CG and NICE NG111 are different publishers and agree on 500 mg twice a day for 7 days.

## Status (44): 1 Verified, 43 Provisional
New second-publisher sources (UK SmPC, NHS formulary, NICE NG111) were added to cefazolin, co-trimoxazole, ceftriaxone and co-amoxiclav. They do not upgrade those entries, because they give different doses, schedules or uses.

## Ready to merge
**Yes, all 44:** azithromycin_shigellosis(_adult), cefixime_shigellosis(_adult), ceftriaxone_shigellosis(_adult), ciprofloxacin_pyelonephritis_adult (V), ciprofloxacin_cystitis_adult, trimethoprim_cystitis_child/_12to15/_adult, cefalexin_cystitis/_12to15/_pregnancy, amoxicillin_cystitis_pregnancy, cefixime_cystitis(/_pregnancy), amoxicillin_clavulanate_cystitis, ceftriaxone_pyelonephritis(_adult), amoxicillin_clavulanate_pyelonephritis(_40kg), cefixime_pyelonephritis_adult, amoxicillin_clavulanate_cellulitis(_40kg), doxycycline_/metronidazole_bites_penicillin_allergy, cotrimoxazole_bites_child, cefazolin_burn_infection(_adult), ciprofloxacin_burn_infection(_adult), ciprofloxacin_tularemia(_adult), levofloxacin_tularemia_under5/_5to17/_adult, gentamicin_tularemia(_adult), doxycycline_tularemia(_adult), amoxicillin_clavulanate_iv_/ampicillin_/metronidazole_iv_obstetric_infection.
The owner questions below are policy only and do not block merging.

## Not re-opened
None. All 13 drafter URLs were re-opened. Extra pages: NICE NG111, two UK co-trimoxazole SmPCs, the cefazolin SmPC, and the NHS Highland formulary.

## Sites needing approval
None.

## Owner questions (other; policy, carried)
1. Keep the "child cap = page's adult dose" rule? It now applies only to cefazolin_burn_infection (2 g).
2. Should pregnancy-only entries start at 12 years?

## Sweep 1: new tests that may now be needed
- ceftriaxone_pyelonephritis at 49.9 kg (50 mg/kg = 2.5 g, under the 4 g max) and at 50 kg (switches to the 1–2 g alternative).
- An adult calling ceftriaxone for pyelonephritis gets no sibling pointer, because the routes differ ("IM or slow IV" vs "IM or IV"). Consider a route-tolerant sibling match. This was already the case before my changes.
- co-trimoxazole with strength_mg=480 vs 400 must not be mixed up between combined and SMX-only entries. A test should check that the warning is present.
- The cefazolin and co-trimoxazole pregnancy warnings now fire (8 pregnancy warnings in the run, up from 7).

## Sweep 2: possible inaccuracies relied on
- Every read is a fetch-tool summary. The NICE PDFs are stored copies with no date.
- The UK co-trimoxazole convention rests on a SmPC tablet marking plus a formulary list. The 400 + 80 = 480 and 1:5 splits are vetter arithmetic.
- NICE NG111 is a 2018 UK guideline; NICE starts ceftriaxone at 3 months and MSF at 1 month.
- The MSF 2019 phrase on IV length has two readings ("until fever disappears (at least 48 h)" vs "fever gone for at least 48 h").
- Chosen numbers that a source would settle (a design of experiment would not help): band edges 0.083/17.99, 10.99/11, the max_weight 50 edge (printed by NICE and MSF ED as "<50 kg / 50 kg and over"), and the 2 g cefazolin cap.
