# Medicine vetter A, round 14 (2026-12-24): append-only live patches, WHO-PQ TB090 on adult HRZE entries

I worked independently and did not read MED_VET_14_B. The only file I edited is this one. drug_doses.json and the staged files are untouched, and nothing was merged.

**Web:** 3 searches, 6 page fetches. who.int was grepped in cards/approved_sites.txt before every fetch (line 340). Every URL was fetched exactly as a search returned it, with no redirects, no curl and no mirrors. All reads are fetch-tool summaries, but the WHO-PQ rows came back as short per-cell quotes.

**Checks:**
- `--validate-only`: 9 patches, no errors. The stored JSON is identical to the script's PATCH (no "differs" note). **0 live fields changed**, 52 items appended, nothing removed, and the script declares no set/set_items. Live hash 5c6711604a059492 is unchanged.
- pytest: 59 passed.
- Calculator grid on the patched temp copy: `/home/claude/scratch/r14vA/grid.py`, with output in `grid_out.txt`.

## 1. WHOPAR TB090 part 4, section 4.2: every row confirmed word for word
I re-opened `extranet.who.int/prequal/sites/default/files/whopar_files/TB090part4v1.pdf` twice (stored copy dated 2026-12-22).
- Lead-in: "Typical recommended doses for initial (intensive phase) treatment in adults and children weighing more than 25 kg:"
- Rows, as quoted cell by cell:
  - "25–29.9 kg" | "2 tablets once daily"
  - "30–34.9 kg" | "3 tablets once daily"
  - "35–64.9 kg" | "4 tablets once daily"
  - "65 kg and over" | "5 tablets once daily"
- The table is for the intensive phase only, which is "normally 2 months". There is no continuation table, only the sentence "generally followed by treatment with isoniazid and rifampicin (continuation phase)".
- "is not suitable for patients with a body weight below 25 kg".
- "Adults" appears only in the lead-in. The section has no other age limit, and the elderly subsection says no special regimen is needed.
- Section 2: "Ethambutol hydrochloride/isoniazid/pyrazinamide/rifampicin 275mg/75mg/400mg/150mg film-coated tablets." Date of revision: "March 2026".

**Rulings**
- **"More than 25 kg" vs a first row that starts at 25:** exactly 25 kg **is covered**. Two printed statements say so: the row "25–29.9 kg" and the exclusion "below 25 kg". Only the loose lead-in phrase says otherwise. This is labelled a vetter inference, and it adds no number.
- **Band edges:** I accept 25 to <30, 30 to <35, 35 to <65 and 65 and over. This is the round 12–13 rule: the next row's start closes the gap. These are printed bands, so a design of experiment would not help.
- **Tier: 1 is accepted.** It is a WHO-published document. It holds product information, so it counts as **one publisher** with WHO Table 5.7 for agreement. It is a single source, so every entry stays **Provisional** (correct as drafted).
- **Letter-order inference: sound.** Section 2 maps E275/H75/Z400/R150, which is the same tablet as HRZE 75/150/400/275 and MSF EHZR 275/75/400/150. It adds no number.

## 2. The disagreement notes against the figures already on each entry: all correct
| Entry | WHO-PQ | MSF/PIH on entry | WHO 5.7 on entry | Note correct? |
|---|---|---|---|---|
| 25to29 | 2 | 2 EHZR + 1 H100 (alt, 23-29 row) | 2 (main, gate 19.99) | yes |
| 30to34 | 3 | 2 (main) | 3 (alt, gate 19.99) | yes, but SHINE is missing (V3) |
| 35to39 | 4 | 2 1/2 (main) | 4 (alt) | yes, but SHINE 35–36.9 is missing (V4) |
| 40to54 | 4 | 3 (main) | 4 (alt) | yes |
| 55kg | 5 at ≥65 | 4 (main, ≥55) | 5 (alt ≥65) | yes. The 55–<65 agreement (4 = 4) is correctly recorded as a warning, not as an alternative |

- The 25to29 "supersedes" warning quotes live warnings[17] and [18] accurately.
- The sentence in [17], "only dose read … not limited to children/adolescents", is now false. Appending a supersede line is acceptable under this round's append-only brief.
- The cleaner option is the round-13 standard (edit in place and archive the old text verbatim), which the lead could adopt in a later round. It is not required, because no dose is wrong.

## 3. SHINE (drafter's open point): disagreement text to add
The live SHINE row (Clin Infect Dis 2021 Table 1, a trial in children, adult-formulation row "25.0-36.9 kg" = 2 tablets) is already on the 25to29, 30to34 and 35to39 intensive entries.
- It agrees with WHO-PQ at 25–29.9 kg.
- It conflicts with WHO-PQ at 30–34.9 kg (3) and at 35–36.9 kg (4).
- The texts in V2–V4 below use only numbers already on those entries or read on TB090.

## Verdicts
| # | entry | verdict | fixes |
|---|---|---|---|
| 1 | hrze_fdc_tb_intensive_25to29kg | **FIX** | V1, V2 |
| 2 | hrze_fdc_tb_intensive_30to34kg | **FIX** | V1, V3 |
| 3 | hrze_fdc_tb_intensive_35to39kg | **FIX** | V1, V4 |
| 4 | hrze_fdc_tb_intensive_40to54kg | **FIX** | V1 |
| 5 | hrze_fdc_tb_intensive_55kg | **FIX** | V1 |
| 6–9 | hr_fdc_tb_continuation_25to29 / 30to34 / 35to54 / 55kg | **PASS** | — |

**Totals: 4 PASS, 5 FIX, 0 HOLD.** All the fixes are appends only, with no count, band or gate changes.

## Required merge changes (append to the staged patch, rerun validate + smoke + grid.py + pytest, then commit and push)
- **V1 (patches 1–5): append to field_notes.** "Vetter A round 14 (2026-12-24): WHO-PQ TB090 part 4 section 4.2 re-read in two fetches; per-cell quotes '25–29.9 kg' '2 tablets once daily', '30–34.9 kg' '3 tablets once daily', '35–64.9 kg' '4 tablets once daily', '65 kg and over' '5 tablets once daily'; intensive phase only; 'adults' appears only in the lead-in. Ruling: exactly 25 kg IS covered — the first row prints '25–29.9 kg' and the section says the tablet 'is not suitable for patients with a body weight below 25 kg' (vetter inference; resolves the drafter's open 'more than 25 kg' note). Band edges, Tier 1 (one publisher with WHO Table 5.7) and the letter-order inference (section 2: 'Ethambutol hydrochloride/isoniazid/pyrazinamide/rifampicin 275mg/75mg/400mg/150mg') accepted."
- **V2 (patch 1): append to disagreements.** "25 to under 30 kg, intensive phase (vetter A round 14): the SHINE trial paper (Clin Infect Dis 2021 Table 1, children; live warning on this entry, unverified copy) prints an adult-formulation row '25.0-36.9 kg' = 2 HRZE 75/150/400/275 tablets. At 25 to under 30 kg this agrees with WHO-PQ TB090 '25–29.9 kg 2 tablets' and WHO Table 5.7 (2). Different populations: SHINE is a trial in children; WHO-PQ is printed for adults and children over 25 kg. Above 29.9 kg SHINE still gives 2 where WHO-PQ gives 3 (30–34.9 kg) and 4 (35–64.9 kg): see hrze_fdc_tb_intensive_30to34kg and hrze_fdc_tb_intensive_35to39kg."
- **V3 (patch 2): append to disagreements.** "30 to under 35 kg, intensive phase (vetter A round 14): WHO-PQ TB090 '30–34.9 kg 3 tablets' (adults and children over 25 kg) differs from the SHINE trial paper (Clin Infect Dis 2021 Table 1, children) adult-formulation row '25.0-36.9 kg' = 2 HRZE tablets, which agrees with the MSF/PIH main dose (2). Different populations and band layouts (SHINE: children in a trial). All kept, neither ranked (a tablet count, not a limit)."
- **V4 (patch 3): append to disagreements.** "35 to 36.9 kg, intensive phase (vetter A round 14): the SHINE trial paper (Clin Infect Dis 2021 Table 1, children) adult-formulation row '25.0-36.9 kg' gives 2 HRZE tablets; WHO-PQ TB090 '35–64.9 kg' gives 4; MSF/PIH Appendix 13 '35-39' gives 2 1/2 (main dose). Above 36.9 kg the SHINE row does not apply. Different populations and band layouts (SHINE: children in a trial; WHO-PQ: adults and children over 25 kg). All kept, neither ranked."

## 4. Calculator results (patched temp copy; generic intensive indication; ages 15, 19, 20, 40 × 11 weights = 44 cases)
- **Ages 15 and 19:**
  - 25–29.99 kg: the WHO 5.7 main dose (2), with MSF/PIH and WHO-PQ shown applies True.
  - 30–<65 kg: the MSF/PIH main dose, with WHO 5.7 and WHO-PQ applies True.
  - Exception at 64.99 kg: both alternatives show applies False. This is by design: WHO-PQ (4) equals the main dose (4), and the agreement is recorded as a warning.
  - 65 and 70 kg: both apply True.
- **Ages 20 and 40:**
  - 25, 27 and 29.99 kg: `main_dose_withheld`, with doses = MSF/PIH + WHO-PQ returned **on the first call**.
  - 30–<65 kg: the MSF/PIH main dose, WHO 5.7 applies False, and WHO-PQ applies True. At 64.99 kg WHO-PQ shows False because it agrees.
  - 65 and 70 kg: WHO-PQ applies True.
- **Cases with a dose withheld and nothing offered: 0.** No errors, and no use_instead.

## 5. Leads for next round (searched only, nothing drafted)
- **WHO-PQ HR 75/150 continuation sheets were found and read once each:**
  - TB085 part 4 (rev. September 2025) and TB068 part 4 (Lupin, rev. July 2025). Both print: "Less than 25 kg" alternative formulation; "25 to less than 30 kg" 2; "30 to less than 35 kg" 3; "35 to less than 65 kg" 4; "65 kg and over" 5 tablets.
  - Section 4.1 of both says "indicated in patients weighing 25 kg or over".
  - **Neither says "adults" or "children".** So "applies to adults" would be an inference, unlike TB090.
  - Both are the same publisher (WHO-PQ).
- **A4.1 as text:** a search for the exact table title returned only tbksp node/3053 (en/fr/es/ru) and the 2022 Module 4 item page. The fr/node/3053 page also embeds A4_TableA4-1.gif, so it is still an image. A4.1 stays a GAP.

## Sweeps
- **New tests:**
  - Regression: an adult at 25–<30 kg gets MSF/PIH + WHO-PQ on the first call.
  - At age 40, WHO-PQ applies True at 30, 34.99, 35 and 65 kg, and False at 64.99 kg.
  - 25.0 kg is covered by the WHO-PQ alternative.
- **Possible inaccuracies:**
  - The TB090 reads are fetch-tool output, but they are consistent across 4 reads by the drafter and me.
  - TB090 covers one product, and it does not name its source WHO table.
  - SHINE is still marked as an unverified copy on the live entries.
