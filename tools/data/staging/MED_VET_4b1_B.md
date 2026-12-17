# MED_VET_4b1_B — vetter B (second, independent), round4b1 (25 entries)
2026-12-17. Backup: `round4b1.before_vetB.json`. **0 WebSearches used** — every URL was already recorded in the entries (all on approved domains: cdc.gov, nice.org.uk, aafp.org, medicalguidelines.msf.org, msdmanuals.com, hse.ie). All 19 source pages were re-opened, plus the second MSF ceftriaxone copy. Fetch tool still returns model summaries, so quotes stay marked "[fetch-tool excerpt]". The A report was read only after my own check was finished.
Owner rule 2026-12-17 13:06 applied: show all, notate the difference. The 3 pending owner questions are closed this way.
Calculator: merged temp copy `/home/claude/scratch/vet4b1B/data`, 7 people × 25 entries → `MED_VET_4b1_B_calc_run.txt`. validate() 0 errors. `pytest homestead_tools`: 25 passed (live data and merged data). `drug_doses.json`, `round4b.json` and `round4b2.json` were not touched.

## Errors fixed (worst first)
| # | Entry | Error | Fix |
|---|---|---|---|
| 1 | doxycycline_lyme | NICE 9–12 alternative printed "75 mg x 2 = 150 mg a day" at 30 kg. That is the day-1 or severe total; from day 2 NICE gives 2.5 mg/kg **per day** | Split into 2 alternatives. "From day 2": 2.5 mg/kg once daily, daily max 2.5 mg/kg, which is 75 mg a day at 30 kg. "Day 1 only, or severe": 2.5 mg/kg twice = 5 mg/kg a day. The 5 ÷ 2 split is vetter arithmetic. NICE prints no split for severe infection, so that split is labelled a vetter adaptation |
| 2 | doxycycline_lyme, _adult, doxycycline_pelvic | A pregnant person got a doxycycline dose | `avoid_in_pregnancy: true`, cited in contraindications. MSF doxycycline: avoid in 2nd/3rd trimester, only for severe infection where it works best. HSE PID: "contraindicated in pregnancy". Calculator now refuses (see run) |
| 3 | ceftriaxone ×6 | "Anyone receiving calcium gluconate" | Now shows both MSF wordings: July 2026 page says "patients"; Sept 2023 `/en/` copy says "neonates". July 2026 page added as a source (same publisher = one source) |
| 4 | metronidazole_pelvic | Liver line said "reduce dose" | MSF: in severe liver disease, cut the total daily dose to one third and give it once daily. Also added MSF pregnancy and breast-feeding advice (divide into smaller doses, avoid prolonged use) and adverse effects |
| 5 | doxycycline_pelvic | No spacing from iron or antacids | MSF says 2 h; HSE says at least 3 h. Both shown. Added HSE: stay upright 30 min |
| 6 | nitrofurantoin ×3 | Adverse-effect list incomplete | MSF list now complete: vomiting, dizziness, G6PD haemolysis. Added the at-term reason (neonatal haemolysis, MSF and NICE) |
| 7 | amoxicillin_lyme ×2 | Penicillin-allergy line had no source | Now uses the vetted wording from live amoxicillin_mild (Medsafe 4.3), marked as a cross-reference |
| 8 | doxycycline_lyme ×2 | Retinoid line cites Medsafe, which no vetter re-opened | Marked `[unverified this round]` |

## Added under the 13:06 rule (all info, notated)
- CDC Lyme-**arthritis** alternatives, labelled as a different use (swollen joints, 28 days):
  - doxycycline: children 8 and over, 4.4 mg/kg/day in 2 doses, max 100 mg per dose; adults 100 mg ×2
  - amoxicillin: children (all ages), 50 mg/kg/day in 3 doses, max 500 mg per dose; adults 500 mg ×3
- NICE text on doxycycline under 9: "limited by licensing and clinical experience". NICE footnote: off-label under 12 (April 2018).
- MSF: a single dose of doxycycline in pregnancy is not contraindicated. Added to child prophylaxis (a pregnant teenager can use that entry).
- Penicillin V entries: MSF adverse effects added.
- Ceftriaxone_pelvic: HSE says the 1 g dose is mixed in 3.5 mL of 1% lidocaine and must never be given IV.

## Checked and matching (re-opened)
- CDC EM page (reviewed 27 Mar 2026). No age limit; adults and children figures match.
- CDC arthritis page (reviewed 10 Dec 2026). Doxycycline only for children 8 and over.
- NICE NG95 Recommendations page and PDF. All rows match, plus 1.3.18 on pregnancy.
- CDC PEP flowchart and AAFP 2021. 4.4 mg/kg for under 45 kg, max 200 mg; adults 200 mg; within 72 h; 36 h attached or engorged.
- MSF penicillin V (Jul 2026) and NICE NG84. All 4 bands, both NICE options, course-length note.
- NICE NG109, MSF nitrofurantoin, MSF fosfomycin. All doses, durations and eGFR lines.
- MSF clindamycin. mg/kg, max 600 mg, capsule table, 7–10 days.
- MSF ceftriaxone, both copies. Newborn, child, adult and gonorrhoea doses; kidney max; lidocaine.
- PID sources: MSF UGTI (Mar 2023), MSD (CDC 2021), HSE (reviewed Apr 2024), AAFP (Dec 2026). All doses, including CDC 1 g over 150 kg.
- MSF metronidazole.

## Disagreements with vetter A, and how they were resolved
No number disagreements; A's figures all match the pages. Differences:
1. metronidazole_pelvic: A kept it Provisional while the owner question was open. That question is now closed by the 13:06 rule, and the 500 mg main dose has 2 agreeing sources from different publishers (MSF; CDC via MSD). **Changed to Verified**, on the same basis as ceftriaxone_pelvic.
2. Open items in A's report, now closed:
   - Pregnancy flag: done (item 2 above).
   - NICE 150 mg wording: done (item 1 above).
   - Amoxicillin allergy and retinoid lines: marked.
   - Ceftriaxone `/en/` citation: both copies now cited.
3. A asked for doxycycline photosensitivity. My MSF re-read did not show it, so it was not added. It needs an opened page.

## Status (25 entries): 12 Verified, 13 Provisional
- **Verified:** doxycycline_lyme_adult; both prophylaxis entries; amoxicillin_lyme_adult; penicillin V ×4; fosfomycin; ceftriaxone_pelvic; doxycycline_pelvic; metronidazole_pelvic.
- **Provisional:**
  - doxycycline_lyme and amoxicillin_lyme: CDC and NICE differ.
  - nitrofurantoin ×3: NICE is the only source for these doses.
  - Single MSF source: clindamycin ×2; ceftriaxone severe ×3; ceftriaxone gonorrhoea ×2; erythromycin_pelvic.

No entry is Verified on 2 MSF books alone.

## Ready to merge
**Yes, all 25**, with the status shown above. Conditions:
- The amoxicillin and retinoid cross-reference lines stay marked until a page is opened.
- `avoid_in_pregnancy` needs the calculator guard that is already in the repo (commit ab2e0fc).

## Owner-question facts (closed by the 13:06 rule; facts kept in the entries)
1. **Doxycycline age for Lyme:**
   - CDC EM: no limit.
   - CDC arthritis: 8 and over.
   - NICE: from 9 ("limited by licensing and clinical experience"; off-label under 12).
   - MSF: no course longer than 21 days under 8.
   - CDC PEP: "safe for people of all ages, including young children".
   - No minimum age is set: a 1-year-old gets the CDC dose. The arthritis and NICE alternatives refuse under 8 and under 9.
2. **Amoxicillin for Lyme in children:**
   - CDC: 50 mg/kg/day (max 500 mg per dose) for 14 days.
   - NICE: 30 mg/kg ×3 = 90 mg/kg/day (vetter arithmetic), 33 kg and under, 21 days.
   - Both shown. CDC is in the main slot.
3. **Metronidazole for PID:**
   - MSF and CDC: 500 mg ×2 for 14 days.
   - HSE: 400 mg ×2 for 14 days.
   - Both shown, neither ranked.

## Sites needing approval
None.

## New tests that may now be needed
- doxycycline_lyme at 10 y / 30 kg, NICE "from day 2" alternative: daily total 75 mg (not 150).
- Pregnant adult with doxycycline_lyme_adult or doxycycline_pelvic: refused. Prophylaxis: not refused.
- Pregnant 15 y / 40 kg with doxycycline_lyme: refused.

## Possible inaccuracies relied on
- All re-reads are model summaries of pages. Several were stored copies (Oct–Dec 2026).
- NICE's "contraindicated in this age group (teeth)" was read as under 12 from a summary. It is not entered as a contraindication, only noted as a dental-risk remark.
- Chosen numbers carried forward (a design of experiment does not apply; these are band encodings):
  - band edges 0.083, 0.99, 5.99, 11.99, 15.99, 17.99, 33.01, 45 and 50 kg
  - 16.666 mg/kg
  - severe-infection 2-dose split (vetter adaptation)
- `avoid_in_pregnancy` refuses in all trimesters. MSF only says to avoid in the 2nd and 3rd trimester; the calculator cannot tell trimester.
