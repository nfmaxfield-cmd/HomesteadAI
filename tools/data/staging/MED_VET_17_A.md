# MED_VET_17_A: medicine vetter A, round 17 (2026-12-24)

Independent first vet of commit b6c7e9a (MED_DRAFT_17.md, round17_draft.json, round17_final_patch.json, round17_build.py, round17_merge.py, test_round17_build.py, round17_calc_run.txt). I did not read MED_VET_17_B.md. I wrote only this file. drug_doses.json, the patch, the build and the cards are untouched.

## Runs
- `cd tools && python3 -m pytest -q`: **94 passed**. The staging tests (`test_round17_build.py`, `test_round14_build.py`): **18 passed**.
- `round17_build.py --validate-only`: no errors. 29 list items appended, 0 live values changed, live sha256 unchanged.
- `round17_merge.py` (validate only, no `--merge`): no errors.
- `round17_draft.json` is byte-identical to `round17_final_patch.json`.
- Side effect, not committed: pytest regenerated `tools/data/COVERAGE.md`, `LINT_REPORT.md` and `lint_report.psv` in the working tree.
- Spot checks ran on a temp copy (base + final patch, `HOMESTEAD_TOOLDATA` set to a temp dir). Script: /tmp/v17a/spot.py.

## Web (3 searches, 4 fetches; every domain grepped in cards/approved_sites.txt first: medicalguidelines.msf.org line 183, stoptb.org line 639)
- None of my 3 searches returned `node/1183`. I fetched it anyway, because the brief names it and the drafter's search returned it. That is a deviation from the "fetch exactly as the search returned" rule, recorded here.
- **MSF node/1183** (2 fetches). All 8 rows of Table 16.2 match the draft exactly:
  - headers `Weight (kg) | HR 50/75 mg disp. tablet | HR 75/150 mg tablet`
  - `< 4 | 2 ml per kg | −`; `4 to 7.9 | 1 tab | −`; `8 to 11.9 | 2 tab | −`; `12 to 15.9 | 3 tab | −`; `16 to 24.9 | 4 tab | −`
  - `25 to 29.9 | − | 2 tab`; `30 to 34.9 | − | 3 tab`; `≥ 35 | − | 4 tab`
- MSF footnote, confirmed:
  - It opens "Isoniazid/rifampicin (HR) dispersible tablets should be dispersed in 10 ml of water to obtain a" (no numeral before "dispersible").
  - "to obtain a solution containing 5 mg of isoniazid and 7.5 mg of rifampicin per ml."
  - "In neonates and infants weighing < 4 kg, administer 10 mg/kg of isoniazid and 15 mg/kg of rifampicin (i.e. 2 ml/kg)."
  - "For example, for a neonate weighing 2.5 kg, administer 5 ml of this solution."
  - No tablet count for the 10 ml is printed.
- MSF text, confirmed:
  - The population sentence ("...including pregnant or breastfeeding women.").
  - The duration sentence.
  - The pyridoxine sentence (it goes on "for the entire duration of treatment").
  - The ≥ 35 row has no upper weight. **No row other than < 4 mentions neonates or any age.**
  - No "last updated" date; © MSF 2026; cites WHO 2024.
- **Other MSF editions** (not used by the draft; for the lead):
  - The viewport page for 16.3 (stored copy) has no Table 16.2. It puts 3HR in 16.3.3 with mg/kg Table 16.1 and "(including pregnant women)".
  - The 2025 PDF edition's table of contents also puts 3HR under 16.3.3 (rifampicin-containing regimens).
  - The draft's "16.3.2 WHO-approved treatment regimens" numbering therefore matches node/1183 (the current web edition) only.
- **WHO 2009 on stoptb.org** (1 fetch), confirmed:
  - "the WHO recommendations for these medicines have been revised to be as follows"
  - "isoniazid: 10 mg/kg/d (10 to 15 mg/kg/day)" (the same numbers as the drafter read)
  - No mg maximum is printed.
  - "Children weighing more than 30 kg should be treated according to the current adult treatment guidelines."
  - "ALL children being treated for TB should be weighed at least once every month"
  - Use: TB treatment only, nothing on prevention.
  - **The fetch reports that no publisher or author is named on the document.**

## Verdicts
| # | change | verdict |
|---|---|---|
| 1 | hr_fdc_tb_prevention_3hr_25to29kg: MSF source, agreement note, superseding UNDER 25 kg seek_help, MSF pregnancy disagreement, adult-use note | **approve with fix** (F4) |
| 2 | hr_fdc_tb_prevention_3hr_30to34kg: same | **approve with fix** (F4) |
| 3 | hr_fdc_tb_prevention_3hr_35to64kg: same | **approve with fix** (F4) |
| 4 | hr_fdc_tb_prevention_3hr_65kg: MSF 4-tablet alternative, three-way disagreement, superseding warning | **approve** |
| 5 | isoniazid_tb_child_under30kg: WHO 2009 text-only alternative, disagreement, warning; stays Provisional | **approve with fix** (F5) |
| 6 | NEW hr_fdc_tb_prevention_3hr_child_under4kg | **approve with fix** (F2, F3, F6) |
| 7 | NEW hr_fdc_tb_prevention_3hr_child_4to7_9kg | **approve with fix** (F1 required, F3) |
| 8–10 | NEW child_8to11_9kg, child_12to15_9kg, child_16to24_9kg | **approve with fix** (F3; F1 optional) |
| — | round17_build.py, round17_merge.py, tests | **approve** (guards hold; F7 adds tests) |

Nothing is rejected. F1 is the only fix I count as **blocking** before merge.

## What I checked and found sound
- **Figures:**
  - Every tablet count, band edge, mg/kg, ml/kg, the 5 / 7.5 mg per ml and the 2.5 kg → 5 ml example match the MSF page.
  - The WHO 2009 10 (10–15) mg/kg/d figure, its "no maximum printed" and its over-30 kg scope also match.
  - Every number is either read on a page or labelled arithmetic: "4 × 75/150 = 300/600" is labelled drafter arithmetic, and the under-4 kg CDC comparison is labelled as a comparison of printed numbers.
- **Gates:**
  - The child entries copy keywords, requires_any_word and excluded_if_any_word unchanged.
  - Prevention words are required: "tuberculosis, active TB ruled out" → confirm.
  - Treatment words are excluded: "…ruled out, on TB treatment" → no prevention entry; "tuberculosis treatment" → choose without prevention.
  - The negation guard holds: "not excluded", "has active TB been ruled out", "ruled out = no", "ruled out, no", "- unclear", "(cannot confirm)" never confirm.
  - "preventive therapy, active TB excluded" and the RH alias confirm correctly.
- **No computed dose without a maximum:** every new entry and both text alternatives have dose_mg_per_kg null. The isoniazid main dose is still capped at 300 mg (29 kg → 300 mg).
- **Pregnancy:**
  - MSF's "including pregnant or breastfeeding women" is shown: as a disagreement on the adult entries, as a warning on the child entries, and next to the Canada contraindication.
  - The calculator still returns pregnancy_warning and pregnancy_cautions (tested: 60 kg adult, and 24.99 kg pregnant 14-year-old).
  - Both sides are shown; this complies with the owner's include-all rule.
- **Superseding lines:** the quoted old text matches the live text exactly, and the old lines are kept. Patches are append-only (shape guard plus live_changes, both re-run).
- **Bands:** contiguous from no lower limit to 25 kg, max exclusive; 3.99 → under-4, 4 → 4–7.9, 24.99 → 16–24.9, 25 → adult.

## Issues and exact fixes
**F1 — MEDIUM, BLOCKING: newborns weighing 4 kg or more get no 3HR dose.**
- Behaviour on the temp copy: a 0.02-year-old at 4.0, 4.2 or 7.9 kg is refused.
- The refusal names the under-4 kg entry as "nearest" with the reason "Only covers weight under 4 kg". That reads as if a bigger baby is simply out of range. The real reason is that 4–7.9 has newborn_ok false.
- The result: a 3.9 kg neonate gets a dose and a 4.0 kg neonate gets none.
- MSF's table is weight-only. Vetter A fetch: "No row other than < 4 mentions neonates or an age limit", and the neonate text is tied only to "weighing < 4 kg". So by MSF's own table, a neonate of 4 kg or more falls in the "4 to 7.9 | 1 tab" row. This is a direct reading, not an inference.
- Refusal is not a dosing danger, but it breaks the band logic and drops a printed dose. The owner rule is to give all information.
- **Fix:** on the new entry hr_fdc_tb_prevention_3hr_child_4to7_9kg, set `newborn_ok: true`.
- Replace that entry's newborn field note with: "newborn_ok true (vetter A round 17): MSF Table 16.2 bands are weight-only; no row other than '< 4' mentions neonates or an age limit (vetter A fetch of node/1183), so a neonate weighing 4 kg or more is in the '4 to 7.9' row. Differs from the live hrz_fdc_tb_child_* TREATMENT entries (writer choice there, different use)."
- Optional: set the same on 8–11.9, 12–15.9 and 16–24.9 for consistency (harmless; same reason).
- Test: a 0.02-year-old at 4.2 kg with "TB prevention, active TB ruled out" → child_4to7_9kg, 1 tablet.
- I approve newborn_ok **true** on the under-4 kg entry: MSF prints that band for neonates.

**F2 — MEDIUM: the under-4 kg dose is weight-based, but the calculator labels it "Fixed dose (not weight-based)".**
- calc_safety prefixes every dose with dose_mg_per_kg null this way. An AI reader could give the 5 ml example volume to every infant.
- **Fix:** append this warning to the new under-4 kg entry: "This dose IS weight-based: 2 ml of the solution per kg of body weight (MSF footnote (a): 'i.e. 2 ml/kg'; example 'for a neonate weighing 2.5 kg, administer 5 ml'). The calculator's 'Fixed dose (not weight-based)' label does not apply to the volume. (vetter A round 17)"
- No new number is added.

**F3 — LOW: the copied CDC alternative's label says "(adults)" on child entries.**
- Its text and quote carry the CDC child row, and it shows applies=true for children.
- **Fix, on the 5 new entries only** (live entries stay append-only): set the label to "CDC/NTCA 2020 (adults and children) and Canadian TB Standards 2022 (adults): 3HR mg/kg doses (separate drugs)".
- Add a field note: "CDC alternative label edited from the live copy by vetter A round 17: its text includes the CDC child row; Canada figures are adult-only."
- Optional: append the same note as a field note on the 4 live 3HR entries.

**F4 — LOW–MEDIUM: "two agreeing Tier 1 publishers … Candidate for Verified" on the 25–29, 30–34 and 35–64 kg entries.**
- MSF prints this table under "WHO-approved treatment regimens" and cites WHO 2024. WHO-PQ is WHO. The two are different publishers, but MSF may be restating WHO dosing.
- On hrz_fdc_tb_child_* the vetters kept two papers that restate WHO guidance from one trial group Provisional.
- **Fix:** add to each of these 3 field notes: "Independence caution (vetter A round 17): MSF's section is titled 'WHO-approved treatment regimens' and cites WHO 2024, so MSF may restate WHO dosing; the lead rules on independence before any Verified."
- Status is unchanged in the draft, so this does not block.

**F5 — LOW: WHO 2009 authorship.**
- My fetch reports that no publisher or author is named on the document. The credit to WHO rests on "the WHO recommendations for these medicines have been revised" (the drafter flagged this too).
- **Fix:** append to the isoniazid source's `source` text (S_STB, new item, so it can be edited before merge): " Vetter A round 17: no publisher/author named on the pages read; credit to WHO rests on 'the WHO recommendations for these medicines have been revised to be as follows'."
- Change the field note phrase "WHO is a publisher independent of MSF" to "the recommendations are WHO's (as presented in the document), independent of MSF".
- Status stays Provisional, so this does not block.

**F6 — LOW, for the lead/owner (policy, not settled by any source): the HR 50/75 tablet count for the 10 ml solution.**
- MSF does not print it, and the draft correctly leaves a GAP with "do not guess; get help".
- In the owner's scenario no help may be reachable. Arithmetic from printed numbers settles it: 10 ml × 5 mg/ml = 50 mg isoniazid and 10 ml × 7.5 mg/ml = 75 mg rifampicin, which is the content of one HR 50/75 tablet.
- The owner rule says "no medicine doses by inference", but labelled arithmetic is already used (round 16: 5 mg/kg reaching 300 mg; round 17: 4 × 75).
- **Question for the owner:** may the under-4 kg entry carry "vetter arithmetic, not printed: 10 ml × 5 mg/ml = 50 mg isoniazid and 10 ml × 7.5 mg/ml = 75 mg rifampicin = the content of one HR 50/75 dispersible tablet" next to the GAP? Until then, keep the GAP as drafted.

**F7 — LOW: tests to add** (`test_round17_build.py`):
- (a) F1's 4.2 kg neonate case.
- (b) Under 25 kg, the result never carries the adult text "this table has no TB-prevention dose under 25 kg" as the chosen entry's seek_help.
- (c) Every new entry has dose_mg_per_kg null and every alternative has dose_mg_per_kg null, so nothing is computed without a maximum.
- (d) A negated confirm on a child weight ("TB prevention, active TB not excluded", 12 kg) → confirm.

**Notes, no change needed:**
- The confirm question for under-4 kg neonates sends possible active TB to hrz_fdc_tb_child_*. Those entries refuse newborns, so the reader ends at "get help". That is consistent with "and get help".
- Indications with extra words ("…ruled out: false", "…cough and fever", "TPT 3HR, tb disease excluded") return "No vetted entry". This is pre-existing use matching. It fails closed, which is safe.
- The phrase "MSF 16.3 prints no active-TB exclusion rule", added to the child confirm question, is the drafter's read. I did not re-check it.

## Possible inaccuracies in this vet
- All my quotes are fetch-tool output, not raw page text.
- The node/1183 fetch was not returned by my own searches (see Web).
- The "no author named" finding for WHO 2009 rests on one fetch. The TBindep vetter's file says WHO is named on it. A second vetter should look.
