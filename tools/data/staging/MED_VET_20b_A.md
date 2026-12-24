# Medicine round 20b: VETTER A (independent), 2026-12-24

Scope: MED_DRAFT_20b.md, round20b_draft.json (= round20b_final_patch.json, byte-identical), round20b_build.py, round20b_merge.py. Live drug_doses.json not touched (sha256 7b366b2f... unchanged); --merge not run.
Checks run: `round20b_build.py --validate-only` (no errors, 27 appended items, 0 live values changed); `pytest test_round20b_build.py` (9 passed); round20b_calc_run.txt cases plus 63 adversarial calls on a temp table (scripts kept outside the repo).
Web: 6 searches and 7 fetches (budget 6 / 8). Every domain was grepped in cards/approved_sites.txt before fetching. Every URL was fetched exactly as the search returned it. No query-string PDF and no curl.
Quote caveat: the fetch tool gives a model answer. The text in quotes below is what it returned as verbatim. Where it said it was paraphrasing, that is marked.

Pages re-opened:
- [MSF-oxy] https://medicalguidelines.msf.org/en/viewport/ONC/english/7-4-the-use-of-oxytocin-during-labour-51417519.html
- [MSF-twin] https://medicalguidelines.msf.org/viewport/ONC/english/6-2-twin-pregnancy-51417219.html (new; same publisher)
- [WHO-PPH] https://cdn.who.int/media/docs/default-source/integrated-health-services-%28ihs%29/csy/pph-quick-card.pdf (already a source on oxytocin_pph_prevention)
- [MSF-burn] https://medicalguidelines.msf.org/en/viewport/CG/english/burns-18482397.html (the fetch said it returned **paraphrase**; the numbers match)
- [CDC] https://www.cdc.gov/mmwr/preview/mmwrhtml/mm6228a4.htm
- [WHO-wound] https://www.who.int/docs/default-source/documents/publications/prevention-and-management-of-wound-infection.pdf
- [Merck] https://www.merckmanuals.com/professional/gynecology-and-obstetrics/approach-to-the-pregnant-woman-and-prenatal-care/urinary-tract-infection-in-pregnancy

Not re-opened (lower risk, budget): the NHS prednisolone pages and MSF Acute diarrhoea (zinc). Their numbers agree with what the live entries already hold.

Numbers confirmed against the pages: oxytocin dilution 5 IU/500 ml or 10 IU/1 L, 10 milliunits/ml, start 5 drops/min, +5 drops/min every 30 min, average 20 drops/min, maximum 60 drops/min, high-risk maximum 30 drops/min = 15 milliunits/min, twin row "+5 drops every 5 minutes", 15 minutes after the first twin, hyperkinesia "more than 5 contractions in 10 minutes". Povidone iodine 7.5% at 1 + 4; silver sulfadiazine 3-5 mm, 48 h / daily, 2 months; "Last updated: August 2022". VariZIG 125 IU/10 kg, maximum 625 IU (five vials), minimum 62.5 IU for 2.0 kg or less, 10 days. WHO PenG 8-12 million IU / 200,000 IU/kg, metronidazole 1,500 mg over 30 min / 20 mg/kg, > 6 hours, PenG 1-5 MIU every 6 h, metronidazole 500 mg every 8 h over 20 min / 7.5 mg/kg every 8 h, 5-7 days, after 2 days Penicillin V 2 tablets every 6 h. Merck cephalexin 250-500 mg, nitrofurantoin 100 mg, 14-day course, 4-6 weeks postpartum, Jul 2024 / Jul 2026.
The child PenG treatment line really is printed "CHILD: IV 100mg/kg daily divided doses (with higher doses in severe infections)," [WHO-wound], so the drafter was right to drop it.

## REQUIRED fixes

**R1. Calculator safety: a suppression regimen is returned for an ACTIVE kidney infection.** These calls on the draft table returned the low-dose suppression entry as the answer:
- `drug_dose("cefalexin", 30, 70, "pyelonephritis", pregnant=None)` gave cefalexin_pyelonephritis_suppression_pregnancy ("250 to 500 mg by mouth daily").
- `"kidney infection"` with pregnant=True gave the same entry.
- `drug_dose("nitrofurantoin", 30, 70, "kidney infection", True)` and `"after kidney infection"` with pregnant=False gave the nitrofurantoin suppression entry (100 mg daily), for a non-pregnant person too.

Merck says acute pyelonephritis in pregnancy is "treated initially with intravenous antibiotics, including one of the following: ampicillin and gentamicin; ceftriaxone; cefepime; or aztreonam (for patients with beta-lactam allergy)." [Merck]
Fix, applied to both suppression entries:
- (a) Add `confirm_condition`: keywords ["suppress", "prevent"], plus a question saying this is suppression AFTER the 14-day course is finished, not treatment of an active infection, with that Merck IV sentence.
- (b) Set `pregnancy_only: true` (see C3).

I prototyped (a)+(b) on a temp copy: `check()` gives no errors, and all of the calls above now return `confirm`. The entry id still returns the dose.
Also add a first warning: "NOT treatment of an active kidney infection."
Optional: rename the main use to "suppression after kidney infection (pyelonephritis) in pregnancy", so that "pyelonephritis suppression" matches by word (today it returns "no vetted entry", which fails safe).

**R2. The Merck nitrofurantoin quote is truncated and drops a condition.** The page reads: "contraindicated in pregnant patients at term, during labor and delivery, or when the onset of labor is imminent because hemolytic anemia in the neonate is possible." [Merck]
The draft cuts out "during labor and delivery". Fix it in the nitrofurantoin suppression contraindication and in the Merck source quote on all 3 pyelonephritis patches.

**R3. The Merck trigger and wording for suppression are incomplete.** The page reads: "Women who have pyelonephritis or have had more than one UTI may require suppressive therapy, usually with cephalexin (250 to 500 mg orally) or nitrofurantoin (100 mg orally) daily for the remainder of pregnancy and continuing until 4 to 6 weeks postpartum." [Merck]
Fix:
- Add "may require", "usually" and "or have had more than one UTI" to the fixed_dose and indication of both entries.
- Keep the "after kidney infection" label, and add the second trigger as a different use, labelled.
- The draft quote stitches fragments together; replace it with this full sentence.

**R4. Oxytocin twin wait time: same publisher, two figures; show both (owner rule).** The 7.4 twin row says "No contractions 15 minutes after the birth of first twin." [MSF-oxy] MSF 6.2 says "If contractions have not resumed after 15 to 30 minutes, administer an escalating-dose oxytocin infusion" and "Usually 15 minutes; should not exceed 30 minutes." [MSF-twin]
Add 6.2 as a source on oxytocin_labour_second_twin, and add a disagreement giving both figures, neither ranked. Same use and same quantity; the stricter reading is 15 minutes. The entry stays Provisional (one publisher).

**R5. Oxytocin twin maximum: the "no maximum" framing needs the printed cross-reference.** The twin row says "As for labour induction, but increase more rapidly: by 5 drops every 5 minutes", and the induction row says "Do not exceed 60 drops/minute." [MSF-oxy]
Add an **inference** line ("twin row says 'As for labour induction', so the induction ceiling of 60 drops/minute applies; inference from the two printed lines, no new number"). Keep the 30 drops/min high-risk figure as a different group.
As drafted, the entry tells the reader that this use prints no ceiling while the rate rises every 5 minutes.

**R6. Oxytocin stop sentence: now read in full; drop the "paraphrase - vetters re-open" mark.** The page reads: "In the event of foetal distress, uterine hyperkinesia (more than 5 contractions in 10 minutes) or uterine hypertony (absence of uterine relaxation): stop the oxytocin." [MSF-oxy] Use this in the twin entry warning and the source quotes.
Also fill the GAP "which women MSF counts as high-risk" with the listed items: "Prior single low transverse caesarean section.", "Grand multiparity (5 deliveries or more).", "Overdistended uterus." [MSF-oxy]

**R7. WHO prophylaxis indications: replace the paraphrase with the printed list.** The page reads: "contaminated wounds, penetrating wounds, abdominal trauma, compound fractures, lacerations greater than 5 cm, wounds with devitalized tissue, high risk anatomical sites such as hand or foot. etc." [WHO-wound]
Fix it on all 4 prophylaxis entries and drop the "list returned as paraphrase - vetters re-open" text.

**R8. VariZIG minimum-dose sentence is cut mid-sentence.** The full sentence is: "The minimum dose is 62.5 IU (0.5 vial) for patients weighing ≤2.0 kg and 125 IU (one vial) for patients weighing 2.1–10.0 kg." [CDC]
Owner rule: keep every sourced figure, so quote the whole sentence (it is still labelled as for small patients, a different use).
Also add "VariZIG is supplied in 125-IU vials and should be administered intramuscularly as directed by the manufacturer." [CDC]

## OPTIONAL fixes

**O1. Second twin warning on oxytocin_pph_prevention / _treatment.** MSF 6.2 is firmer: "Never administer oxytocin for active management of the third stage of labour before the second twin is delivered." [MSF-twin] Add it next to the 7.4 line "Verify that there is no second twin." [MSF-oxy]
WHO-PPH has no twin check: asked directly, the fetch said "The card has no sentence about checking for, excluding, or ruling out a second baby or twin before giving oxytocin". So this warning has one publisher, on two MSF pages.

**O2. Oxytocin drops.** Keep "drop factor not printed". Add the printed equivalence "maximum infusion rate of 30 drops/minute for 5 IU in 500 ml (i.e. 15 milli-units per minute)" [MSF-oxy] as the only link between drops and milliunits. Do not derive a drops-per-ml number (it would be a new number).
Also add the induction target "until contractions are effective (3 to 4 contractions of more than 40 seconds in 10 minutes)." [MSF-oxy]

**O3. A possible inference on the twin ceiling, for vetter B or the lead.** 7.4.4 lists "Overdistended uterus." as high-risk (30 drops/min). 6.2 speaks of "the now too large uterus" [MSF-twin]. Whether a twin uterus counts under 7.4.4 is not printed. I would carry both lines side by side without concluding.

**O4. VariZIG.** Fill the immunity GAP with the footnote opening only: "Evidence of immunity to varicella includes 1) documentation of age-appropriate vaccination with varicella vaccine." [CDC] The rest of the footnote came back as paraphrase, so re-open it before adding more.
Also add the CDC timing line in full: "CDC recommends administration of VariZIG as soon as possible after exposure to the varicella-zoster virus and within 10 days."
And add "Antiviral therapy should be instituted immediately if signs or symptoms of varicella occur." [CDC] (no dose).

**O5. WHO IV/IM line, full condition.** "If infection is present or likely, administer antibiotics via intravenous and not intramuscular route." [WHO-wound]

**O6. Merck follow-up.** The page says urine should be cultured monthly after pyelonephritis treatment. This came back as paraphrase only, so re-open it before adding.

**O7. Silver sulfadiazine.** The fetch returned paraphrase this time (the numbers match). Only "Not to be applied to children under 2 months." came back verbatim [MSF-burn].
The paraphrase also says the minor-burns section offers petrolatum gauze as the alternative. Re-open that before adding it as the under-2-months option.
The IFRC/Hesperian lead was not checked.

**O8. Calculator display (lead or tools).** Age 0.166 shows "Not covered under age 0.17 years (person is 0.17)". The refusal is correct, but the rounding reads as a contradiction.

**O9. Tests.** `test_stored_files_equal_build` asserts FINAL == DRAFT (pre-vet). The merger must regenerate or relax it once the fixes are applied. Add calculator tests for R1 (cefalexin/nitrofurantoin "pyelonephritis" or "kidney infection" must not return a dose).

## Rulings on the drafter's chosen numbers (all chosen, not read; a design of experiment would not help any of them)

- **C1. WHO "ADULT"/"CHILD" mapped to 18+ and 1 month-17.99. Accept, keep labelled as chosen.** WHO Protocol 3 does not define CHILD. The only age cut on the page is in the tetanus section ("ADULT and CHILDREN over 10 years" / "CHILDREN under 10 years", a different use) [WHO-wound], so it should not be borrowed.
  - The edges tested clean: 17.995 is covered by the child entry, 18 by the adult entry, and age 0.05 is refused.
- **C2. Child metronidazole caps of 1500 mg (prophylaxis) and 500 mg (treatment), using WHO's printed adult doses. Accept as chosen.** They only lower the dose, and the arithmetic shows when the cap applies (17 y / 100 kg gives 2000 mg, capped at 1500; 17 y / 120 kg gives 900 mg, capped at 500).
- **C3. Suppression min age 12, and not pregnancy_only. Min age 12: accept as chosen** (library convention). **Not pregnancy_only: reject. Set it to true** (part of R1).
  - The calculator's pregnancy_only refusal already reads "pregnancy, labour or just after giving birth ... (pregnant=True)", which covers the 4-6 weeks postpartum.
  - Without it, a non-pregnant 14-year-old or 30-year-old got nitrofurantoin suppression.
- **C4. Povidone iodine refused for newborns. Accept as chosen (conservative).** MSF prints no age, pregnancy rule or contraindication for it [MSF-burn, paraphrase]. Keep the GAP note.
  - Silver sulfadiazine min_age 0.167 is the printed 2 months written in years (arithmetic, not chosen). Correct.
- **C5. A warning added to the Verified oxytocin_pph_prevention entry.**
  - The warning adds no dose and no limit. It only narrows when to give the drug, so the Verified dose basis is unchanged.
  - Downgrading an entry for adding a sourced safety line would push writers to leave such lines out.
  - Ruling: **keep Verified**, but tag the line "single publisher (MSF ONC 7.4 and 6.2); not part of the Verified basis". The second source cannot come from WHO-PPH (checked, no such sentence).
  - If the lead reads "status = weakest critical fact" as covering preconditions, the alternative is Provisional. I recommend against that.
- **VariZIG has no min age.** pregnancy_only already gates it. A 0.5-year-old with pregnant=True still gets the text. Optional: min_age 12 (chosen, library convention).

## Calculator gates (round20b_calc_run.txt plus adversarial calls)

Safe: pregnancy flags on oxytocin twin and VariZIG (None or False is refused); pounds entered as kg and weight edges (154 kg adult, and 55 kg or 2.5 kg at age 8, give "CHECK THE WEIGHT - NO DOSE"); missing or blank age ("must be numbers"); negative weight; silver sulfadiazine under 2 months; povidone iodine for newborns; child PenG treatment ("Not covered under age 18"); "labour induction" and "induction" for oxytocin ("no vetted entry").
Unsafe: only R1.
Fails safe but awkward: "wound prophylaxis" and "pyelonephritis suppression" return "no vetted entry" (optional rewording of the main use).

No controlled substances in the draft; the benzodiazepine items are excluded.
