# MED_VET_19_B - independent vetter B, round 19 (required weight_unit): regression and merge safety (2026-12-24)

No web. No live file edited. All runs were in temp copies under /home/claude/scratch/vet19B/ (HEAD f48ce96).
Verdict: **the code is safe to merge once R1-R6 are done.** The calculator itself showed no regression. The open
risks are in the merge order, the migration script and the card edit plan.

## What I checked (results)
| Check | Result |
|---|---|
| Baseline pytest (unmerged copy) | 466 passed |
| Full merge by the drafter's steps 1-3 (archive, copy modules, migrate the 6 files) | 466 passed |
| Migration: every `drug_dose(` caller in tools/ and staging/ grepped | All calls on the live module were changed: 73 + 5 + 17 + 1 + 1 + 1 calls, 4 argument dicts, 1 CLI call. None of the 6 files skipped one. Calls left alone were correct: `before.` / `live.` / `m.` (r18 draft) / `cs` in test_round18_guard (r18 draft module), plus the signature, docs and comments. No other live caller exists: lint_cards.py, test_lint.py, cards.py and build_index.py have no calls. |
| round19_calc_compare.py re-run | Byte-identical to the drafter's .txt apart from line 1. 8217 calls; A 8217 refusals; B 4111 changed, 0 that aren't wording-only; C 8217 = live + note; D/E 0 / 0; 0 unexplained |
| My own grid, 491 entries x 18 ages (0-80) x 10 weights (3.3-330 lb), each as lb, kg (x 0.45359237) and g; 88,380 people | lb vs kg and g vs kg: 19,149 identical apart from `weight_entered`. 69,231 differ only in `error` / `weight_units_warning` text and the weight_check hint fields; weight_check problem, gate, confirmability and rule are the same. **0 dose, kind or weight_kg differences, 0 exceptions.** kg (round 19) vs live: 19,149 byte-identical. The rest differ in wording only, with **the same numbers in every changed text** (checked by number extraction, which the compare script does not do: it leaves `error` out). |
| Same grid with weight_confirmed=True and pregnant=True from 14 y (17,185 people) | Same picture. Confirmed doses are equal in lb/g/kg; only weight_confirmed_note wording changes |
| ORDER RISK: 20a then 20b merged with their own merge scripts (491 -> 496 -> 509 entries) | **1 test fails before round 19 is even touched** (R1). With R1 patched: 466 passed. Then round 19 merged on top: migration counts are unchanged and **466 passed**. Compare re-run on 509 entries: 8791 calls, 0 unexplained. My grid on the 18 new entries (3,240 + 630 people): 0 dose differences |
| Server: schema required list, `weight_kg` alias, both-names conflict, "KG.", "kilograms", "lb oz", bool/list units, unknown medicine with a bad unit, NaN/negative, selftest, CLI with and without --unit | All behave as MED_DRAFT_19 describes |

## Required fixes
**R1 (blocks the 20a -> 20b -> 19 order; the cause is in 20a/20b, not 19).** After 20a merges,
`test_calc_safety.py::test_use_text_plus_genuine_confirm_doses` raises KeyError 'within 72 hours'. `_GENUINE` (line 666)
has no phrase for the new confirm keywords: 'within 72 hours' (both PEP entries, 20a) and 'under 10 mg'
(prednisolone_sick_day_under10mg, 20b). Neither MED_DRAFT_20a nor 20b mentions this. Fix at those merges: add
`"within 72 hours": ", within 72 hours", "under 10 mg": ", under 10 mg"`. I tested exactly this, and 466 passed.
The round 19 migration also works on the file once it holds that edit.

**R2. The card plan misses H088 (the main calculator card).** After the merge, these records would be wrong:
- WARN "pounds" (line 29): "the calculator wants kg ... Convert: kg = lb / 2.2". This contradicts round 19's
  never-convert rule, and 2.2 is not the NIST factor. Rewrite it: pass the number as weighed with weight_unit lb,
  do not convert; a call with no unit gets no dose.
- STEP calc 1 (line 11): "weight in kg". It should say the weight and the unit it was weighed in.
- STEP calc pregnant CLI (cont.) (line 16): a runnable `python3 -c "...drug_dose('misoprostol', 25, 60, ...)"`. It will
  now return WEIGHT UNIT MISSING. Add `weight_unit='kg'`.
- STEP calc 3 (line 17) usage and EXAMPLE (line 52) `calc_safety.py amoxicillin 4 16 "ear infection"`: add `--unit kg`.
  The usage line should also read WEIGHT, not WEIGHT_KG.
- Optional in the same edit: STEP 15 says the CLI "has no pregnant option", but the live CLI already has `--pregnant`.

**R3. The mechanical regex puts `weight_unit` in the 4th positional slot.** In calc_safety (and server) the 4th
positional parameter is `indication`. Read as Python, `drug_dose("x", age, weight, weight_unit, indication="...")`
binds two values to indication (TypeError). It also disagrees with the keyword form in the H240 EXAMPLE. Use the
keyword form instead: `age, weight,` -> `age, weight, weight_unit=unit,` (or `weight_unit="as weighed"`). Anchor the
regex to `drug_dose(` so it touches nothing else. I checked: in this copy every `age, weight,` match sits inside a
`drug_dose(` call.

**R4. TOOL and other texts the regex misses, or does not fix fully** (list them in the card vet pass):
- H511 lines 32-33: `drug_dose("paracetamol", age, weight)` and `drug_dose("chlorphenamine", age, weight)`. There is no
  comma after weight, so the regex misses them.
- H240 FACT "dose calculator": the signature still says `weight_kg`. The real signature is
  `(medicine, age_years, weight_kg=None, indication, route, strength_mg, strength_per_ml, pregnant, weight_confirmed,
  weight_unit, weight)`. weight_unit is last, so name it as a keyword. The record is already about 280 characters:
  split it.
- H240 EXAMPLE "child fever" `drug_dose("ibuprofen", 4, 16)` (in the plan), and **EXAMPLE "child fever (cont.)"**
  (not in the plan). The second one records a 2026-12-24 vetter run of `drug_dose("ibuprofen",4,16)`, which now returns
  WEIGHT UNIT MISSING. Re-run it with `weight_unit="kg"`, or label it as a pre-round-19 run.
- H240 STEP "confirm and weight": add "re-check the number and its unit".
- H461 FACT "why weight matters": `drug_dose(name, age, weight, indication)`. The regex gives the positional form
  (R3). The record should also say to keep the unit each weight was taken in.
- Counts are in flux. The draft says 372 in 102 cards. HEAD has 369 `age, weight,` matches in 99 files (368 TOOL plus
  the H461 FACT). The shared working tree, with other agents' uncommitted card edits, has 382 in 100 files. Re-count
  at merge time and log the before and after counts.

**R5. round19_migrate_tests.py is not idempotent.** Calls are guarded, but the dict and CLI substitutions are not.
I ran it a second time: test_server.py got 3 duplicate `"weight_unit": "kg"` keys, and test_weight_guard.py got
`"--unit", "kg", "--unit", "kg"`. The CLI then reads "--unit" as the medicine, so the test fails. That is loud, but it
is an easy trap after a rebase or a retried merge. Fix: skip a dict that already holds `"weight_unit"`, and skip
the CLI line if `"--unit"` is already in it. Or state in step 3: "run once, on unmodified files only".

**R6. Under-5 grams hole (the drafter's "found, not fixed").** Reproduced: `drug_dose(HR, 0.5, 3.5,
"... , weight confirmed", weight_unit="g")` gives an HR dose for 0.0035 kg (entry hr_fdc_tb_prevention_3hr_child_under4kg).
Live kg 0.0035 does the same. Round 19 adds a new route to it: a "g" picked by mistake. Make a weight at or under
one tenth of the age's -3 SD not confirmable under 5 y, before or together with this merge. This uses the drafter's
decimal-slip inference and needs no new number. If the lead does not fix it, the lead should accept it in writing.

## Optional fixes
- O1. The built-in and SDK schemas still offer `weight_kg` to the model. A field named "kg" invites a converted
  number. Keep the Python alias, but drop it from the model-facing schemas, or say there "do not use".
- O2. kg CHECK THE WEIGHT text still gives "if in pounds it is Y kg". A model may call again with Y kg, which is
  self-conversion. Suggested change: "if it was pounds, call again with the same number and weight_unit 'lb'". The
  numbers can stay.
- O3. The card edit takes 27 records over 300 characters (lint overlong warnings go from 1344 to 1371; 0 errors).
  Use the shortest form, or split those records.
- O4. round20b_build.py is migrated, but round20a_build.py is not: its code string at line 597 has no unit. Once
  round 19 is merged, re-running round20a_build would log refusals. Add it to the migration list, or name it as an
  archive in step 3.
- O5. The migration script has a dead branch (`if before.count('"') ... : pass`). It also edits `drug_dose(` inside
  docstrings and comments: line 2 of the test_weight_guard docstring becomes `server.drug_dose(weight_confirmed=...,
  weight_unit='kg')`. That is cosmetic.
- O6. After the card edits, rebuild cards_index.json (build_index.py) and add the lint rule for TOOL calls without
  weight_unit.
- O7. Low: `weight=True` is read as 1 (a Python bool is a number). Round 18 does the same, and the weight guard gates it.
- O8. The compare script's B/D/E tests leave out the whole `error` text. My number extraction covers that gap.
  Consider adding it to the script.

## New tests that may now be needed
- After the 20a/20b merges: a test that every live confirm keyword has a `_GENUINE` phrase, so a new entry gives a
  clear message instead of a KeyError.
- Run the migration script twice: the second run should change nothing.
- R6 under-5 rule: 3.5 g at 0.5 y gets no dose, even with "weight confirmed".
- A lint test for card call texts in positional form (`weight, weight_unit,`).

## Possible inaccuracies relied on
- The grid's ages, weights and the pregnancy cut at 14 y are my choices. A design of experiment isn't needed,
  because the lb/kg equality is exact arithmetic and the grid only needs coverage.
- The 20a/20b simulation used today's final patches, before their B vets. If a later fix to those patches adds more
  confirm keywords, R1 grows.
- Card counts come from HEAD and from a shared working tree that other agents were editing.
