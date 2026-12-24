# MED_MERGE_19 - explicit weight unit MERGED (merger, 2026-12-24)

Merged after round 20b (94d33f2), on the live 509-entry table. No web. Inputs: MED_DRAFT_19, MED_VET_19_A, MED_VET_19_B,
lead rulings. Archives: `homestead_tools/calc_safety.before_19merge.py`, `homestead_tools/server.before_19merge.py`.
Live `calc_safety.py` / `server.py` = `staging/round19_calc_safety.py` / `round19_server.py` (a test checks they match).

## Lead rulings applied
| Ruling | What changed |
|---|---|
| A R1 | 3rd positional parameter is now `weight` (the number as weighed); `weight_kg` is keyword-only. `weight_kg` with `lb` or `g` gets "WEIGHT NAME AND UNIT DISAGREE - NO DOSE GIVEN". With `kg` it still works. Same in server.py. |
| A R2 | `sdk_schema_patch()`: the SDK schema now requires `weight` and `weight_unit`, has the unit enum and the built-in field descriptions. Wrapped in try/except (a failure leaves the old schema; calc_safety still refuses a missing unit). Tests compare the SDK and built-in schemas (in-process and over stdio). |
| A R3 / B R6 | Vetter A's floor, toggle `UNDER5_FLOOR = "hi_from_1y"`: under 1 y a weight at or under WHO -3 SD / 10, from 1 to 5 y at or under WHO 3 SD / 10, can't be confirmed. Rule text is labelled "inference", with no new number (10 = the existing slip factor). Tests: 3.5 g at 0.5 y (no dose even with "weight confirmed"), 0.79 kg at 0.5 y, a 0-60 month grid at the floor +/- 1e-6, and 2 y 1.2 kg / 4.9 y 1.3 kg. Toggle values: `"lo"` = drafter's version, `None` = round 18. |
| A R4 | **Overrides round 18 lead ruling 5 (warning-only for low weights over 5 y), for lb entries only. The owner may overturn it** with toggle `LB_KG_READING_GATE = False`. When an lb entry would only be warned about and the same number read as kg is inside the sourced range, it is gated (confirmable). The cost: a real light person weighed in lb needs one "weight confirmed". |
| A O1 | `_fmt_w`: weights under 0.01 kg show 3 significant figures in the unit and guard texts (3.5 g -> "0.0035 kg", not "0 kg"). Doses still use `_fmt`. |
| A O3 | lb/g wording: "If 26.5 lb really is the person's weight as weighed ..."; the note says "real weight as weighed (26.5 lb)". The server's weight_confirmed text now says "the number as entered, in its weight_unit". |
| A O4 | Unit text is NFKC-normalised (fullwidth kg and the kg sign now read as kg; the mg sign reads as mg and is refused). Greek mu "μg" was added to the refused list, because NFKC turns the micro sign into it. |
| A O5 | No-dose replies (error / choose / confirm) don't say "so the dose is given". Their warning ends "No dose is in this reply." |
| B O1 | `weight_kg` was taken out of both model-facing schemas. call_tool (`legacy_args`) and the SDK function still accept it. |
| B O2 | kg CHECK THE WEIGHT and kg CHECK UNITS replies no longer give a converted pounds or grams number. They say "call again with the same number and weight_unit 'lb' or 'g' - do not convert it yourself". The decimal-slip number stays, and `weight_check` keeps the hint numbers as data. The no-unit (toggle) wording is unchanged. |
| B R1 | `_GENUINE` already held every live confirm keyword after 20a/20b. A new test fails with a clear message if a future entry lacks one (nifedipine is special-cased, as before). |
| B R5 / O4 / O5 | The migration script is idempotent: dicts or CLI lines that already have the unit are skipped, and files are written only when changed. The dead branch was removed. Ran once at merge, and a second run changed 0. Migrated: test_calc_safety (73 calls), test_server (5 calls, 3 dicts), test_weight_guard (17, 1 dict, 1 CLI), test_round17_build, test_round20a_build, round20a_build, round20a_compare, round20b_build (1 each). test_round20b_build had none. |

Also: 2 test_weight_guard asserts now read the pounds/grams arithmetic from `weight_check.hint_arithmetic` (B O2).
test_round19_unit: 5 draft tests were updated for R1/R4/B O1/B O2, and 31 merge tests were added.

## Results
- `cd tools && python3 -m pytest -q`: **517 passed** (484 before + 31 merge tests + 1 _GENUINE test + 1 lint test).
- `round19_calc_compare.py` against the live 509-entry table (before = the archive): 9187 calls + 63 known-miss calls,
  **0 unexplained** (`round19_calc_compare.txt`). New classes: B R3 145 calls (low -> low, not confirmable);
  B O1/O5 wording 1371; D R4 455 calls (warned dose/confirm/choose/error -> gated, confirmable); F R4 3 (14 y 42 kg
  type: confirm, then the real-kg dose). With the toggle on, the reply is live plus the note, apart from R3 (145)
  and O1/O5 wording: the toggle restores the unit handling, not the old guard.
- Lint: **0 errors**. New rule `tool_dose_no_weight_unit` (error) flags a TOOL drug_dose call text with no weight_unit (with a test).
- `server.py --selftest`: SELFTEST DONE. cards_index.json was rebuilt (808 cards; not committed, it is gitignored).

## Cards (need a vet pass: card edits)
- Mechanical edit (`staging/round19_cards_edit.py`, idempotent; a second run changed 0): the regex is anchored to `drug_dose(`, and
  `age, weight` becomes `age, weight, weight_unit=unit` (keyword form), including H511's `age, weight)` form. Count at merge:
  **395 call texts in 103 files, 394 TOOL texts edited** (the 395th is H461's FACT, edited by hand).
- H088: STEP calc 1 (weight as read + unit; never convert); STEP calc pregnant CLI (it now says the CLI has `--pregnant`;
  the old text said it had none); the python3 -c command gets `weight_unit='kg'`; calc 3 usage `WEIGHT --unit kg|lb|g ... [--pregnant]`;
  WARN pounds rewritten (no "lb / 2.2"); EXAMPLE `--unit kg`.
- H240: FACT signature split into 3 records (signature, keyword form + weight_kg note, and "no unit = WEIGHT UNIT MISSING");
  dose 1, EXAMPLE child fever, confirm and weight (re-check the unit). EXAMPLE (cont.) was re-run by the merger with `weight_unit="kg"`:
  still "choose", and with the id it gives ibuprofen_oral_child (Provisional).
- H461 FACT: keyword form; a new (cont.) record says to keep each weight's unit.
- Overlong: 46 records in 35 cards went over 300 characters (almost all TOOL lines). They were left with the overlong warning,
  because splitting a TOOL record would split its id from its call text. H240's FACT was shortened and H461's was split.
- Offline model system prompt (docs/MCP_SERVER.md Step B6): "ask how the person was weighed; pass the number exactly as
  weighed with weight_unit; never convert; re-ask on WEIGHT UNIT MISSING / CHECK THE WEIGHT".
- Docs: MCP_SERVER.md maintainer note, homestead_tools/README.md, and the drug_dose docstrings (calc_safety, server).

## Weak spots
- 0.79 kg at 0.5 y (a slip from 7.9 kg) can still be confirmed: under 1 y the floor stays at -3 SD / 10 to leave room for
  preterm babies (no sourced preterm weight is held). It is gated, and it carries the baby caution once confirmed.
- R4 adds a step for real light people weighed in lb (over 5 y, under the 5th percentile).
- The unit is only as good as the caller. A pounds number sent as "kg" is still the round 18 miss.
- `weight=True` is still read as 1 (vetter A O2, not in the rulings; the guard gates it).
- H240 FACT "table contents" still says 491 entries (the live table has 509). I didn't change it, because it isn't in this round's scope.

## New tests that may now be needed
- The LM Studio transcript run from MED_DRAFT_19: does the installed model pass the right unit with the new system
  prompt? (A design of experiment fits here: wordings x model x spoken units. It needs the owner's laptop.)
- A vet pass on the 103 edited cards, mainly H088, H240 and H461.

## Possible inaccuracies relied on
- The NIST factor was taken from growth_limits.json (not re-opened).
- The rule that no real child of 1-5 y weighs at or under 3 SD / 10 is an inference (no sourced minimum survivable weight).
- `_tool_manager` is a private attribute of mcp 2.3.0. A later mcp version may drop the patch; the test and stderr would show it.
