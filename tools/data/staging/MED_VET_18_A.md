# MED_VET_18_A - vetter A, round 18 (weight-for-age guard draft, commit d31f674), 2026-12-24

Verdict: **APPROVE WITH FIXES**. Fixes F1-F3 must go in before merge; F4-F7 are recommended.
Reviewed: MED_DRAFT_18.md, round18_calc_safety.py (diffed against live tools/homestead_tools/calc_safety.py),
round18_growth_limits.json, test_round18_guard.py, round18_calc_compare.py/.txt. Live module untouched (confirmed by diff).

## 1. Sources (re-opened this round: 8 fetches, 5 searches, approved domains only, URLs as returned by search)
| Source | Re-opened? | Values checked vs JSON | Result |
|---|---|---|---|
| WHO sft-wfa-boys-z-0-5.pdf (who.int) | yes | -3 SD / 3 SD at months 0, 1, 2, 6, 11, 12, 23, 24, 36, 47, 59, 60 (24 values, both ends) | all 24 match |
| WHO sft-wfa-girls-z-0-5.pdf | **no** - none of my 3 WHO searches returned the query-free URL in the draft; the WHO index page links only `...girls-z-0-5.pdf?sfvrsn=...` (query string, forbidden); the two old who.int/childgrowth pages failed (client_error) | none | **girls values are drafter-read only - vetter B or the lead must re-open** (open item O1) |
| CDC/NCHS 2015-2018 (stacks.cdc.gov cdc_100478_DS1.pdf) | yes | Table 1 ages 5, 9, 14, 16, 17, 19 male+female 5th/95th (24 values incl. both ends); Table 3 and 5 rows "20 and over", 20-29, 30-39, "80 and over" (16 values) | all 40 match; row labels are "20-29" ... "70-79", "80 and over" (JSON keys "80+" etc. are fine) |
| NIST HB44 2023 App. B sec 3.2 (nist.gov) | yes | "1 avoirdupois pound = 0.453 592 37 kilogram." | matches pound_kg 0.45359237 |

Total spot-checked: 65 values, 0 mismatches.

**WHO unit (kg) - settled as inference, not by a unit statement.** No unit is printed on the boys z table, the girls
percentile table (sft-wfa-girls-p-0-5, header/footer quoted by the reader: "Simplified field tables", "Weight-for-age GIRLS",
"Birth to 5 years", "(percentiles)", "WHO Child Growth Standards"), or the WHO weight-for-age index page. Two companion pages
failed to load. Stronger inference than the draft's (label it this way on merge): CDC Table 1, titled "Weight in kilograms",
gives age 1 y 8.7-14.3 and age 2 y 10.5-17.6 (5th-95th, both sexes), inside the WHO 12-24 month band (6.3-17.1) and
24-36 month band (8.1-20.9). The WHO 60-month boys median is 18.3; read as pounds it would be about 8.3 kg (arithmetic,
x 0.45359237), under the CDC age-5 5th percentile (15.6 kg), which is impossible for a median. So kg. Change the JSON/draft
mark from [unverified] to "inference (drafter + vetter A)" with these facts.

## 2. Logic - findings
- Grams rule (>= 2000 kg, never confirmable), WHO band 0-5.0 y, decimal-slip floor > 5 y (p95/10, never confirmable), 95th
  gate 5-<18, sex-unknown widest: correct as coded. WHO -3 SD and 3 SD are monotonic over months 0-60 for both sexes
  (checked in the JSON), so floor-from-earlier-month / ceiling-from-later-month always widens. Age exactly 5.0 uses WHO.
- No plausible weight inside the sourced ranges is blocked (draft test plus my spot runs: 10 y 60 kg, 19.99 y 60 kg pass).
- Confirm clause: phrase, negation guard (? / : no / (no) / no, / unsure / maybe / unknown / not / unconfirmed) all work;
  "weight was confirmed", "weight-confirmed" do not count (fail-safe). It cannot confirm a condition directly. But see F2.
- Compare script: reran it, output identical to round18_calc_compare.txt apart from the header/explanation; every changed
  class (A-E) is an out-of-range pair or a unit-mistake grid call. All intended.
- Tests: `tools/` pytest 153 passed; staging test_round18_guard.py 54 passed.

## 3. Issues and exact fixes
**F1 - HIGH (blocking): adult decimal slips and pounds get a full dose with only a warning.** Repro:
`drug_dose("Gentamicin", 30, 700, indication="gentamicin_severe_adult")` -> 3500-4200 mg per dose + CHECK UNITS warning
(70 kg gives 350-420 mg). 8 adult entries are per-kg with no single/daily cap (gentamicin x4, ivermectin x2, levothyroxine,
prednisolone trichinellosis). Not a regression (live has no check), but it is the exact error class the guard exists for.
Fix in `weight_check`, the `elif weight > p95 + 1e-9:` adult branch: set `gate = True` (confirmable stays True), rule text
"above the 95th percentile for this age (%s kg); no sourced adult ceiling is held - confirm if real". Drop the warning-only
path (keep the `weight_units_warning` code behind a toggle `ADULT_HIGH_WARN_ONLY = False`, per the owner's keep-features rule).
Tests: 30 y 700 kg and 30 y 154.3 kg (lb) gated with confirm_phrase; same + ", weight confirmed" -> dose + weight_confirmed_note;
30 y 139.9 kg passes ungated. Update compare class E and draft text.

**F2 - MEDIUM (blocking): removing the whole clause can drop a doubt or an exclusion word about the condition.**
`_WCONF_SEG_RE` deletes everything between separators around the phrase. Repros:
(a) `drug_dose("HR fixed-dose combination", 10, 30, indication="TB prevention, active TB ruled out, weight confirmed (active TB not ruled out)")`
-> 3HR prevention DOSE (the "not ruled out" doubt was removed with the clause);
(b) `indication="TB prevention; treatment weight confirmed"` -> prevention confirm question, whereas "TB prevention, treatment"
-> "No vetted entry" (excluded_if_any_word "treatment" was removed).
Fix: keep segment-based negation detection, but remove only the phrase itself:
`rest = re.sub(r"\bweight\s+confirmed\b", " ", text, flags=re.I)` then the existing separator clean-up. Whatever doubt
words surround the phrase stay in the indication and can only make condition matching stricter (fail-safe: e.g.
"weight confirmed? no" leaves "? no", which turns a keyword match into the confirm question). Tests: (a) gives no dose,
(b) gives the same error as "TB prevention, treatment", and the existing confirm-path tests still pass.

**F3 - MEDIUM (blocking): NaN / infinity crash the staging module** (docstring: "never raises"). `drug_dose("paracetamol", float("nan"), 10)`
-> ValueError; `(3, inf)` and `(inf, 10)` -> OverflowError; `(3, nan)` passes the guard silently. (Live accepts them too and
would compute NaN doses - pre-existing.) Fix in `_drug_dose`, right after the two `float()` calls:
`if not (math.isfinite(age) and math.isfinite(weight)): return {"error": "age_years and weight_kg must be numbers."}`.
Test all four inputs return that error.

**F4 - LOW (recommended): year rows make an edge inside each year, and NHANES 95ths dip.** A 5.01-year-old uses the age-5 row
(95th 28.5) while 5.0 uses WHO 60 mo (3 SD 29.5); males 16 y 95th 102.0 sits between 15 y 114.5 and 17 y 124.6, so a 16-year-old
at 110 kg is checked but a 15- or 17-year-old is not. Fix (mechanics, same idea as the whole-month widening): ceiling for
5-<18 = max of the 95th for completed year k and k+1 (k+1 capped at 19); floor unchanged. Label "mechanics: widening to
the next year row". Fewer false checks; no lower limit is loosened.

**F5 - LOW: the confirm path accepts absurd kg values under 2000** (10 y 1500 kg + "weight confirmed" -> dose with note).
Optional: also make "high" not confirmable when weight >= 10 x the age's 95th (inference: the same one-decimal error model
as the existing low rule, factor 10 reused, no new number). Does not catch 70 -> 700 in adults (10 x 139.9 = 1399), which is
why F1 is needed separately.

**F6 - LOW: "no, weight confirmed" leaves "no" as the indication text.** Harmless (stricter), but say so in a test.

**F7 - LOW (note only): the non-confirmable decimal-slip floor (> 5 y) can't be overridden for a real person.** Inference:
extreme primordial dwarfism exists, but no approved page gives a weight, so leave the rule; add one line to the draft's
weak spots so the offline AI says "get help" rather than retrying.

## 4. Safety judgement (point 3) - recommendation
- **5-17 above the 95th: keep gate + confirm (not warning-only).** Reasons: (1) the common errors at these ages (pounds = x2.2,
  decimal slip x10) all land above the 95th, and child entries are per-kg, often reaching uncapped or top-band doses; (2) the cost of a
  false check is one extra question and one phrase, not a missed dose; (3) a warning inside an otherwise normal dose reply is easy
  for an offline LLM to pass over, while a no-dose reply forces the check. The ~5% false-check rate (5th/95th are what is held)
  should shrink if the WHO 2007 or CDC P97 tables become readable (open item O2).
- **Adults: change to the same gate + confirm** (F1). Same reasons; the "no sourced ceiling" argument is about refusing outright,
  and a confirmable gate doesn't refuse anyone who's really that heavy.
- **Preterm newborns and infants under -3 SD: keep gate + confirm. Don't make it warning-only, and don't make it non-confirmable.**
  Small babies are where a gram/kg or decimal slip does the most harm, so the no-dose stop is worth it. But real preterm and
  severely malnourished infants exist and may be the actual patient, so a hard block would deny them. The entries' own
  min_weight_kg / newborn_ok limits still apply after the confirm (e.g. paracetamol child entry: min 4 kg, not newborns), so
  confirming the weight doesn't unlock doses the sources don't give. Suggest (wording only, no number) the confirmed note for
  age < 1 y below -3 SD adds: "Premature or very small babies: check the entry's own weight and newborn limits; get help if you can."
- DOE: agree with the drafter - weighing false checks against missed mistakes needs real (age, weight) records; none are held offline.

## Open items
- O1: WHO girls z-score table not re-opened by vetter A (rules block the only URL found). Vetter B / lead must check girls values.
- O2: WHO 2007 5-10 y tables and CDC 2000 P97 tables still unreadable within the rules.
- Merge steps in the draft (rename JSON, drop staging `_data_dir` fallback, server-level test) agreed.
