# Medicine round 20b: MERGE (2026-12-24)

Merged after both vets (MED_VET_20b_A.md, MED_VET_20b_B.md) with the lead's rulings. No web use: every added quote is copied from the two vet files or the draft.

**Base:** live table after the round 20a merge (commit 8eb67db), sha256 39035e3a…; the patch was rebased onto it (build script `EXPECTED_BASE_SHA256` updated; the draft and final patch came out byte-identical before and after the rebase). Backup: `tools/data/drug_doses.before_20bmerge.json` (same sha). New live sha256 486ebb95….
**Result:** 496 -> 509 entries (13 new, all Provisional); 8 live entries got 36 appended list items; no existing value changed, none removed (`round20b_compare.py`).
**Tests:** `cd tools && python3 -m pytest -q`: 484 passed. Round 20b tests: 19 (9 drafter, 10 new). Lint: 0 errors.

## How the fixes are built
`round20b_build.py` now has `build_final(DRAFT)`: the draft stays as written, and the final patch is the draft plus the fixes below. `--validate-only` checks that both stored files equal the build and that the base table has the expected sha256. The single-publisher check now counts hosts, not URLs (the twin entry has two MSF pages).

## Rulings applied
- **Suppression entries (A R1–R3, B1, B4, C3):**
  - `pregnancy_only` set true; min age 12 kept and labelled as chosen.
  - `confirm_condition` added: keywords suppress/prevent, excluding treatment/treat/treating. The question carries Merck's IV sentence.
  - First warning is now "NOT treatment of an active kidney infection."
  - Merck's full trigger sentence is in the fixed dose. "More than one UTI" is labelled as a different use.
  - The full nitrofurantoin contraindication ("during labor and delivery") is on the entry and in all 4 Merck source quotes, plus the G6PD and neonatal-jaundice lines.
  - Main use renamed to "suppression after kidney infection (pyelonephritis) in pregnancy" (vetter A optional).
- **Oxytocin second twin (B2, A R4–R6, O1–O3, B6):**
  - `confirm_condition` uses MSF's row wording. "labour", "no second twin" and "second twin" now return a confirm question, not a dose. Excluded words: induction, augmentation, bleeding, haemorrhage, hemorrhage, pph, placenta.
  - Main use renamed to "second twin with contractions stopped", so "<use>, contractions stopped" confirms (library pattern).
  - New lines: an inference that the 60 drops/minute ceiling applies; both MSF waits, unranked with a note; the stop sentence word for word; the 7.4.4 high-risk list and the uterine-rupture sentence (gap closed); the MSF 6.2 "Never administer…" line; the 30 drops = 15 milliunits equivalence as text only.
  - Whether a twin uterus counts as "overdistended" stays a GAP, with no inference.
  - MSF 6.2 added as a second source (same publisher). Min age 12, chosen.
- **oxytocin_pph_prevention / _treatment:** stay Verified / unchanged. The twin warning now also carries the MSF 6.2 line and the tag "single publisher (MSF), not part of the Verified basis".
- **WHO wound:**
  - The word-for-word indication list is on all 4 prophylaxis entries and in the source quote; the paraphrase marks are gone.
  - The full IV/IM line is in place (A O5).
  - The metronidazole prophylaxis entries now have a `confirm_condition` (a wound or injury word, or the id). "metronidazole" + "prophylaxis" now returns the confirm question.
- **VZIG:** the full minimum-dose sentence (2.1–10.0 kg), still text only. Also added: the vial line, CDC timing, the immunity footnote opening and the antiviral line (A O4, no dose). Min age 12, chosen.
- **NHS prednisolone (B3):**
  - The common-questions quotes, the card warning and the blue-card half of the disagreement are tagged "[unverified: not on page re-read 2026-12-24]", not deleted.
  - A new source dated today, with the card line, "more than 2 weeks" and "Page last reviewed: 14 October 2026".
  - The 3-week claim now says it has one confirmed publisher (MSF).
  - A new disagreement sets out the three thresholds for three uses.
- **Merck note (B5):** now says Merck names IV options (paraphrase; no doses).
- **Zinc:** the MSF under-6-month line ends at 0.499 (arithmetic encoding of "under 6 months", the library convention as on vitamin_a_measles_under6m). The MSF 20 mg line starts at 0.5. "(main)" became "(in the duration field)".
- **Tests (A O9):** `test_stored_files_equal_build` now checks FINAL == build_final(DRAFT). New calculator and text tests cover each ruling. `test_calc_safety._GENUINE` gained the 3 new first keywords.

## Cards
- TOOL pointers added: H261 (prednisolone_allergic_inflammatory), H063 (ringer_lactate_burns, povidone iodine, silver sulfadiazine), H467 (two suppression entries, VZIG), H474 (oxytocin_labour_second_twin), H061 (WHO penicillin G and metronidazole prophylaxis and treatment).
- H536 already pointed to zinc.
- Stale GAPs updated: H261 steroid thresholds; H063 RL dose table, fluid adjustments and antiseptic dilution; H536 zinc course; H467 urine course lengths and immune globulin; H474 oxytocin infusion; H061 WHO regimens.

## Open (lead)
- The live WHO zinc under-6-month alternative and the live oxytocin PPH entries still have max age 0.5 / no min age. These are live values, and this round was append-only.
- Benzylpenicillin wound prophylaxis is not gated; only metronidazole is, as ruled.
- Still to be read next round: the Merck IV names (exact quote), Merck "daily" (doses a day), the drop factor, erythromycin, the child penicillin G treatment line, and the rest of the CDC immunity footnote.

## New tests that may now be needed
- An end-to-end MCP server call for one confirm-gated entry (the server path, not just `drug_dose`).
- A lint rule: a TOOL pointer to a confirm-gated entry should call it by id.

## Possible inaccuracies relied on
- Every quote came through a fetch tool that returns a model answer, not raw page text.
- Min age 12 on 4 entries is chosen. 0.499 is an encoding, not a printed figure. A design of experiment would not help either.
