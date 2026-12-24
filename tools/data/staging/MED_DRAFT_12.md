# Medicine round 12 — DRAFT (live patches only), 2026-12-24

STAGING ONLY. Nothing merged. Needs two independent vetters, then a lead-written `round12_merge.py` (same append/set semantics as `round10_merge.py`).

- Patch: `tools/data/staging/round12_live_patch.json` (12 patches, nothing removed, no new entries)
- Build/validate: `python3 tools/data/staging/round12_build.py [--validate-only]` — applies the patch to a temp copy, runs `test_structure.validate`, checks no live field or list item changes, runs calculator smoke checks, asserts the live file hash is unchanged.
- Web use: 4 searches, 11 fetches (budget 8 / 12). All hosts approved main domains (who.int, medicalguidelines.msf.org, dailymed.nlm.nih.gov, fda.gov). One fetch wasted (`es/node/1210` = Appendix 10 index, not Appendix 13).

## Patches

| # | Entry | Change | Source |
|---|---|---|---|
| 1 | hrze_fdc_tb_intensive_35to39kg | + disagreement, + alt WHO 4 tabs (35–<40) | WHO 2022 Table 5.7 |
| 1 | hrze_fdc_tb_intensive_40to54kg | + disagreement, + alt WHO 4 tabs (40–<55; WHO 35–<50 and 50–<65 both 4) | WHO Table 5.7 |
| 1 | hrze_fdc_tb_intensive_55kg | + disagreement, + alt WHO 5 tabs (≥65), warning: 55–<65 agrees (4) | WHO Table 5.7 |
| 1 | hr_fdc_tb_continuation_35to54kg | + disagreement, + alt WHO 4 tabs (35–<55) | WHO Table 5.7 |
| 1 | hr_fdc_tb_continuation_55kg | + disagreement, + alt WHO 5 tabs (≥65), warning: 55–<65 agrees | WHO Table 5.7 |
| 1 | hrze/hr_fdc_tb_*_30to34kg | field note only; 3-vs-2 disagreement kept unchanged | — |
| 2 | hrze_fdc_tb_intensive_25to29kg | + disagreement, + alt MSF 2 EHZR + 1 isoniazid 100 mg; old GAP line marked superseded (kept) | MSF/PIH App. 13 PDF p.246 + French online page |
| 2 | hr_fdc_tb_continuation_25to29kg | + disagreement, + alt MSF 3 adult HR 75/150; old GAP line superseded (kept) | same |
| 2 | hrz_fdc_tb_child_16to24_9kg | + disagreement, + alts MSF 23–<25 kg intensive, 22–<25 kg continuation | same |
| 3 | levofloxacin_epididymitis_adult | + 3 US-label sources; + alts US 10–19 ml/min and dialysis; 3 disagreements vs UK SmPC | DailyMed (rev 1/2019, 2/2014), FDA LEVAQUIN 10/2018 (text only) |
| 3 | levofloxacin_tularemia_adult | + 3 kidney alts (750 mg regimen: 20–49, 10–19, dialysis) + same sources | same US label |

All statuses unchanged (all Provisional).

## Conflicts kept (all, unranked)
- WHO Table 5.7 (children/adolescents) vs MSF/PIH (all ages): 35–<40 kg 4 vs 2½ (intensive); 40–<55 kg 4 vs 3; ≥65 kg 5 vs 4; continuation 35–<55 kg 4 vs 3; ≥65 kg 5 vs 4. 55–<65 kg agrees (4).
- 25–<30 kg intensive: WHO 2 HRZE; MSF 2 EHZR **+ 1 isoniazid 100 mg**. Continuation: WHO 2 HR; MSF 3 HR. MSF's 30–34 kg row (2 HR) is lower than its own 22–29 row (3) — printed so in both agreeing reads.
- 22/23–<25 kg: WHO child dispersible tablets vs MSF adult tablets.
- Levofloxacin kidney (500 mg regimen): 20–49 / 50–20 ml/min **agree** (500 then 250 every 24 h); band edge at exactly 50 differs. 10–19: UK 125 mg every 24 h vs US 500 first then 250 every 48 h. Under 10 / dialysis: UK 125 mg every 24 h (incl. dialysis) vs US dialysis row 500 then 250 every 48 h; US has **no** row for under 10 ml/min without dialysis (GAP). Both: no extra dose after dialysis.

## Read-quality notes for vetters
- WHO Table 5.7: fetch tool assigned numbers to columns/bands by order; the HR column's phase label was not in the extracted text. HTML page (node/2147) has the table only as an image. Same rows as vetter A round 10.
- MSF App. 13: PDF (raw rows with dashes) and French page (Markdown cells) agree. The Arabic-UI page (node/1205) had no cell structure and guessed the continuation 22–29 count under the *paediatric* column — outvoted by the two reads that show the dash, but recorded.
- The PDF fetch called the HR table "Appendix 13.2 … 2HPZ-Mfx/2HP-Mfx regimen". This contradicts vetter A round 7 (HR table under 13.1 Continuation phase). Its 30–54 kg rows equal the live continuation entries. **Re-check this heading** — if right, all live MSF HR continuation entries would be citing the wrong table.
- DailyMed rev 1/2019 table layout reported clear; rev 2/2014 is a paraphrase. US generic labels copy the reference label → counted as ONE source (writer call).

## Questions for vetters / lead
1. WHO alternatives carry no max age (none printed), so the calculator shows them to adults too; the `when` text says child/adolescent. Set a max age, or leave as is?
2. Levofloxacin tularemia: applying the US label's 750 mg regimen kidney rows to CDC's 750 mg tularemia regimen (same pattern as round 10's SmPC on epididymitis). Is that allowed under "no doses by inference"?
3. hrze 25–29 kg: WHO and MSF agree on 2 HRZE tablets but MSF adds isoniazid 100 mg — still Provisional (writer), or does the HRZE count count as agreeing?

## Left out
- MSF App. 13 rows 14–15, 16–17, 18–22 kg (intensive) and 15–21 kg (continuation): read, not patched (outside 22–29 kg). Listed in a field note on hrz_fdc_tb_child_16to24_9kg for the next round.
- No paediatric levofloxacin kidney dose (none on the US label).
- FDA LEVAQUIN Table 3 cells: scrambled, not used as numbers.

## Sites needing approval
None.

## Weak points (possible inaccuracies)
- Every figure is from a fetch-tool excerpt, not raw text; column assignments are by cell order.
- The band edges (23–29 → 23 to under 30 kg; 22–29 → 22 to under 30 kg) are the writer's choices, made the same way as the live 30 kg+ bands. A design of experiment would not help; a source that prints decimal edges would.
