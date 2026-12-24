# MED_DRAFT_19 - explicit weight unit (tools drafter, 2026-12-24)

Staging only; no live file edited. Files: `round19_calc_safety.py`, `round19_server.py`, `test_round19_unit.py` (138 tests),
`round19_calc_compare.py` / `.txt`, `round19_migrate_tests.py` (test migration for the merge).

## Premise
The round 18 weight-for-age guard cannot catch a light person whose weight in pounds still looks like a real kg weight
(MED_MERGE_18 "known weak spots": e.g. 4 y 11 kg on the scale as 24.3 lb, 14 y 42 kg as 92.6 lb, adults 48-63 kg).
Those calls got a dose for about 2.2 x the real weight. No plausibility range can fix it, because the pounds number lies
inside the sourced kg range. Only the caller knows the unit, so the tool must be told it.

## Design
- **Unit required.** `drug_dose(..., weight_unit=..., weight=...)` in `calc_safety` and `server`. `weight_unit` is `kg`, `lb`
  or `g`. The number is read in that unit and converted to kg **before every check** (round 18 guard, 10 x / grams rules,
  confirm clause and negation guard, condition confirms, weight bands). lb: x 0.45359237 (NIST, read from
  `growth_limits.json` "units", already sourced). g: / 1000 (the same arithmetic the round 18 guard uses).
- **No unit = no dose.** "WEIGHT UNIT MISSING - NO DOSE GIVEN", asking how the person was weighed and saying not to convert.
  kg is never assumed. One exception: an unknown medicine still gets the old "No vetted entry" reply first, so nobody is
  sent to re-weigh for a medicine the table does not hold.
- **Toggle** `ASSUME_KG_WHEN_UNIT_MISSING = False` (keep-features rule). If it is set to True, a call with no unit gets the
  exact round 18 reply plus a `weight_unit_note`.
- **Unit parsing.** Upper/lower case, extra spaces and one trailing "." are ignored. Accepted spellings: kg/kgs/kilo(s)/
  kilogram(me)(s); lb/lbs/pound(s); g/gram(me)(s). **Refused with their own message:** mg, mcg/ug/µg, oz/ounce(s) (any
  "lb oz" text too), st/stone, t/ton(ne)(s). Anything else, or a non-string, is "NOT RECOGNISED". Refusing ounces matters
  because US baby scales read "7 lb 8 oz", which is easily typed as 7.8 lb.
- **The AI never converts.** The schema drops the old "(pounds / 2.2)" hint. The tool description and every CHECK reply
  for kg say "give the number as weighed and its weight_unit - do not convert it yourself".
- **Readable replies.** lb/g replies carry `weight_entered` {value, unit, weight_kg, conversion arithmetic}. In a gated or
  warned lb/g reply, the hints read the *entered* number in the other units ("if the number was really kg: 240 kg; if
  grams: 0.24 kg"); they do not convert a second time. kg replies stay the round 18 reply. Only the advice sentences
  change; the numbers and `weight_check` stay the same.
- **Legacy name.** `weight_kg` (the 3rd positional argument) is kept as another name for `weight`. It is read in
  `weight_unit` like `weight`. If both are given with different values, the call is refused.
- **Server.** In the built-in schema, `required` is `[medicine, age_years, weight, weight_unit]`, and `weight_unit` has
  enum `[kg, lb, g]`. `call_tool` leaves weight and weight_unit to calc_safety (`checked_by_fn`), so a missing unit gets the
  full refusal text, not "Missing argument(s)". SDK path: `weight` and `weight_unit` have defaults so that calc_safety's
  refusal is what comes back. For that reason the SDK schema does not mark them required; the description says they are.
  Selftest now passes `weight_unit="kg"`. CLI: `--unit kg|lb|g`.
- **Alternatives weighed.** (a) Rename to `weight_kg` only and trust the AI: this is the round 18 state. (b) Make the guard
  stricter: it cannot separate a light pounds entry from a real kg weight, and it would gate many real people. (c) Take a
  string like "24.3 lb" in one field: a free-text parser would be harder to vet, and the JSON schema could not use an
  enum. (d) Chosen: a separate required unit field with an enum. It is easiest for a model to fill in, and the schema
  enforces it.

## Chosen numbers
None new. 0.45359237 is sourced (NIST HB44, already in growth_limits.json). /1000 is the SI definition already used in
round 18. Test tolerances (0.05 kg for the known-miss check, 1e-6 / 1e-9 elsewhere) are test-only. The alias list is a
writer choice.
**Design of experiment?** Not for the code; the conversion is exact. It would make sense for the part that matters: does
the offline model pass the right unit? A small run in LM Studio: scripted caregiver turns (weights said in kg, lb, g,
"lb and oz", and no unit) x two or three tool-description wordings x the installed model. Measure the wrong-unit and
self-conversion rates from the transcripts. This needs the owner's laptop.

## Results
- Compare (`round19_calc_compare.txt`, 8217 calls = the round 18 final2 set, same data; plus a 63-call known-miss grid),
  every class explained, 0 unexplained:
  - A, no unit: **all 8217 change to UNIT REFUSAL** (MISSING). This is intended: every existing caller must add the unit.
  - B, kg: 4111 change. All of them are wording only (same kind, numbers, gate and weight_check). They are the gated or
    warned replies: 1505 + 696 + 291 + 833 gated, 276 + 340 + 42 + 128 warned. The other 4106 are byte-identical.
  - C, toggle on: each reply equals live plus `weight_unit_note`.
  - D (lb) / E (g), same person: 0 calls differ from live at the converted kg (only wording or `weight_entered` change);
    0 change kind compared with the real kg.
  - F, known misses: **63 of 63 now use the real weight** with `lb`. Examples: 4 y 24.3 lb gets paracetamol 165.3 mg
    (live: 364.5 mg for "24.3 kg"); 8 y 47.6 lb gets 323.9 mg (live 714.0). Ibuprofen child at 8-10 y moves from a
    refusal (the pounds number was over the entry's 30 kg limit) to a dose.
- The same pounds number passed with `weight_unit="kg"` is still the round 18 miss, so the unit is only as good as the
  caller (tested).
- Tests: `cd tools && python3 -m pytest -q` gives **466 passed** in the live repo (309 existing + 138 new + 19 from the
  other agents' round 20 staging). With the live tests unchanged and the round 19 modules dropped in (temp copy), **144
  existing tests fail**, all because they pass no unit. After `round19_migrate_tests.py`, 466 passed in a merged temp
  copy. That copy holds the round 19 modules as live, the archive `calc_safety.before_19merge.py`, the migrated tests and
  a migrated `round20b_build.py`.
- New coverage also asked for in MED_MERGE_18: the SDK stdio path (`--sdk`) and the built-in stdio path with `weight_unit`.

## Merge steps (for the lead)
1. Archive: `cp homestead_tools/calc_safety.py homestead_tools/calc_safety.before_19merge.py` (test_round19_unit then
   compares with it automatically). Also archive server.py if wanted.
2. `cp staging/round19_calc_safety.py homestead_tools/calc_safety.py`; `cp staging/round19_server.py homestead_tools/server.py`.
3. Tests: `python3 data/staging/round19_migrate_tests.py homestead_tools/test_calc_safety.py homestead_tools/test_server.py
   homestead_tools/test_weight_guard.py data/staging/test_round17_build.py data/staging/test_round20a_build.py
   data/staging/round20b_build.py`. It adds `weight_unit='kg'` to calls on the live module only (not to `before.` /
   `live.` / draft modules), `"weight_unit": "kg"` to argument dicts, and `--unit kg` to the CLI test. Then add a comment
   at the top of each file. Re-grep for any new `drug_dose(` callers made since this draft (e.g. later round builders).
   Older staging builders (round10-17 and their compare scripts) are archives: they call drug_dose with no unit and will
   now get refusals if re-run.
4. `cd tools && python3 -m pytest -q` (expect 466 + anything new).
5. Docs: in `docs/MCP_SERVER.md`, `tools/homestead_tools/README.md` and the docstring signature lines, add weight_unit
   (required; kg/lb/g; never convert), the toggle, and the `--unit` CLI flag.
6. **H240 card** (cards/batchR6/H240.md):
   - FACT "dose calculator": the signature gains `weight, weight_unit`.
   - STEP "dose 1": "give the weight as read on the scale and its unit (kg, lb or g); do not convert".
   - EXAMPLE: `drug_dose("ibuprofen", 4, 16, weight_unit="kg")`.
   - STEP "calculator from chat": "who weighs 20 kg" is fine as is.
   - Add a record: a call with no unit gets WEIGHT UNIT MISSING.
   These are card edits, so they need a vet pass.
7. **Card TOOL lines**: 372 `drug_dose("x", age, weight, ...)` texts in 102 cards. Suggested mechanical edit:
   `age, weight,` becomes `age, weight, weight_unit,`. Optionally add a lint rule that flags a TOOL drug_dose call text
   without weight_unit.
8. AnythingLLM / LM Studio system prompt: "ask how the person was weighed; pass the number and its unit; never convert".
9. Commit and push.

## Weak spots
- The unit is only as good as the caller. A model that converts the number itself, or passes a pounds number as "kg",
  falls back to the round 18 guard (same misses as before).
- Pounds-and-ounces readings are refused, not converted. 16 oz = 1 lb was not read on an opened page this round. Next
  round: open NIST HB44 App B for the ounce and add an `lb_oz` input.
- SDK schema: weight and weight_unit are not marked required (see Design).
- Missing-unit refusal comes before the number and entry checks (one extra round trip for a bad call).
- **Found, not fixed (round 18 hole, live today):** under 5 y a weight far below WHO -3 SD is "low, confirmable" at any
  size. Live gives an HR dose for 0.5 y at 0.0035 kg with "weight confirmed". Round 19 makes this easier to reach
  (3.5 with unit "g" by mistake gives 0.0035 kg). For the lead: make under-5 weights at or under one tenth of the age's
  -3 SD not confirmable. That is the same decimal-slip inference as the over-5 low rule, with no new number.

## New tests that may now be needed
- The LM Studio transcript run above (unit chosen by the model).
- A lint test for card TOOL lines without weight_unit (once step 7 is done).
- After merge: the toggle-on path through the server's call_tool.

## Possible inaccuracies relied on
- The NIST factor comes from growth_limits.json, which records an earlier read (not re-opened this round).
- The alias list (e.g. "kilo" = kg) is a writer choice.
- The known-miss test values are taken from the ranges in MED_MERGE_18, which are arithmetic on the round 18 JSON.
