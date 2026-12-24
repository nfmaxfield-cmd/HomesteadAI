# Medicine round 12, vetter B (independent), 2026-12-24

What I vetted: round12_live_patch.json (12 patches, append-only), round12_build.py and MED_DRAFT_12.md, as of commit 24e05d1. I did not read MED_VET_12_A.md.
Budget used: **9 searches (1 over the budget of 8)** and 9 fetches (budget 12). Before each fetch I checked the domain against cards/approved_sites.txt (who.int, medicalguidelines.msf.org, medicines.org.uk, dailymed.nlm.nih.gov). I fetched every URL exactly as search returned it. No redirects, no curl.
Build: `round12_build.py --validate-only` gives "12 patches; validate() ... no errors" and "hash unchanged". Its check() confirms that every patch is `append` only (there are no `set` ops). Every old list item is kept as a prefix, and no scalar live field changes. I also checked the diff myself: none of the 12 patches carries a `set` key. **No live field is changed silently.**
Calculator: I applied the patch, plus my proposed age gate, to a temp copy (HOMESTEAD_TOOLDATA=/tmp/r12b/data). validate() gave []. The runs are below the rulings.

## Sources I opened (all are fetch-tool summaries, not raw text)
- B1 WHO TB KSP node/3016 (Module 4 handbook, executive summary). It has no table. It points to Annex 4.
- B2 WHO TB KSP node/3053, Module 4 Annex 4 "Dosing of medicines used in TB regimens, adults and children". Table A4.1 (the DS-TB weight bands) is **an image only**, so I could not read the WHO adult FDC bands (GAP).
- B3 WHO Module 5 handbook PDF (tbksp.who.int, the same file as the writer's), definitions, p.xiii: "Child: aged under 10 years"; "Adolescent: aged 10–19 years (inclusive)"; "Adult: aged 20 years or over". Also p.4: the age cut-offs "were informed by the evidence available..." and vary by recommendation.
- B4 Same PDF, offset 258000, Table 5.7. Rows (HRZE / HR): 25–<30 (footnote a) 2/2; 30–<35 3/3; 35–<50 4/4; 50–<65 4/4; ≥65 5/5. Footnote a: "Dosages based on expert opinion." Text before the table: "For children and adolescents weighing 25 kg or over, adult guidance and dose recommendations should be followed." The phase label over the HR column was not extracted. **This matches the writer's read and vetter A round 10's read.**
- B5 MSF/PIH Appendix 13 online page (medicalguidelines.msf.org/ar/node/1205). Headings in order: "13.1 Conventional regimens for drug-susceptible TB", "Intensive phase", "Continuation phase", "13.2 2HPZ-Mfx/2HP-Mfx regimen for drug-susceptible TB". **The HR 50/75 | HR 75/150 table sits under "Continuation phase", in 13.1.** The 13.2 table has the columns "HP 300/300 mg; P 300 mg; Z 400 mg; Mfx 400 mg". HR rows: 15-21 2; 22-29 3; 30-34 2; 35-39 3; 40-54 3; 55-70 4; >70 4.
- B6 MSF/PIH PDF guideline-1063-en.pdf, offset 393000, read 1. In the text order, the 13.2 heading comes before the HR table (p.247). HR rows are the same as in B5. The summary called the 23-29 kg intensive cell "1 adult E tablet". Read 2 below settles that cell.
- B7 Same PDF, offset 394000, read 2, raw rows: "18-22 4 tab − 1 tab − −"; "23-29 − − − 1 tab 2 tab"; "30-34 − − − − 2 tab". The fetch tool says "1 tab" is cell 4 = **H 100 mg**, with three dashes before it. This agrees with the writer's PDF and French reads. B6's "E" was a summarising error.
- B8 Levofloxacin 5 mg/ml solution for infusion SmPC (Mercury Pharmaceuticals / ADVANZ, revision 18/09/2024), emc 11107. This is **a second UK SmPC, from a different company than the live Ipca SmPC**. Its 4.2 table has the same numbers: 500 mg/24 h regimen 50–20 "First dose 500 mg, then 250 mg/24 h"; 19–10 "then 125 mg/24 h"; <10 (incl. HD and CAPD) "then 125 mg/24 h". 250 mg/24 h and 500 mg/12 h are as on the live entry. "First dose" appears once, on the 50–20 row (the same layout question as before). Footnote: "No additional doses are required after haemodialysis or continuous ambulatory peritoneal dialysis (CAPD)." No 750 mg anywhere in 4.2.
- B9 DailyMed levofloxacin tablets, Redpharm Drug / Macleods (effective 2025-04-09, v4), setid 0a0fd993-7bea-42d8-e063-6394a90a4e0e. This is a **third US label copy, from a different manufacturer than the writer's two**. It gives "No adjustment is necessary ... greater than or equal to 50mL/minute". Table 3 (flattened text; the fetch tool's best reading): 750 mg/24 h: 20–49 750 mg every 48 h; 10–19 750 mg initial then 500 mg every 48 h; HD/CAPD the same as 10–19. 500 mg/24 h: 20–49 500 then 250 every 24 h; 10–19 500 then 250 every 48 h; HD/CAPD the same as 10–19. There is no row for CrCl <10 off dialysis. 8.6: supplemental doses "not required following hemodialysis or CAPD". Plague is listed as an indication; tularemia is not mentioned.

## Verdicts per patch
| # | patch | verdict | reason |
|---|---|---|---|
| 1 | hrze_fdc_tb_intensive_35to39kg | **FIX** | 4 tablets (35–<50) matches B4 and 2½ (MSF) matches the live entry. Disagreement kept, neither ranked: correct. Needs the age gate (R1). |
| 2 | hrze_fdc_tb_intensive_40to54kg | **FIX** | 4 (35–<50 and 50–<65) matches B4. Age gate (R1). |
| 3 | hrze_fdc_tb_intensive_55kg | **FIX** | 4 at 50–<65 (agrees) and 5 at ≥65 match B4. Alt min 65 is correct (calculator: 64.9 kg is "Not covered under 65 kg"). Age gate (R1). |
| 4 | hr_fdc_tb_continuation_35to54kg | **FIX** | 4 vs MSF 3 matches B4/B5. Age gate (R1). |
| 5 | hr_fdc_tb_continuation_55kg | **FIX** | 4/5 vs MSF 4 matches B4/B5. Age gate (R1). |
| 6 | hrze_fdc_tb_intensive_30to34kg (field note) | **PASS** | Text only. See merge item M2 (optional gate on the existing live WHO alt). |
| 7 | hr_fdc_tb_continuation_30to34kg (field note) | **PASS** | As for 6. |
| 8 | hrze_fdc_tb_intensive_25to29kg | **FIX** | MSF 23-29 = 1 H 100 mg + 2 EHZR, confirmed by B7 (cell 4). EHZR 275/75/400/150 is the same tablet as WHO's HRZE 75/150/400/275 (letter order only), so "same 4-drug tablet and count" is correct. Status stays **Provisional** (the WHO main dose is one publisher plus expert opinion; MSF adds H, so it is not an agreeing second source). Needs the 13.2 quote correction (R3) and an adult-applicability warning. |
| 9 | hr_fdc_tb_continuation_25to29kg | **FIX** | 3 adult HR 75/150 at 22-29 is confirmed (B5, B6). The 30-34 = 2 inversion is confirmed (B5, B6). R3 quote correction plus the adult warning. |
| 10 | hrz_fdc_tb_child_16to24_9kg | **FIX** | Rows and edges are correct (R4). This entry holds both phases, but the alt **labels** do not name the phase, so a reader could take the HR row as intensive. Add the phase to both labels. Also the R3 quote correction. |
| 11 | levofloxacin_epididymitis_adult | **FIX** | US rows match B9 and SmPC rows match B8. The three disagreements are correct and unranked. Treating the US generics as ONE source is correct (all copy one reference label; B9 is the same text). Add B8 and B9. Status stays Provisional (main dose CDC only). |
| 12 | levofloxacin_tularemia_adult | **FIX** | 750 mg rows match B9. Allowed (R2). Record the ruling and add B9. |

**PASS 2 / FIX 10 / HOLD 0.** Every FIX is a text, label, source or age-gate change. The only new number is 19.99, and it was read on an opened page (B3). No controlled substances.

## Rulings
**R1. Must the WHO child/adolescent alternatives be gated from adults? Yes, with max_age_years 19.99 on the five round-12 WHO alternatives.**
Reason: Table 5.7 is titled "for children and adolescents". The same handbook defines adolescent as "aged 10–19 years (inclusive)" and adult as "aged 20 years or over" (B3). 19.99 is the table's existing "under the next whole year" convention (calc `_over_max`: age ≥ 20 is over), so it is a printed number, not an invention.
Nothing is dropped. The gated alt is still returned, with applies=False and "Not covered above age 19.99 years". Calculator runs: age 40 / 45 kg and age 20 / 70 kg give applies False; age 19.5 / 45 kg gives True.
Keep the "GAP: adult use not stated" wording, and add the B4 sentence ("adult guidance and dose recommendations should be followed" at 25 kg or over) plus: WHO's adult table (Module 4 Annex 4, Table A4.1) is image-only and not read (GAP).

**R2. Are the US 750 mg kidney rows on CDC's tularemia regimen allowed? Yes. This is a printed adjustment, not a dose by inference.**
Every number on the alternatives was read on opened pages (three US label copies: writer ×2 and B9). The table is keyed to the normal-function regimen "750 mg every 24 hours" for the same drug and route, not to an indication. CDC's tularemia regimen is exactly that regimen. Nothing is computed, scaled or interpolated.
What is inferred is only the *applicability* to an indication the label does not list. The CDC main dose is already off-label in the same way, and round 10 applied the SmPC rows to epididymitis on the same basis (that patch passed both vetters and was merged). That inference must be labelled; the writer's "Use note" warning does label it. Append the ruling (M5).
The limit stands: there is no row for CrCl <10 off dialysis (GAP), and no paediatric kidney dose.

**R3. Is the MSF HR table Appendix 13.1 Continuation phase or 13.2? It is 13.1 Continuation phase.**
- B5 (HTML, structured headings) puts the HR 50/75 | HR 75/150 table under "Continuation phase" in 13.1.
- 13.2's own table has HP 300/300, P 300, Z 400 and Mfx 400 columns. It has no HR column.
- In the PDF text layer (B6) the 13.2 heading comes before the HR table. That is how the writer's fetch came to call it 13.2. Inference (labelled): this is text-extraction order on p.247, not the table's heading.

What it means for the live entries:
- The tablet counts on hr_fdc_tb_continuation_30to34kg, _35to54kg and _55kg are **correct and cite the right table**.
- But the **live MSF PDF source quote on all seven MSF-cited 30 kg+ TB entries says "13.2 continuation phase, adult HR 75/150"**. The label is wrong; the numbers are right. Append a correcting field_note to each (do not rewrite the live quote).
- The round-12 MSF PDF source quote's sentence "this contradicts ... vetters re-check" is resolved in the staged text (M4).

**R4. Are the 22/23 to under 30 kg band edges right? Yes, PASS.**
MSF prints whole-kg bands that meet with no gaps: 18-22 / 23-29 / 30-34 (intensive) and 15-21 / 22-29 / 30-34 (HR). Reading "a–b" as a to under b+1 is the same rule the live 30 kg+ bands already use, and it leaves no gap or overlap.
Calculator runs:
- 21.9 kg: neither MSF alt applies.
- 22.5 kg: only the HR alt applies (22-29). The intensive alt is "Not covered under 23 kg".
- 23 kg and 24.99 kg: both apply.
- 29.99 kg on the 25to29 entry: applies.
- The split at 25 kg across hrz_..._16to24_9kg and the 25to29 entries is seamless.
These edges are writer choices. A design of experiment would not help; only a source printing decimal edges would settle them.

## Exact changes (staged patch, before merge)
1. **Patches 1-5 (WHO alts):**
   - Set `"max_age_years": 19.99` on each "WHO 2022 Table 5.7" alternative.
   - Append to `when`: " WHO handbook definitions: adolescent 'aged 10–19 years (inclusive)', adult 'aged 20 years or over' (gate 19.99, vetter B round 12)."
   - Append a field_note: "Vetter B round 12 2026-12-24: re-read Table 5.7 at offset 258000, same five rows (B4). Gated at max_age 19.99 from WHO M5 p.xiii definitions: 'Adolescent: aged 10–19 years (inclusive)'; 'Adult: aged 20 years or over'. Text before Table 5.7: 'For children and adolescents weighing 25 kg or over, adult guidance and dose recommendations should be followed.' WHO adult DS-TB weight bands (Module 4 handbook Annex 4 Table A4.1, tbksp node/3053) are image-only - not read (GAP)."
2. **Patches 8 and 9:** append a warning: "Who the main dose is for: WHO Table 5.7 is for children and adolescents (WHO M5 definitions: adolescent 10–19 years inclusive; adult 20 or over). For an adult of 25 to under 30 kg, the MSF/PIH Appendix 13 row (no age limit printed) is the only row read that is not limited to children/adolescents; WHO's adult table was not readable (image) - GAP. (vetter B round 12)"
3. **Patch 10 labels:**
   - "MSF/PIH Appendix 13 (23-29 kg row): 2 EHZR tablets + 1 isoniazid 100 mg tablet" becomes "Intensive phase - MSF/PIH Appendix 13 (23-29 kg row): 2 EHZR tablets + 1 isoniazid 100 mg tablet".
   - "MSF/PIH Appendix 13 (22-29 kg row): 3 adult HR 75/150 tablets" becomes "Continuation phase - MSF/PIH Appendix 13 (22-29 kg row): 3 adult HR 75/150 tablets".
4. **Patches 8, 9, 10:** in the MSF PDF source quote, replace "Fetch tool (second read) said this HR table is 'Appendix 13.2' ... vetters re-check the heading." with: "Heading resolved (vetter B round 12): online page node/1205 puts the HR table under '13.1 Conventional regimens' - 'Continuation phase'. The 13.2 '2HPZ-Mfx/2HP-Mfx' table has columns HP 300/300, P 300, Z 400, Mfx 400. In the PDF text the 13.2 heading precedes the HR table (inference: extraction order). Vetter B PDF read at offset 394000: '23-29 − − − 1 tab 2 tab', '1 tab' in cell 4 = H 100 mg."
5. **Patch 12:** append a warning: "Vetter B round 12 ruling: allowed - the US label's kidney table is keyed to the regimen '750 mg every 24 hours' (same drug and route as CDC's tularemia dose); every number was read on the label; only the use for tularemia (not a labelled indication) is an inference, labelled here. Third label copy (Redpharm/Macleods, DailyMed 2025) gives the same rows." Also append source B9: {source: "Levofloxacin tablets, US prescribing information (DailyMed; Redpharm Drug, adverse-event contact Macleods Pharma USA; effective 2025-04-09, version 4), 2.3 Table 3 and 8.6", url: "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0a0fd993-7bea-42d8-e063-6394a90a4e0e", quote: "'No adjustment is necessary for patients with a creatinine clearance greater than or equal to 50mL/minute'. Table 3 (flattened text, fetch-tool mapping): 750 mg/24 h - 20-49 750 mg every 48 hours; 10-19 750 mg initial dose, then 500 mg every 48 hours; hemodialysis/CAPD 750 mg initial dose, then 500 mg every 48 hours. 500 mg/24 h - 20-49 500 mg initial, then 250 mg every 24 hours; 10-19 and HD/CAPD 500 mg initial, then 250 mg every 48 hours. No row for CrCl under 10 off dialysis. 8.6 'supplemental doses of levofloxacin are not required following hemodialysis or CAPD'. Tularemia not mentioned. Same reference-label text as the other DailyMed copies = same source. [fetch-tool excerpt]", tier 1, date "2026-12-24"}.
6. **Patch 11:**
   - Append source B9, as in change 5.
   - Append source B8: {source: "Levofloxacin 5 mg/ml solution for infusion, SmPC (Mercury Pharmaceuticals Ltd / ADVANZ Pharma; revision 18/09/2024), via emc medicines.org.uk, 4.2 renal table; fetch tool served a stored copy dated 2026-10-15", url: "https://www.medicines.org.uk/emc/product/11107/smpc", quote: "CrCl <=50 ml/min: 500 mg/24 h regimen - 50-20 'First dose 500 mg, then 250 mg/24 h'; 19-10 'then 125 mg/24 h'; <10 (including haemodialysis and CAPD) 'then 125 mg/24 h'. 250 mg/24 h and 500 mg/12 h columns as on the Ipca SmPC. 'First dose' printed once, on the 50-20 row. 'No additional doses are required after haemodialysis or continuous ambulatory peritoneal dialysis (CAPD).' No 750 mg in 4.2. Infusion product; same renal table. [fetch-tool excerpt]", tier 2, date "2026-12-24"}.
   - Append a warning: "Kidney alternatives now number five (three UK SmPC, two US label); the earlier line 'see the three kidney alternatives' predates the US rows. (vetter B round 12)"
   - Append a field_note: "Vetter B round 12: SmPC rows confirmed by a second UK SmPC from a different company (Mercury/ADVANZ infusion, emc 11107): same numbers, same once-only 'First dose' layout - the spanning-cell question stays open. Status stays Provisional (main dose CDC only)."

## Required changes for the merge script (round12_merge.py)
- M1. Apply changes 1-6 to the staged patch before merging. Keep the semantics append/set only, with no removals; check() must stay green.
- M2. Optional, and the lead decides, because it edits a live list item: set max_age_years 19.99 on the existing WHO Table 5.7 alternative in hrze_fdc_tb_intensive_30to34kg and hr_fdc_tb_continuation_30to34kg, so that all six WHO alts are gated the same way. If done, the check() "live list changed" test must allow that one key on those two items only. If not done, append a warning to both entries that the WHO alt is for ages under 20 (WHO M5 definitions).
- M3. Append a field_note to all seven live MSF-cited 30 kg+ TB entries (hrze 30to34/35to39/40to54/55kg; hr 30to34/35to54/55kg; the hrze entries carry the same quote): "Vetter B round 12: the live MSF PDF quote's label '13.2 continuation phase' is wrong - the HR 75/150 table is under 13.1 'Continuation phase' (online page node/1205); 13.2 is the 2HPZ-Mfx/2HP-Mfx table (HP/P/Z/Mfx columns). Tablet counts unaffected." Do not rewrite the live quote.
- M4. Statuses: leave all 12 entries Provisional.
- M5. After the merge, run the full tests and the R1/R4 calculator cases: age 40/45 kg, 19.5/45 kg, 20/70 kg; child 21.9, 22.5, 23 and 24.99 kg; 29.99 kg.
- M6. Commit and push right after the merge (CLAUDE.md hard rule).

## Weak points (possible inaccuracies)
- Every figure comes from a fetch-tool summary. The column mappings in MSF (B7) and WHO (B4) are positional readings by the tool.
- The 19.99 gate rests on the handbook's general definitions. Its p.4 caveat says that recommendation age cut-offs vary, and Table 5.7 prints no age of its own.
- My first PDF summary (B6) misnamed the 23-29 cell as "E". Only the raw-row read (B7) settles it as H 100 mg. A vetter or the next round could re-read the French page to make it three for three.
- B9's Table 3 text was "flattened", so its mapping is the tool's best reading. It agrees with the writer's two copies.
- The search budget was exceeded by one (9 against 8).
