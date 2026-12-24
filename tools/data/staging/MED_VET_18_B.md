# MED_VET_18_B - vetter B, round 18 weight-for-age guard (commit d31f674)

Vetter B, 2026-12-24, worked independently (did not read MED_VET_18_A). Module under test:
`tools/data/staging/round18_calc_safety.py` + `round18_growth_limits.json`, imported against the live
`tools/data/drug_doses.json`. Live files not changed. Scripts used: /tmp/vb/adv.py, edge.py, conf.py (not committed).

## Verdict: APPROVE WITH FIXES - do not merge until B1-B3 are fixed and tested

The guard does its main job. Every unit mistake (g, lb, oz, x10, /10) at ages 0-17.9, for all 6 medicines tested,
is gated. Weights exactly at the sourced limits pass, and whole-month boundaries work. No plausible real weight
gets an unconfirmable refusal. But there are three blocking holes: two in the confirm phrase and one for NaN.

Tests: `cd tools && python3 -m pytest -q`: 153 passed. `pytest -q data/staging/test_round18_guard.py`: 54 passed.

## Blocking

### B1 (high) - the confirm phrase lets an impossible weight through
A "high" weight under 2000 is always confirmable. So a preterm newborn's weight in grams (1000-1999) can be
confirmed as kg.
```
drug_dose("ceftriaxone", 0.08, 1500, "severe bacterial infection; weight confirmed")
-> ceftriaxone_severe_newborn, mg_low 75000.0, mg_high 120000.0, weight_confirmed_note
drug_dose("paracetamol", 0.08, 1500, "Pain and fever; weight confirmed", route="oral") -> 1000 mg, confirmed
drug_dose("ceftriaxone", 10, 1500, "severe bacterial infection; weight confirmed") -> adult 1-2 g, confirmed
drug_dose("ceftriaxone", 3, 494, "severe bacterial infection; weight confirmed")  (14 kg in ounces) -> adult dose
```
Fix: under 18, a "high" weight above 10 x the age's ceiling (WHO 3 SD, or NHANES 95th) is `confirmable: False`.
Label it as an inference using the same decimal-slip error model as the existing low rule (no new number). This
gives 66 kg at 0.08 y and about 220 kg at 3 y. Add tests for the four calls above.

### B2 (high) - NaN weight gives a dose; NaN age and infinite weight raise exceptions
```
drug_dose("HR fixed-dose combination", 0.5, float("nan"), "TB prevention, active TB ruled out")
-> hr_fdc_tb_prevention_3hr_25to29kg (the 25-29 kg band for a 6-month-old). Same with weight "nan" (string)
   and at age 30. The live module does the same, but the guard should catch it.
drug_dose(..., float("nan"), 70, ...) and (..., "nan", 70, ...) -> ValueError('cannot convert float NaN to integer')
   (staging only: _adult_group's floor; live returns a dose)
drug_dose(..., 0.5, float("inf"), ...) -> OverflowError (live too)
```
Fix: in `_drug_dose`, after `float()`, reject `not math.isfinite(age) or not math.isfinite(weight)` with the
existing "age_years and weight_kg must be numbers." error. Add tests (nan/inf, as floats and as strings).

### B3 (high) - removing the whole clause also removes doubt about the medical condition
`_WCONF_SEG_RE` removes the whole comma clause that carries the phrase. Doubt words in that clause ("unsure",
"maybe", "if") disappear, and the condition confirm then succeeds. This happens even at a normal weight:
```
drug_dose("HR fixed-dose combination", 30, 70, "TB prevention, active TB ruled out, unsure but weight confirmed")
  STAGING -> hr_fdc_tb_prevention_3hr_65kg dose     LIVE -> refused (no vetted entry)
same with ", maybe weight confirmed" and ", if weight confirmed" -> dose
```
B4 has the same cause. The deny-list negation check misses many ways of saying "no" or of asking a question,
and these all count as a confirmation (6-month-old, 17.6 = pounds):
```
drug_dose("HR fixed-dose combination", 0.5, 17.6, "TB prevention, active TB ruled out; <X>")
  X = was the weight confirmed | ask whether weight confirmed | weight confirmed by nobody | weight confirmed = false
    | weight confirmed: none | weight confirmed: nope | weight confirmed: n | weight confirmed - wrong
    | weight confirmed incorrectly | Mum says weight confirmed is wrong | note: "weight confirmed"
  -> hr_fdc_tb_prevention_3hr_child_16to24_9kg dose + weight_confirmed_note
```
These are correctly refused: `? no`, `: no`, `(no)`, `no,` before, `not`, `weight not confirmed`, `unconfirmed weight`,
`weight confirmed?`, quoted `'weight confirmed' was not said`, `—no`, and typos (`weight confirmd`, `weigth`,
`weight-confirmed`). Mixed case and double spaces confirm, as intended.

Fix (B3 and B4): replace the deny-list with an allow-list. A confirmation counts only when a whole clause (split on
`;,.\n`) matches `^\s*weight\s+confirmed(?:\s*[:=\-]?\s*yes)?\s*$` (case-insensitive). Strip only that clause. Any
other clause that contains the phrase means `wconf=False` and stays in the indication, so indication matching and
the condition-negation guard still see it. Add the calls above as tests.

## Fix before merge (medium, not blocking)

### M1 - over 5 y, a very low weight gets no warning (stones, age-in-months, adult entered as child)
The only check is weight <= 95th / 10. So:
```
drug_dose("ceftriaxone", 30, 14.0, "severe bacterial infection") -> ceftriaxone_severe_child 2000-4000 mg, no warning
drug_dose("ceftriaxone", 80, 40, ...) -> child dose, no warning
weight in stones is missed at every age 5.1-80 (e.g. diazepam 5.1 y 3.43 -> 1.72 mg; HR 30 y 14.98 -> 12-16 kg band)
```
Fix: above 5 y, a weight under the age's 5th percentile gets a warning only (`weight_units_warning`, dose still given).
That treats it the same as adults over the 95th. No real child is refused, and the cut-off is a value already held.

## Low / notes
- L1: at the 5.0 y switch, 29.0 kg passes at 5.0 (WHO 3 SD 29.5) and is gated at 5.01 (NHANES 95th 28.5). This is
  as designed. Document it.
- L2: NHANES is non-monotonic, so 15 y 110 kg passes and 16 y 105 kg is gated (114.5 vs 102.0). It's confirmable, so OK.
- L3: an adult weight in grams under 2000 (e.g. 18 y 1999.9) gets a dose plus a warning only. Optional: apply B1's
  10 x 95th rule to adults too, as an unconfirmable gate.
- L4 (data, separate): `ceftriaxone_severe_newborn` has no `max_single_dose_mg`, which is why B1's call reaches 120 g.
- L5: age 1e6 or inf gives the 80+ adult reply. No sourced maximum age is held. Optional: a warning.
- (b) Wrongly refused plausible weights: all of these are confirmable, as designed. 1.8 kg at 0.02 y, 4.9 kg at 6 mo,
  14 kg at 1 y, 24 kg at 3 y, 80 kg at 12 y, 105 kg at 16 y. None is unconfirmable.
- Edge cases that pass: None/negative/0/"8 kg" -> number error; -0.0 OK; "8" string OK; at limits 0 y 2.0/5.0,
  0.5 y 5.1/10.9, 5.0 y 12.1/29.5 pass and +/-0.01 gates; month boundaries 1/6/11/12/23/24/59/60 at +/-1e-7 bracket correctly.

## Source spot-check (re-opened this round, WebSearch first, URLs as returned)
- WHO boys z 0-5 (`www.who.int/docs/.../sft-wfa-boys-z-0-5.pdf`): -3 SD / 3 SD for months 0, 3, 9, 13, 18, 30, 42, 52, 60
  = 2.1/5.0, 4.4/9.0, 6.4/12.3, 7.1/13.7, 7.8/15.3, 9.4/19.0, 10.6/22.4, 11.6/25.4, 12.4/27.9. All 18 values match the JSON.
- CDC 2015-2018 (`stacks.cdc.gov/view/cdc/100478/cdc_100478_DS1.pdf`), 5th/95th: male 6 17.9/34.1, 9 23.6/57.1,
  13 38.0/96.2, 15 47.2/114.5, 17 49.8/124.6; female 7 19.7/41.7, 11 29.7/72.4, 14 45.1/84.5, 18 44.9/111.1;
  men 20-29 58.3/128.1, 70-79 60.5/119.0; women 40-49 53.3/123.8, 80+ 46.4/96.8. All 26 values match the JSON.
- WHO girls z table: NOT re-verified. My searches didn't return its URL. The index page links it only with a query
  string (forbidden). Its values stay unverified by this vetter.
- Unit: still [unverified]. The boys z table, the girls percentile table and the index page state no unit. The
  inference to kg is consistent: girls percentile table (cdn.who.int, sft-wfa-girls-p-0-5.pdf), 3rd/97th at 0 mo
  2.4/4.2 and 60 mo 14.0/24.4. Both fall inside the JSON girls -3/+3 SD (2.0/4.8, 12.1/29.5).
- Web used: 3 searches, 4 fetches. All on approved domains (who.int, cdc.gov).
