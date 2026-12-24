# Medicine round 14, drafter, 2026-12-24 (STAGING ONLY, not merged, not vetted)

Files: `round14_live_patch.json` (9 patches, append only, 52 items), `round14_build.py` (round-13 hardened apply_patch B1–B5 copied verbatim; temp copy; validate; declared-change set must be empty; live hash asserted), this note.
Build: `--validate-only` → 9 patches, no errors, **0 live fields changed**, 52 appended, live hash 5c6711604a059492 unchanged. Tests: 51 passed.
Budget: **8/8 searches, 9/12 fetches.** Every fetched main domain (who.int, ncbi.nlm.nih.gov) grepped in cards/approved_sites.txt first; every URL fetched exactly as a search returned it; no redirects, no curl, no mirrors.

## 1. WHO Module 4 Annex 4 Table A4.1 — GAP on every band (nothing drafted from it)
- **Premise:** vetter B round 13 read A4.1 as raw text in the 2025 accessible Module 4 handbook PDF on tbksp.who.int.
- **Data:** none of 8 searches (handbook title, "ACCESSIBLE ELECTRONIC", "HANDBOOK Module 4", the file path words, the annex title, the A4.1 title, the band strings) returned that PDF URL, so it was not fetched. Opened instead:
  - tbksp.who.int/en/node/3053 (Annex 4): A4.1 is an image (A4_TableA4-1.gif); only the legend is text; no PDF link seen.
  - tbksp.who.int/en/node/3000 (Annex 1.3) and /en/node/3016 (Module 4 handbook executive summary): no table; 3016 only says the annexes give "weight-based dosing guidelines for all age groups".
  - tbksp.who.int/en/node/2147 (M5 5.2.7.4): Table 5.7 is an image.
  - NCBI NBK613096: rate-limited, then reCAPTCHA (2 fetches).
- **Conclusion:** no A4.1 cell could be mapped to a band → GAP field note on all 9 entries; no A4.1 number written.
- **Next:** a search that returns the PDF URL itself, or an owner ruling on the open question "fetch a download link shown on an opened approved page".

## 2. WHO-PQ TB090 (outside the brief — lead decides; strip items labelled "WHO-PQ" if not wanted)
The band-string search returned a WHO Prequalification product document, WHOPAR TB090 part 4 (extranet.who.int → who.int, approved). It covers the E/H/Z/R 275/75/400/150 tablet (= HRZE 75/150/400/275), revised March 2026. I read section 4.2 twice, with different prompts, and both reads agree:
- "Typical recommended doses for initial (intensive phase) treatment in adults and children weighing more than 25 kg:"
- Rows:

| Printed row | Tablets, once daily | Phase |
|---|---|---|
| 25–29.9 kg | 2 | intensive |
| 30–34.9 kg | 3 | intensive |
| 35–64.9 kg | 4 | intensive |
| 65 kg and over | 5 | intensive |

- "not suitable for patients with a body weight below 25 kg"; the intensive phase is "normally given for 2 months".
- **It applies to adults: yes, that is printed.** It cites WHO Module 4/5 (2022), so it is **not** Table A4.1.

These rows are consistent with vetter B's unmapped A4.1 raw rows ("2 3 4 / 4 5" over 25–<30, 30–<35, 35–<50, 50–<65, 65+). That is a lead only; I did not use it.

**Patches (append only; each = 1 alternative + disagreement + source + notes):**

| Entry | WHO-PQ alt | Live main | Conflict |
|---|---|---|---|
| hrze…25to29kg | 25–<30: 2, **covers_outside_main True** | WHO 5.7: 2 (gated 19.99) | Same count as 5.7. MSF/PIH: 2 EHZR + 1 H 100 (one H 100 tablet more). Adults now get MSF/PIH and WHO-PQ as two unranked doses on the first call. The new warning supersedes the old "only dose … not limited to children/adolescents" line. |
| hrze…30to34kg | 30–<35: 3 | MSF/PIH: 2 | Agrees with 5.7 (3). Adults: WHO-PQ applies True, 5.7 applies False. |
| hrze…35to39kg | 35–<40: 4 | MSF/PIH: 2½ | Agrees with 5.7 (4). |
| hrze…40to54kg | 40–<55: 4 | MSF/PIH: 3 | Agrees with 5.7 (4). |
| hrze…55kg | 65+: 5 | MSF/PIH: 4 | Agrees with 5.7 (5). At 55–<65 kg WHO-PQ 4 = MSF/PIH 4: recorded as a warning, not a duplicate alternative. |
| hr…25to29 / 30to34 / 35to54 / 55kg | none | — | GAP note only: A4.1 not read; no WHO-PQ HR 75/150 sheet was searched (search budget used up). |

Calculator smoke checks on the temp copy:
- Age 40 at 27 and 29.95 kg: main dose withheld; doses = MSF/PIH + WHO-PQ.
- Age 15 at 27 kg: WHO 5.7 main; both alternatives applies True.
- Age 40 at 32, 34.95, 37 and 50 kg: WHO-PQ applies True, 5.7 applies False.
- Age 40 at 60 and 64.95 kg: no WHO-PQ alternative applies (by design, they agree); at 65 kg WHO-PQ 5 applies.
- HR entries: unchanged.

## Drafter choices (flagged)
- **Band edges.** I read "25–29.9" as 25 to <30, "30–34.9" as 30 to <35 and "35–64.9" as 35 to <65 (clipped to each entry). A design of experiment would not help: this is a reading of printed bands. Open point: the sentence says "more than 25 kg" but the row starts at 25.
- **Tier 1** for WHO-PQ (WHO document). It could be argued as Tier 2 (product label). WHO-PQ and WHO Table 5.7 are counted as **one publisher**. All entries stay **Provisional**.
- **Letter-order inference.** 275/75/400/150 E/H/Z/R is the same tablet as HRZE 75/150/400/275. Labelled "inference".

## Sweeps
- **New tests now needed:** a regression test that an adult at 25–<30 kg gets two covering doses (MSF/PIH + WHO-PQ); a test that WHO-PQ applies True for age 40 at 30–<35 kg.
- **Possible inaccuracies:**
  - Both WHO-PQ reads are fetch-tool summaries, not raw text.
  - WHO-PQ is for one product, and it does not name the WHO table its bands come from.
  - The live SHINE warning on the 25to29 entry (adult-formulation row 25.0–36.9 kg = 2 tablets) also conflicts with WHO-PQ's 3 at 30–<35 kg. I did not re-read it and did not add it to the new disagreement text; vetters may add it.
