# Medicine round 21: MERGE (2026-12-24)

Merged after both vets (MED_VET_21_A.md, MED_VET_21_B.md) with the lead's rulings. No web was used. No new number: every value set is already in the table (a neighbouring band's min age) and every note number is on its entry.

**Base:** table sha256 486ebb95… (backup `tools/data/drug_doses.before_21merge.json`), calc_safety.py 88c3136f… (backup `calc_safety.before_21merge.py`), server.py 439dd9eb… (backup `server.before_21merge.py`).
**Result:** table 1c5669db…, calc_safety.py f53a5ce6…, server.py a621d1d1…. 509 entries (unchanged), no status changed, nothing removed.
**Checks:** `round21_build.py --validate-only` and `round21_merge.py` validate: no errors. `cd tools && python3 -m pytest -q`: **555 passed, 1 skipped** (the skip is round 21's "validate-only writes nothing" test, which only runs before the merge). Lint: 0 errors.

## Rulings applied
| ruling | what was done |
|---|---|
| 1 | **c1/c2** merged as drafted (benzylpenicillin prophylaxis gated like metronidazole). **d1** merged, plus "or threw up" (merger adaptation, ruling 5), "or enzyme inducers" (vetter B O4) and "or rifampin" (the US name from the entry's Plan B line, so every lead word also routes to the entry). |
| 2 | **a1, b1, b2 dropped**. They're kept in `round21_patch.json` under `dropped` and are never applied. Both oxytocin PPH entries keep min age null and get a field note recording the ruling. |
| 3 | New optional key **`max_age_exclusive`** (code plus the table's field_notes). Applied to the zinc WHO line (0.5 kept), the zinc MSF line, `vitamin_a_measles_under6m` and `vitamin_a_routine_under6m` (0.499 → 0.5 + flag). Also applied to **`vitamin_d_rickets_under3m`** (0.2499 → 0.25 + flag). That entry isn't named in the ruling, but it meets the ruling's test: MSF prints "<3 months" and the next band is "3 to <12 months" (vet A O3 lists it). **The lead may want to confirm this one.** Not applied, and listed below: `vitamin_d_prevention_infant` (MSF prints "until 6 months", not "under") and `levothyroxine_0to3m` / `_3to6m` (DailyMed prints "0-3 months; 3-6 months"). For those, deciding where the edge sits is a reading of the source, not arithmetic. Ages under 1 y now show to 4 significant figures in refusals and limit texts. An age that would still round onto its limit shows up to 6 figures (11.999, vet B O2). Exclusive limits read "Only covers age under X" / "age A to under X". Both test_structure whitelists added: an optional-key check, plus a check that the key is documented in field_notes. |
| 4 | Bool guard: weight, weight_kg, age_years, strength_mg and strength_per_ml given as True/False are refused ("… IS NOT A NUMBER - NO DOSE GIVEN"). SDK path: raw `Any` arguments, and the built-in schema is copied whole (vet B diff B). JSON `true`/"yes"/1 for pregnant or weight_confirmed is no longer turned into True. **All 22 cases give the same reply on call_tool, built-in stdio and the SDK.** Direct calc_safety gives the same keys; the server only adds its own dose_rule/status keys. This is tested in `test_round21_live.py`. |
| 5 | New optional alternative key **`lead_if_any_word`** on the levonorgestrel double-dose line. Words: the MSF list in the line's own `when`, "rifampin", "inducer", "inducers", "inducing". The entry's own use text is removed first, so a copied use never triggers it. If the call names one of these words, the reply starts with `lead_dose` (the 3 mg line), `lead_reason`, and a first warning "LEAD DOSE: …". If the call also has a negation or doubt word, only a first "CHECK: …" warning points to the line. The main dose is still shown and nothing is removed. "threw up" was added because the entry holds the MSF/WHO vomiting re-dose. |
| 6 | "no wound" is covered for both drugs. A requires_any_word with "no", "without" or "non" among the two words before it, in the same clause, now vetoes the confirm. A first version also required the word outside the entry's own use text. It broke the TB-prevention "use + keyword" pattern (`test_use_text_plus_genuine_confirm_doses`), so it was replaced by the veto before merging. |
| 7 | Vetter B's chain check is in `test_round19_unit.py` (passes). round21_build.py now builds both modules from anchored edits (each anchor must match once). round21_merge.py backs up and copies server.py too. test_round21_build.py is rewritten (15 tests); vetter B's tests are adopted in `test_round21_live.py` (12 tests, skipped before the merge). |

## Whole-table compare (`round21_compare.py` → `round21_compare.txt`)
The grid covers every name and alternative name × 12 age/weight pairs (with the edge ages 0.0219, 0.24995, 0.4995, 0.5 and 11.999) × general uses, plus each name's ids and main uses. pregnant=True was added for pregnancy-only names, and the round's own phrasings were run for touched and gated names. That's **172,860 calls**, comparing the base table + base module against the merged table + new module.
- **0 exceptions. 0 dose-number changes. 0 unexplained changes.** 162,708 replies are unchanged and 10,152 changed.
- Text only (same kind, same dose signature), 9,108:
  - age display: 6,386
  - levonorgestrel use text in "Listed uses": 2,394
  - exclusive wording: 152
  - appended notes, alone or with display/wording changes: 120
  - refusal now points to the covering sibling (gap closed): 44
  - age display and exclusive wording together: 12
- Kind or dose-line changes:
  - penicillin prophylaxis dose/error → confirm: 144
  - metronidazole "…, no wound" dose/error → confirm: 48
  - levonorgestrel "No vetted entry" → dose: 315 (all 120 checked had the same numbers as the base reply for the entry id)
  - levonorgestrel "No vetted entry" → age refusal: 441
  - vitamin A gap ages → dose: 12; vitamin D gap ages → dose: 36 (same numbers as the base reply at 0.49 / 0.24 y)
  - zinc at 0.4995 y, MSF 10 mg line now applies: 24
  - zinc at exactly 0.5 y, WHO 10 mg line no longer applies: 24
- No TB, PEP, prednisolone or oxytocin-twin reply changed.

## Open for next set round
1. **Pelvic-infection antibiotics under 12:** the round 6a obstetric-infection entries (gentamicin, ampicillin, amox-clav IV, metronidazole IV; min 12 "writer choice") refuse under 12 for sepsis after birth or abortion. That's the same life-threatening case as PPH (vet A §1).
2. **oxytocin_labour_second_twin under 12** (vet A O2): it still refuses under 12. Move it to null plus the age check below, for consistency with PPH.
3. **Code AGE CHECK line for pregnancy-only entries** (vet A O1): a non-blocking "AGE CHECK: confirm she is pregnant or has just given birth" line under 12. Dose still given; the 12 is chosen.
4. **Remaining encoded bands:**
   - 0.499: `vitamin_d_prevention_infant` ("until 6 months") and `levothyroxine_3to6m` ("3-6 months").
   - 0.249: `levothyroxine_0to3m` ("0-3 months").
   - 0.49: levetiracetam 1–5 m, trimethoprim alt, co-trimoxazole alt.
   - Newborn bands (0.077/0.08/0.0218/0.0829 → 0.083).

   Each needs its printed wording re-read before any flag.
5. **Prophylaxis main-use widening** (vet A O5): put "contaminated or penetrating wound, abdominal trauma, compound fracture" before the first comma on all four prophylaxis entries. The confirm keyword "fracture" then fires. Cross-reference the open-fracture entries. Treating "open fracture" as the same as "compound fracture" would be an inference and needs that label.
6. Smaller items:
   - The levonorgestrel 3 mg line has no `covers_outside_main`, so a girl 10–<16 on an inducer gets only the 1.5 mg girl line and no lead.
   - "without a wound" / "no open wound" fall through to "No vetted entry", because the word match needs every word in the main use. Safe, but an extra round trip.
   - "sick" still misses the EC re-dose route.

## New tests that may now be needed
- A whole-table sweep for adjacent age bands (gaps and overlaps) across all medicines, not only the exclusive ones.
- A test that the server-only keys (dose_rule, table_status_meanings) are the only difference between direct calls and call_tool.

## Possible inaccuracies relied on
- 0.5 = "6 months" and 0.25 = "3 months" are unit readings of the printed limits.
- The 1e-9 tolerance, 4/6 significant figures and the two-word negation window are mechanics choices; a design of experiment wouldn't help (they're boundary conventions).
- The lead words and "threw up" were chosen by the merger from the entry's text. MSF's list ends "etc.", so an inducer not on it won't trigger the lead.
- SDK parity was tested with mcp 2.3.0 and pydantic 2.13.5 as installed here.
- The quotes the sets rely on are vet-file copies of fetch-tool output.
