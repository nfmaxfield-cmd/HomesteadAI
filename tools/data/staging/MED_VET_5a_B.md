# MED_VET_5a_B — vetter B (second, independent), round5a (52 entries)
2026-12-17. Backup: `round5a.before_vetB.json`. **5 of 6 WebSearches; 36 page fetches** (about 6 over the ~30 pacing; no fetch limit hit). All domains approved (msf.org, ncbi.nlm.nih.gov incl. https.ncbi subdomain, dailymed.nlm.nih.gov, cdc.gov, merckmanuals.com, hse.ie, rightdecisions.scot.nhs.uk, aafp.org). Fetch tool returns summaries with short quotes. Own check done before reading MED_VET_5a_A / A2.
Calculator: merged temp copy `/home/claude/scratch/vet5aB/data` (live + 52), 8 people × 52 → `MED_VET_5a_B_calc_run.txt`. validate() 0 errors, 0 duplicate ids. pytest 38 passed (live) and 38 passed (merged). drug_doses.json and other staging files untouched.

## Errors fixed (worst first)
| # | Entry | Problem (page read) | Fix |
|---|---|---|---|
| 1 | ampicillin_severe_newborn_0to7d | MSF splits week 1 by weight: "0 to 7 days (< 2 kg): 50 to 100 mg/kg every 12 hours"; "(≥ 2 kg): … every 8 hours" (asked twice). Entry gave every 12 h to all weights — writer, A and A2 missed it. | Main = ≥2 kg every 8 h (min_weight 2); under 2 kg → covering alternative every 12 h. WHO 50 mg/kg q12h kept, labelled stricter for ≥2 kg. MSF "neonates IV only" route note added (WHO: IM/IV). |
| 2 | doxycycline_cholera | MSF EssDr doxycycline: "Child: 4 mg/kg (max. 100 mg) single dose" under the cholera heading. Entry said "no source prints a maximum". | max 100 mg applied to main (stricter, same use) + MSF EssDr alternative. 30 kg child now 100 mg. **Verified → Provisional** (cap single-source). |
| 3 | tetracycline_cholera_adult | No pregnancy source had been opened. DailyMed tetracycline: "Pregnancy Category D"; "should not be used during pregnancy unless absolutely necessary". | `avoid_in_pregnancy: true` with exact wording (calculator warns, still doses). Child entry: label's under-8 warning added; CDC still lists it for children (both shown). |
| 4 | ampicillin_severe_child | Writer's "(max. 2 g)" is not on the child line ("No" when asked directly). | 2 g cap kept as a **labelled vetter adaptation** (MSF adult per-dose top 2 g); MSF anthrax child caps 3 g/4 g shown. Owner may reject. |
| 5 | ampicillin ×4 | MSF quote wrong (no weight split, false max). | Quote replaced. |
| 6 | cipro ×3 | DailyMed label not in sources | Added: adult typhoid 500 mg q12h 10 d; infectious diarrhoea 500 mg q12h 5–7 d (vs MSF 3 d, shown); child caps; boxed warning; pregnancy wording. |
| 7 | doxycycline ×2 | "Cross-reference to doxycycline_general" (not read) | Replaced with the MSF EssDr wording read: avoid 2nd/3rd trimester; "No contra-indication for single dose treatments". |

## Cipro typhoid cap: ACCEPTED (still labelled vetter adaptation)
No typhoid-specific child cap is printed (WHO ch.6, MSF typhoid CG, DailyMed). Support read: MSF EssDr "15 mg/kg (max. 500 mg)"; DailyMed "15 mg/kg (maximum 500 mg per dose)" for anthrax/plague, the same 15 mg/kg regimen; DailyMed adult typhoid = 500 mg q12h, so the cap equals the adult typhoid dose. The higher caps (750 mg) belong to 10–20 mg/kg regimens for other uses.

## Checked and matches
MSF cipro EssDr + shigellosis CG; WHO PDF p.144 (cipro dysentery), p.139/p.145 (**metronidazole 10 mg/kg ×3 ×5 d confirmed**), p.181 + ch.6 (typhoid), p.180 (amp 50 q6h + gent 7.5), p.169 (cefotaxime q6h), p.182/187 (cloxacillin 50 q6h), **p.246 nystatin 1–2 ml ×4 ×7 d confirmed**, p.252 (1 ml); WHO ch3 table (**ampicillin and gentamicin re-checked: match**; cefotaxime, cloxacillin match; LBW "< 2.0 kg" in 3.11.2; eye prophylaxis "once"); MSF gentamicin, cefotaxime, cloxacillin inj, nystatin, ivermectin, benzyl benzoate, tetracycline eye, amoebiasis CG, metronidazole EssDr, typhoid CG; MSF cholera 2018 table 5.4; CDC 2010; Merck cholera; CDC scabies; HSE; NHS FV; AAFP.

## Disagreements with vetter A / A2 and resolution
- Ampicillin week 1 frequency: A2 "every figure matches" → wrong on the page; fixed (#1).
- Ampicillin child max 2 g: A/A2 kept as printed → not printed; relabelled adaptation.
- Tetracycline pregnancy flag: A2 cleared (no page opened) → re-set on DailyMed wording.
- Doxycycline child max: A2 "no source prints a maximum" → MSF EssDr prints 100 mg.
- Benzyl benzoate over-12 cell: agree with A2 (cell came back blank; label stays).
- Gentamicin pregnancy flag off, permethrin 1% flag off, cipro cap: agree with A2.

## Status (52): 14 Verified, 38 Provisional
Verified: doxycycline_cholera_adult, azithromycin_cholera ×2, ciprofloxacin_cholera ×2, gentamicin_severe_child, cloxacillin_iv_child, flucloxacillin_mastitis, clindamycin_mastitis, nystatin ×2, tetracycline_eye_newborn, permethrin_scabies, ivermectin_scabies. Change: doxycycline_cholera V→P.

## Ready to merge
Yes, all 52 entries. Vetter B changed the doses of two entries, so a quick look before merge would be good: ampicillin_severe_newborn_0to7d (main frequency) and doxycycline_cholera (new cap).

## Not re-opened by vetter B (A2 opened them)
MSF cloxacillin oral, tinidazole EssDr, permethrin 5% and 1%, emc nystatin SmPC, DailyMed nystatin, Merck typhoid. CDC typhoid page.

## Sites needing approval
None.

## Owner questions (other; policy, carried)
Mastitis entries start at 12 y; newborns refused for cholera. New: keep or drop the 2 g ampicillin child cap (vetter adaptation)?

## New tests that may now be needed
- ampicillin 0–7 d at 1.99/2.0 kg: q12h alternative vs q8h main.
- doxycycline_cholera at 25/26 kg (cap starts biting at 4 mg/kg).
- tetracycline_cholera_adult pregnant=True warns.
- Suggest adding ciprofloxacin_typhoid_adult (DailyMed 500 mg q12h 10 d; single source → Provisional).

## Possible inaccuracies relied on
- All reads are fetch-tool summaries; several MSF/DailyMed pages were stored copies (Oct–Nov 2026).
- Vetter adaptations: cipro typhoid 500 mg cap; ampicillin child 2 g cap; 2 kg LBW edge; band edges 0.0218/0.0219/0.0829, 17.99/18, 12 y cholera split (chosen; a source would settle them, a design of experiment would not help).
- CDC cholera 2010 and AAFP 2008 are old. AAFP also lists amoxicillin/clavulanate, ciprofloxacin and TMP-SMX for mastitis; none of these were entered.
