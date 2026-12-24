# Medicine vetter A, round 15 (2026-12-24): WHO-PQ HR 75/150 continuation bands on the 4 adult HR entries

I worked independently and did not read MED_VET_15_B. The only file I edited is this one. drug_doses.json and the staged files are untouched, and nothing was merged.

**Web:** 3 searches, 6 page fetches (budget 5 / 8). who.int was grepped in cards/approved_sites.txt before every fetch (line 340). Every URL was fetched exactly as a search returned it, with no redirects, no curl and no mirrors. All reads are fetch-tool summaries; the table rows came back as per-cell quotes.

**Checks:**
- `--validate-only`: 4 patches, no errors, the stored JSON matches the script's PATCH (no "differs" error). **0 live fields changed**, 52 items appended, nothing removed. Live hash 9e176dfc165d70e0 unchanged.
- pytest: 70 passed.
- Calculator grid on a patched temp copy: `/home/claude/scratch/r15vA/grid.py`, output in `grid_out.txt` (56 cases).

## 1. WHOPAR TB068 and TB085 part 4, sections 4.1–4.2: every row confirmed word for word
**TB068 part 4 v2** (`.../whopar_files/TB068part4v2_1.pdf`), two fetches, stored copy 2026-12-24:
- Headers: "Patient's weight" | "Daily dose of isoniazid/rifampicin" | "Number of [TB068 trade name] tablets".
- Rows: "Less than 25 kg" | "An alternative formulation should be used to supply the appropriate dose"; "25 to less than 30 kg" | "150 mg/300 mg" | "2"; "30 to less than 35 kg" | "225 mg/450 mg" | "3"; "35 to less than 65 kg" | "300 mg/600 mg" | "4"; "65 kg and over" | "375 mg/750 mg" | "5".
- 4.1: "patients weighing 25 kg or over"; also prevention in persons at risk. 4.1 has no "once daily".
- 4.2, in printed order: "For the initial, two-month intensive phase of treatment, isoniazid and rifampicin should be combined with pyrazinamide…"; "For the subsequent continuation phase of treatment, [TB068 trade name] is used alone"; "[TB068 trade name] is taken once daily in the following doses."; the table; then "Treatment is normally given for a total of 4 or 6 months, depending on the regimen."
- Section 2: "Each film-coated tablet contains 150 mg rifampicin and 75 mg isoniazid." Revision: July 2025.
- "adult", "children", "paediatric", "elderly" and "adolescent" do not appear in 4.1–4.2.

**TB085 part 4 "WHO-recomm"** (`.../whopar_files/TB085part4_WHO-recomm.pdf`), two fetches, stored copy 2026-12-23:
- The same headers (product name "[Isoniazid/Rifampicin tablet 75mg/150mg]"), the same five rows, cell for cell.
- 4.1: "is indicated in patients weighing 25 kg or over for the treatment of tuberculosis due to Mycobacterium tuberculosis"; also prevention.
- 4.2 has the same order: intensive sentence, continuation "used alone", once daily, table, "total of 4 or 6 months". None of the five age words appear. Revision: September 2025.

**Companion sheets (inference fact 2)**, one fetch each:
- TB070 (Lupin Limited, Mumbai; July 2022) and TB090 (March 2026) both print "Typical recommended doses for initial (intensive phase) treatment in adults and children weighing more than 25 kg:", with rows "25–29.9 kg" 2, "30–34.9 kg" 3, "35–64.9 kg" 4 and "65 kg and over" 5 tablets once daily.
- **Both** say the 2-month phase "is generally followed by treatment with isoniazid and rifampicin (continuation phase)". The draft credits only TB090 with this (see O1).

**Rulings**
- **R1. TB085 is WHO-recommended text, not a second maker's leaflet.** Its header says "WHO-recommended information for HCP", and the opening page says "WHO-PQ recommended clinical and preclinical information for the health care provider" that "reflects the recommendations of current WHO guidelines". The product name is a bracketed placeholder. No manufacturer is named: sections 6–8 defer to the reference authority and to WHOPAR part 1, and section 2 gives no composition detail. It attaches to prequalified product TB085, whose maker (in part 1) was not read. So TB068 and TB085 confirm the read, not the fact. The drafter's field note says this correctly. The publisher is the same either way, so status is unaffected.
- **R2. Band edges and Tier 1 are accepted.** The edges are printed as "to less than", so no choice was needed and a design of experiment would not help. All four WHO-PQ sheets and WHO 5.7 count as one publisher, so all 4 entries correctly stay **Provisional**.
- **R3. The adult-use inference is sound.** Both facts were re-read. "Same band edges" holds under the round-14 ruling ("25–29.9" = 25 to <30 and so on). It adds no number and no dose.

## 2. The disagreements against the figures already on each entry: all correct
| Entry | WHO-PQ alt (clip) | MSF/PIH on entry | WHO 5.7 on entry | SHINE on entry | Note correct? |
|---|---|---|---|---|---|
| 25to29 | 2 (25–30), covers_outside_main True | 3 (22-29 row, alt) | 2 (main, gate 19.99) | 2 (warning W3) | yes |
| 30to34 | 3 (30–35) | 2 (main) | 3 (alt, gate 19.99) | 2 (source + disagreement) | yes |
| 35to54 | 4 (35–55, from row 35–<65) | 3 (35-39 and 40-54 rows) | 4 (35-<50, 50-<65) | 2 at 35–36.9 | yes |
| 55kg | 5 (min 65, no max) | 4 (55-70, over 70) | 5 (≥65); 4 at 50-<65 | — | yes. 55–<65: 4 = 4 = 4 is correctly a warning, not an alternative |

- The inference warning names both facts.
- The clipping is right: none of the bands overlap or leave a gap at 30, 35, 55 or 65 kg (grid below).
- **Gap in the 25to29 "supersedes" warning (V2):** it supersedes sentences in warnings[16] and [17], but warnings[15] holds the same claim, which is now false: "the MSF/PIH Appendix 13 row (no age limit printed) is the only row read that is not limited to children/adolescents".

## 3. "Total for both phases" is a reading, not printed (V1)
Both sheets print only "Treatment is normally given for a total of 4 or 6 months, depending on the regimen". The sentence comes after the intensive-phase and continuation-phase sentences. Neither sheet says whether the total includes the 2-month intensive phase; the TB085 fetch said so explicitly. The label must say this is a reading.

## Verdicts
| # | Entry | Verdict | Fixes |
|---|---|---|---|
| 1 | hr_fdc_tb_continuation_25to29kg | **FIX** | V0, V1, V2 |
| 2 | hr_fdc_tb_continuation_30to34kg | **FIX** | V0, V1 |
| 3 | hr_fdc_tb_continuation_35to54kg | **FIX** | V0, V1 |
| 4 | hr_fdc_tb_continuation_55kg | **FIX** | V0, V1 |

**Totals: 0 PASS, 4 FIX, 0 HOLD.** The fixes are text only, with no count, band, gate or status changes. Every patch stays append only.

## Required merge changes (edit the staged script, regenerate, rerun validate + smoke + grid.py + pytest, then commit and push)
- **V0 (patches 1–4): append to field_notes.** "Vetter A round 15 (2026-12-24): TB068 part 4 v2 and TB085 part 4 section 4.1-4.2 re-read in two fetches each; all five rows confirmed cell for cell ('25 to less than 30 kg' '150 mg/300 mg' '2'; '30 to less than 35 kg' '225 mg/450 mg' '3'; '35 to less than 65 kg' '300 mg/600 mg' '4'; '65 kg and over' '375 mg/750 mg' '5'; 'Less than 25 kg' alternative formulation), 'patients weighing 25 kg or over', 'taken once daily', continuation phase 'used alone'. TB070/TB090 lead-in re-read once each. Ruling: TB085 is WHO-PQ recommended text (header 'WHO-recommended information for HCP'; product name a bracketed placeholder; no manufacturer named), not a second maker's leaflet; it confirms the read, not the fact. Band edges, Tier 1, one publisher and the adult-use inference accepted; status Provisional."
- **V1 (patches 1–4): replace the staged `duration` text** (staged text, not a live value) with: "'Treatment is normally given for a total of 4 or 6 months, depending on the regimen' (WHO-PQ TB068 and TB085 section 4.2, printed after the sentences on the 'initial, two-month intensive phase' and the continuation phase). The sheets do not say whether this total includes the intensive phase; reading it as the total for both phases is a reading, not printed (drafter round 15; relabelled vetter A round 15)."
- **V2 (patch 1): reword the start of the supersede sentence in the 25to29 warning** to: "This supersedes the sentence 'the MSF/PIH Appendix 13 row (no age limit printed) is the only row read that is not limited to children/adolescents' in the 'Who the main dose is for' warning, the sentence 'This is the only dose read for this weight that is not limited to children/adolescents' in the age-gate warning, and 'the MSF/PIH row as the dose' in the age-20 warning; old text kept as is." Make the same edit to the MED_DRAFT_15 line that cites warnings[16]/[17] (the indexes become [15]–[17]).

**Optional (lead's call, no number added):**
- O1: in the inference warning, change "and TB090 says the intensive phase is generally followed by isoniazid and rifampicin" to "and TB090 and TB070 both say…". Both were read this round.
- O2: TB085 source text: add "header 'WHO-recommended information for HCP'; product name a bracketed placeholder".

## 4. Calculator results (patched temp copy; generic continuation indication; ages 15, 19, 20, 40 × 14 weights = 56 cases)
- **Ages 15 and 19:**
  - 25–29.99 kg: the WHO 5.7 main dose (2), with MSF/PIH and WHO-PQ shown applies True.
  - 30–54.99 kg: the MSF/PIH main dose, with WHO 5.7 and WHO-PQ applies True.
  - 55 and 64.99 kg: both show False. This is by design, because they agree with the main dose.
  - 65 and 70 kg: both apply True.
- **Ages 20 and 40:**
  - 25, 27 and 29.99 kg: `main_dose_withheld`, and doses = MSF/PIH + WHO-PQ are given **on the first call**.
  - 30–54.99 kg: MSF/PIH main dose, WHO 5.7 False, WHO-PQ True.
  - 55 and 64.99 kg: WHO-PQ False (agreement).
  - 65 and 70 kg: WHO-PQ True.
- **24.99 kg (all ages):** error "No vetted dose covers this person; get help". This is unchanged from before. The sheets say an alternative formulation should be used below 25 kg, and the entries' "CHILD UNDER 25 kg" warning points to the hrz child entries.
- **Cases with a dose withheld and nothing offered: 0.** No doubling at 30, 35, 55 or 65 kg.

## Sweeps
- **New tests (for the merge):**
  - Age 20 at 25.0 kg gets MSF/PIH + WHO-PQ on the first call.
  - Age 20 at 30, 35 and 65 kg: WHO-PQ applies True.
  - At 55 and 64.99 kg: False.
  - A test that the 25to29 supersede warning names all three superseded sentences.
- **Possible inaccuracies:**
  - Every read is a fetch-tool summary, but 8 reads agree on the rows (4 by the drafter, 4 by me).
  - TB085's maker (part 1) was not read.
  - The adult use is an inference.
  - SHINE is still an unverified copy.
  - Outside this round: the below-25 kg error does not name the hrz child entries in the calculator answer itself (it relies on the warnings).
