# MED_VET_7_A — vetter A (first of two), round7 (25 entries)
2026-12-23. Backup: `round7.before_vetA.json`. Edit script: `/home/claude/scratch/vet7A/edit.py` (77 logged changes, `/home/claude/scratch/vet7A/editlog.txt`). **0 of 4 WebSearches; 11 page fetches.** Every domain was checked against `cards/approved_sites.txt` before fetching: medicalguidelines.msf.org, medicines.org.uk, uiowa.edu, nsw.gov.au, epa.gov, gouv.qc.ca (the Quebec page is a subdomain), and nhs.uk (the icb.nhs.uk page is a subdomain). The fetch tool returns summaries with short quotes. MSF TB PDF, UIHC and node/1205 were stored copies.
Calculator: merged temp copy `/home/claude/scratch/vet7A/data` (live 372 + 25). 7 people × 25 → `MED_VET_7_A_calc_run.txt`. validate() gave 0 errors and found 0 duplicate ids. `pytest -q homestead_tools` passed 38/38. LINT files were restored with checkout. drug_doses.json and the other staging files were not touched. No controlled substances.

## Errors fixed (worst first)
| # | Entry | Problem (page as printed) | Fix |
|---|---|---|---|
| 1 | vitamin_k_rodenticide_adult | Quebec's "Some patients have received up to 125 mg/day" sat in the **no-bleeding oral** row. The page prints it in the **active-bleeding IV** row. Quebec's "At least 100 mg" was given as a dose. It is printed under "Amount required to treat a person weighing 70kg during 24 hours", which is an amount to stock. | Both moved or relabelled to the printed context; neither was dropped. Added the printed rule for bleeding: prothrombin complex concentrates first line, fresh frozen plasma second line. Disagreement line rewritten. |
| 2 | rifampicin ×2 + fixed-dose tablets ×7 | The contraceptive interaction was writer knowledge. The page prints it. | Sourced text replaces it (MSF/PIH 9.4.1 and the rifampicin sheet): rifamycins reduce the effect of implants and oral contraceptives; use an IUD or a progestogen-only injectable (medroxyprogesterone) for the whole treatment. Also added the printed drug classes ("antimicrobials, some antiretrovirals, some hormones, antidiabetics", warfarin). |
| 3 | nifedipine | "UIHC clinic use is limited to 6 weeks or less after birth" was a misread. UIHC sets no postpartum time limit. The 6-week line is an exception: severe high BP found in clinic up to 6 weeks after birth may be treated while awaiting transport. | Corrected. Added the printed fetal heart-rate notification trigger, the NSW monitoring rule (every 5–15 min until 150/95 or less for 3 readings, then hourly for 4 h), and the full NSW first-line wording. "Up to 50 mg in 40 min" is now labelled vetter arithmetic. |
| 4 | vitamin_k_rodenticide ×2 | "Onset 48–72 hours (Quebec)" was ambiguous: Quebec prints it as "Onset of action on INR". Quebec prints IM as "no longer recommended", not "generally not recommended". | Replaced with the printed timings from EPA (12–24 h coumarin; brodifacoum about 48 h; a normal PT/INR at 48–72 h makes significant bleeding very unlikely) and Quebec. Route wording fixed. Quebec INR monitoring intervals, the stopping rule and the IV risks added. |
| 5 | ethambutol_tb | The printed renal schedule was missing. | Added: 15–25 mg/kg **three times a week**. |
| 6 | fluconazole_thrush_child | "MSF/WHO usually use a local treatment first" is not on the MSF page. MSF prints only "moderate to severe" thrush. | Relabelled as a vetter adaptation pointing to the live nystatin entries. |
| 7 | fluconazole ×5 | Missing printed text: MSF liver monitoring in long courses; the SmPC renal steps (100% / 50% / dialysis); the SmPC 4.6 wording ("standard doses and short courses"). | Added or aligned. Child ×2: the SmPC 12–17 sentence and "100/200/400 mg ≈ 3/6/12 mg/kg" added. |
| 8 | fluconazole_thrush_child (newborn) | The sources differ on day 14. MSF: 72 h under 14 days, 48 h at 14 days and over. SmPC: 72 h at 0–14 days, 48 h at 15–27 days. | Both shown. SmPC (the longer interval) is the stricter for day 14. The SmPC newborn maxima (12 mg/kg per 72 h or per 48 h) are noted. |
| 9 | isoniazid ×2 | Pyridoxine for the breastfed infant (5 mg) and the printed interactions (antiseizure drugs, benzodiazepines, warfarin) were missing. The live pyridoxine ids were not named. The Hh pyridoxine doses were missing. | Added. Both live ids are now named: `pyridoxine_isoniazid_prevention` and `pyridoxine_isoniazid_neuropathy`. |
| 10 | all TB ×16 | The shared pregnancy line left out "for the whole treatment course" for pyridoxine. The printed liver monitoring was missing. | Fixed. The live `vitamin_k_newborn_term` id is now named. Added Table 9.4: LFTs at baseline and monthly with pre-existing liver disease. Pyrazinamide ×2: Appendix 12 CrCl <30 threshold added. |
| 11 | rifampicin ×2 contraindication | My read printed only "hypersensitivity reaction or severe haematologic disorders". | The printed short form was added. The drafter's fuller wording is kept, marked "not seen in this read". |
| 12 | B12 ×2 | | Added from the page: "seek urgent haematology advice first" (nerve symptoms); anaemia corrects within 2 months and nerve signs within 6 months; twice-yearly 1 mg injections as the diet-related alternative; injections may be preferred for the elderly and vegans. The folic-acid line is marked as not on the page. |

## Checked and match (re-opened)
- **MSF/PIH drug sheets:** every H/R/Z/E dose, range, maximum and hepatic rule (rifampicin 8 mg/kg), pyrazinamide renal schedule, adverse effects, contraindications, isoniazid risk groups, and Hh doses.
- **Table 9.1** (all 4 regimens) and **9.4.1** (vitamin K 10 mg for 2 weeks; neonate 1 mg IM).
- **Appendix 13, 30 kg and over** (PDF and online page): EHZR 2 / 2½ / 3 / 4 / 4 and HR 2 / 3 / 3 / 4 / 4. The online page puts the HR table under "13.1 … Continuation phase". The PDF read mislabelled it as the 2HPZ-Mfx table. The quirks the drafter flagged (35–39 kg: 2½ EHZR but 3 HR; 22–29 kg prints 3 HR, then 30–34 kg prints 2) are as printed.
- **Weight bands meet with no gaps.** The calculator counts min as inclusive and max as exclusive: under 30 / 30+, and 30–35 / 35–40 / 40–55 / 55+. A 30 kg child is sent to the 30 kg+ entries.
- **MSF fluconazole:** every dose and the "1 month and over" start. **SmPC 4.2/4.3/4.6:** every adult and child dose, the 400 mg child maximum, and the newborn intervals.
- **UIHC:** 10 / 20 / 20 mg at 20 minutes, the BP goal, kinetics and notification values. **NSW:** 10–20 mg, max 40 mg, repeat after 45 min, targets.
- **EPA:** 10–50 mg adult, 5–10 mg or 0.4 mg/kg child, 100–400 mg initially, 3–4 months, no empirical use, no K3/K4, FFP. **Quebec:** 2.5–10 mg / 1–5 mg by mouth, 5–10 mg / 1–5 mg IV, no prophylaxis, pregnancy "Safety has not been established".
- **NHS SWL:** every B12 dose and the monitoring.

## Flags checked
pregnancy_only is set on nifedipine and on vitamin_k_rifampicin_late_pregnancy; both refuse unless pregnant=True. avoid_in_pregnancy is set only on the 5 fluconazole entries, because both MSF and SmPC restrict pregnancy use. TB entries have no avoid flag (MSF: "no contra-indication"). Vitamin K rodenticide has no avoid flag (Quebec: use if the risk is significant). 3 PREGNANCY WARNINGs fire.

## Status (25): 1 Verified, 24 Provisional
- **fluconazole_vaginal_candidiasis_adult → Verified.** MSF (Tier 1) and the Genus SmPC (Tier 2) are different publishers and both print 150 mg as a single dose for adults (vaginal candidiasis and balanitis). The SmPC row now reads cleanly.
- The rest stay Provisional. TB: one publisher. Vitamin K in pregnancy and B12: one source each. Fluconazole thrush and cryptococcal, nifedipine, vitamin K rodenticide: two publishers, but the doses differ.

## For vetter B (dangers or checks to add)
- Fixed-dose tablets under 30 kg are still NOT used. The PDF read returned rows, but the tool "inferred the column for each value from the dash positions". A clean table would settle this.
- A child under 30 kg asking for the fixed-dose tablet entries gets no pointer to the single-drug entries (only a warning). A cross-name pointer would fix it.
- Vitamin K child at 0.4 mg/kg goes past EPA's 10 mg fixed top above 25 kg (15 y, 50 kg: 20 mg per dose, 80 mg a day). No child maximum is printed.
- Fluconazole cryptococcal child at 15 y: MSF 12 mg/kg = 600 mg. The SmPC child maximum of 400 mg stops at 11.99 y, because the SmPC leaves 12–17 to the prescriber.

## Not re-opened
None. All 9 source URLs were re-opened.

## Sites needing approval
None new. (Drafter's list stands: unmc.edu, uth.edu, childrensmn.org, jsomonline.com, health.qld.gov.au.)

## Sweep 1: new tests that may now be needed
- 29.9 / 30 / 34.9 / 35 / 54.9 / 55 kg edge tests for the TB entries.
- The 0.037 y vs 0.039 y newborn fluconazole interval.
- The Quebec active-bleeding alternative must keep the 125 mg/day text.
- A weekly frequency ("3 times a week") must not be read as daily.

## Sweep 2: possible inaccuracies relied on
- Every read is a fetch-tool summary or paraphrase, not raw text.
- The full rifampicin contraindication wording was not seen in my read.
- The MSF/PIH Appendix 13 lower rows are unreliable in every read so far.
- Quebec's "Onset of action on INR" may mean vitamin K's own onset, not the poison's. The wording is ambiguous, so both EPA and Quebec are shown.
- Chosen numbers (a source would settle each; a design of experiment would not help): the 0.083 / 17.99 / 0.038 y edges and the 3–6 mg/kg newborn range (writer adaptation).
