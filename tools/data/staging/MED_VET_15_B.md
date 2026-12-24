# Medicine round 15, vetter B (independent), 2026-12-24

What I vetted: round15_live_patch.json (4 patches, append only, 52 appended items), round15_build.py and MED_DRAFT_15.md, at commit 0957c73. I did not read MED_VET_15_A.md. I did not edit drug_doses.json and did not merge. Lead decisions applied: adult use is allowed as a labelled inference, and the 25to29 alternative that equals the age-gated main dose is kept (round-14 precedent).
Budget used: **3 searches (budget 6), 8 fetch attempts (budget 8): 2 pages read, 6 failed.** Before each fetch I grepped the main domain in cards/approved_sites.txt (ncbi.nlm.nih.gov line 215, who.int line 340). Each URL was fetched exactly as a search returned it. No redirects, no curl, no mirrors. Three domains came up in results that are not approved, so I did not open them: stoptb.org (the GDF product sheet), unicat.msf.org (the MSF catalogue; only medicalguidelines.msf.org is approved) and rsc-prod.niaid.nih.gov (a copy of a maker's package insert).

Build: `round15_build.py --validate-only` gives "4 patches … no errors", **0 live fields changed**, 52 appended, and the live hash 9e176dfc165d70e0 is unchanged. The stored patch equals the PATCH the script builds. **My own deep diff** (live vs a temp copy with the patch applied, /tmp/vb15) found:
- the same entries in the same order, and no top-level key changed;
- **0 non-append changes**;
- 52 appended items, each block equal to the patch's `append` contents.

Tests on the patched temp copy of tools/: **70 passed**.

## Second-source search (task 1)
- **Result: no independent second publisher was found for 25 to <30: 2; 30 to <35: 3; 35 to <65: 4; ≥65: 5. The bands are neither confirmed nor contradicted by another publisher.**
- Search 1 returned only WHO-PQ WHOPARs: TB068, TB085, TB090, and also TB189, TB199, TB168, TB302 and TB309, which I did not open. All of these are the same publisher (R2).
- **PMC5909210 Tab2** (Trials 2018, opened): a children's table "based on WHO guidelines", 3–24.9 kg. For "≥ 25.0 kg" it says only "Adult formulation and doses". It gives no HR 75/150 count. Not usable.
- **PMC7038290 T4** (Antimicrob Agents Chemother 2020, opened): the fetch read was garbled. It shows "Summary of weight band-based doses" with an older adult layout: 30–37, 38–54, 55–70 and >70 kg. RHZE counts are 2, 3, 4 and 5. The continuation columns are RH 75/150 and RH 300/150, and the tool could not say which number belongs to which column. The table cites no guideline. **Lead only, not used.** It is a different band layout, the same one PMC5841574 showed in round 14.
- **Not read:**
  - NCBI NBK613096 (WHO Module 4 handbook on Bookshelf; it may hold Table A4.1 as text): rate-limited twice.
  - PMC5909210 Tab3 (probably the adult table): rate-limited twice.
  - tbksp.who.int/en/node/2147: two answers were dropped (the summary quoted too much).
- Unchanged: the status stays **Provisional** on all 4 entries. The WHO-PQ sheets and WHO Table 5.7 are one publisher. MSF/PIH, the other publisher, differs.

## Verdicts per patch
| # | Entry | Verdict | One line |
|---|---|---|---|
| 1 | hr_fdc_tb_continuation_25to29kg | **FIX** | The row, count (2), band 25–<30, covers_outside_main True and source tags are correct. The supersede warning names warnings[16] and [17] but not **warnings[15]**, which says the same stale thing ("the MSF/PIH Appendix 13 row … is the only row read that is not limited to children/adolescents"). Fix in M1. |
| 2 | hr_fdc_tb_continuation_30to34kg | **PASS** | 3 tablets, 30–<35. The disagreement matches the live figures (MSF/PIH 2, SHINE 25.0–36.9 = 2, WHO 5.7 = 3). |
| 3 | hr_fdc_tb_continuation_35to54kg | **PASS** | 4 tablets, clipped to 35–<55 from the row 35–<65. The disagreement matches the live figures (MSF/PIH 3 in the 35–39 and 40–54 rows; SHINE 2 at 35–36.9; WHO 5.7 = 4 at 35–<50 and 50–<65). |
| 4 | hr_fdc_tb_continuation_55kg | **PASS** | 5 tablets with min 65. The 55–<65 agreement (4 = MSF/PIH 4 = WHO 5.7 4) is a warning only, not an alternative. The disagreement matches the live figures (MSF/PIH 4 in the 55–70 and >70 rows; WHO 5.7 = 5 at ≥65). |

**Totals: PASS 3, FIX 1, HOLD 0.** M2 below is a labelling change on all 4 entries. No FIX changes a dose, a count or a band. All entries stay **Provisional**.

## Item checks (task 3)
- **Tiers:** all 16 new sources are Tier 1 (R1, round 14) and dated 2026-12-24. Each alternative's source_url is TB068.
- **Source tags:** TB070 and TB090 are tagged "cited here ONLY as fact (2) of the adult-use inference; no HR count comes from it" on all 4 entries. **Correct.**
- **Disagreement texts:** I checked every figure against the live entries (MSF/PIH Appendix 13, WHO Table 5.7 and the SHINE row). **All match**, and no live figure is dropped. Each is labelled include-all and "neither ranked", which is right: it is a tablet count, not a limit, so no stricter-main rule applies. "Different uses" is stated where the populations differ.
- **55–<65 kg:** a warning only, with no duplicate alternative. The calculator confirms WHO-PQ shows applies False at 55–64.99 kg.
- **The inference** is labelled "inference", names facts (1) and (2), and adds no number. Its logic is sound: same publisher, same band edges, same counts, and the HRZE sheets say "adults and children". **KEEP.**
- **Prevention lead (PREV15):** a field note only, with no dose and no alternative. **Correct.**
- **Every number in the appended items** appears in the drafter's quoted rows or in the live entries. No new number was found.

## Rulings
- **R1 (keep the round-14 ruling):** two WHO-PQ HR sheets that agree confirm the read, not the fact. A second publisher is still needed for Verified.
- **R2 The duration "total for both phases" is the drafter's reading.** TB068 prints "a total of 4 or 6 months, depending on the regimen". The parenthetical "(…; total for both phases)" in `duration` is the drafter's gloss and must be labelled as one (M2). It adds no number.
- **R3 The record length** of the new disagreements (about 400–550 characters) is above the "about 300" guide. The live disagreements are the same length, and validate() accepts them. Note only.

## Build-script findings (round15_build.py, task 2)
- **Round 14's guards are kept, and B6 is now stronger:** `shape_errors()` runs inside `check()`, so the guard holds wherever `check()` is reused. I tested each of these on `check()` directly:
  - an injected `set` with a matching `set_expect`: refused (key not allowed, and declared);
  - an injected `set_items`: refused;
  - the typo `apend`: refused;
  - `archive_and_remove`: refused;
  - an empty `append`: refused.
- **B8:** under `--validate-only`, a stored patch that differs from the built PATCH is an **error** (it goes into `pre`, and the script exits 1). Confirmed in code. In this run the two were equal.
- The asserts on live facts (fixed_dose prefixes, bands, gates, warnings[3]/[16]/[17], no prequal URL yet) stop the build if the live table has drifted. Good.
- **Minor:** `SMOKE` covers ages 15 and 40, not 20. My grid below covers age 20. For the merge tests, add an age-20 row at 27 kg.

## Calculator results (task 4; patched temp copy, HOMESTEAD_TOOLDATA=/tmp/vb15/tools/data, generic continuation indication)
Ages 20 and 40 at 24.99, 25, 27, 29.99, 30, 32, 34.99, 35, 37, 50, 54.99, 55, 60, 64.99, 65 and 70 kg. **Both ages gave the same answers.**

| Weight | Entry | What adults see |
|---|---|---|
| 24.99 | none | Error, no dose. Correct: the sheets say an alternative formulation should be used below 25 kg, and no live entry covers this weight. Cosmetic, carried over from earlier rounds: at age 20 the "Nearest" names 25to29 with the age reason. |
| 25 – 29.99 | 25to29 | `main_dose_withheld`, with **two doses on the first call**: MSF/PIH 3 and WHO-PQ 2. |
| 30 – 34.99 | 30to34 | Main MSF/PIH 2 tablets. WHO 5.7 shows applies False; **WHO-PQ 3 shows applies True**. |
| 35 – 54.99 | 35to54 | Main 3 tablets. WHO 5.7 shows False; **WHO-PQ 4 shows True**. |
| 55 – 64.99 | 55kg | Main 4 tablets. WHO 5.7 and WHO-PQ both show False (agreement, by design). |
| 65, 70 | 55kg | Main 4 tablets. WHO 5.7 shows False; **WHO-PQ 5 shows True**. |

- At every edge (25, 30, 35, 55, 65 kg) there is exactly one WHO-PQ alternative, and none is doubled or missing.
- **No case withholds the main dose while offering nothing.** The only "withheld" case (25–29.99 kg) gives two doses.
- The age-15 run (the drafter's smoke test, which I re-ran) gives the same results, except that WHO 5.7 also applies, and at 25–29.99 kg the main dose is WHO 5.7 (2), with MSF/PIH 3 and WHO-PQ 2 as alternatives.

## Required merge changes
1. **M1 (25to29):** append to the new supersede warning, or add one line: "Also supersedes, in warnings[15], 'the MSF/PIH Appendix 13 row … is the only row read that is not limited to children/adolescents'; old text kept." Do not edit warnings[15] itself.
2. **M2 (all 4):** in `duration`, label the gloss: "(WHO-PQ TB068 section 4.2; drafter reading: total for both phases)".
3. **M3 (all 4):** append a field note: "Vetter B round 15: no second publisher found for the HR 75/150 25/30/35/65 kg scheme (3 searches; PMC5909210 Tab2 gives no adult count; PMC7038290 T4 is an older 30–37/38–54/55–70/>70 layout, garbled read, lead only). NBK613096 and PMC5909210 Tab3 were rate-limited and not read."
4. **Merge script:** reuse `check()` (its B6–B8 guards), abort on any error, then re-run validate, the 0-change diff, the full tests and the grid above.
5. **New tests**, agreed with the drafter's sweep, with age 20 added:
   - ages 20 and 40 at 27 kg get 2 doses (MSF/PIH and WHO-PQ);
   - 32 and 37 kg: WHO-PQ applies True;
   - 60 kg: False; 65 kg: True;
   - exactly one WHO-PQ alternative at each of 30, 35, 55 and 65 kg.

## Next round (leads, not used)
- NBK613096 (the WHO Module 4 handbook on Bookshelf) may give Table A4.1 as text. Try it again when the fetch service is not rate-limited: that would settle WHO's own adult rows.
- PMC5909210 Tab3 (Trials 2018, probably the adult table "based on WHO guidelines") was not read. It is a lead for a second publisher, but it cites WHO, so it may not be independent.
- The unapproved domains stoptb.org (GDF product sheet) and unicat.msf.org (MSF catalogue) may print HR 75/150 bands. The owner could approve them in the next paste-back box.

## Weak points (possible inaccuracies)
- All reads are fetch-tool summaries. I did not re-open TB068 or TB085: my checks of the counts are against the drafter's quotes and round 14's vetter-B reads (V2 and V3), not a fresh read.
- No second publisher, so the adult-use inference and the counts rest on WHO alone.
- SHINE is still an unverified copy.
