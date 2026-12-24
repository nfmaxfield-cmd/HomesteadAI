# Medicine round 21: independent post-merge check (2026-12-24)

Checked commit 45c1190 (live table 1c5669db…, calc_safety.py f53a5ce6…). No web. Probes and outputs: `tools/data/staging/postcheck21/` (copied from the cloud scratch).
**Verdict:** the merge is sound. No dose number changed. I found and fixed 2 clear bugs (P1, P2) as anchored edits on the round 21 build, so the staged module is still the build of the base and live still equals it. Backup: `calc_safety.before_postcheck21.py` (= f53a5ce6…). New live calc_safety.py: 30dd6eec…. Table not touched.
**After the fix:** `pytest`: **599 passed, 1 skipped** (555 + 44 new in `test_postcheck21.py`). Lint: **0 errors**.

## Fixes applied
| | bug | fix |
|---|---|---|
| P1 | "emergency contraception, **no rifampin**" / "**no enzyme inducers**" / "no inducers" gave **LEAD DOSE 3 mg**. `_negated()` only counts "no" as an answer. | A lead word right after no/without/non (`_negated_words`, the ruling-6 helper) now gives the CHECK warning. "on rifampin, no vomiting" still leads, because it's a different clause. |
| P2 | strength_mg/strength_per_ml: **-5 gave "-54 tablets"**; "250", "true", NaN and inf crashed the tool on all paths ("Tool failed: TypeError"); 0 was silently ignored. This was there before round 21 too. | A strength must be a finite number above 0. Numeric text is read as a number, the same as age and weight. Anything else gets "… IS NOT A USABLE NUMBER - NO DOSE GIVEN". |

Merged vs fixed module, 14,532 calls (all 7 EC names × the round's phrasings, a 1-in-25 sample of the other names, with and without strengths): 84 changed. All 84 are "no rifampin" / "no inducers" going from LEAD to CHECK. The main and 3 mg doses are still shown.

## 1. Paths
- **Vet B's 22 cases:** direct, call_tool, built-in stdio and SDK stdio all give the same reply, before and after the fix. The SDK advertises number/boolean types.
- **My own 89 cases** (`paths_own.py`, full-reply compare):
  - pregnant and weight_confirmed set to True/False/None/"true"/"yes"/1/"1"/0/"false"/"False"/1.0: only exactly `True` counts on all 4 paths. Oxytocin is refused, and the weight gate stays on, for everything else.
  - age and weight as bools: refused ("IS NOT A NUMBER").
  - age and weight as "true", "abc", "", "nan" or "inf" text, and as NaN/inf numbers: "must be numbers".
  - "5" as text: read as 5.
  - Bool strengths: refused.
  - 7 cases still differ, and all of them refuse:
    - NaN/inf weight or strength: the SDK *test client* serialises NaN as null, so the server sees "missing". JSON can't carry NaN, so a real client can't send it.
    - Missing age: the wording differs by path. That was already the case before round 21.

## 2. Age edges
These are the merged results.
- **zinc:**
  - 0.4995 and 0.49999: main withheld ("Not covered under age 0.5 years (person is 0.4995)" / "0.49999"); both 10 mg under-6-month lines apply.
  - 0.5 and 0.5001: 20 mg main plus the MSF 20 mg line; no under-6-month line.
- **vitamin A** (measles and routine):
  - 0.4995 and 0.49999: under6m.
  - 0.5 and 0.5001: 6to11m.
  - Called by the wrong id, you get "Only covers age under 0.5 years (person is 0.5)" / "Not covered under age 0.5 years (person is 0.4995)", plus use_instead naming the sibling.
- **vitamin_d_rickets_under3m:**
  - 0.2499: under3m.
  - 0.25 and 0.2501: 3to11m.
  - Range text reads "age 0 to under 0.25 years".
- **Fine sweep:** 8,022 ages, 1e-6 steps ±0.002 around 0.25 and 0.5, plus ±1e-9…1e-12. There were **0 gaps and 0 overlaps** across all three medicines.
- **Display, minor, not fixed:** within about 1e-8 of a limit, the 6-figure display still rounds onto it. Example: 0.49999999 shows as "Not covered under age 0.5 years (person is 0.5)". That age is a fraction of a second from the limit. Cosmetic.

## 3. Emergency contraception (EC)
- **Leads with 3 mg:**
  - "after rape, on efavirenz", "on rifampin", "on carbamazepine" and "taking enzyme inducers".
- **CHECK warning instead of a lead:**
  - "not on efavirenz" and "not taking rifampin". After P1, "no rifampin" and "no enzyme inducers" too.
- **"stopped rifampin":** gets a "No vetted entry" error, not CHECK and not LEAD. The word "stopped" isn't in the main use, so the call doesn't route. That's safe, but it costs a round trip. WHO SmPC counts inducers taken "during the last 4 weeks", so the lead should decide whether "stopped" should route to CHECK. That would be a data change for a set round.
- **Also don't route:** "takes rifampicin", "on an enzyme inducer", "without efavirenz", "no longer on", "never on", "not sure if on" and "was sick".
- **"threw up":** routes to the entry and carries the re-dose texts (MSF re-administer within 2 h; WHO SmPC another tablet within 3 h; Plan B call within 2 h; repeated vomiting: vaginal). There's no lead, which is correct.
- **The 441 "No vetted entry" → age refusal calls** are all correct refusals:
  - They're 7 names × 9 EC phrasings × 7 ages (0.02, 0.0219, 0.24995, 0.4995, 0.5, 1 and 5 y), all under the 16 limit and under the girl line's 10.
  - Before the merge these phrasings didn't route at all.
  - 0 refusals at age 10 and over. On a fine grid from 10 to 90 y with every phrasing, 0 age refusals. At 10 to <16, the girl line gives the dose.
  - One display oddity: 0.24995 shows as "(person is 0.25)" against the 16 limit. Not misleading.

## 4. "no wound" veto
- **Vetoed (CONFIRM) for both drugs:**
  - "wound at high risk of infection, no wound"
  - "high risk of infection, no wound": before the merge this gave a **dose**.
- **"prophylaxis, no wound", "without a wound" and "non-wound":** "No vetted entry", because they don't route. That's safe.
- **Real calls still dose:**
  - "high risk wound"
  - "high risk wound, no infection"
  - "wound with no infection, high risk"
  - "high risk of infection, wound"
  - "high risk wound at risk of infection"
- **"wound, not cleaned yet" and "no tetanus shot, dirty wound":** "No vetted entry" both before and after the merge. They don't route, so nothing is vetoed.
- **One wrong veto, minor:** "high risk wound, **no wound infection**" gave a dose before and now gets CONFIRM, because "no" is within 2 words of "wound". The confirm text asks the question and gives the id, so the dose is one call away. Not fixed: a "keep it if the word also appears un-negated" rule needs to work alongside the TB "use + keyword" pattern the merger hit.

## 5. No dose number changed
- **Table diff** (field by field, before_21merge → live): same 509 ids.
  - The only value changes are the 5 max_age_years/flag sets (0.499/0.2499 → 0.5/0.25 + max_age_exclusive), lead_if_any_word, 2 confirm_conditions and the EC indication text, which adds no new digit.
  - Every field_note and disagreement change is append-only. The only digits in the appended text are ages and round numbers, no doses.
  - No dose field changed.
- **My own reply grid** (`grid_run.py`: every entry × id / main use / full indication × 46 ages, including 0.0218/0.0219/0.0829/0.083/0.2499/0.24999/0.25/0.4999/0.49999/0.5/0.50001/11.9999/15.99/16; pregnant None/True for pregnancy-only entries; weight_confirmed): **65,228 calls, 0 exceptions, 0 dose-number changes** within any entry's main, lead or applying lines.
  - 56,727 unchanged.
  - 8,339 refusal text only (4-figure ages, "Only covers age under").
  - 80 dose → confirm and 58 error → confirm: penicillin gate.
  - 15 error → dose: vitamin A/D gap ages. The numbers equal the base reply at 0.49 / 0.12 y.
  - 9 zinc line changes at 0.4999/0.49999 (MSF 10 mg now applies) and 0.5 (WHO 10 mg no longer applies). The numbers equal the base reply at 0.49 / 0.50001.

## What's next (for the lead)
1. "stopped rifampin" and the other EC phrasings that don't route (§3). Data, set round.
2. "no wound infection" wrong veto (§4). Code, next round.
3. The levonorgestrel 3 mg line has no covers_outside_main, so a girl 10–<16 on an inducer gets the 1.5 mg girl line and no lead. This is item 6 in the merge file, and it's confirmed here.

## New tests that may now be needed
- A whole-table check that no dose path can give a negative or non-finite count (tablets, ml, mg) for any input.
- A test that every lead word in lead_if_any_word gives CHECK when negated with no/not/without, for every alternative that carries the key.

## Possible inaccuracies relied on
- The grid's weights are a rough median by age that I chose (mechanics only, to get past the growth guard, with weight_confirmed=True). So weight-band edges are less covered than age edges. A design of experiment wouldn't help.
- Refusing a strength of 0 (instead of ignoring it) is my choice. It's safe either way.
- The SDK NaN result depends on the test client (mcp 2.3.0 / pydantic 2.13.5), not on the server.
