# Medicine round 20a: vetter B (independent; MED_VET_20a_A.md not read), 2026-12-24

Target: commit c0d19d7 (`round20a_final_patch.json`, `MED_DRAFT_20a.md`). The patch was applied with `round20a_build.apply_draft` to a temp copy (`/tmp/vb20a/data/drug_doses.json`; growth_limits copied). The live calculator was called with `HOMESTEAD_TOOLDATA` set to that copy. The live table was never written (sha256 7b366b2f… unchanged).

**Overall: no blocking defect.** When a gate is answered correctly, no call gave a wrong mg or a wrong volume. Two Medium findings (M1, M2) should be fixed before merge. M1 is source fidelity: the sick-day dose fires for a cold, and UHS says not to raise the dose for a cold. Everything else is Low or usability.

## Tests
- `cd tools && python3 -m pytest -q`: 466 passed. With `HOMESTEAD_TOOLDATA` set to the patched copy: 466 passed.
- `test_round20a_build.py`: 10 passed. `round20a_build.py --validate-only`: no errors; 17 appended items; 0 live values changed. `round20a_merge.py` (validate-only default): no errors, live table not written.
- Regression sweep: every medicine name × 5 age/weight pairs × 13 indications, compared live vs patched. 80 results changed, all of them prednisolone, amoxicillin or levonorgestrel. Amoxicillin and levonorgestrel changed only in appended keys (sources, warnings, strengths, disagreements, other_doses). Prednisolone: 'emergency', 'sick' and 'steroid' now return the sick-day confirm question instead of an error. Every other prednisolone change is the Listed-uses text in the error.

## Sources re-opened (2 searches, 4 fetches; unhcr.org line 317, nhs.uk line 225 of approved_sites.txt)
- **CMR 2020 Annex 9.** Search result `cms.emergency.unhcr.org/...%28humanitarian%29.pdf` → 302 to `emergency.unhcr.org/...(humanitarian).pdf` (same approved domain, URL given by the tool) → fetched at offset 200000. Confirmed: "PEP for adults and adolescents over 10 years (over 30 kg)"; row "Lamivudine + tenofovir" "300 mg/300 mg 1 tablet once daily 28 days"; "Plus Dolutegravir 50 mg 1 tablet once daily 28 days"; "Dolutegravir 50 mg can be used once daily from 20 kg."; "Pregnancy is not a contraindication to PEP."; "Duration for PEP for children: 28 days". **The drug names in the row are now confirmed**, which resolves the drafter's caveat.
- **UHS leaflet 3997** (URL exactly as search returned; 2 fetches). Confirmed: "Take 5mg twice daily (morning and evening)."
  - The **row label is "Less than 10mg"**, not "under 10mg".
  - Other row: "10mg and above": "Split your usual daily dose into two equal doses" (the cell continues past the quote limit).
  - Mild illness without fever (e.g. a cold), regular oral steroids: "Continue taking your usual steroid dose."
  - Illness list: "A fever (a high temperature of 38°C or more)", "Mild vomiting or diarrhoea", "Physical injury or severe shock (for example, a bereavement or traffic accident)".
  - 30-minute rule: "If you vomit or have diarrhoea within 30 minutes of taking your steroid medication," … "it will be very unlikely that you have absorbed the steroids properly." "Another dose straight away" came back as paraphrase this time; the drafter's quote stands.
  - No age statement.
- Fetch-tool caveat applies to all quotes (model output, not raw text).

## Verdicts
| # | change | verdict | severity |
|---|---|---|---|
| 1 | `tenofovir_lamivudine_hiv_pep` | PASS with notes (L1–L4) | Low |
| 2 | `dolutegravir_hiv_pep` | PASS with note (L5) | Low |
| 3 | `hepatitis_b_vaccine_under20` / `_20plus` | PASS | – |
| 4 | `prednisolone_sick_day_under10mg` | FIX BEFORE MERGE (M1, M2, L6, L7) | Medium |
| 5 | `amoxicillin_severe` patch | PASS with fix (L8) | Low–Medium |
| 6 | `amoxicillin_severe_adult` patch | PASS | – |
| 7 | `levonorgestrel_emergency_contraception` patch | PASS (L9 usability) | Low |
| 8 | `tetanus_vaccine_wound_7plus` patch | PASS (append only; sweep unchanged) | – |

### Findings, each with the call that reproduces it (`drug_dose(med, age, kg, indication)`)
**M1 (Medium): the sick-day dose fires for a mild illness without fever, which UHS says needs the usual dose.**
- Call: `prednisolone, 40, 70, "sick, usual dose under 10 mg"` → dose "Take 5mg twice daily". `requires_any_word` accepts sick/unwell/ill/illness/infection.
- UHS: a cold or other mild illness without fever → "Continue taking your usual steroid dose." The 5 mg twice-daily row is only for fever ≥38 °C, mild vomiting or diarrhoea, or physical injury or severe shock.
- Fix:
  - Narrow `requires_any_word` to fever / temperature / vomiting / diarrhoea / diarrhea / injury / shock.
  - Put the three illness-list quotes and the "Continue taking your usual steroid dose." quote (mild illness without fever) into the confirm question and the warnings.

**M2 (Medium): the bare word "emergency" now goes to the sick-day entry.**
- Calls: `prednisolone, 3, 14, "emergency"` and `prednisolone, 40, 70, "steroid emergency card"` → confirm question for `prednisolone_sick_day_under10mg` (before: no match). Bare `prednisolone` → choose list with sick-day first, because `_is_emergency` sorts on "emergency".
- Cause: "e.g. steroid emergency card" sits before the first ':', so it is part of the base use.
- An asthma or allergy emergency is pointed first at a sick-day rule. The question text does say "regular daily prednisolone", so no wrong dose results.
- Fix: move "(e.g. steroid emergency card)" after the colon, or drop the word "emergency" from the base use.

**L6 (Low): the row label is "Less than 10mg", and the "less than" keyword never matches.**
- Call: `prednisolone, 40, 70, "unwell, usual dose less than 10 mg"` → "No vetted prednisolone entry". "less" and "than" are not in the base use, so `_match_indication` fails before the confirm step.
- Fix: use the verbatim label in the indication ("usual daily dose less than 10 mg") and keep both keywords.
- The ≥10 mg row is now readable in part ("Split your usual daily dose into two equal doses"). It may go in as a warning (no new number). Adding it would also stop a 20 mg user from assuming this row applies to them.

**L7 (Low): a hydrocortisone pointer in the sick-day warnings names an entry for a different use.**
- The warning points to `hydrocortisone_severe_allergic_adult` "only if a clinician directs". That is an entry for severe allergy, not adrenal crisis.
- Fix: remove the pointer, or label it "different use (severe allergy), not an adrenal-crisis dose; adrenal-crisis injection dose = GAP".

**L8 (Low–Medium): the MSF "under 5" text-only alternative shows for any age.**
- Calls: `amoxicillin, 10, 30, "amoxicillin_severe"` → other_doses "MSF 'Pneumonia in children under 5'… applies: true". The same happens at 0.5 y. The page lists "Infants 1 to < 6 months" separately, and its dose for that group was not read.
- Both MSF lines are visible together and both say applies: true: the live "30 mg/kg 3 times daily" and the new "40 to 45 mg/kg (max. 1 g) 2 times daily". They are in different keys, and the disagreement entry explains them.
- Fix: set `max_age_years` 4.99 on the alternative (from the page title "under 5 years"), or leave the text-only "when" warning as it is. Lead decides.

**L1 (Low): the exclusion word "positive" refuses a valid PEP case.**
- Call: `TDF/3TC, 30, 60, "needlestick exposure within 72 hours, source HIV positive"` → refused. This errs on the safe side.
- Fix (optional): explain in the question text that "positive" must not describe the source.

**L2 (Low): "(HIV+)" passes the exclusion.**
- Call: `TDF/3TC, 30, 60, "HIV PEP within 72 hours of exposure (HIV+)"` → dose. "hiv+" tokenises to "hiv". The input is ambiguous (it could describe the source).
- Fix (optional): add "+" handling or "hiv+" to the exclusions.

**L3 (Low): exactly 10 y and 30 kg gets the adult backbone although CMR says "over".**
- Call: `TDF/3TC, 10, 30, "HIV PEP within 72 hours"` → dose.
- This is not resolvable without a new number. Keep the field note; the lead decides.

**L4 (Low): the keyword "within 3 days" can never match** ("days" is not in the base use).
- Call: `TDF/3TC, 30, 60, "HIV PEP, exposure 3 days ago, within 3 days"` → "No vetted entry". The result is safe.

**Adversarial PEP grid: all safe.**
- These give the confirm question: "after 72 hours", "not within 72 hours", "HIV PEP 96 hours after rape".
- These are refused: "exposure 3 days ago?", "within 72 hours? no", "unclear whether…", PrEP, "pre-exposure prophylaxis", "HIV positive", "HIV-positive person", "already has HIV", "living with HIV", "HIV infection", "HIV therapy", "ART", "HIV treatment" (dolutegravir).
- Age and weight limits: 9.9 y and 29.9 kg refused; dolutegravir at 19.9 kg refused, at 20 kg given.
- Pregnancy: no avoid flag; the sourced "Pregnancy is not a contraindication" warning is shown.
- Weight guard: TDF/3TC at 30 y 6 kg and dolutegravir at 0.02 y 20 kg → CHECK THE WEIGHT. 132 kg adults → dose.
- "tenofovir" or "lamivudine" alone → "No vetted entry". This is safe, but adding those alternative names would help usability.

**L5 (Low): a dolutegravir dose is given for a 20–29.9 kg child although that child's backbone is a GAP.**
- Call: `dolutegravir, 8, 22, "HIV PEP within 72 hours"` → dose, with the warning "20 to 30 kg: … child backbone … not drafted - GAP, get help".
- This matches the source ("from 20 kg"). Dolutegravir alone is not PEP, but the dose plus the warning is acceptable.

**Hepatitis B: all correct.**
- 19.9 / 19.99 / 19.995 y → 0.5 mL; 20 y → 1 mL; under20 id at 30 y → use_instead 20plus.
- Newborns 0–0.0833 y refused; 0.09 y → 0.5 mL.
- Pregnancy shows the label line. The warning that other brands use other volumes is present.
- Newborn refusal is a drafter choice (the label covers birth). It errs on the safe side; GAP for a birth-dose plan.

**L9 (Low, usability): emergency contraception re-dose questions do not match.**
- Calls: `levonorgestrel, 25, 60, "emergency contraception, vomited within 2 hours"` and "after rape, on efavirenz" → "No vetted entry", because the words are not in the base use.
- A call with the base use returns the 2 h re-dose text in fixed_dose and the double-dose alternative (applies true). Nothing is wrong, just extra round trips.

**Weight units and the round-18 guard: no bad interaction.** The PEP and vaccine entries are weight-gated like all others (8 y 70 kg hep B → CHECK THE WEIGHT; needs "weight confirmed"). Low-percentile warnings appear beside refusals and doses as designed.

## Blocking
None that gives a wrong dose. Before merge, fix M1 (cold case and illness list) and M2 ("emergency" in the base use); L6–L8 are recommended.

## Possible inaccuracies in what this vet relied on
- The UHS quotes in this vet are fetch-tool output. "Continue taking your usual steroid dose." is attributed to the oral-steroid column by the tool's framing.
- The CMR footnote markers (24/25) were stripped by the tool.
- The regression sweep covers 5 age/weight pairs and 13 indication words; it is not exhaustive.
