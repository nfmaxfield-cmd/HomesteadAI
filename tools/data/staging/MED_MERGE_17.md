# MED_MERGE_17: medicine round 17 merged (2026-12-24)

Inputs: MED_DRAFT_17.md, round17_draft.json (drafter original, unchanged), MED_VET_17_A.md (65451f6), MED_VET_17_B.md (2958842). Both vetters approved with fixes; nothing rejected. No web fetching this step.

## Result
- Live table: **486 -> 491 entries** (5 new, all Provisional). 5 live entries patched append-only: 29 list items appended, 0 live values changed (guard re-run on the backup).
- Backup: `tools/data/drug_doses.before_17merge.json` (sha256 682f4d55..., equal to the pre-merge live table). New live sha256 7b366b2f....
- `round17_final_patch.json` = `round17_fixes.py` applied to `round17_draft.json` (`round17_fixes.py --check` passes).

## Lead rulings applied (all labelled; overturnable by owner)
1. **Newborns 4 kg+** (A-F1 / B-F3): `newborn_ok` true on `hr_fdc_tb_prevention_3hr_child_4to7_9kg` only. Its "newborn_ok false" field note is replaced by one labelled "inference (lead ruling 2026-12-24): MSF Table 16.2 bands are weight-only and its <4 kg row explicitly covers neonates; refusing a 4.0 kg newborn while dosing a 3.9 kg one is inconsistent" (the different-use note on the treatment entry is kept inside it). The same inference is a reader-facing warning on that entry. The 8 kg+ bands keep `newborn_ok` false as drafted. The under-4 kg note records that both vetters approved `newborn_ok` true there. A 4.2 kg newborn now gets 1 HR 50/75 dispersible tablet (test added).
2. **Tablets per 10 ml** (A-F6 / B-F2): GAP kept as drafted. A field note records that the owner question is pending. No tablet count, and no dose by inference.
3. **MSF independence** (A-F4): the three "Candidate for Verified" notes (25-29, 30-34, 35-64 kg) are reworded. MSF is a different publisher but NOT independent of WHO-PQ for these tablet counts: its section is titled "WHO-approved treatment regimens" and cites WHO 2024. Not a Verified candidate; status stays Provisional.
4. **Other vetter fixes**, exact vet texts:
   - B-F1: the warning that the solution is made ONLY from HR 50/75 dispersible tablets (labelled inference, no new number).
   - A-F2 + B-F4: the "This dose IS weight-based" warning, plus "the AI must multiply 2 ml × the child's weight in kg", plus a GAP warning: MSF prints nothing on how long the solution keeps or whether leftover is discarded.
   - A-F3 / B-F6: the CDC alternative is relabelled "(adults and children)" on the 5 new entries only, with a field note.
   - A-F5 / B-F5: the WHO 2009 source text now credits WHO through the "WHO recommendations…" sentence and the stoptb.org/node/15449 landing page (paraphrase). It also notes both the "/d" and "/day" forms. "WHO is a publisher independent of MSF" becomes "the recommendations are WHO's (as presented in the document), independent of MSF".
   - A-F7: 4 tests added: 4.2 kg newborn, under-25 kg never gets the adult no-dose line, nothing computed without a maximum, negated confirm at 12 kg.

## Not applied (and why)
- Optional A-F1 extension (newborn_ok on the 8 kg+ bands): ruling 1 keeps them as drafted.
- Optional A-F3 note on the 4 live 3HR entries: ruling restricts the relabel to the new entries.
- B-F5 optional age limit on the WHO 2009 alternative: no printed age exists.
- B-F6 optional pregnancy contraindication text: not in the rulings.
- Editing the 65 kg main dose text to add the MSF count: this round is append-only. The superseding warning carries the count.
- B-C1 (no check that weight is plausible for age, which predates this round): a follow-up round. Limits must come from WHO growth standards.

## Calculator diff (round17_calc_compare.txt)
Same calc module, before vs after data, 5438 calls (round-16 generator over both tables plus a newborn/child band grid). 994 calls changed, in 21 classes. All are intended, and each class is explained in the file. Only HR fixed-dose combination and Isoniazid results changed. No existing dose changed entry or amount, and treatment wording never reaches prevention.

## Tests
- `cd tools && python3 -m pytest -q`: **99 passed**.
- One round-16 test (`test_r16_band_edges`) asserted a refusal at 24.99 kg. Round 17 intentionally replaces that refusal, so the test now expects `child_16to24_9kg`.
- Staging: `test_round17_build.py` (15) + `test_round14_build.py`: **23 passed**.
- `round17_merge.py` validate: no errors. `round17_build.py --validate-only` with ROUND17_BASE = backup: no errors.

## Owner question still pending
May the under-4 kg entry carry labelled arithmetic? It would read: "10 ml × 5 mg/ml = 50 mg isoniazid and 10 ml × 7.5 mg/ml = 75 mg rifampicin = one HR 50/75 dispersible tablet".
