# Medicine round 21: VETTER A (logic, sources, safety policy) (2026-12-24)

Independent vet. No web. Nothing live edited, nothing merged. Probe calls were run on a throwaway patched copy in /tmp: staged module plus the patch applied by hand.
Base checked: live table sha256 486ebb95…, live calc 88c3136f… (both match the draft). `round21_build.py --validate-only`: no errors. Live `pytest`: 529 passed.

## Quotes and dropped items
- All 19 justification quotes (sets a1–d1 and code e) occur **exactly once, word for word**, in the files named. Each one sits under the item it cites. "ruling 12" in MED_MERGE_20a.md is table row 12 of "Lead rulings as applied"; the quote is in that row.
- c1/c2: `keywords` and `requires_any_word` are identical to metronidazole's, and there are no extra keys. Only the question's last sentence differs. Its "child penicillin G treatment line … GAP" agrees with the child entry's seek_help and with MED_MERGE_20b line 49.
- d1: no new digit. "rape", "vomits", "vomited", "medication" and "enzyme-inducing" are already in the entry. The old full indication still matches by word match, and the old main use matches by substring (both tested).
- Nothing sourced is dropped. All changes are sets on a value, or appends. The old EC indication and the old oxytocin "Age:" note are both kept.

## 1. Oxytocin PPH min age 12: verdict (ii) as a non-blocking warning. Drop b1/b2 now.
Probe, patched (11 y, 40 kg, pregnant=True):
- `oxytocin … PPH treatment` → "Not covered under age 12 years … get help."
- `misoprostol … heavy bleeding after birth` → 800 micrograms.
- `carbetocin …` → 100 micrograms.

So b1/b2 refuse the **first-line** drug and leave the second-line ones open. No other PPH entry has a minimum age: misoprostol, carbetocin, methylergometrine, ergometrine and magnesium sulfate all have none. Misoprostol's vetter B note says on purpose that older children are "handled by the contraindication text instead of an invented age". The guard's aim is a wrong pregnant=True. That aim is already met twice over: the PPH indication itself names a birth, and newborns are refused. Inference: the min age adds little protection, and it costs a life-saving drug in a no-help scenario.
- **R1 (required):** do not merge b1/b2. Keep the entries at min age null (option i), and append a field note recording this ruling.
- **O1 (optional, code, later round):** a generic non-blocking age check for every `pregnancy_only` entry with no minimum age. When age < 12 (CHOSEN, copied from the convention), the reply gets a top-level "AGE CHECK: confirm she is pregnant or has just given birth" line and the dose is still given. This is option (ii) without an extra round trip. It applies to oxytocin, misoprostol, carbetocin and the other PPH entries alike. A design of experiment would not help: this is a source gap, not a tunable.

Round 20b entries with a chosen min age of 12:
| entry | refusing under 12 | keep? |
|---|---|---|
| oxytocin_labour_second_twin | Some risk: a time-critical labour step, the same drug and population as PPH, already confirm-gated. Very rare. | **O2:** move to the same treatment as PPH (null + O1 warning) for consistency. Low priority. |
| cefalexin_/nitrofurantoin_pyelonephritis_suppression_pregnancy | Harmless: weeks-long low-dose suppression, not urgent. Child cystitis entries exist for nitrofurantoin. | keep |
| varicella_zoster_immune_globulin_pregnancy | Harmless and useful. The window is days ("within 10 days"), not minutes. It is the only VZIG entry, so the refusal also blocks a wrong pregnant=True infant (20b B O1). The CDC prints a separate small-patient minimum. | keep |

Outside scope, for the sweep: the round 6a obstetric-infection antibiotics (gentamicin, ampicillin, amox-clav IV, metronidazole IV; min 12 "writer choice") refuse under 12 for pelvic sepsis after birth or abortion. That is the same life-threatening case as PPH, so the lead should look at it with O1.

## 2. Zinc 0.499: the gap is real and systemic. Verdict: fix it in code with an exclusive-bound flag; drop a1.
- How the calculator handles it today: `_over_max` is `age > mx`, so a max of 0.5 includes 0.5. A fractional part ≥ .98 means "under the next whole year". Nothing else is special. Min is inclusive (`age < mn - 1e-9`).
- Probe at 0.4995 y: zinc → refused ("Not covered under age 0.5 years (person is 0.5)"), and vitamin A → refused.
- The scan for small max→min gaps within one medicine found **about 100 pairs**:
  - 0.499→0.5 (about 9 h): zinc MSF, vitamin A ×2, levothyroxine 3–6 m.
  - 0.249/0.2499→0.25: levothyroxine, vitamin D rickets.
  - 0.49→0.5 (about **88 h**): levetiracetam 1–5 m, trimethoprim alt, co-trimoxazole alt.
  - 0.077→0.083 (about 53 h): azithromycin and ceftriaxone newborn eye.
  - 0.08→0.083 (about 26 h): cefalexin, iron, vitamin K.
  - 0.0218→0.0219 and 0.0829→0.083 (about 1 h): every newborn 0–7 d / 8–28 d antibiotic.
- **R2 (required):** do not merge a1. It widens the convention the lead wants to retire, and it removes a sourced dose for about 9 hours.
- **O3 (code, recommended next round):** add an optional boolean `max_age_exclusive` on entries and alternatives, meaning "printed as *under* X". It's a clean fix:
  - `_over_max(age, mx, exclusive)` returns `age >= mx - 1e-9` when the flag is set. That plus the inclusive min gives contiguous bands, with no gap and no overlap beyond the tolerance.
  - Pass the flag in `_refusal`, `_distance` and `_range_text` ("age under 0.5 years" / "age 0.25 to under 0.5 years").
  - Add the key to both whitelists in test_structure.py (lines 16, 26).
  - The .98 rule stays (keep-features rule).
  - The flag carries no number. The only value change is 0.499→0.5, and 0.5 already appears as the neighbouring band's min.
- Table follow-up with that code: zinc WHO alt0 stays 0.5 + flag. Zinc MSF alt3, vitamin_a_measles_under6m, vitamin_a_routine_under6m, vitamin_d_prevention_infant and levothyroxine_3to6m go 0.499→0.5 + flag. levothyroxine_0to3m and vitamin_d_rickets_under3m go to 0.25 + flag. The 0.49 ("1–5 months", "3–5 months", "6 weeks–5 months") and newborn bands each need their printed wording re-read first: whether "5 months" means "under 6 months" is a reading of the source, not arithmetic, so those can't be done blind.
- **R3 (required with O3, or on its own):** the refusal text is self-contradictory. `_fmt` rounds to 2 decimals, so 0.499 and 0.4995 both show as "0.5"; 0.0218 shows as "0.02" and 0.0829 as "0.08". Use an age formatter for ages under 1 y with 4 significant figures (`%.4g`); adding days or months in brackets is optional and would be labelled arithmetic. Also use "Only covers age under X" for exclusive bounds, which matches the weight wording.
- New tests: a sweep that every adjacent band pair within one medicine leaves no gap, and the refusal-text format under 1 y.

## 3. EC: yes, lead with 3 mg when an enzyme inducer is named
The quotes already in the entry:
- MSF: "Double the dose (3 mg single dose) in women taking enzyme-inducing drugs".
- WHO SmPC: "a double dose of levonorgestrel (i.e. 2 tablets taken together)", for inducers "during the last 4 weeks".
- Plan B: ask a doctor or pharmacist; "it prints no double dose".

For that situation, two Tier 1/2 sources give 3 mg and **no source gives 1.5 mg**: Plan B gives a referral, not a dose. Probe: `levonorgestrel 25 y 60 kg "…after rape, on efavirenz"` → fixed_dose leads with "One 1.5 mg tablet", and 3 mg is the first other dose. This is a different situation, not a stricter-versus-looser conflict, so leading by situation drops nothing. The risk is under-dosing, which means contraceptive failure. Vomiting calls should keep leading with the main dose, because the re-dose is the same tablet.
- **R4 (required, small):** pick one:
  - (a) Data, this round: append a warning, "Taking enzyme-inducing medicines (now or in the last 4 weeks, WHO SmPC; MSF list in other doses): the dose is the 3 mg double dose in other doses, not the 1.5 mg main dose (MSF, WHO SmPC); Plan B: ask a doctor or pharmacist." It uses only numbers already in the entry.
  - (b) Code, later: an alternative field `lead_if_any_word` (the MSF list words plus "enzyme"), which puts that alternative first as `lead_dose` when the indication names one of them.
  - Either way, note MSF's "etc.". Inference: an inducer that isn't on the list won't trigger the lead.
- O4: "threw up" and "sick" still miss the re-dose route. Adding synonyms is a mechanics choice and would be labelled a writer adaptation.

## 4. Benzylpenicillin gate: consistent with metronidazole
- Probes give the same results for both drugs:
  - "prophylaxis" → confirm.
  - "high risk wound" → dose.
  - The id → dose.
  - The bare main use → confirm.
  - "wound prophylaxis" and "prophylaxis, wound" → "No vetted entry". That's the word match on the base use before the comma, the same as metronidazole: safe, just an extra round trip.
- The confirm message says "If no, use the first-line medicine named in the entry's seek_help". Penicillin has seek_help; metronidazole's is empty. There's no inconsistency in the gate itself.
- "compound fracture" gets "No vetted entry" for **both** drugs. The wording **is** in an opened source: WHO Protocol 3 "…abdominal trauma, compound fractures, lacerations…", re-opened by vetter A in 20b (MED_VET_20b_A.md line 57). It's also already in all four prophylaxis entries' text.
- **O5 (optional, a later set round, all four prophylaxis entries together):** widen the main use *before the first comma*, keeping the old text as the prefix. For example, add "(contaminated or penetrating wound, abdominal trauma, compound fracture)". The gate keyword "fracture" then confirms. Cross-reference the cefazolin, ceftriaxone and clindamycin open-fracture entries in seek_help: those are other sources' regimens for the same injury. Keep both and label them as different sources, not ranked. Treating "open fracture" as the same thing as "compound fracture" would be an inference and should be labelled.
- c1/c2 can merge as drafted.

## Summary for the merger
| set | verdict |
|---|---|
| a1 zinc 0.499 | **Do not merge** (R2); code fix O3 + R3 |
| b1/b2 oxytocin min 12 | **Do not merge** (R1); O1 warning later |
| c1/c2 penicillin gate | merge |
| d1 EC main use | merge, plus R4 |
| e bool weight | merge (not in my focus; quotes check out) |

If a1/b1/b2 are dropped, the compare counts for zinc (24+24+72) and oxytocin (80+48+16) fall away. The build's set list and the 12 tests need trimming to match.

## New tests that may now be needed
- A gap sweep across adjacent age bands (all medicines).
- The age display under 1 year.
- An EC lead for an inducer word (if R4b).
- An age warning for pregnancy_only entries under 12 (if O1).

## Possible inaccuracies relied on
- The gap list is pairs within the same medicine name; same-use pairing wasn't checked one by one, so some pairs are different uses and not real gaps.
- The WHO and MSF quotes are vet-file copies of fetch-tool output, not raw page text.
- 12 (in O1) is still a chosen number.
