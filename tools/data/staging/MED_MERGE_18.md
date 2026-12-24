# MED_MERGE_18 - weight-for-age plausibility guard, lead merge (2026-12-24)

Inputs: MED_DRAFT_18.md + round18_* (drafter), MED_VET_18_A.md (7d796c4), MED_VET_18_B.md (5d37f30). Both vetters:
approve with fixes. Lead rulings below were applied exactly; the owner can overturn any of them.

## Files
- Live: `tools/homestead_tools/calc_safety.py` (guard merged), `tools/data/growth_limits.json` (from round18_growth_limits.json,
  metadata updated), `tools/homestead_tools/server.py` (`weight_confirmed` argument + description line),
  `tools/homestead_tools/test_weight_guard.py` (134 new tests), `docs/MCP_SERVER.md` (one line).
- Archive: `tools/homestead_tools/calc_safety.before_18merge.py` (live module before the merge). The staging draft files
  stay as they were (archive); `test_round18_guard.py` now compares the draft with the archived pre-merge module.
- Compare: `round18_calc_compare_final.py` / `_final.txt` (+ `_final_explain.txt`, read by the script).

## Rulings applied
1. Gate + confirm for ages 5-17 above the (widened) 95th and for adults above the 95th (A-F1). The draft's adult
   warning-only path is kept behind `ADULT_HIGH_WARN_ONLY = False` (tested both ways).
2. Not confirmable: weight >= 10 x the age's sourced ceiling at any age (WHO 3 SD under 5; the widened 95th for 5-17;
   the age group's 95th for adults), labelled as an inference on the same decimal-slip error model; grams rule kept.
   Covers B-B1, A-F5 and B-L3 (18 y at 1999.9 kg is now not confirmable).
3. Confirm clause = allow-list (B-B3). A clause (split on `; , . newline`) that is exactly `weight confirmed`
   (case-insensitive, optional `yes` / `: yes` / `- yes`) confirms and is the only text removed. Refused when: any other
   clause carries the phrase (it stays in the indication), a remaining clause about the weight is negated/doubted
   (`_negated`, the existing guard), or a bare `no`/`not`/`nope`/`none`/`n` clause comes right before the exact clause.
   All adversarial strings from both vet files are tests (38 strings; also run at a normal weight to show they never
   give a dose where the pre-merge module refused).
4. NaN / inf age or weight -> "age_years and weight_kg must be numbers." in `_drug_dose` (also fixes the live hole:
   NaN weight used to give the 25-29 kg band, inf raised OverflowError).
5. Over 5 y, under the 5th percentile (but above 95th/10): warning only (`weight_units_warning` with the decimal-slip
   hint); dose, choose, confirm or error reply otherwise unchanged (B-M1).
6. Ages over 5 and under 18: ceiling = higher of this completed year's and the next year's 95th (next capped at 19);
   floors unchanged (A-F4). Removes the 5.0 y step (B-L1) and the NHANES dips (B-L2).
7. Babies under 1 y with a confirmed weight: `weight_confirmed_caution` (wording only, no number).

## Low items
Applied: A-F6 ("no, weight confirmed" is now refused, tested); A-F7 (non-confirmable reply now says to get help from a
trained person if the weight cannot be entered another way); A unit label (JSON `unit_note` changed from [unverified]
to "inference (drafter + vetter A + vetter B)" with the facts it rests on); B-L1/L2 (fixed by ruling 6); B-L3 (ruling 2);
draft's "new tests" list (server-level test, JSON complete/monotonic test, CLI gram-weight test).
Not applied: B-L4 (`ceftriaxone_severe_newborn` has no max_single_dose_mg) - dose-table data, outside this tools merge;
needs a medicine round. B-L5 (warning for age 1e6) - no sourced maximum age is held; inf is now rejected (ruling 4).

## WHO girls table (ruling 9)
Not re-opened. 2 searches (neither returned the query-free girls z-score PDF; only the girls percentile PDF, the boys z PDF
and the old who.int/childgrowth pages); the two old pages (chts_wfa_girls_z, weight_for_age_field) were refused by the
fetcher (client_error, failed earlier this session). 2 fetch attempts, 0 pages read; no query-string URL used.
**The girls -3 SD / 3 SD values rest on the drafter's single read** (recorded in `growth_limits.json` ->
`who_0_5.verification.girls`, and tested). Indirect support only: girls P3/P97 at 0 and 60 months lie inside them (vetter B).

## Compare (round18_calc_compare_final.txt; before = archived pre-merge module, after = merged; same data)
8217 calls, 3941 changed, 41 classes, every class explained in the file. Summary: implausible existing pairs gated
(confirmable, or not when >= 10 x ceiling / decimal slip); 784 existing calls only gain the over-5 low-weight warning;
unit-mistake grid (138 names x 5 people): every gram, decimal-slip, infant, toddler, 15 y and adult pound entry is gated,
real weights all unchanged; merge grid shows rulings 1-5 and 7 working.

## Weak spot caused by ruling 6 (for the lead / owner)
The next-year widening lets more pound entries through for typical children. The 8-year-old in pounds (25 kg -> 55.1)
was gated by the draft and now gets a normal dose (138 grid calls). Newly missed real-kg ranges (pounds entry falls
between this year's and next year's 95th): 5 y 12.9-15.8, 6 y 15.8-18.9, 7 y 18.9-21.9, 8 y 21.9-25.9, 9 y 25.9-28.8,
10 y 28.8-32.8, 11 y 32.8-34.5, 12 y 34.5-43.6, 13 y 43.6-45.3, 14 y 45.3-51.9, 16 y 46.3-56.5 kg (arithmetic from the
JSON; 15 and 17: none). Several of these are ordinary weights (e.g. 12 y at 40 kg). Tested as known misses.
Option for the lead (not applied): a running maximum instead of next-year (ceiling = max of the 95ths for all years up to
the current one, plus WHO 60 mo at 5-6 y). That also removes the 5.0 y step and the 16 y dip, with far fewer new misses.

## Tests
`cd tools && python3 -m pytest -q`: **287 passed** (153 before + 134 in test_weight_guard.py). Earlier tests changed
only where intended, each with a comment: test_calc_safety.py (sibling-pointer test confirms a preterm 1.5 kg weight; the
use-text confirm tests confirm the weight and move a child weight band at age 30 to age 1, since those generated pairs
are now gated), staging test_round17_build.py (0.5 y at 4 kg -> 0.1 y at 4 kg), staging test_round18_guard.py (compares
against the archived pre-merge module).

## New tests that may now be needed
- A server test through the MCP SDK path (`--sdk`) with `weight_confirmed` (only the built-in path is tested).
- An AnythingLLM prompt check that the offline AI asks the caregiver to re-weigh rather than adding the phrase itself.

## Possible inaccuracies relied on
- Girls WHO values: single drafter read (above). WHO unit kg: inference. NHANES 5th/95th are survey percentiles used as
  limits by proxy. The 10 x rule and grams rule are inferences from the error model, not sourced maxima.

## Follow-up: ruling 6 reverted (lead, 2026-12-24)
Lead ruling (supersedes ruling 6): safety outranks smoothness. For ages over 5 and under 18 the ceiling is again the
age's own-year 95th percentile (as in the vetted draft). Floors, rulings 1-5 and 7 unchanged.
- Toggle `CEILING_SMOOTHING` in `calc_safety.py` (default `None` = OFF). `"next_year"` = old ruling 6 (higher of this and
  next year's 95th, next capped at 19); `"running_max"` = highest 95th of all years from 5 to this age plus the WHO 3 SD
  at 60 months. Both implemented and tested; any other value raises ValueError.
- Check against the draft: ages 5.1-17.9 x 1-1200 kg (515,613 pairs): same problem, gate and range as
  `round18_calc_safety.py` apart from rulings 2 and 5 (0 other differences).
- Compare: `round18_calc_compare_final2.py` / `_final2.txt` (+ `_final2_explain.txt`). 8217 calls, 4116 changed,
  41 classes (the same 41 as `_final.txt`), every class explained. Against the ruling-6 merge one more existing pair is
  gated (10.995 y at 70 kg, 34 calls), the 8 y pounds entry is gated again (138 calls) and the merge grid's 5.01 y 29 kg,
  16.5 y 110 kg and 12 y 88.2 kg are gated (confirmable). The file also holds a pounds-entry miss scan per age for all
  three modes.
- Unit-mistake grid (138 names x 5 people x grams / pounds / decimal slip): 2070 of 2070 gated; real weights 690 of 690
  unchanged. (Matches the draft except the adult in pounds, now gated by ruling 1.)

### Known weak spots (default OFF)
- Extra "weight confirmed" requests (safe direction): the 5.0 y step (WHO 29.5 kg at 60 months, NHANES 28.5 kg from
  5.01 y) and the 16 y dip (102.0 kg vs 114.5 kg at 15 y). A real child in those bands must be confirmed.
- Missed pound entries (pounds value falls inside the age's own sourced range, so it gets a normal dose of about 2.2 x
  the right weight). Pounds-entry scan, real kg in the age's sourced range, step 0.1 kg:
  4 y 10.9-11.4, 4.5 y 11.5-12.4 (e.g. 11 kg -> 24.3, draft-known), 8 y 21.4-21.8, 9 y 23.6-25.9, 10 y 24.9-28.7,
  11 y 28.5-32.8, 12 y 30.4-34.4, 13 y 36.7-43.6, 14 y 42.5-45.2 (e.g. 42 kg -> 92.6, draft-known), 15 y 44.2-51.9,
  17 y 46.0-56.5; adults 20-29 48.5-58.1, 30-39 50.3-63.4, 40-49 53.3-60.4, 50-59 49.2-59.2, 60-69 50.8-58.1,
  70-79 50.7-54.0, 80+ 46.4-48.9. None at 0.5-3 y, 5-7 y, 16 y. All are the light end of the age range.
  (`next_year` misses more: e.g. 8 y 21.4-25.9, 12 y 30.4-43.6, 16 y 47.7-56.5; `running_max` equals OFF except
  16 y 47.7-51.9.)
- A design of experiment is not possible offline: weighing extra confirms against misses needs real (age, weight)
  records (as the draft and vetter A said).

### Tests
`cd tools && python3 -m pytest -q`: **309 passed**. test_weight_guard.py: the ruling-6 known-miss test and the
next-year test were replaced by: 11 pound entries at real weights in the ranges ruling 6 let through (5.5 y 15.5 kg ...
16 y 50 kg) are gated, confirmable, equal to the draft, and confirmable to a dose; the same 11 are missed with
`next_year` (toggle kept); the 8 y 55.1 entry is gated; OFF weak spots (step, dip, own-year ceiling and 10 x rule at
every age 5-17); `next_year` and `running_max` modes; bad mode; 4 y 24.3 documented as a known miss (14 y 92.6 kept).
