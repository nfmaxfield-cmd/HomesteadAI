# Medicine round 14, vetter B (independent), 2026-12-24

What I vetted: round14_live_patch.json (9 patches, append only, 52 appended items), round14_build.py and MED_DRAFT_14.md, at commit a1c1181. I did not read MED_VET_14_A.md. I did not edit drug_doses.json and did not merge. Lead decision applied: the WHO-PQ TB090 items are kept for review.
Budget used: **6 searches (budget 8), 7 fetches (budget 12).** Before each fetch I grepped the main domain in cards/approved_sites.txt (who.int, ncbi.nlm.nih.gov). Each URL was fetched exactly as a search returned it. No redirects, no curl, no mirrors. uct.ac.za and ersnet.org came up in results; they are not approved, so I did not open them.
Build: `round14_build.py --validate-only` gives "9 patches … no errors", **0 live fields changed**, 52 appended, and the live hash 5c6711604a059492 is unchanged. The stored patch equals the PATCH the script builds. **My own generic deep diff** (live vs a temp copy with the patch applied, /tmp/vb14) found:
- the same 482 entries in the same order, and no top-level key changed;
- **0 non-append changes**;
- 52 appended items, each block equal to the patch's `append` contents.
Tests on a patched temp copy of tools/: **59 passed** (the whole tools/ tree; 42 of them are in homestead_tools). The drafter reported 51; the count depends on which folders are collected, and every test passes.

## Sources I opened (fetch-tool summaries, not raw text)
- **V1 WHO-PQ WHOPAR TB070 part 4** (Lupin Ltd, Mumbai), "ethambutol hydrochloride 275 mg, isoniazid 75 mg, pyrazinamide 400 mg and rifampicin 150 mg" FDC tablets, July 2022 (section 6 updated August 2023). URL: extranet.who.int/prequal/sites/default/files/whopar_files/TB070part4.pdf. Section 4.2: "Typical recommended doses for initial (intensive phase) treatment in adults and children weighing more than 25 kg:" 25–29.9 kg 2; 30–34.9 kg 3; 35–64.9 kg 4; 65 kg and over 5 tablets once daily. It says the product is "not suitable for patients with a body weight below 25 kg" and is "normally given for 2 months". **This matches TB090 word for word, from a second maker.**
- **V2 WHO-PQ WHOPAR TB068 part 4 v2** (Lupin), isoniazid/rifampicin 75 mg/150 mg film-coated tablets, July 2025 (…/TB068part4v2_1.pdf). I read it twice with different prompts and the reads agree.
  - Table: "Less than 25 kg: An alternative formulation should be used"; "25 to less than 30 kg 150 mg/300 mg 2"; "30 to less than 35 kg 225 mg/450 mg 3"; "35 to less than 65 kg 300 mg/600 mg 4"; "65 kg and over 375 mg/750 mg 5".
  - 4.1: "indicated in patients weighing 25 kg or over". Continuation: "For the subsequent continuation phase of treatment, [TB068] is used alone".
  - **Sections 4.1 and 4.2 never say adults, children or adolescents.**
- **V3 WHO-PQ WHOPAR TB085 part 4, "WHO-recomm"**, isoniazid/rifampicin 75mg/150mg, September 2025 (…/TB085part4_WHO-recomm.pdf). The manufacturer is not named on the page (it says see WHOPAR part 1). Its table is identical to V2, with the same "25 kg or over" wording and no age words.
- **V4 tbksp.who.int/fr/node/3053** (Annex 4, French page): Table A4.1 is again an image (A4_TableA4-1.gif), the same as the drafter found on the English page.
- **V5 PMC5841574 table T1** (Gates Open Research 2017): "Adult weight-based dosing guidelines … using FDC tablets by country". It covers South Africa's national guidelines and a Chinese package insert, with HRZE 30–37 kg 2, 38–54 kg 3, 55–70 kg 4, >70 kg 5. It cites no WHO guideline. **Lead only, not used:** it is an older national band layout, not WHO.
- Not readable: the NCBI NBK138748 PDF (WHO 2010 TB guidelines) gave a reCAPTCHA. Two searches for the 2025 accessible Module 4 handbook PDF did not return its URL, so A4.1 is still not read as text this round.

## Second-source findings
1. **HRZE adult bands 25–29.9: 2; 30–34.9: 3; 35–64.9: 4; ≥65: 5: CONFIRMED by a second WHO-PQ sheet from another maker (V1, TB070 Lupin), with identical wording and the same "adults and children weighing more than 25 kg".**
   - This is the **same publisher** (WHO-PQ uses one template), so it is not an independent second publisher.
   - No source from another publisher printing these adult bands was found. MSF/PIH (the live main) prints different counts.
   - **The status stays Provisional.**
2. **HR 75/150 bands (recorded, not drafted):** two WHO-PQ sheets (V2 TB068, V3 TB085) print 25 to <30 kg: 2; 30 to <35: 3; 35 to <65: 4; ≥65: 5 tablets, with per-band mg printed. The same scheme as HRZE. Compared with the live MSF/PIH continuation counts:
   - 25–<30: 2 vs MSF/PIH 3;
   - 30–<35: 3 vs 2;
   - 35–<55: 4 vs 3;
   - 55–<65: 4 = 4 (they agree);
   - ≥65: 5 vs 4.
   - These sheets say only "patients weighing 25 kg or over". Whether they apply to adults rests on **inference** (no age limit is printed), not on printed text. Next-round drafter item.
3. **WHO Table A4.1:** still a GAP, because it is an image on the en and fr pages. Vetter B round 13's raw-text row "2 3 4 / 4 5" fits the WHO-PQ scheme (2, 3, 4, 4, 5 over 25–<30, 30–<35, 35–<50, 50–<65, 65+). That is still a lead only.

## Verdicts per patch
| # | Entry | Verdict | One line |
|---|---|---|---|
| 1 | hrze_fdc_tb_intensive_25to29kg | **PASS** | The row, count, band, covers_outside_main True and the supersede warning are correct. Ages 20/40 get MSF/PIH + WHO-PQ as two doses on the first call. Add the V1 source (M1). |
| 2 | hrze_fdc_tb_intensive_30to34kg | **FIX** | The disagreement omits the live SHINE 25.0–36.9 kg = 2 row, which also differs from WHO-PQ's 3. Add it (M2). |
| 3 | hrze_fdc_tb_intensive_35to39kg | **FIX** | The same omission, and it is larger here: at 35–36.9 kg SHINE prints 2, MSF/PIH 2½ and WHO-PQ 4. Add SHINE (M2). |
| 4 | hrze_fdc_tb_intensive_40to54kg | **PASS** | Correct; add V1 (M1). |
| 5 | hrze_fdc_tb_intensive_55kg | **PASS** | Correct: alt min 65 kg, and the 55–<65 agreement is recorded as a warning; add V1 (M1). |
| 6–9 | hr_fdc_tb_continuation_25to29 / 30to34 / 35to54 / 55kg | **PASS** | The GAP note is accurate for the drafter's round. Append one line saying WHO-PQ HR sheets TB068/TB085 now exist as a lead for the next round (M3). |

**Totals: PASS 7, FIX 2, HOLD 0.** No FIX changes a dose or a count. All entries stay **Provisional**.

## Rulings
- **R1 Tier of a WHOPAR: Tier 1 (accept).** It is published by WHO (Prequalification), and TB085 is headed "WHO-recomm" (WHO's recommended text), so it is not a maker's own leaflet. Keep the drafter's note that it is product-specific information. That limits what it can be used for (one tablet, weight bands only); it does not lower the tier.
- **R2 One publisher: YES.** WHO-PQ (TB090, TB070, TB068, TB085) and WHO GTB Table 5.7 all count as **one publisher (WHO)** for agreement counting. Two WHO-PQ sheets that agree confirm the read, not the fact. The status stays Provisional until a second publisher (not MSF/PIH, which differs) agrees.
- **R3 Band edges and "more than 25 kg": accept the drafter's reading,** now backed by a sister document.
  - The WHO-PQ HR sheets (V2, V3) print the same scheme as "25 to less than 30", "30 to less than 35", "35 to less than 65", "65 kg and over", "Less than 25 kg: alternative" and "25 kg or over". That supports reading "25–29.9" as 25 to <30, and shows that exactly 25 kg is covered.
  - Label this "inference (same publisher, same band scheme on the HR sheets)". Keep the drafter's "noted, not resolved" text and add this support (M4).
  - A design of experiment would not help: these are printed bands.
- **R4 Letter-order inference: KEEP.** It is sound, and its base is now stronger: V1 names each drug with its mg ("ethambutol hydrochloride 275 mg, isoniazid 75 mg, pyrazinamide 400 mg … rifampicin 150 mg"), so the match to HRZE 75/150/400/275 is by named drug and mg. It adds no new number.
- **R5 SHINE vs WHO-PQ: record both, unranked, as different uses.** SHINE's 25.0–36.9 kg adult-formulation row (2 tablets) is a children's trial table, marked as an unverified copy. WHO-PQ is for adults and children over 25 kg. The two overlap at 30–36.9 kg and disagree (2 vs 3 at 30–<35, 2 vs 4 at 35–36.9). They are not the same use, so neither is "stricter main". Both are kept under include-all (M2). On the 25to29 entry SHINE (2) agrees with WHO-PQ (2): add that to the existing SHINE warning by appending, not by an edit.

## Build-script findings (round14_build.py)
- **Append-only: confirmed.**
  - The stored and built patches contain only `id` and `append` keys.
  - `archive_and_remove` is refused.
  - `--validate-only` adds an error and exits 1 if `declared(patch)` is non-empty.
  - Tested: an injected `set_items` with a wrong `expect` → "expect mismatch", refused. An injected `set` with a matching `set_expect` → declared `('…25to29kg','status')`, and `__main__` then refuses it.
- **B6 (merge change):** the append-only guard is only in `__main__`; `check()` alone accepts a declared `set` (my test: a `set status: Verified` with a matching `set_expect` passed `check()` and `validate()`). If the merge script reuses `check()`, put the guard inside it, or refuse any patch key other than `id` and `append`.
- **B7:** unknown patch keys (for example `remove` or a typo such as `apend`) are silently ignored. Whitelist `{id, append}` for round 14.
- **B8:** under `--validate-only`, a stored patch that differs from the built PATCH prints only a NOTE. Make it an error.
- The diff (`diff_live`) plus my independent deep diff show **only the declared appended items**: 52 items, 0 other changes.

## Calculator results (patched temp copy, HOMESTEAD_TOOLDATA=/tmp/vb14t/tools/data, generic indication)
Ages 20 and 40 at weights 24.99, 25, 27, 29.9, 29.95, 29.99, 30, 32, 34.9, 34.99, 35, 37, 39.99, 40, 50, 54.99, 55, 60, 64.9, 64.99, 65 and 70 kg. Ages 20 and 40 gave identical results.

HRZE, intensive phase:
| Weight | Entry | What adults see |
|---|---|---|
| 24.99 | none | Error, no dose. Correct: WHO-PQ says not under 25 kg, and no live entry covers it. Cosmetic: at age 20 the "Nearest" names the 25to29 entry with the age reason, not the weight reason. This is earlier calculator wording, not a round-14 issue. |
| 25 – 29.99 | 25to29 | `main_dose_withheld`, `sources_disagree_on_limit`, two doses, both applies True: MSF/PIH 2 EHZR + 1 H 100, and WHO-PQ 2 HRZE. |
| 30 – 34.99 | 30to34 | Main MSF/PIH 2 tablets. WHO 5.7 shows applies False; WHO-PQ 3 shows applies True. |
| 35 – 39.99 | 35to39 | Main 2½ tablets. WHO-PQ 4 shows True. |
| 40 – 54.99 | 40to54 | Main 3 tablets. WHO-PQ 4 shows True. |
| 55 – 64.99 | 55kg | Main 4 tablets. WHO-PQ shows False (by design: the two agree on 4, and that is a warning). |
| 65, 70 | 55kg | Main 4 tablets. WHO-PQ 5 shows True. |

HR, continuation phase (unchanged by round 14):
- 25–29.99 kg: main dose withheld; MSF/PIH 3 adult HR.
- 30–34.99 kg: 2 tablets; WHO 5.7 shows False.
- 35–54.99 kg: 3 tablets.
- 55 kg and over: 4 tablets.

At every edge, exactly one WHO-PQ alternative was expected, and none was missing or doubled.

## Required merge changes
1. **M1:** add V1 (WHOPAR TB070 part 4, Lupin, July 2022, with its section 4.2 quote and URL) as a second WHO-PQ source on all 5 HRZE entries. Add the field note "same publisher as TB090; confirms the read, not an independent source".
2. **M2:** on 30to34 and 35to39, append to the new disagreement (or add a second one): "SHINE paper (Clin Infect Dis 2021, children's trial, unverified copy) prints 25.0–36.9 kg = 2 tablets: differs from WHO-PQ 3 at 30–<35 kg and WHO-PQ 4 at 35–36.9 kg; different uses, neither ranked." On 25to29, append: "SHINE 2 also agrees with WHO-PQ 2 at 25–<30 kg."
3. **M3:** on the 4 HR entries, append the line "WHO-PQ HR 75/150 sheets TB068 (Lupin, July 2025) and TB085 (Sept 2025) print 25–<30: 2, 30–<35: 3, 35–<65: 4, ≥65: 5 for 'patients weighing 25 kg or over' (vetter B round 14, not drafted; next round)", or leave it to the next round's drafter.
4. **M4:** append the R3 band-edge support note to EDGE14.
5. **M5:** the stale warning on all 9 entries ("25 to under 30 kg: no tablet entry - use the single-drug child entries") contradicts the 25to29 entries. Append a note that it is superseded, without editing the old text.
6. Merge script: apply B6–B8, abort on any error, then re-run validate, the 0-change diff, the full tests and the calculator grid above.
7. New tests (drafter's sweep, agreed): an adult at 27 kg with the generic indication gets 2 doses (MSF/PIH and WHO-PQ); age 40 at 32 kg shows WHO-PQ applies True; age 40 at 60 kg shows WHO-PQ applies False and at 65 kg True.

## Next round (leads, not used)
- Draft the WHO-PQ HR alternatives from TB068/TB085 (finding 2). Rule first whether "25 kg or over" with no age limit printed can be marked as applying to adults (inference).
- A4.1 is still image-only on the en and fr pages. The 2025 accessible PDF URL was not returned by 2 more searches. Owner question R6 (fetch a download link shown on an opened approved page) stays open.
- An independent second publisher for the WHO-PQ adult scheme (for example national guidelines on an approved domain, or CDC/FDA labels for a US FDC) would be needed before anything could become Verified.

## Weak points (possible inaccuracies)
- All reads are fetch-tool summaries. V1 and V3 were read once each, and V2 twice.
- V3 names no manufacturer, so it may be WHO's generic template rather than a separate product.
- The 2-vs-4 tablet gap at 35–36.9 kg rests on SHINE's row, which is marked as an unverified copy.
