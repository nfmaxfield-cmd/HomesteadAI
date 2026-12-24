# Medicine round 17: drafter (2026-12-24). MSF 3HR Table 16.2, WHO 2009 child isoniazid, and child 3HR under 25 kg

STAGING ONLY. Nothing has been merged. drug_doses.json is untouched (the build asserts its sha256 is unchanged). Two independent vetters are needed before merge.

**Files:**
- `round17_build.py`: writes `round17_draft.json` and `round17_final_patch.json` (the two are identical before vetting). `--validate-only` checks that the stored draft equals the build. `--calc-run` writes `round17_calc_run.txt`. `ROUND17_BASE` selects the base table.
- `round17_merge.py`: not run as a merge; only its validate-only default was run. It merges only with `--merge`.
- `test_round17_build.py`: 10 tests.

**Web:** 2 searches and 7 fetches (budget 8 / 10).
- Domains were grepped in `cards/approved_sites.txt` before each fetch: medicalguidelines.msf.org (line 183) and stoptb.org (line 639).
- Every URL was fetched exactly as the search returned it. No PDF with a query string, no redirect, no curl.
- **Quote caveat:** the fetch tool refused full-section verbatim reproduction. The quotes below are the exact cell strings and short quotes it returned when asked for exact text. They are still fetch-tool output, and vetters should re-open the pages.

## Sources
- **MSF-TB-16.3:** https://medicalguidelines.msf.org/en/node/1183, MSF Tuberculosis guideline.
  - Location: "Chapter 16: Treatment of latent tuberculosis infection" > "16.3 Latent tuberculosis infection treatment regimens" > "16.3.2 WHO-approved treatment regimens" > "3HR regimen" > Table 16.2 and footnote (a).
  - No "last updated" date is shown. 4 fetches; the table was asked for in 3 of them, and the rows were identical each time.
- **WHO-2009:** https://www.stoptb.org/sites/default/files/2024-10/Interim%20Paediatric%20FDCs%20dosing%20instructions_Sept%202009.pdf. This is WHO's interim "Dosing instructions for the use of currently available fixed-dose combination TB medicines for children" (Sept 2009), Document 1 "Introduction", hosted on stoptb.org. It is credited to WHO under the document-library owner rule of 2026-12-24. 3 fetches.

## Figures used (verbatim as returned)
| entry | figure | quote | source / section |
|---|---|---|---|
| hr_fdc_tb_prevention_3hr_25to29kg | 2 HR 75/150 tablets (agrees with WHO-PQ) | `'25 to 29.9' \| '−' \| '2 tab'` | MSF-TB-16.3, Table 16.2 |
| hr_fdc_tb_prevention_3hr_30to34kg | 3 tablets (agrees) | `'30 to 34.9' \| '−' \| '3 tab'` | Table 16.2 |
| hr_fdc_tb_prevention_3hr_35to64kg | 4 tablets (agrees) | `'≥ 35' \| '−' \| '4 tab'` | Table 16.2 |
| hr_fdc_tb_prevention_3hr_65kg | **4 tablets, printed count for the ≥ 35 band**, added as an alternative | `'≥ 35' \| '−' \| '4 tab'`; no upper weight printed (asked directly, same answer in 2 reads) | Table 16.2 |
| all 3HR (adult and child) | duration | "This regimen is the combination of isoniazid and rifampicin once daily for 3 months." | 16.3.2 |
| all 3HR | who it is for | "It can be used regardless of HIV status in children, adolescents and adults, including pregnant or breastfeeding women." | 16.3.2 |
| column headers | formulations | `'Weight (kg)' \| 'HR 50/75 mg disp. tablet' \| 'HR 75/150 mg tablet'` | Table 16.2 |
| child_4to7_9kg | 1 HR 50/75 dispersible tablet | `'4 to 7.9' \| '1 tab' \| '−'` | Table 16.2 |
| child_8to11_9kg | 2 | `'8 to 11.9' \| '2 tab' \| '−'` | Table 16.2 |
| child_12to15_9kg | 3 | `'12 to 15.9' \| '3 tab' \| '−'` | Table 16.2 |
| child_16to24_9kg | 4 | `'16 to 24.9' \| '4 tab' \| '−'` | Table 16.2 |
| child_under4kg | 2 ml/kg (printed in the table and the footnote) | `'< 4' \| '2 ml per kg' \| '−'`; "In neonates and infants weighing < 4 kg, administer 10 mg/kg of isoniazid and 15 mg/kg of rifampicin (i.e. 2 ml/kg)." | Table 16.2 and footnote (a) |
| child_under4kg | solution | "Isoniazid/rifampicin (HR) dispersible tablets should be dispersed in 10 ml of water" "to obtain a solution containing 5 mg of isoniazid and 7.5 mg of rifampicin per ml." "For example, for a neonate weighing 2.5 kg, administer 5 ml of this solution." | footnote (a), read once in full and once in part |
| child entries | pyridoxine | "People who are at risk of peripheral neuropathy should receive pyridoxine (vitamin B6)" | 16.3.2 |
| isoniazid_tb_child_under30kg | WHO 2009 alternative | "the WHO recommendations for these medicines have been revised to be as follows" … "isoniazid: 10 mg/kg/d (10 to 15 mg/kg/d)"; no maximum in mg is printed (asked directly) | WHO-2009, Document 1 Introduction |
| isoniazid_tb_child_under30kg | scope | children over 30 kg "should be treated according to the current adult treatment guidelines."; "ALL children being treated for TB should be weighed at least once every month." | WHO-2009 |

## What the draft does
**Five append-only patches.** Only `id`/`append` keys are used, and 0 live values change. The guard is enforced in `check()`.

The four 3HR entries each get:
- the MSF source;
- an agreement field note marking a candidate for Verified (status is not changed, because the round is append-only; the lead decides);
- a seek_help line that supersedes the old "no TB-prevention dose under 25 kg" line;
- an MSF pregnancy disagreement against Canada;
- a note that adult use is now printed by MSF.

The 65 kg entry also gets:
- the MSF 4-tablet alternative (`min_weight_kg` 35, no upper weight, `covers_outside_main` false). The text "4 × 75/150 = 300/600 mg" is labelled *drafter arithmetic*.
- a three-way disagreement: CDC/Canada mg (main) = MSF 4 tablets < WHO-PQ 5 tablets. All three are kept.
- a warning that supersedes "No HR 75/150 tablet count is printed". The main text is not edited; the lead may edit it at merge.

The isoniazid child entry gets:
- the WHO 2009 source;
- a text-only alternative (`dose_mg_per_kg` null; this is a drafter choice, because WHO 2009 prints no maximum and a computed amount would go past MSF's 300 mg with no cap);
- a disagreement on the lower bound (MSF 7, WHO 2009 10; both target 10);
- a warning that the 300 mg maximum is MSF-only.

The entry stays Provisional.

**Five new entries** (Provisional, single publisher MSF):
- `hr_fdc_tb_prevention_3hr_child_under4kg`
- `hr_fdc_tb_prevention_3hr_child_4to7_9kg`
- `hr_fdc_tb_prevention_3hr_child_8to11_9kg`
- `hr_fdc_tb_prevention_3hr_child_12to15_9kg`
- `hr_fdc_tb_prevention_3hr_child_16to24_9kg`

How they are built:
- **Copied from the adult 3HR entries:**
  - The name "HR fixed-dose combination" and its alternative names.
  - The base use.
  - The `confirm_condition`: keywords, `requires_any_word` and `excluded_if_any_word` are identical. Only the question's last sentence changes, so that it names the `hrz_fdc_tb_child_*` entries.
  - `avoid_in_pregnancy` true.
  - The contraindications, warnings and seek_help (each marked as copied; the adult-use inference and the "UNDER 25 kg" line are left out).
  - The sources, marked as supporting the copied warnings only.
  - The CDC alternative.
- Ages are null and bands are contiguous to 25 kg (max exclusive, as on the `hrz_fdc_tb_child_*` entries).
- `newborn_ok`: **true for under 4 kg** (MSF prints that band for "neonates and infants"; this differs from the live child TB entries, so the lead decides) and **false from 4 kg**, consistent with the live child entries.

**Calculator** (`round17_calc_run.txt`, temp copy):
- Every band boundary returns the right entry, from 2.5 kg through 80 kg.
- "TB prevention" alone returns the confirm question. "active TB not ruled out" also returns the confirm question.
- "tuberculosis treatment" returns `choose` and never offers prevention.
- The alternative name RH and the entry id both work.
- A 4.2 kg newborn is refused.
- A pregnant 60 kg adult gets the pregnancy warning.
- Isoniazid: 29 kg is capped at 300 mg, and the WHO 2009 alternative is shown as text.

## Dropped or not drafted
- **The number of HR 50/75 tablets dispersed in the 10 ml** is not printed (asked directly). No count was written. It is a GAP on the under-4 kg entry, which carries a "do not guess; get help" instruction.
- **Rifampicin, pyrazinamide and ethambutol** WHO 2009 figures were read but not drafted (outside the brief). For the record, the rifampicin and pyrazinamide reads printed "/day" in the range.
- **MSF Appendix 17 pyridoxine doses:** not read.
- **Renal schedules:** excluded by the brief.

## Possible inaccuracies
- All quotes are fetch-tool output; the tool would not reproduce the page verbatim.
- One WHO 2009 read gave "(10 to 15 mg/kg/day)" and a targeted re-read gave "(10 to 15 mg/kg/d)". The numbers are the same.
- The claim that WHO is named as author on the WHO 2009 document rests on the sentence "the WHO recommendations…" and on MED_VET_17.
- The copied CDC alternative's label says "(adults)", but its text carries the CDC child row, and it shows `applies` true for children (live label, copied unchanged).
- "Prevention treatment" counts as prevention under the round-16 rule (calc run line 22).

## New tests that may now be needed
- After merge, re-run the band grid against the live table.
- A test that the adult 25 kg+ seek_help refusal text is no longer returned for under 25 kg.
