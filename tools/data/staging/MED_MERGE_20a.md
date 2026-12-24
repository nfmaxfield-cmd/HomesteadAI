# Medicine round 20a: MERGE (2026-12-24)

**Merged.** Live table went from 491 to 496 entries. There are 4 append-only patches (17 list items; 0 live values changed) and 5 new Provisional entries.
- Backup: `tools/data/drug_doses.before_20amerge.json` (sha256 7b366b2f…, equal to HEAD before the merge). Live table after the merge: 39035e3a….
- No web was used. Every quote added comes from MED_DRAFT_20a.md or from the two vet files (MED_VET_20a_A.md, MED_VET_20a_B.md).

**Files**
- `round20a_final.py` (new) builds `round20a_final_patch.json` from `round20a_draft.json` plus lead rulings 1–12. Use `--check` to compare the stored patch with a fresh build.
- `round20a_draft.json` and `round20a_build.py` are unchanged (the drafter's record).
- `test_round20a_build.py`: 18 tests, up from 10.
- `homestead_tools/test_calc_safety.py`: `_GENUINE` gains the two new confirm keywords.
- `round20a_compare.py`: the whole-table compare script.

## Lead rulings as applied
| # | ruling | what changed |
|---|---|---|
| 1 | PEP "positive" | Both PEP entries: `excluded_if_any_word` is now treatment, treat, treating, prep, art, living, already. The calculator matches one word at a time, so the phrases "living with HIV" and "already has HIV" are caught by the single words "living" and "already". The confirm question and a new warning carry "If the EXPOSED person already tested HIV positive, this is not PEP: get help." **Merger choice:** the main use now reads "...other exposure such as a source partner who is HIV positive...", and requires_any_word adds "source" and "partner". Without this, "source partner HIV positive, within 72 hours" could not match the entry at all, because the calculator needs every word of the call to appear in the main use. |
| 2 | "within 3 days" | The main use now contains "HIV PEP for 28 days" (all three sources print 28 days), so "HIV PEP, within 3 days" matches and confirms. "…3 days ago…" still gets no match ("ago" is not in the main use), which is the safe side. |
| 3 | sick-day gate | requires_any_word is now fever / temperature / vomiting / diarrhoea / diarrhea / injury / shock. The applies-when list and "Mild illness (for example, a cold) without a fever: Continue taking your usual steroid dose." (both vets read these verbatim) are in the question and in the warnings. Keywords: "less than 10 mg/10mg" and "under 10 mg/10mg". The main use carries both wordings so that both can match. |
| 4 | "emergency" order | "steroid emergency card" is gone from the main use. The text after the colon now reads "adult; e.g. carries a steroid card". A bare "prednisolone" call lists sick-day last. "emergency" and "steroid emergency card" no longer reach this entry. |
| 5 | hydrocortisone pointer | The pointer is labelled a DIFFERENT USE (severe allergy). The adrenal-crisis injection dose is a GAP, stated in a warning and in seek_help. |
| 6 | min_age 18 | Kept. Field note: CHOSEN (writer adaptation); the UHS table names no age; no children's source was opened. A design of experiment does not apply (this is a source gap). |
| 7 | dolutegravir | fixed_dose starts "Never alone: only with a two-drug backbone; no backbone dose is held for under 30 kg or under 10 y (GAP, get help)." The GAP warning for the 20–29.9 kg backbone is kept. |
| 8 | tetanus CMR intervals | "second dose at 4 weeks, third dose at 6 months to 1 year" is tagged "[unverified: not found on re-read]" in the warning, the disagreement and the source quote. The disagreement with MSF 2014 is kept, unranked and labelled older. |
| 9 | child amoxicillin MSF line | Still text only (`dose_mg_per_kg` null, no age limits). `when` records both readings: vetter A "Children 6 months to 15 years, outpatient" and vetter B's page title "under 5". New disagreement: the live "30 mg/kg 3 times daily" line was not found on the re-read; the line is kept (owner rule). |
| 10 | footnote, Engerix ages | The TDF/3TC warning carries "Or emtricitabine." (no emtricitabine strength read: GAP). The drafter's "names from summary" caveat is cleared, because both vets read "Lamivudine + tenofovir". Both hepatitis B entries carry the Engerix-B Table 2 alternate-schedule ages as text (vetter A single read, labelled as such). The under-20 entry notes that the label also offers 1 mL for 11–19 y; both are shown, unranked. |
| 11 | exactly 10 y / 30 kg | Kept inclusive. Field note: the page says "over", and inclusive is a calculator convention (writer adaptation). |
| 12 | EC re-dose keywords (B L9) | **Not done.** The keywords can only be fixed by changing the live entry's main use, which needs a `set`, and round 20a is append-only (the build guard refuses `set`). The re-dose and double-dose text already comes back on a plain EC call. |

Also added, with no new numbers:
- UHS "10mg and above": "Split your usual daily dose into two equal doses" as warning text. Both vets read it; it is a different row and no entry holds its dose (GAP).
- A note that the "another dose straight away" sentence is the drafter's read only.

## Checks
- `round20a_merge.py` (validate) found no errors, then `--merge` ran. `ROUND20A_BASE=../drug_doses.before_20amerge.json round20a_build.py --validate-only` found no errors and 0 live values changed. `round20a_final.py --check` matches.
- After the merge, `round20a_merge.py` without `--merge` reports "new entry id already live". This is expected: the drafter's script always reads the live table.
- `cd tools && python3 -m pytest -q`: **484 passed** (includes the 18 staging tests). The first run had 1 failure, `test_use_text_plus_genuine_confirm_doses`, because `_GENUINE` had no entry for the new keywords. Fixed by adding ", within 72 hours" and ", fever, usual dose less than 10 mg".
- Lint: **0 errors**. 3231 issues before and after, with no new issue lines.

## Whole-table calculator compare (backup vs live)
- Scope: 79,954 calls. Every table medicine name and alternative name × 7 age/weight pairs (0.02/3.5 … 70/70) × 16 general indications plus each name's ids and main uses.
- 2,563 results changed, all explained:
  - **New entries** (TDF/3TC, dolutegravir, hepatitis B vaccine, prednisolone sick-day, and their alternative names): error → confirm question or dose. Doses appear only where the gate is answered (or the id is given) and age/weight is in range. Under 18 the sick-day entry is refused; at 0.02 y hepatitis B is refused.
  - **Prednisolone (existing name):**
    - "sick", "steroid", "fever" and the main use alone now give the sick-day confirm question (with the cold rule), not a dose.
    - "steroid sick day, fever, usual dose under 10 mg" or the id at 30/70 y gives the new dose; at under 18 it is refused.
    - A bare call gives the choose list with sick-day last.
    - Every other prednisolone change is the "Listed uses" text inside an error; "emergency" is still an error.
  - **levonorgestrel, tetanus vaccine, amoxicillin (and alternative names):** the same entry and the same dose. Only the appended keys differ (sources, strengths, warnings, disagreements, other_doses). There is no change to fixed_dose, dose_mg or arithmetic anywhere in the table.

## Cards (TOOL drug_dose pointers, positional call style kept)
- **H472:**
  - TOOL records for tenofovir_lamivudine_hiv_pep and dolutegravir_hiv_pep. Their calls pass "HIV PEP, within 72 hours" so the gate is kept.
  - TOOL records for hepatitis_b_vaccine_under20 and _20plus.
  - GAPs updated: "HIV PEP medicines" is partly closed (child bands are still a GAP); "hepatitis B vaccine" is closed except the birth dose and HBIG; "EC and PEP timings" and "vaccine schedules" now point to the table entries.
  - EC and tetanus pointers already existed.
- **H464, H082, H261:** a TOOL record for prednisolone_sick_day_under10mg. H464's sick-day STEP and timing GAP now point to it; H261's adrenal-crisis GAP is partly closed.
- **H462** (needlestick): PEP and hepatitis B TOOL records. **H465:** hepatitis B TOOL records.
- **H084** (amoxicillin) already points to amoxicillin_severe / _adult; no change needed.

## For the lead (not done here)
- Vet A F5(c): making the MSF 40–45 mg/kg twice-daily line a computed alternative is left for a later round. The live main dose works out to 40 mg/kg/day, against the current MSF page's 80–90 mg/kg/day. That gap is pre-existing (owner decision 2026-12-17).
- EC keywords (ruling 12) need a `set` round.
- Unchanged and safe: "source status unknown" and "possible exposure" trip the doubt-word negation guard and get the confirm question, not a dose.

## New tests that may now be needed
- Sick-day: a call that names a cold AND a fever (UHS treats a fever of 38 °C or more as the table case).
- A test of PEP calls that use words outside the main use (needlestick, "3 days ago"), so that any widening is deliberate.

## Possible inaccuracies in what this merge relied on
- The Engerix-B alternate ages and the UHS hydrocortisone and dexamethasone rows are vetter A single reads of fetch-tool output.
- "source partner" in the PEP main use is merger wording, not a quote.
- The tetanus CMR intervals are still unverified.
