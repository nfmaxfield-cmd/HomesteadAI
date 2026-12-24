# MED_VET_19_A - round 19 weight unit, vetter A (safety logic), 2026-12-24

Scope: `round19_calc_safety.py`, `round19_server.py` (staging, commit f3562c1). I worked in a temp copy
(/home/claude/scratch/vet19A/). No live file edited. No web used. The 138 round-19 tests pass in the copy, also with
both of my under-5 floor patches below.

## Verdict
The unit design is sound and fails closed: no unit, a bad unit or an unknown unit means no dose, and kg is never
assumed while the toggle is off. Before merge it needs 2 required fixes (R1, R2) and the round-18 hole fix (R3).
R4 is a recommended fix for a new error class that round 19 itself creates.

## Checks
| Question | Finding |
|---|---|
| lb factor sourced? | Yes. `to_kg`, `weight_check` and `_unit_hints` all read `growth_limits.json` `units.pound_kg` = 0.45359237. That value cites NIST HB44 2023 App B 3.2, which an earlier vetter re-opened. No hard-coded factor. (The help text repeats 0.45359237 as a string; that is wording only.) |
| kg never assumed? | Yes, with `ASSUME_KG_WHEN_UNIT_MISSING = False` (the default, which is the safe one). `None`, `""` and `"  "` count as missing, so they are refused. |
| Conversion before every check? | Yes, structurally. `drug_dose` converts once, then calls `_drug_dose_kg(kg)`, so the grams rule, the 10x rules, the WHO bands, the confirm and negation guard, the condition confirms and the entry weight bands only ever see kg. Probes: 12000 lb at 2 y hits the grams rule (non-confirmable); 3.5 "g" at 0.5 y becomes 0.0035 kg in the guard; lb entries go through `max_weight_kg` in kg. |
| `weight` vs `weight_kg` | Different values are refused ("Give the weight once"). `30` and `"30"` count as equal; NaN on either side is refused. **Hole: see R1.** |
| Unit text | Accepted: "Kg." "LBS" "pound" "kilo" "kilos" "KG " "Lb" "pounds." "kgs.". Refused with their own message: "st", "oz", "7 lb 8 oz", "lb oz", "lb-oz", "lbs/oz". Not recognised (so no dose): None (counts as missing), 5, "" (counts as missing), fullwidth "ｋｇ", "㎏", "kg"+zero-width space, "k g", "kg..", "gr", "grm". All of these fail closed. "gr" is rightly not taken as grams: it is also the apothecary grain. |
| Toggle | The default is OFF, which is safe. When it is ON, `""` is read as kg too (consistent: it counts as missing). |
| Server unit required? | Built-in path: yes. `required` lists weight and weight_unit with an enum. `checked_by_fn` hands a missing unit to calc_safety, so the reply is the full refusal; non-enum text such as "LBS" is still parsed by calc_safety. SDK path: **no** (R2). |

## Required fixes
**R1 - `weight_kg` with weight_unit "lb" or "g" must be refused.** Today the legacy name is read in the given unit,
so `drug_dose(x, 10, 13.6, weight_unit="lb")` (the model converted 30 lb itself, then also passed "lb") is read
as 13.6 lb = 6.17 kg. That is a second conversion and a 2.2x underdose (gated here, because 6.17 kg is low at
10 y; at other ages it may only warn). The argument's name says kg, so pairing it with another unit
contradicts it. Fix: if `weight_kg` is given (positionally or by name) with a unit other than kg, give no dose
and ask for `weight` plus `weight_unit`. Update the server's weight_kg description to match. One catch: the 3rd
positional argument is `weight_kg`, so callers using the new positional form `drug_dose(med, age, 24.3,
weight_unit="lb")` would be refused too. That form is the H240 EXAMPLE in merge step 6 and the TOOL-line edit in
step 7. Either make the 3rd positional argument `weight` (keep `weight_kg` as keyword-only) or change those
examples to `weight=`. I recommend the first.

**R2 - SDK path: advertise the unit as required.** The SDK schema shows `required: [medicine, age_years]` and
`weight_unit` as a plain string or null with no enum (`list_tools` output). This is not a dose hole: a missing unit
still gets the refusal. But the draft's own reason for choosing (d) is "the schema enforces it", and that is false
on the path that only runs after the built-in server has broken. Tested fix (it works on mcp 2.x): after
registering, set `app._tool_manager.get_tool("drug_dose").parameters["required"]` to the built-in list, and add
`"enum": ["kg","lb","g"]` to `weight_unit`. Argument checking still follows the Python signature, so a missing
unit still reaches calc_safety's refusal text. It touches a private attribute, so wrap it in try/except and add a
test that compares the SDK `list_tools` schema with the built-in schema.

**R3 - round-18 hole (live today), with my judgement of the drafter's fix.**
- Reproduced in the temp copy: HR at 0.5 y, 0.0035 kg, "weight confirmed" gives a dose. So do 3.5 "g", 0 y at
  0.3 kg, 2 y at 1.2 kg and 4.9 y at 1.3 kg. At 5.1 y, 1.3 kg is refused.
- The drafter's fix (under 5, weight at or under WHO -3 SD / 10 cannot be confirmed) is an inference with no new
  number (10 is the existing slip factor; -3 SD is already in the json). It is safe: it only takes away
  confirmability. It closes the 0.0035 kg / "3.5 g" case. Patched, all 138 tests pass.
- **It is not the same rule as the over-5 one, and it is incomplete.** Over 5, the rule uses the **top** of the band
  (95th / 10): "a one-decimal slip of any real weight". The drafter uses the **bottom** (-3 SD / 10). That still lets
  a typical slip be confirmed: a 6-month-old of 7.9 kg typed as 0.79 kg, or 0.6 kg, still gets a dose with
  "weight confirmed". It also leaves a step at 5 y (1.21 kg under 5, 2.85 kg over 5).
- Recommended version (inference, no new number, tested): **under 1 y, -3 SD / 10; from 1 y to 5 y, 3 SD / 10.**
  The 1 y boundary already exists (the `age < 1.0` baby caution). The split keeps room for premature babies, whom
  that caution names; I hold no sourced preterm weight, so I do not move the under-1 floor higher. With it, 2 y at
  1.2 kg and 4.9 y at 1.3 kg cannot be confirmed. The floor at 4.9 y is 2.92 kg against 2.85 kg at 5.1 y, so the
  5 y step is almost gone. A scan of 0-60 months found no weight at or above 0.3 x (-3 SD) made non-confirmable,
  because 3 SD / 10 is only about 0.21-0.24 x (-3 SD). Patch: /home/claude/scratch/vet19A/under5_floor.diff (the
  toggle `UNDER5_FLOOR` is mine, for the test). The rule text should follow `_ten_x_rule`'s "inference -" wording.
- Over-5 low weights: there is no need for the same check, because 95th / 10 is already stricter than any
  "5th / 10" floor. The live gap over 5 is different: below the 5th percentile the reply is warning-only (ruling 5),
  and round 19 creates a new route into that gap (R4).

## Recommended fix
**R4 - a kg number sent as "lb" (the reverse error, new in round 19).** Over 5 y, this lands in warning-only, so
the dose is given at 2.2x too little. Probes: 10 y, real 30 kg, sent as "30 lb", gets paracetamol 204.1 mg for
13.61 kg. The warning even says "if the number was really kg it is 30 kg", which is inside the sourced range.
Adults and 8 y fall in the same gap. Under 5 y the reply is gated anyway. "g" is caught, because /1000 falls under
the 95th / 10 floor. Fix (logic only, no new number): when the unit is lb and the low warning fires, gate the dose
(confirmable) if `if_unit_was_kg_kg` lies inside the sourced range. This is an exception to ruling 5, so it is the
lead's call. The cost: real light people weighed in lb need one extra "weight confirmed".

## Optional
- O1: `_fmt` rounds to 2 decimals, so small weights show as "0 kg" ("3.5 g / 1000 = 0 kg"; the CHECK text says
  "0 kg is ..."). Show kg under 0.01 with 3 significant figures in the unit text and the guard text.
- O2: `weight=True` is read as 1 kg. Refuse bool weights (this was already so in round 18).
- O3: the server's `weight_confirmed` description says "really is that many kg". For lb or g entries, say "the
  number as entered, in its unit".
- O4: NFKC-normalise the unit text, so fullwidth "ｋｇ" or "㎏" become kg. This is safe either way, because today
  they are refused.
- O5: replies with errors such as "Not covered above age" and choose replies still carry `weight_units_warning`
  with "so the dose is given" (round 18 wording). Drop that clause when no dose is in the reply.

## New tests that may now be needed
R1 (weight_kg plus lb or g refused, and the positional form); R2 (SDK schema matches built-in); R3 grid over
0-60 months at the floor ± 1e-6, with and without the confirm; R4 (a kg number sent as lb, over 5 y, gated);
O1 text for 0.0035 kg.

## Possible inaccuracies relied on
- The claim that 3 SD / 10 from 1 y up blocks no real child is an inference. I read no sourced minimum survivable
  weight by age. The under-1 floor stays at -3 SD / 10 for that reason.
- The SDK checks used mcp 2.x as installed here. `_tool_manager` may change in later versions.
- I took the NIST factor as recorded in growth_limits.json and did not re-open it.
