# MED_VET_7_B — vetter B (independent second vet), round7 (25 entries)
2026-12-23. Backup: `round7.before_vetB.json`. Edit script `/home/claude/scratch/vet7B/edit.py`, 36 logged changes (`/home/claude/scratch/vet7B/editlog.txt`). **1 of 15 WebSearches, 20 of 25 page fetches.** Every domain was checked with grep against `cards/approved_sites.txt` before fetching. No mirrors or copies were opened. Every source was re-read from scratch; A's notes were not trusted. The fetch tool returns summaries with short quotes, not raw text.
Calculator: temp copy `/home/claude/scratch/vet7B/data` (live + 25). 10 people × 25 → `MED_VET_7_B_calc_run.txt` (A's 7 plus 12 y/29.9 kg, 15 y/45 kg and a 20-day 3.5 kg newborn). validate() gave 0 errors and found 0 duplicate ids. `test_server.py`: 11 passed. Full `homestead_tools` on the merged copy: 38 passed. No controlled substances. drug_doses.json was not touched.

## Pages opened (20)
MSF/PIH TB PDF guideline-1063 (offsets 0, 100k, 200k, 300k ×2, 400k), MSF node/1205 (Appendix 13 online), MSF fluconazole, emc SmPC 5268 (×2), EPA RMPP ch.18 (×2), Quebec vitamin K1 (×2), UIHC, NSW SESLHD, NHS SWL (×2), WHO tbksp node/2145 (who.int; the table is an image), PMC5909210 Table 2 (ncbi.nlm.nih.gov).

## Errors fixed (worst first)
1. **Fluconazole + rifampicin (5 entries).** Only MSF's "12 hours apart" was shown. SmPC 4.5 prints different advice: rifampicin cut fluconazole AUC by 25%, so "an increase of the fluconazole dose should be considered". Added. Both are kept.
2. **Fluconazole liver deaths (5).** Missing: SmPC 4.4 "rare cases of serious hepatic toxicity including fatalities", stop immediately, and QT/torsades. Added.
3. **Contraception (9: rifampicin ×2 and the fixed-dose tablets ×7).** "For the whole TB treatment" is not printed. It is now labelled a vetter adaptation. The printed 9.4.1 and sheet wording is quoted.
4. **Ethambutol.** The sheet prints both "do not administer … severe renal impairment" and "renal insufficiency 15–25 mg/kg 3 times a week". The contradiction is now shown, with a get-help note. Added "from the 4- and 6-month regimens" and the Appendix 17 rule: stop if red-green colour vision is lost.
5. **Nifedipine.** Added from UIHC: first-line only "if no IV access or contraindications to labetalol or hydralazine"; post-goal monitoring (every 10 min for 1 h, 15 min for 1 h, 30 min for 1 h, then hourly for 4 h); steps for low BP. Added the NSW thresholds (150/95 "severe", 160/110 "urgent") beside UIHC's 160/110.
6. **Vitamin K rodenticide (2).** Quebec's softer key-point wording on IM ("generally not recommended") was added beside the administration wording ("no longer recommended"). Added: consult a poison centre; bleeding risk higher at INR >5 and in elderly or hypertensive patients.
7. **Rifampicin contraindication.** The full wording (thrombocytopenia, purpura, previous rifamycin) is now confirmed on the page. A's "not seen" duplicate line was removed. The 6HRZEto TB-meningitis dose (20 mg/kg, max 600 mg) was added as a separate use, not drafted.
8. **Isoniazid (2).** Added Appendix 17 pyridoxine: 10 mg for adults and for children 5 kg and over. It is shown beside the sheet's child 5–10 mg. Both are kept.
9. **Cyanocobalamin.** The writer-adaptation line is now partly sourced from SWL: "parenteral therapy should be preferred" in manifest deficiency; about 1% of a 1 mg oral dose is absorbed.

## A's open items
- **Fixed-dose tablets under 30 kg:** resolved by pointer. All 7 entries now put the four single-drug ids first in seek_help and warnings, and the refusal returns both (checked in the calculator). Still no under-30 kg tablet counts. MSF node/1205 is still garbled, and the WHO tbksp table is an image. A clean WHO-based table was read: PMC5909210 Table 2 (Trials 2018;19:237), "Number of tablets to be taken once daily based on WHO guidelines". Dispersible H50/R75/Z150 (intensive) and H50/R75 (continuation): 3.0–3.9 kg 0.75; 4.0–7.9 kg 1; 8.0–11.9 kg 2; 12.0–15.9 kg 3; 16.0–24.9 kg 4; 25 kg and over use the adult formulation. Ethambutol 100 mg tablets follow the same counts where used. **These counts are NOT on any entry.** They need drafting and two vetters in a later round, and they are single-source.
- **Vitamin K child maximum at 0.4 mg/kg:** EPA and Quebec were re-opened. Neither prints a child maximum or weight cut-off, and Quebec's child doses are flat (1–5 mg). The gap is now explicit in the disagreements (25 kg crossover; 50 kg = 20 mg a dose). No cap was invented.
- **Fluconazole cryptococcal, 12–17 y:** resolved. SmPC: "A maximum dose of 400 mg daily should not be exceeded in paediatric population", and its paediatric population is 0–17 y. For 12–17 the prescriber picks adult or child posology. The SmPC alternatives in both child entries now run to 17.99 y. At 15 y/45 kg: MSF gives 540 mg; SmPC gives 270–540 mg capped at 400 mg. The 12–17 disagreement line was added.

## Per entry
| Entry | Result | Note |
|---|---|---|
| isoniazid ×2 | fixed | Every dose, max, contraindication, adverse effect, risk group, Hh line and interaction checked |
| rifampicin ×2 | fixed | Doses, 600 mg, hepatic 8 mg/kg and interaction classes match |
| pyrazinamide ×2 | pass | Doses, 2000 mg, renal 25 mg/kg 3×/week, adverse effects match |
| ethambutol_tb | fixed | 15–25 mg/kg, 1200 mg, renal schedule match |
| hrze_fdc ×4, hr_fdc ×3 | fixed | 30 kg and over rows match (EHZR 2 / 2½ / 3 / 4; HR 2 / 3 / 3 / 4); strengths match; pointer added |
| vitamin_k_rifampicin_late_pregnancy | pass | 10 mg PO daily for 2 weeks; neonate 1 mg IM |
| fluconazole_thrush_child | fixed | MSF 3–6 mg/kg max 200 mg; SmPC 6→3 mg/kg max 400 mg; newborn 72 h/48 h |
| fluconazole_thrush_adult | fixed | MSF 50–200 mg (max 400 mg); SmPC 200–400 then 100–200 mg, 7–21 / 14–30 days |
| fluconazole_vaginal_candidiasis_adult | fixed (warnings only); **Verified kept** | MSF and SmPC both print 150 mg single dose; recurrent schedule matches |
| fluconazole_cryptococcal_child / _adult | fixed | MSF 12 mg/kg / 1200 mg then 800 mg; SmPC 400 then 200–400 mg (800 mg max) |
| nifedipine | fixed | UIHC 10/20/20 mg at 20 min; NSW 10–20 mg, 45 min, max 40 mg; targets match |
| vitamin_k_rodenticide_child / _adult | fixed | EPA 10–50 mg, 5–10 mg or 0.4 mg/kg, 100–400 mg; Quebec 2.5–10 / 1–5 / 5–10 / 1–5 mg, 125 mg/day row and "At least 100 mg" context match |
| hydroxocobalamin | pass | Every SWL regimen, pregnancy referral and monitoring line confirmed |
| cyanocobalamin | fixed | 50–150 micrograms matches |

No entry failed.

## Status (25): 1 Verified, 24 Provisional
Same as A; no change made or warranted. The TB entries come from one publisher. B12 and vitamin K in pregnancy have one source each. The other entries have two publishers whose doses differ.

## Fit to merge: yes
There are no wrong numbers, and every figure was re-read on an opened page. The calculator and the tests pass.

## Suggestions for the lead (not done)
- Code idea: give the fixed-dose refusals a cross-name `use_instead`, e.g. an optional `see_ids` field in the entries. For now the pointer is only text.
- Draft the paediatric fixed-dose entries from the PMC table above. A second, different publisher is needed for Verified.

## Sites needing approval
None.

## Sweep 1: new tests that may now be needed
- A fixed-dose refusal under 30 kg must return the pointer as seek_help[0].
- Fluconazole child at 15 y: the SmPC alternative must cap at 400 mg.
- The ethambutol renal contradiction text must be present.

## Sweep 2: possible inaccuracies relied on
- All reads are fetch-tool summaries. The Appendix 13 rows under 30 kg are still unreliable.
- The PMC table restates WHO; it is not the WHO page itself.
- Chosen edges (0.038 / 0.077 / 0.083 / 17.99 y; the fixed-dose band edges) are writer choices that a source would settle. A design of experiment would not help.
