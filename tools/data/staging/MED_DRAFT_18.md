# MED_DRAFT_18 - weight-for-age plausibility guard (STAGING, drafter, 2026-12-24)

Status: draft for two vetters. Live `tools/homestead_tools/calc_safety.py` and `drug_doses.json` are NOT changed.
Files: `round18_calc_safety.py` (copy of live module + guard), `round18_growth_limits.json` (sourced limits),
`test_round18_guard.py`, `round18_calc_compare.py` / `round18_calc_compare.txt`.

## Premise
Vetter B, round 17, C1: `drug_dose("HR fixed-dose combination", 0.5, 3800, indication="TB prevention, active TB ruled out")`
(a 6-month-old's weight in grams) returned the 65 kg+ adult dose. Pounds also land in the wrong band. The calculator
had no check that a weight is plausible for the age.

## Sources (all opened this round; values read through the WebFetch reader, which passes page text through a
summarising model - vetters must re-open each page and check the values against the JSON)
1. WHO Child Growth Standards, Simplified field tables, "Weight-for-age BOYS" and "Weight-for-age GIRLS",
   "Birth to 5 years (z-scores)" (Tier 1).
   - https://www.who.int/docs/default-source/child-growth/child-growth-standards/indicators/weight-for-age/sft-wfa-boys-z-0-5.pdf
   - https://www.who.int/docs/default-source/child-growth/child-growth-standards/indicators/weight-for-age/sft-wfa-girls-z-0-5.pdf
   - Columns used: "-3 SD" and "3 SD", every month 0-60, both sexes (all 244 values are in the JSON). Examples:
     boys 0 mo 2.1 / 5.0, 6 mo 5.7 / 10.9, 24 mo 8.6 / 17.1, 60 mo 12.4 / 27.9;
     girls 0 mo 2.0 / 4.8, 6 mo 5.1 / 10.6, 24 mo 8.1 / 17.0, 60 mo 12.1 / 29.5.
   - [unverified] Unit: the tables print no unit (only "z-scores"), and the index page
     (https://who.int/tools/child-growth-standards/standards/weight-for-age) did not state one. I read them as kg.
     That's an inference: the NHANES age-5 kg values (15.1-28.5) fall inside the widest WHO 60-month band (12.1-29.5).
2. CDC/NCHS, Anthropometric Reference Data for Children and Adults: United States, 2015-2018 (Tier 1).
   https://stacks.cdc.gov/view/cdc/100478/cdc_100478_DS1.pdf
   - Table 1 "Weight in kilograms for children and adolescents from birth through age 19 years ... by sex and age".
     Table 3 (adult females aged 20 and over) and Table 5 (adult males aged 20 and over), "All race and Hispanic-origin
     groups" rows. Lowest printed = 5th, highest = 95th percentile.
   - Ages 5-19 (male 5th/95th; female 5th/95th): 5: 15.6/28.3; 15.1/28.5 ... 8: 22.2/48.2; 21.4/47.6 ...
     15: 47.2/114.5; 44.2/95.7 ... 19: 54.7/112.2; 47.9/110.0 (all rows in the JSON). Adults e.g. men 30-39 65.0/139.9,
     women 30-39 50.3/127.6; men 80+ 56.2/107.9, women 80+ 46.4/96.8.
   - Not used: females age 3, where the 5th percentile isn't shown (dagger). WHO covers ages under 5.
3. NIST Handbook 44 (2023), Appendix B, sec. 3.2 "Standards of Mass": "1 avoirdupois pound = 0.453 592 37 kilogram."
   https://www.nist.gov/document/2023-nist-handbook-44-appendix-b-0 (Tier 1). 1 kg = 1000 g is the SI prefix (arithmetic).

Not readable within the rules: the WHO Growth Reference 2007 weight-for-age tables for 5-10 years (the only links are
PDFs with query strings), and the CDC 2000 `wtage.csv`/xls tables for 2-20 years (P3-P97; the reader got binary only).
No adult plausibility ceiling or floor was found on an approved page.

## Design (drafter's call)
Sex isn't an input, so every limit is the **widest of male/female**. There's no interpolation: between whole months the
floor comes from the earlier month and the ceiling from the later one. For 5+ the row is the completed year (or the adult
decade group). The guard runs after the normal lookup. Bad numbers and unknown medicines keep their old error.

| Age | Rule | Gate? | Confirmable? |
|---|---|---|---|
| any | weight >= 1000 x 2.0 kg (= 2000 kg; 2.0 = lowest sourced weight at any age, WHO girls -3 SD at birth). Inference: read as grams it's a possible human weight; read as kg it's over 14 x the highest 95th percentile held (139.9) | yes | **no** |
| 0-5.0 y | outside WHO -3 SD .. 3 SD for the age | yes | yes |
| >5 y | weight <= the age's 95th percentile / 10. Inference: a slipped decimal point (nobody that age weighs so little) | yes | **no** |
| >5 to <18 y | above the age's 95th percentile (NHANES) | yes | yes |
| 18+ | above the age group's 95th percentile | **warning only** (`weight_units_warning`, dose still given) | - |

- A gated reply has no dose. It's `{"error": "CHECK THE WEIGHT - NO DOSE GIVEN ...", "weight_check": {...}}`, with the rule,
  the sourced range, and hints: the weight converted from grams (/1000), from pounds (x 0.45359237) and, for low weights,
  from a slipped decimal (x 10). Each conversion is labelled as arithmetic and flagged as inside or outside the range.
  The reader is asked to re-weigh or re-enter in kg.
- To confirm a real but unusual weight, add `weight confirmed` to the indication (no server change needed). The clause
  carrying it is removed before indication matching, so it never confirms a medical condition. It doesn't count when the
  clause is negated or doubted (the same `_negated` guard as condition confirms: `? no`, `: no`, `(no)`, `unsure`,
  `unknown`, `maybe`, `?`) or comes right after a bare `no,`. "weight not confirmed" and "unconfirmed weight" don't contain
  the phrase. A confirmed reply carries `weight_confirmed_note`.
- 5-<18 has no lower gate except the decimal slip. That's deliberate: the only lower limit held is the 5th percentile,
  which about 5% of real children are under, and unit mistakes (g, lb) only make the number bigger.
- Adults: the task said not to gate without a sourced ceiling, and the 95th percentile isn't a plausibility ceiling
  (about 5% of US adults are above it). So adults get a warning only, except for gram-size and decimal-slip weights.

## Chosen numbers (flagged)
- **Age 18** switches from gate to warning above the 95th percentile. It's the module's existing `ADULT_YEARS`, not new.
  A design of experiment wouldn't help: it's a policy line.
- **Age 5.0** switches from WHO to NHANES. It's where the WHO table ends (source-given), and at exactly 5.0 the WHO band is used.
- **Factor 10** (decimal slip) and **factor 1000** (grams) are error models (one decimal place; g->kg), not tuned margins.
- **The 95th percentile as a gate for 5-<18** isn't a plausibility limit. It's the widest value held. That means about
  5% of real children of each age get a "check the weight" reply and need the confirm phrase. If the WHO 5-10 tables
  (+3 SD) or the CDC P97 tables can be opened, swap them in.
- No margin was added anywhere: a weight exactly at a sourced value passes.
- A design of experiment would be a sensible way to weigh false checks against missed mistakes for the 5-<18 ceiling,
  using a sample of real (age, weight) records plus the same records converted to lb. No such data is held offline.

## Results
- Tests: `python3 -m pytest -q` in `tools/`: 153 passed (99 existing + 54 new in `test_round18_guard.py`).
- Whole-table compare (`round18_calc_compare.txt`, live vs staging module, same data, 491 entries): 8198 calls,
  3316 changed, 28 classes. Every class is explained in the file:
  - Existing calls: every newly gated (age, weight) pair is outside the sourced range. They come from the round 17
    band grid (e.g. a 6-month-old at 12-120 kg) and the round 16 generator (6-11 y at 70 kg; age 30 with child
    weights 3.5-12 kg).
  - Unit-mistake grid (every medicine x 5 people x g/lb/decimal): every mistake is gated, except the adult in pounds
    (154.3 kg), which gets the dose plus a CHECK UNITS warning.
  - Plausible weights: replies are identical to the live module (tested).

## Weak spots / open items
- **Missed mistakes.** Pounds in an adult can't be caught (warning only). Pounds in a light teen can be missed, e.g.
  14 y, real 42 kg entered as 92.6 is under the 99.8 kg 95th percentile (tested as a known miss). Pounds in a small
  4-year-old can also be missed (11 kg -> 24.3 is under the 25.2 +3 SD).
- **Real weights now needing confirmation.** Real severely underweight infants under -3 SD, preterm newborns
  (e.g. 1.2 kg at 1 week), and obese toddlers over +3 SD.
- **Unit and transcription.** The WHO unit is an inference (see source 1). Every value was read via the summarising
  reader, so vetters should re-open the pages.
- **Merge steps.** Rename the JSON to `tools/data/growth_limits.json`. Drop the staging `_data_dir` fallback.
  Optionally add a `weight_confirmed` argument to `server.drug_dose`.

## New tests that may now be needed
- A server-level test (`server.drug_dose` passes the confirm phrase through and adds status to a gated reply).
- A lint/consistency test that `growth_limits.json` is monotonic for WHO months, and complete for 0-60 months and 5-19 years.
- A test for the CLI path with a gram weight.

## Possible inaccuracies relied on
- The NHANES percentiles are US 2015-2018 survey estimates (non-monotonic in places, e.g. males 16 y 95th 102.0 vs
  15 y 114.5), used as limits by proxy.
- WHO is a prescriptive standard (healthy breastfed children), so real sick or poor-growth children fall outside it more often.
- The "no real person" inferences rest on comparison with sourced values, not on a sourced maximum.
