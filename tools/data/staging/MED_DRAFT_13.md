# Medicine round 13 — drafter notes (2026-12-24). STAGING ONLY, not merged, not vetted

Files: `round13_live_patch.json` (patch), `round13_build.py` (applies the patch to a temp copy, validates it, prints every live field that changes, runs smoke checks, asserts the live hash is unchanged). Run: `python3 round13_build.py --validate-only`. Result: 6 patches, validate() finds no errors, 16 live fields change (all declared), 46 list items appended, live hash fc3ba2fd… unchanged, 50 tests pass.

**New this round: live list items get edited in place.** The patch format adds `set_items` (field, index, `expect` = old value, then `set` or `replace`). The build applies an edit only when `expect` matches the live value. It then checks that the set of changed live fields equals the declared `set`/`set_items` exactly. Every edited item's old value is copied word for word into an appended field note. The merge script must use the same `apply_patch()`.

## Live fields that change (old -> new)
| Entry | Field | Change |
|---|---|---|
| hrze_fdc_tb_intensive_30to34kg, hr_fdc_tb_continuation_30to34kg | alternative_doses[0].max_age_years | null -> 19.99 |
| same two | alternative_doses[0].label | prefixed "Child/adolescent table only — " (same as the round-12 35 kg+ WHO alternatives) |
| same two | alternative_doses[0].when | WHO definitions appended |
| same two | warnings[10] | round-12 "gate pending … calculator treats it as applying to adults" replaced by the gate text (old text archived) |
| hrze_fdc_tb_intensive_25to29kg, hr_fdc_tb_continuation_25to29kg | max_age_years (entry) | null -> 19.99 |
| same two | alternative_doses[0].covers_outside_main (MSF/PIH row) | false -> true |
| same two | alternative_doses[0].when | note appended |
| same two | warnings[17] / warnings[16] | round-12 pending GAP replaced (old text archived) |

## Item 1 — age gate
- Gate number: WHO M5 handbook p.xiii, "Adolescent: aged 10–19 years (inclusive)"; "Adult: aged 20 years or over". I re-read it this round (tbksp PDF, stored copy dated 2026-11-02). The calculator reads 19.99 as "under 20": age 19.995 is covered and age 20 is not (smoke-checked).
- 30–34 kg: the WHO alternatives are gated. The main MSF/PIH dose has no printed age limit, so it still covers adults. From age 20 the WHO row is shown with applies False.
- 25–29 kg: the WHO Table 5.7 row is the main dose. I weighed three options:
  - (a) Gate the entry and set the MSF/PIH row to covers_outside_main. **Chosen.**
  - (b) Swap the main dose to MSF/PIH. Rejected: it rewrites the live main dose and changes the answer for children.
  - (c) Leave it ungated. Rejected.
- Result: adults (20 and over) at 25–<30 kg get `main_dose_withheld` plus the MSF/PIH row, with the calculator's "sources disagree on whether this age … is covered" note. The MSF/PIH row is intensive 2 EHZR + 1 isoniazid 100 mg, or continuation 3 adult HR 75/150. With a generic indication, the calculator points adults to the 25to29 entry through `use_instead`. Under 20 nothing changes. No dose was invented.

## Item 2 — WHO adult table (Module 4 Annex 4 Table A4.1): GAP
- tbksp fr/node/3053: the table is an image (A4_TableA4-1.gif); only the legend is text.
- NCBI Bookshelf NBK613096: the first try hit the fetch service's rate limit, the second got a reCAPTCHA page.
- The WHO publication page for the 2025 consolidated Module 4 operational handbook (who.int 9789240108141) links an iris.who.int PDF. No search returned that URL, so I did not fetch it (fetch rule).
- The GAP is recorded in a field note on the four 25–34 kg entries.
- **Lead/owner question:** may a download link shown on an opened approved page (same main domain, who.int) be fetched?

## Item 3 — MSF/PIH Appendix 13 child rows (English PDF at offset 393000 + French online page, both agree)
- **hrz_fdc_tb_child_12to15_9kg**
  - New alternatives: intensive 12–13 kg row, 3 HZR + 2 E 100 (12–<14 kg); continuation 15–21 kg row, 2 adult HR 75/150 (15–<16 kg).
  - Rows that agree with the main dose go in a warning: 14–15 kg intensive (3 + 3) and 12–14 kg continuation (3 paediatric HR 50/75).
  - The 12–13 row was not on the task list. I added it because it was read on both pages and it differs from the main dose (include-all rule).
- **hrz_fdc_tb_child_16to24_9kg**
  - New alternatives: 16–17 kg row, 4 HZR + 3 E 100 (16–<18); 18–22 kg row, 4 HZR + 1 E 400 (18–<23), backed by the PDF's printed 20 kg worked example; 15–21 kg row, 2 adult HR 75/150 (16–<22).
- Band edges are my choice, the same rule as round 12 (MSF/PIH prints whole-kg bands). A design of experiment would not help: these are printed bands, not tuned numbers.
- "HZR 50/150/75 = the same tablet as H50/R75/Z150" is labelled as an inference (letter order).
- Two "writer arithmetic" mg comparisons are labelled so vetters can strip them.

## Conflicts kept (all unranked, each with source and use)
- 25–29 kg: WHO (children and adolescents) vs MSF/PIH (any age). Already in the live table; not changed.
- 12–13, 16–17 kg intensive: Trials/CID print 1 more ethambutol 100 mg tablet than MSF/PIH.
- 18–22 kg intensive: 4 × E 100 (Trials/CID) vs 1 × E 400 (MSF/PIH). Same amount; labelled as inference by arithmetic.
- 15–21 kg continuation: 3–4 dispersible H50/R75 (Trials/CID) vs 2 adult HR 75/150 (MSF/PIH).

## Status
All six entries stay Provisional. MSF/PIH counts as one publisher, and Trials/CID count as one trial group.

## Left out
- I did not gate the WHO-based child dispersible main doses on the 3–25 kg entries. The source (SHINE trial, ages 0–16) prints no age limit; that would be a candidate for a future round.
- I added no paediatric HR rows below 12 kg; they were not asked for, and the live entries already match them as far as read.
- I made no fetch of the iris PDF (see item 2).

## Weak spots for vetters
- The French page read was a fetch-tool summary, not verbatim cells; the English PDF raw rows are the main evidence.
- The `when` and label edits change wording on live items: check the archived old values.
- Re-check that 19.99 is the right reading of "10–19 years (inclusive)".

Budget used: 7 fetches, 7 searches. All fetches were on approved domains (who.int, ncbi.nlm.nih.gov, medicalguidelines.msf.org).
