# Medicine vetter A, round 13 (2026-12-24): live patches, including in-place edits

I worked independently and did not read MED_VET_13_B. The only file I edited is this one. drug_doses.json and the staged files are untouched, and nothing was merged.

**Web:** 3 page fetches and 2 searches. Both domains were grepped in cards/approved_sites.txt first (who.int, medicalguidelines.msf.org). Every URL was fetched exactly as a search returned it. All reads are fetch-tool summaries, not raw text.
- WHO Module 5 operational handbook PDF (tbksp.who.int, stored copy 2026-11-02), offset 0: the p.xiii definitions.
- MSF/PIH PDF guideline-1063-en.pdf at offset 392000 (Appendix 13, pp.246–247), and at offset 0 (the abbreviations list).
- MSF/PIH `/ar/node/1205` (English Appendix 13 page). It declined to give cells and only summarised: 13.1 Intensive and Continuation phases, the 9 kg and 20 kg worked examples, and 13.2 = HP/P/Z/Mfx at 40–49, 50–64 and ≥65 kg only. I took no counts from it.

**Checks:**
- Independent script `/home/claude/scratch/r13vA/check.py`. It confirms that the script's PATCH is identical to round13_live_patch.json and that validate() finds no errors. It prints all 16 live changes in full, old and new. It confirms that no unpatched entry and no top-level key changes.
- Calculator grid and band-edge runs on the patched temp table: `/home/claude/scratch/r13vA/grid.py`, output in `grid_out.txt`.
- pytest: 50 passed. The live hash is unchanged.

## Sources re-checked
- **WHO M5 p.xiii "Age groups":** "Adolescent: aged 10–19 years (inclusive)." "Adult: aged 20 years or over." This matches the drafter word for word. The page also has "Older adolescent: aged 15–19 years".
- **MSF/PIH Appendix 13, PDF offset 392000.** Every count matches the drafter's PDF and French reads.
  - Intensive phase: 12-13 3 HZR + 2 E100; 14-15 3 + 3 E100; 16-17 4 + 3 E100; 18-22 4 HZR + 1 E400; 23-29 1 H100 + 2 EHZR; 30-34 2 EHZR.
  - Continuation phase: 12-14 3 HR 50/75 (paediatric); 15-21 2 HR 75/150 (adult); 22-29 3 adult; 30-34 2 adult.
  - Worked examples: 9 kg 2 HZR + 2 E100, and "A child weighing 20 kg takes 4 tablets of HZR … + 1 tablet of E (400 mg)".
  - The extraction again labels the HR table "2HPZ-Mfx/2HP-Mfx" (13.2). This is the known off-by-one heading artefact (round 12 ruling 1), and the ar/node/1205 page confirms that 13.2 holds no HR.
- **MSF/PIH abbreviations (PDF offset 0):** "E ethambutol", "H isoniazid (standard dose)", "R rifampicin", "Z pyrazinamide".

## 1. Live field changes (16): all intended, nothing else changes
| Entry | Field | Old → new | Old value archived word for word? |
|---|---|---|---|
| hrze_fdc_tb_intensive_30to34kg, hr_fdc_tb_continuation_30to34kg | alt[0].max_age_years | null → 19.99 | n/a (the field note states None → 19.99) |
| same two | alt[0].label | "WHO 2022 Table 5.7 (children and adolescents): 3 tablets" → prefixed "Child/adolescent table only — " | **No.** The note only says "label prefixed" |
| same two | alt[0].when | old + " WHO handbook definitions (p.xiii) … (gate 19.99, drafter round 13)." | **No.** The note only says "appended" |
| same two | warnings[10] | pending GAP → gate text | Yes, verbatim |
| hrze_fdc_tb_intensive_25to29kg, hr_fdc_tb_continuation_25to29kg | max_age_years | null → 19.99 | n/a |
| same two | alt[0].covers_outside_main | false → true | n/a |
| same two | alt[0].when | old + "; also the dose given for age 20 and over …" | **No** |
| same two | warnings[17] / warnings[16] | pending GAP → gate text | Yes, verbatim |

- The old label and `when` values can be recovered, because each new value is the old value with text added before or after it. They are still not archived word for word as the round requires (fix A1).
- Every new warning keeps all the sourced content of the old one: the WHO definitions quote and the 5.2.7.4 quote.

## Verdicts per patch
| # | entry | verdict | fixes |
|---|---|---|---|
| 1 | hrze_fdc_tb_intensive_30to34kg | **FIX** | A1 |
| 2 | hr_fdc_tb_continuation_30to34kg | **FIX** | A1 |
| 3 | hrze_fdc_tb_intensive_25to29kg | **FIX** | A1, A2 |
| 4 | hr_fdc_tb_continuation_25to29kg | **FIX** | A1, A2 |
| 5 | hrz_fdc_tb_child_12to15_9kg | **FIX** | S1, G1 |
| 6 | hrz_fdc_tb_child_16to24_9kg | **FIX** | S1 |

**Totals: 0 PASS, 6 FIX, 0 HOLD.**
- All the fixes are wording only. No count, band or gate changes.
- All six entries stay Provisional: MSF/PIH is one publisher, and Trials/CID are one trial group.

## Rulings
**2. Age gate 19.99: correct. Option (a) is sound.**
- "10–19 years (inclusive)" and "20 years or over" mean an adolescent is anyone under their 20th birthday.
- The calculator's `_over_max` treats a maximum whose fractional part is ≥ .98 as "under the next whole year". So 19.995 is covered and 20 is not (checked in the grid).

Calculator results on the patched copy. Generic indication, both phases, ages 15, 19, 19.995, 20 and 40, weights 25, 29.99, 30 and 34.9 kg:
- **Under 20, 25 and 29.99 kg:** the main dose is the WHO 25to29 entry (2 adult HRZE / 2 adult HR). The MSF/PIH row is shown with applies True.
- **Under 20, 30 and 34.9 kg:** the main dose is MSF/PIH, 2 tablets. The WHO "Child/adolescent table only" row shows with applies True.
- **20 and 40, 25 and 29.99 kg:** the first call returns `use_instead` → the 25to29 id. Calling that id gives `main_dose_withheld` plus the MSF/PIH dose, with sources_disagree_on_limit = True:
  - Intensive: 2 EHZR + 1 H100.
  - Continuation: 3 adult HR 75/150.
- **20 and 40, 30 and 34.9 kg:** the main dose is MSF/PIH, 2 tablets. The WHO row shows with applies False.
- **No case gives a withheld dose with nothing offered.**

Why option (a) is sound:
- It changes no dose text, and the answer for under-20s is the same as before.
- It routes adults to the only weight-band row read that has no age limit.
- Option (b) would rewrite the main dose for children. Option (c) would give adults a child-table dose as the main answer.
- Code follow-up (not data): the generic-indication first call to an adult at 25–29.99 kg says "None of the 5 vetted … entries … covers this person" before it says that another entry covers them. The "first covering entry" loop could also count an entry whose `covers_outside_main` alternative covers the person (`_alt_covers`). Then the generic call would return the dose directly.

**3. MSF/PIH Appendix 13 child rows: every count and band is confirmed.**
- **Band edges:** these are kept, and the drafter's EDGE note is accurate. The reading rule is the round-12 one: "a–b" means a to under (b+1), and the next row's start closes any gap. Checks:
  - 12 and 13.99 kg get the 12-13 alternative; at 14–15.99 kg the intensive row agrees with the main dose, so there is no alternative.
  - 15 and 15.99 kg get continuation 15-21.
  - 16 and 17.99 kg get 16-17; 18 and 21.99 kg get 18-22.
  - At 22 and 22.99 kg, continuation switches to 22-29 while intensive stays 18-22. From 23 kg, intensive is 23-29.
  - So there is exactly one MSF intensive row and one continuation row wherever MSF differs from the main dose.
  - A design of experiment would not help, because these are printed bands.
- **"HZR 50/150/75 = H50/R75/Z150": keep it, as a sound inference.**
  - MSF's abbreviations are H = isoniazid, Z = pyrazinamide, R = rifampicin.
  - MSF writes strengths in letter order on its own adult label: EHZR 275/75/400/150 = ethambutol 275 / isoniazid 75 / pyrazinamide 400 / rifampicin 150. This matches the live adult tablet strengths.
  - The inference adds no new number.
- **18–22 kg "4 × 100 mg and 1 × 400 mg are the same ethambutol amount": keep it.** It is a sound inference and creates no new number.
- **"Writer arithmetic" lines: strip both (S1).**
  - They state new mg totals that are printed nowhere (isoniazid 150 / rifampicin 300 / 225 / 200 mg).
  - The owner rules say: no new numbers and no medicine doses by inference, and never write a number not read on an opened page.
  - Dropping them loses no sourced figure, because the tablet counts and strengths stay on the cards.

**4. Replacing the round-12 pending-GAP warnings: acceptable, with the old text archived.**
- The old warnings were not sourced medicine warnings. They described the calculator's state ("treats it as applying to adults too"), and that state is now false.
- Leaving a false operating statement in `warnings`, which the offline AI reads at dose time, is a safety problem. Append-only would make the entry contradict itself.
- The owner's never-drop rule is met for three reasons:
  - every sourced quote in the old text is carried into the new one;
  - the old text is archived verbatim in field_notes;
  - the replacement is guarded by `expect`.
- The same standard must apply to the label and `when` edits (fix A1).
- For future rounds: in-place edits are allowed only for text that has become false about the library or the calculator. Sourced records stay append-only.

## Required changes for the merge (use the same `apply_patch()`, then rerun validate, the drafter's 15 smoke calls, my grid.py, and pytest; then commit and push)
- **A1 (patches 1–4): archive the old values verbatim.**
  - Append to each of the 30to34 entries: "Vetter A round 13: old alternative_doses[0] values kept verbatim. label: 'WHO 2022 Table 5.7 (children and adolescents): 3 tablets'; when: 'child or adolescent 30 to under 35 kg treated by the WHO child/adolescent table (4-month 2HRZ(E)/2HR under 16, or 6-month 2HRZE/4HR)'; max_age_years: null."
  - Append to each of the 25to29 entries: "Vetter A round 13: old values kept verbatim. max_age_years: null; alternative_doses[0].covers_outside_main: false; alternative_doses[0].when: 'any age, MSF/PIH Appendix 13 weight band (no age limit printed)'."
- **A2 (patches 3–4).** Append the following to the new "Age 20 and over …" warning: " With the generic indication the calculator first returns use_instead naming this entry id; call again with that id to get the MSF/PIH dose (vetter A round 13)."
- **S1 (patches 5–6).** Remove the two field notes that begin "Writer arithmetic (not printed)". Do not write them anywhere.
- **G1 (patch 5).** Append this warning to hrz_fdc_tb_child_12to15_9kg: "Superseded, kept for history (vetter A round 13): warnings 'MSF/PIH child dispersible table (garbled fetch read …)' and '25 to under 30 kg: … MSF Appendix 13 rows under 30 kg unreadable …'. MSF/PIH Appendix 13 was read cleanly in rounds 12–13 (rows 12-13, 14-15, 12-14, 15-21 on this entry). For 25 to under 30 kg use entries hrze_fdc_tb_intensive_25to29kg and hr_fdc_tb_continuation_25to29kg (WHO Table 5.7 under age 20; MSF/PIH row from age 20)." The 16to24 entry already has this pointer (warnings[11]) and the round-13 supersede line.

## Open
- **Lead/owner question (drafter item 2): may a download link shown on an opened, approved page be fetched?** My view: yes, if it is on the same approved main domain. iris.who.int is under who.int. This is a fetch-rule change, so the lead or owner decides.
- **Next round:** gate or flag adults on the child dispersible entries (3–25 kg have no age limit). For example, a 40-year-old at 24 kg currently gets the child dispersible main dose.
- **Code follow-up:** the `_alt_covers` change in the "first covering entry" loop (ruling 2).
