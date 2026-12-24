# Medicine round 17: vetter B (independent, 2026-12-24)

Reviewed commit b6c7e9a: MED_DRAFT_17.md, round17_draft.json, round17_build.py, round17_final_patch.json, round17_merge.py, test_round17_build.py, round17_calc_run.txt. MED_VET_17_A.md was not read.

**Bottom line: approve with fixes. Nothing blocks the merge.** One warning must be appended at merge (F1). Two items are lead decisions (F2, F3). There is one calculator-wide finding from before this round (C1).

## Checks run
- `cd tools && python3 -m pytest -q`: 94 passed.
- `python3 -m pytest -q data/staging/test_round17_build.py`: 10 passed.
- `python3 data/staging/round17_build.py --validate-only`: no errors. Live values changed: 0. sha256 682f4d55e0ad28d9 unchanged.
- `python3 data/staging/round17_merge.py` (validate-only, no `--merge`): no errors.
- `round17_draft.json` and `round17_final_patch.json` are byte-identical.
- **Adversarial calculator runs:** I applied the draft to a temp copy (`round17_build.apply_draft(LIVE, DRAFT)` written to /tmp, then `HOMESTEAD_TOOLDATA=<tmp>`). The live table was not written.

## Sources re-opened (3 searches, 4 fetches; domains grepped first: medicalguidelines.msf.org line 183, stoptb.org line 639)
**MSF node/1183**, URL as returned by the search, 2 fetches:
- Table 16.2 rows confirmed exactly: `< 4 | 2 ml per kg | −`, `4 to 7.9 | 1 tab | −`, `8 to 11.9 | 2 tab | −`, `12 to 15.9 | 3 tab | −`, `16 to 24.9 | 4 tab | −`, `25 to 29.9 | − | 2 tab`, `30 to 34.9 | − | 3 tab`, `≥ 35 | − | 4 tab`.
- Footnote confirmed: "In neonates and infants weighing < 4 kg, administer 10 mg/kg of isoniazid and 15 mg/kg of rifampicin (i.e. 2 ml/kg)." and "For example, for a neonate weighing 2.5 kg, administer 5 ml of this solution." Also "...dispersed in 10 ml of water to obtain a solution containing 5 mg of isoniazid and 7.5 mg of rifampicin per ml."
- Confirmed as not printed: the number of tablets that go into the 10 ml, any 1-tablet-to-10-ml relation, an upper weight for the ≥ 35 row (open-ended), and how long the solution keeps or what to do with leftover.
- Section text confirmed: "once daily for 3 months"; "It can be used regardless of HIV status in children, adolescents and adults, including pregnant or breastfeeding women."; "...should receive pyridoxine (vitamin B6) for the entire duration of treatment".

**stoptb.org WHO 2009 PDF**, URL as returned by the search:
- "the WHO recommendations for these medicines have been revised to be as follows"; "isoniazid: 10 mg/kg/d (10 to 15 mg/kg/day)". My read also gave "/day" inside the brackets. The numbers agree with the draft.
- No maximum in mg is printed.
- "Children weighing more than 30 kg should be treated according to the current adult treatment guidelines."; "ALL children being treated for TB should be weighed at least once every month".
- Scope: TB disease treatment only; nothing on preventive therapy.
- **No author or publisher line is printed in the PDF** (see F5).

**stoptb.org/node/15449** (landing page, as returned by the search). The fetch tool paraphrased: the document is credited to WHO's Global Tuberculosis Programme, the Global Drug Facility and the Department of Essential Medicines and Pharmaceutical Policies; the dosages were agreed in 2008.

All figures in the draft match what I read. No number was found that was not read on a page.

## Verdicts
| # | change | verdict |
|---|---|---|
| 1 | 3 adult 3HR entries (25-29, 30-34, 35-64 kg): MSF source, agreement note, Verified-candidate note, superseding under-25 seek_help, MSF-vs-Canada pregnancy disagreement | **approve** |
| 2 | 65 kg+ entry: MSF 4-tablet alternative (min 35, no max, covers_outside_main false; 300/600 labelled drafter arithmetic), three-way disagreement, superseding tablet-count warning | **approve** |
| 3 | isoniazid_tb_child_under30kg: WHO 2009 text-only alternative, lower-bound disagreement, MSF-only 300 mg maximum warning | **approve with fix** (F5, minor) |
| 4 | new hr_fdc_tb_prevention_3hr_child_under4kg | **approve with fix** (F1 required at merge; F2, F4 lead) |
| 5 | new child_4to7_9kg / 8to11_9kg / 12to15_9kg / 16to24_9kg | **approve** (F3 lead decision; F6 minor) |

Owner rules:
- All conflicting figures are kept, each with its use and a note: MSF pregnancy wording vs Canada / avoid_in_pregnancy; CDC/Canada mg = MSF 4 tablets < WHO-PQ 5 tablets; MSF 7 vs WHO 2009 10 lower bound. The stricter figure is labelled only where the use and the quantity are the same.
- Arithmetic is labelled.
- Single publisher gives Provisional on all new entries; the isoniazid entry stays Provisional.
- Append-only guard holds.

## Adversarial calculator results (temp copy)
Unless stated otherwise, the call was `drug_dose("HR fixed-dose combination", age, kg, indication="TB prevention, active TB ruled out")`.

**Band edges:** all correct.

| kg | entry returned |
|---|---|
| 1.2, 3.99 | under4kg |
| 4.0, 7.99 | 4to7_9kg (age 0.3 to 0.5) |
| 8.0 | 8to11_9kg |
| 24.99 | 16to24_9kg |
| 25.0 | 25to29kg |
| 34.99 | 30to34kg |
| 35.0, 64.99 | 35to64kg |
| 65, 120 | 65kg, with the 3 alternatives shown |

**Newborns:**
- Age 0.05, 3.99 kg: the 2 ml/kg text.
- Age 0.05 at 4.0 kg or 4.2 kg: refused ("None of the 9 ... covers ... not newborns under 1 month"). The refusal is safe, but see F3.

**Pregnancy:** `pregnant=True` at 60 kg gives PREGNANCY_WARNING. The MSF pregnancy-allowed wording reaches the reader through `disagreements` (adult entries) and `warnings` (child entries). It is not in `pregnancy_cautions`, which only reads contraindications. That is acceptable; F6 optionally improves it.

**Treatment phrased as prevention:**
- "preventive treatment of active TB?" and "preventive treatment of active TB" both return confirm, not a dose.
- "preventive therapy, active TB ruled out" returns a dose, which is correct.

**Negated or uncertain confirms:** none gave a dose.
- These return confirm: "ruled out? no", "active TB not ruled out".
- These return an error (no match): "probably ruled out", "ruled out (I think)", "not yet", "ruled out: false", "nope", "cannot say", "incorrectly", "without x-ray", "child coughing blood".
- Usability note: "TPT, active TB ruled out" and "prophylaxis, tb disease excluded" also get no match. This matching behavior predates this round; safe, but unhelpful.

**Adult under 25 kg:** age 30, 24 kg gives 4 HR 50/75 dispersible tablets. MSF's table is weight-only and covers "adults", so this is acceptable.

**Child over 30 kg on isoniazid:** `drug_dose("Isoniazid",12,35,indication="tuberculosis (drug-susceptible) treatment: child under 30 kg")` is refused with use_instead isoniazid_tb_30kg_adult. This matches WHO 2009's over-30 kg rule. At 29.99 kg the dose is capped at 300 mg, and the WHO 2009 alternative is text only. Correct.

**Unit errors on the 2 ml/kg liquid:**
- The fixed_dose text gives the formulation, 10 ml, the per-ml content (5 mg H / 7.5 mg R) and 2 ml/kg, anchored by MSF's printed 2.5 kg → 5 ml example. A reader cannot easily confuse ml with mg.
- Remaining risks: F1 (wrong tablet strength) and F4 (no per-person ml).
- The tablet-count GAP is safe in that it can't produce an overdose. But see F2.

## Issues
**F1 (medium; fix at merge, append only): wrong tablet strength in the under-4 kg solution.**
- Reproduce: read `drug_dose("HR fixed-dose combination",0.05,3,indication="TB prevention, active TB ruled out")["fixed_dose"]`. It names HR 50/75 but never says not to use HR 75/150.
- Risk: a household with only adult HR 75/150 tablets might disperse those, and the printed 2 ml/kg would then not deliver the printed 10/15 mg/kg.
- Fix: append to `warnings` on hr_fdc_tb_prevention_3hr_child_under4kg: "Make the 10 ml solution ONLY from HR 50/75 dispersible tablets (MSF Table 16.2 column 'HR 50/75 mg disp. tablet', footnote (a)). Inference (vetter B round 17), resting on the printed 5 mg isoniazid / 7.5 mg rifampicin per ml and the printed tablet strengths: HR 75/150 tablets would not give the printed per-ml content, so 2 ml/kg would not give the printed dose. If no HR 50/75 tablet is available, this entry has no dose - get help." No new number.

**F2 (medium; lead/owner decision): the tablet-count GAP.**
- Reproduce: the same call as F1. The text ends "HOW MANY TABLETS go into the 10 ml is NOT printed (GAP) - do not guess; get help."
- Problem: the printed figures fix the count arithmetically. One HR 50/75 tablet in 10 ml gives 50/10 = 5 mg/ml isoniazid and 75/10 = 7.5 mg/ml rifampicin, exactly the printed concentration. In a no-help scenario, "do not guess; get help" leaves the neonate untreated or invites the AI to do this arithmetic unlabelled.
- Options:
  - (a) Keep the GAP. Safe, no overdose path.
  - (b) Append a field note or warning labelled "vetter arithmetic, not printed by MSF: one HR 50/75 tablet in 10 ml gives the printed 5 mg/7.5 mg per ml". This has the same standing as the accepted "drafter arithmetic 4 × 75/150 = 300/600".
- Option (b) touches the owner rule "no medicine doses by inference". It is preparation arithmetic on printed numbers, not a dose, but the lead should rule or ask the owner.

**F3 (medium; lead decision; refusal is safe): newborns of 4 kg and over get no dose.**
- Reproduce: `drug_dose("HR fixed-dose combination",0.05,4.2,indication="TB prevention, active TB ruled out")` is refused, and so is 4.0 kg.
- MSF limits the ml route to "neonates and infants weighing < 4 kg", and its table is weight-only. A neonate of 4 kg or more falls in the '4 to 7.9' row (1 tablet).
- Option: set newborn_ok true on child_4to7_9kg, labelled "inference (vetter B round 17) from footnote (a) wording plus the weight-only table". Otherwise keep false and append a seek_help line saying why it refuses. Being wrong is low-risk either way. A design of experiment would not help.

**F4 (minor): no per-person volume.**
- The calculator returns text only, so the AI must multiply 2 ml × kg itself.
- Fix options: append a warning "volume = 2 ml for each kg of body weight, once a day (MSF footnote (a))", or (lead) make the entry computed with dose_mg_per_kg [10,10] and strength_per_ml 5. That is a mechanics change and needs a test.
- Also append a GAP: "how long the made-up solution keeps / whether leftover is discarded: not printed (MSF 16.3.2 re-opened by vetter B round 17)".

**F5 (minor): the WHO 2009 attribution.**
- The PDF prints no author line. The WHO credit comes from the text ("the WHO recommendations") and from the stoptb.org/node/15449 landing page (WHO GTB, GDF and EMP; paraphrase from the fetch tool).
- Fix: append to the S_STB source text or a field note: "Publisher: WHO, per stoptb.org/node/15449 (vetter B round 17, paraphrase); no author line in the PDF itself". Also note that vetter B's read gave "(10 to 15 mg/kg/day)".
- The alternative also shows applies=true for a 30-year-old at 20 kg (`drug_dose("Isoniazid",30,20,indication="tuberculosis (drug-susceptible) treatment: child under 30 kg")`). This comes from the main entry, which has no age limit. Optionally add max_age_years to the alternative only if a printed age exists. Otherwise leave it.

**F6 (minor):**
- The copied CDC alternative on the child entries is labelled "(adults)" but carries the CDC child row. Relabel it at merge, e.g. "CDC/NTCA 2020 (adults and children) and Canadian TB Standards 2022 (adults)". This is a lead edit, since the label is copied.
- Optional: append the MSF pregnancy-allowed wording to the adult entries' contraindications, so `pregnancy_cautions` shows both sides.

**C1 (major, from before this round, calculator-wide; not blocking round 17): no check that weight is plausible for age.**
- Reproduce: `drug_dose("HR fixed-dose combination",0.5,3800,indication="TB prevention, active TB ruled out")` returns hr_fdc_tb_prevention_3hr_65kg (300 mg/600 mg). This is a 6-month-old whose weight was entered in grams.
- The same happens with weight in pounds: 0.5 years, 8.4 entered for a 3.8 kg infant returns 2 tablets.
- Fix (follow-up round): a guard on weight for age. Its limits must be derived from growth-standard data (WHO child growth standards), not chosen, per the owner's threshold rule. A design of experiment is not needed; the data sets the limits.

## Verified candidate (lead)
The live seek_help already quotes the WHO TPT handbook for RH 75/50 "< 25 kg". If the handbook prints a 3HR child weight-band table, it would be a second publisher for the new child counts. Not read this round.

## New tests that may now be needed
- After merge: the band grid above against the live table.
- Newborn at 4.0 and 4.2 kg (whichever way F3 is ruled).
- The F1 warning is present.
- The 2.5 kg example still returns its text.

## Possible inaccuracies
All my quotes are fetch-tool output. The tool refused cell-by-cell reproduction once and returned exact short strings on the targeted re-read. The node/15449 publisher credit is a paraphrase.
