# Medicine round 20a: vetter A (independent; MED_VET_20a_B.md not read). 2026-12-24

Reviewed commit c0d19d7 (MED_DRAFT_20a.md, round20a_draft.json = round20a_final_patch.json (cmp identical), round20a_build.py, round20a_merge.py, round20a_calc_run.txt, test_round20a_build.py) against calc_safety.py and the round 17/18 patterns.

**Web:** 4 searches, 6 fetches (budget 4/6). Domains grepped first: unhcr.org (317), nhs.uk (225), msf.org (640), nih.gov (558). URLs fetched exactly as search returned. The CMR search returned cms.emergency.unhcr.org, which gave a 302 redirect to emergency.unhcr.org (same domain, server-supplied). That redirect was followed, as the drafter did. No query-string PDF and no curl. All quotes below are fetch-tool output, not raw page text.

**Runs:** `cd tools && python3 -m pytest -q` gave 466 passed. Staging `test_round20a_build.py` gave 10 passed. `round20a_merge.py` (validate only): 4 patches, 5 new entries, no errors, live table not written. `round20a_build.py --validate-only`: no errors, 17 appended items, 0 live values changed, live sha256 unchanged. I also made 23 spot calculator calls on a temp copy built with `test_round20a_build._tmp()`; the live table was not touched.

## (1) Sources re-opened
| item | vetter A read | agrees? |
|---|---|---|
| CMR Annex 9 adult heading | "PEP for adults and adolescents over 10 years (over 30 kg)" | yes |
| CMR adult row | "Lamivudine[24] + tenofovir" \| "300 mg/300 mg" \| "1 tablet once daily" \| "28 days"; footnote 24 "Or emtricitabine." | yes. The drug names ARE printed, so the drafter's "name from tool summary" caveat can be cleared. The footnote is new. |
| CMR DTG | "Dolutegravir 50 mg can be used once daily from 20 kg." (footnote 27, children's section) | yes |
| CMR pregnancy / child duration | "Pregnancy is not a contraindication to PEP."; "Duration for PEP for children: 28 days" | yes |
| CMR EC | "If she vomits within 2 hours after taking EC pills, she should return for another dose as soon as possible."; "If the patient had been taking one of these medications before the rape, she will need to take a double dose of EC pills." (the sentence before it names rifampicin, efavirenz) | yes |
| CMR hep B Table 3.3 | "at first visit"; "2nd dose: 1–2 months after the first dose (or at the 3-month follow-up visit* if not done earlier)"; "3rd dose: 4–6 months after the first dose" | yes |
| CMR PEP 72 h | My chunk (characters 100k–200k) gave "Start the regimen as soon as possible and no later than 72 hours after the incident." The drafter's wording, "should be started as soon as possible and up to 72 hours after possible exposure", was not seen by me. | Same number. The drafter's wording may come from another part of the document; I did not confirm it. |
| CMR tetanus schedule | The tool said "second dose at 4 weeks, third dose at 6 months to 1 year" is **not present** in the tetanus section or Table 3.2 within characters 100k–200k. "vaccinate immediately, no matter how long…" was confirmed. | **NOT confirmed** (see F4) |
| Engerix-B (Revised 5/2026) | "Persons from Birth through 19 Years … 3 doses (0.5 mL each)", 0, 1, 6 months; "persons aged 20 years and older … 3 doses (1 mL each)", 0, 1, 6 months. Table 2 alternates: HBsAg+ mother infants 0.5 mL 0-1-2-12; birth–10 y 0.5 mL 0-1-2-12; 5–10 y 0.5 mL 0-12-24; 11–16 y 0.5 mL 0-12-24; 11–19 y 1 mL 0-1-6 and 0-1-2-12; 20+ 1 mL 0-1-2-12; hemodialysis 2 mL ×4 | yes. The drafter's "age groups not quoted" can now be filled (F7). |
| UHS sick-day row | Prednisolone "Less than 10mg": "Take 5mg twice daily (morning and evening)." Also read: "10mg and above": "Split your usual daily dose into two equal doses"; hydrocortisone "Variable": "Take 20mg in the morning, 10mg at lunchtime and 10mg in the evening or your usual dose if it is higher than this."; dexamethasone "Less than 1.5mg": "Take 2mg once a day in the morning."; "1.5mg and above": "Continue taking your usual daily dose." Table applies to: "A fever (a high temperature of 38°C or more)", "Mild vomiting or diarrhoea", "Physical injury or severe shock (for example, a bereavement or traffic accident)". "Mild illness (for example, a cold) without a fever": "Continue taking your usual steroid dose." | Row confirmed (the page says "Less than 10mg"). **The applies-when list changes the gate (F2).** |
| UHS 30 min | "If you vomit or have diarrhoea within 30 minutes of taking your steroid medication" … "it will be very unlikely that you have absorbed the steroids properly." The "take another dose straight away" sentence was not in my answer. | Partly: the 30-minute trigger is confirmed; the re-dose sentence rests on the drafter's read only. |
| UHS age | Sick-day guidance names no age; the only age line is "The condition can occur at any age" (primary adrenal insufficiency). | Confirms min_age 18 is unsourced. |
| MSF under-5 pneumonia ("Content updated: April 2026") | Under "Children 6 months to 15 years" (outpatient): "amoxicillin PO: 40 to 45 mg/kg (max. 1 g) 2 times daily for 5 days". Under "Infants 1 to < 6 months" (admit block): "amoxicillin PO: 40 to 45 mg/kg (max. 1g) 2 times daily" with "discharge home to complete 5 days of treatment". "30 mg/kg 3 times daily": **not present on the page**. Severe, after switch to oral: "complete a total of 5 to 7 days of treatment (dosage expressed in amoxicillin)". | yes. The age group is now known (F5). |

## (2)/(3) Verdicts per change
| # | change | verdict | severity |
|---|---|---|---|
| P1 | levonorgestrel_emergency_contraception append | **approve** | — |
| P2 | tetanus_vaccine_wound_7plus append | **approve with fix F4** | low |
| P3 | amoxicillin_severe append | **approve with fix F5** | medium |
| P4 | amoxicillin_severe_adult append | **approve** | — |
| N1 | tenofovir_lamivudine_hiv_pep | **approve with fix F1 (blocking) + F6** | medium |
| N2 | dolutegravir_hiv_pep | **approve with fix F1 (blocking) + F3** | medium |
| N3 | hepatitis_b_vaccine_under20 | **approve with fix F7** (optional) | low |
| N4 | hepatitis_b_vaccine_20plus | **approve** | — |
| N5 | prednisolone_sick_day_under10mg | **approve with fix F2 (blocking) + F8 + F9** | medium |

All appends are append-only (only `id`/`append`; 0 live values changed). No mg/kg is computed on any new entry. Every conflict is shown with its use and a note, and none is ranked. Apart from F4, no number appears that was not read on a page (tetanus CMR intervals and EC 0.75 mg × 2 were not re-seen by me; EC was not in my chunk).

## Fixes
**F1 (blocking, medium): PEP `excluded_if_any_word` "positive" refuses real PEP.** A spot call on N1, `'HIV PEP, within 72 hours, source partner HIV positive'`, gave an error "No vetted … entry". A known-positive source is the strongest PEP indication. Fix: remove `"positive"` from `excluded_if_any_word` on both PEP entries (keep treatment/treat/treating/prep). Add this to the confirm question: "If the EXPOSED person already tested HIV positive, this is not PEP: get help." Add a test that a 'source … positive' call reaches the dose.
- Also checked and acceptable: `'start PEP treatment within 72 hours'` is refused by "treatment". The error names the use, so the caller can retry, and it fails safe. `'possible exposure … within 72 hours'` and `'needlestick exposure within 3 days'` give a no-match error, not a dose, because of the general matcher. Low; noted only.

**F2 (blocking, medium): the sick-day gate gives a dose increase when UHS says do not increase.** UHS: "Mild illness (for example, a cold) without a fever: Continue taking your usual steroid dose." The table applies only to fever 38 °C or more, mild vomiting/diarrhoea, or physical injury/severe shock. The gate's `requires_any_word` includes "sick", "unwell", "ill", "illness" and "infection", so `'steroid sick day, usual dose under 10 mg'` gives 5 mg twice daily for a cold. Fixes:
- (a) Add the three applies-when cases and the "mild illness without fever: usual dose" line, verbatim with the source, to the confirm question and to the warnings.
- (b) Narrow `requires_any_word` to fever / vomiting / diarrhoea / diarrhea / injury / shock (drop sick, unwell, ill, illness, infection).
- (c) Update the confirm question's "call again with" phrase to match, e.g. 'steroid sick day, fever, usual dose under 10 mg'.
- (d) Fix the tests and the calc run.

**F3 (low–medium): DTG alone for 20–<30 kg children.** N2 returns 50 mg for 22 kg / 8 y, while its backbone is a GAP. Fix: start N2's fixed_dose with "Never alone: only with a two-drug backbone; no backbone dose is held for under 30 kg or under 10 y (GAP, get help)". This is text only and adds no number.

**F4 (low): CMR tetanus "second dose at 4 weeks, third dose at 6 months to 1 year".** Vetter A could not find it (CMR characters 100k–200k, tetanus section and Table 3.2). Fix: tag that phrase in the P2 warning, the disagreement and the source quote as "[unverified - vetter A 2026-12-24 did not find]", unless vetter B confirms it. Keep the MSF 2014 and live MSF intervals as they are. They are a same-use disagreement between an older MSF document (2014 protocol: TV3 6 mo, TV4 1 y, TV5 1 y) and the current MSF guideline (TV4 1–5 y, TV5 1–10 y). The draft labels the 2014 document as older, which is correct; it should not be ranked as main.

**F5 (medium): amoxicillin MSF line.** The age group is now read: "Children 6 months to 15 years" outpatient, and "Infants 1 to < 6 months" after admission. The live alternative "30 mg/kg 3 times daily" (read 2026-12-17) is **no longer on the same MSF page**, at the same URL in its en/viewport form. Fix:
- (a) Change the P3 alternative's `when` to the read group, e.g. "Children 6 months to 15 years, outpatient (MSF April 2026)".
- (b) Append a disagreement: "MSF under-5 page re-read 2026-12-24 (vetter A): the 30 mg/kg 3 times daily line is not printed; current page 40 to 45 mg/kg (max. 1 g) 2 times daily for 5 days". The live alternative stays (owner rule), noted as not found on re-read.
- (c) Lead decision, not this round: make the new line computed (min_age 0.5, max_age 15, [40, 45] mg/kg, max single 1000 mg, 2 doses a day; all numbers read) once vetter B confirms. If so, at the same merge the live 30 mg/kg TID alternative should be marked superseded via a lead `set`.
- Null `duration`: acceptable. Course length is carried as a warning (same pattern as tetanus/rabies). The lead may set `duration` at merge to "5 days (MSF outpatient); severe 5 to 7 days total (MSF)", numbers read.
- **Lead flag (pre-existing, not this round):** the live main dose is 13.33 mg/kg every 8 h, which is 40 mg/kg/day. That is about half the current MSF 80–90 mg/kg/day for child pneumonia (and the US label's 45 mg/kg/day q12h alternative). It is an owner decision from 2026-12-17, so it is not reopened here. Under the owner rule it is a different-source, same-use difference that the calculator answer should show prominently. It already appears as alternatives.

**F6 (low): CMR footnote "Or emtricitabine."** Fix: append a strength/warning text line to N1: "WHO CMR 2020 Annex 9: lamivudine may be replaced by emtricitabine (footnote 'Or emtricitabine.')". No mg is added. Also clear the field note's "drug names from fetch-tool summary" caveat: the names "Lamivudine + tenofovir" are printed.

**F7 (optional, low): Engerix-B alternates.** The age groups are now read (table in section 1). They can go into the N3/N4 warnings as text, which closes the drafter's "age groups not quoted" GAP. Note the label's own "adolescents 11 through 19 years 1 mL 0, 1, 6 months" option. It is not computed; keep the 0.5 mL main.

**F8 (low): prednisolone min_age 18 (chosen).** The source prints no age, as read. Recommendation: **keep 18**, labelled as "chosen (writer adaptation) - UHS sick-day table names no age; child steroid sick-day rules not opened". Below 18 the answer falls to "get help", which is the conservative side for a rule that raises a dose. No design of experiment applies; this is a source gap, not a tunable. Next round: open a paediatric sick-day source (e.g. an NHS children's endocrine leaflet) to replace the chosen number.
- Optional: the "10mg and above" row ("Split your usual daily dose into two equal doses") adds no new number. It could become a second entry later, or warning text now. The hydrocortisone and dexamethasone rows carry new numbers read by vetter A only, so they stay out until vetter B or a second read.

**F9 (low): "emergency" sort.** The bare `prednisolone` choose list now shows sick-day first because its indication contains "steroid emergency card". This is **not unsafe**: a pick of the first item hits the confirm gate, which needs "under 10 mg" plus a symptom word and refuses asthma and croup, so no dose comes without an explicit answer. It is misleading, though, because `_is_emergency` exists to float true emergencies. Fix: change the indication's "e.g. steroid emergency card" to "e.g. carries a steroid card". Update any test or check text that quotes it.

**Boundary "over 10 years (over 30 kg)" (no fix required).** The coding of 10/30 as inclusive minimums was confirmed by a spot call: 10 y / 30 kg gets the dose. The page says "over", so strictly it excludes exactly 30.0 kg. The practical difference is nil, and making it exclusive would need an invented number (30.01), which the owner's rules forbid. Keep inclusive, and add to the field note: "inclusive minimum is a calculator convention (writer adaptation); page says 'over'".

## Spot-check results (temp copy)
- Gate and negation: 'within 72 hours? no' gave no dose; 'not within 72 hours' gave confirm; 'PrEP' and 'HIV treatment' were refused (both PEP entries). 'HIV PEP within 72 hours' gave the dose.
- Newborn and infant: TDF/3TC at 0.01 y was refused; DTG at 3.5 kg was refused; hep B at 0.02 y was refused (newborn) and at 0.09 y gave 0.5 mL (label covers it).
- Hep B boundary: 19.995 and 19.999 y gave under20; 20 gave 20plus. No gap.
- Prednisolone: 17.9 y was refused; "not under 10 mg" gave no dose; the entry id gave the dose; 'asthma attack' still goes to the asthma entry; pregnant=True gave the dose (no pregnancy source either way; acceptable).
- PEP pregnancy: dose given with the warning, per CMR and CDC.

## Blocking before merge
F1 and F2. Every other fix is non-blocking text, or a lead decision.

## Possible inaccuracies in this vet
- Every read is fetch-tool output. The UHS hydrocortisone and dexamethasone rows and the Engerix age table are single reads by vetter A.
- The CMR is about 240k characters and I read only the 100k–240k range (two chunks), and asked about tetanus only in 100k–200k. The tetanus phrase or the drafter's PEP wording may exist in 0–100k or 200k+.
