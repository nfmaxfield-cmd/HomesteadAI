# Medicine round 21: DRAFT, small `set` edits to live entries (2026-12-24)

Staging only. Not vetted. Not merged: `--merge` was not run. No web was used. No new numbers.
Base: live table sha256 486ebb95… (after the 20b and 19 merges, 0e60ea9) and live `calc_safety.py` sha256 88c3136f….

**Files (all in tools/data/staging)**
- `round21_build.py` builds the patch and the staged module and checks them. `--validate-only` writes nothing. It checks: both base sha256s; that each stored file equals a fresh build; that each set's before value matches the base table; that each justification quote is found word for word in the named vet or merge file; that no after value or appended note has a number missing from the entry or the copied-from value; that only the listed fields change; that every list is append-only; that no status changes.
- `round21_patch.json` holds the 6 sets (with before, after, why, quotes and copied_from for each) and 8 appended notes.
- `round21_calc_safety.py` is the live module plus one 7-line guard. `round21_calc_safety.diff` shows the change; it has no removed lines.
- `round21_merge.py` is validate-only by default. `--merge` backs up both files and writes them. **Not run.**
- `round21_compare.py` writes `round21_compare.txt`, the whole-table before/after compare.
- `test_round21_build.py` has 12 tests.

## Sets (before → after)
| set | entry | field | before | after | justification (quote copied from) |
|---|---|---|---|---|---|
| a1 | zinc_oral_diarrhoea_child | alternative_doses[0] (WHO/UNICEF "Infant under 6 months").max_age_years | 0.5 | 0.499 | 20b vet B O2 "…max_age 0.5 includes 0.5…"; 20b merge "Zinc" and "Open (lead)". The encoding copies vitamin_a_measles_under6m and the MSF line (both 0.499). |
| b1 | oxytocin_pph_prevention | min_age_years | null | 12 (CHOSEN) | 20b vet B O1 "…the live oxytocin entries behave the same." / "…library convention of min_age 12 … labelled as chosen." The value is copied from oxytocin_labour_second_twin and cefalexin_cystitis_pregnancy. Status stays **Verified**: vet A 20b C5 reasoning, a refusal adds no dose. |
| b2 | oxytocin_pph_treatment | min_age_years | null | 12 (CHOSEN) | same as b1. Status stays Provisional. |
| c1 | benzylpenicillin_wound_prophylaxis_adult | confirm_condition | (absent) | keywords and requires_any_word copied from metronidazole_wound_prophylaxis_adult | 20b merge "Open (lead)" "Benzylpenicillin wound prophylaxis is not gated…"; 20b vet B O5. The question is metronidazole's, with only the last sentence changed: it points to benzylpenicillin_wound_infection_adult and notes that the child penicillin treatment line is a GAP. |
| c2 | benzylpenicillin_wound_prophylaxis_child | confirm_condition | (absent) | same as c1, copied from the _child entry | same as c1 |
| d1 | levonorgestrel_emergency_contraception | indication | "emergency contraception after unprotected sex: woman 16 and over" | "emergency contraception after unprotected sex or rape for a woman 16 and over (including a repeat or another dose if she vomits or vomited or is vomiting within hours of the tablet and a double dose if she is taking enzyme-inducing drugs or medicines or medication such as rifampicin … griseofulvin): woman 16 and over" | 20a vet B L9 (the calls that failed); 20a merge ruling 12 ("needs a `set`"). The added words are the entry's own sourced vocabulary and the MSF list; no digit was added. The old main use is kept as the prefix, and "woman … over" was added so that the old full indication still matches. |

Appended (nothing deleted):
- zinc: a disagreements note (its field_notes is a string, as in 20b).
- Both oxytocin entries: an "Under 12 years: refused… CHOSEN" contraindication and a field note. The note says it supersedes the old "Age:" note for the calculator only. Design of experiment: not applicable (a source gap).
- Both penicillin entries: a field note.
- levonorgestrel: a field note that keeps the old indication word for word.

## Code (e): bool weight
`drug_dose` now refuses `weight=True/False` and `weight_kg=True/False` before anything else: "WEIGHT IS NOT A NUMBER - NO DOSE GIVEN…". The quotes are from 19 vet A O2 and the 19 merge "Weak spots". Before, `weight=True` was read as 1 kg and got the CHECK THE WEIGHT gate. After, it gets the refusal. Every numeric call gives exactly the same result as before (compare run C: 0 diffs).

## Checks
- `round21_build.py --validate-only`: no errors. `round21_merge.py` (validate): no errors, writes nothing. The live sha256s are unchanged.
- `cd tools && python3 -m pytest -q`: **529 passed** (517 + 12 new).
- **Simulated merge** on a throwaway copy of `tools/` (/tmp, applied by hand, not with `--merge`): 526 passed, 1 skipped, 1 expected failure. The failure is `test_round19_unit.py::test_merge_live_modules_are_round19`, which requires live == round19_calc_safety.py. **At merge:** make that test compare against the newest staged module, or accept round21_calc_safety.py.
- **Whole-table compare** (`round21_compare.txt`): 163,719 calls per run. Grid: every name and alternative name, × 9 age/weight pairs (including 0.4995 and 0.5 y), × 23 general indications plus each name's ids and old and new main uses. Pregnant=True is added for names that have a pregnancy-only entry.
  - Base vs patched: **1,683 changed, 0 unexplained, 0 exceptions.** No dose number changed anywhere.
  - zinc: 24 at 0.5 y (the WHO 10 mg line no longer applies; the 20 mg main is unchanged); 72 note text only; 24 dose→error at 0.4995 y (see weak spot 1).
  - oxytocin: 80 dose→error under 12 with pregnant=True; 48+16 text only.
  - penicillin: 54 →confirm ("prophylaxis" and the bare main use). The id and "…, wound" still give the dose.
  - levonorgestrel: 140 error→dose (L9 calls, 11 y and over); 168 dose→dose with the same dose fields (only the indication text differs); 1,057 error→error with text only (the "Listed uses" text).
  - Staged module vs live module on the patched table: **0 changed**.

## Weak spots (for vetters / lead)
1. **Zinc gap from 0.499 to 0.5 y:** nothing applies (about the last 9 hours before 6 months), so the reply is a refusal. Before this round the WHO 10 mg line applied there. The same gap already exists on the MSF line and on vitamin A, and it is the library convention. The display also rounds: "Not covered above age 0.5 years (person is 0.5)". A real fix would be in the calculator, reading a max ending in .499 as "under 0.5", like the .98 rule. That is code, not in scope.
2. **Oxytocin min age 12 refuses the drug for a pregnant girl under 12 with postpartum bleeding** ("get help"). This guards against a wrong pregnant=True, but the drug is life-saving and the sources print no age. The number was chosen, as directed. The lead or owner may prefer no minimum, or a confirm instead of a refusal.
3. **EC double-dose calls still lead with the 1.5 mg main dose.** The 3 mg dose is the first other_dose (applies true), and the re-dose text is in fixed_dose. The long main use now shows in every levonorgestrel "Listed uses" error.
4. **The bool guard does not reach the MCP SDK path.** FastMCP/pydantic (2.13.5, checked) turns JSON `true` into 1.0 for a `float` parameter before calc_safety sees it. The built-in stdio path and direct calls are covered. A fix would be in server.py (a strict type), which is not in scope. `age_years=True` is still read as 1 year.
5. Penicillin: "wound at high risk of infection, compound fracture" still gets no match, because every word must be in the main use. This was already the case and is the same for metronidazole.

## New tests that may now be needed
- A server-level test (stdio and SDK) for `weight: true` once the SDK path is fixed.
- A calculator test that a max ending in .499 leaves no gap, if the lead adopts the code fix.

## Possible inaccuracies relied on
- 0.499 is an encoding and 12 is chosen; neither is a printed figure.
- The EC routing words were chosen by the drafter from the entry's own lines. Callers' real wording (for example "threw up") may still miss.
- Every quote used as justification is vet or merge text, which itself came from fetch-tool output.
