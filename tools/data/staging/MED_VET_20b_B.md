# Medicine round 20b: VETTER B (independent, 2026-12-24)

Scope: code and calculator safety, a re-open of 5 sources, and a check that nothing was dropped. Not coordinated with vetter A. The live table was not touched and `--merge` was not run.
Web: 5 searches and 8 fetches (budget 6 / 8). Every domain was grepped in cards/approved_sites.txt before fetching (medicalguidelines.msf.org, nhs.uk, merckmanuals.com). Every URL was fetched exactly as the search returned it. No curl, and no query-string PDFs. The fetch tool returns a model answer; the quotes below are the exact strings it returned.

## Code checks (harness: /home/claude/scratch/vet20bB/, patch applied to a COPY of the table)
- `check()` gives no errors. `live_changes` is empty. 27 list items are appended. The live sha256 7b366b2f… is unchanged before and after.
- The 9 round-20b tests pass. The live suite passes (466). On a copy of tools/ with the patched table, the suite passes (457) without test_round20b_build. That test needs the pre-merge base by design; once a backup was simulated, all 9 pass.
- `--calc-run` reproduces the stored round20b_calc_run.txt exactly.
- The merge writes in the same format as the live file (indent 2 plus a newline, so the diff is clean). A second merge is refused.
- Adversarial inputs: weight 0 or negative, NaN, a missing age, and "25kg" are all refused. 7000 kg and 30000 kg are gated with no dose. 66 kg at age 10 is gated, then accepted once confirmed. pregnant="yes" (a string) is not treated as True, which is the safe way round.
- Band edges: 0.08 is refused and 0.083 is covered. 17.99 and 17.995 go to the child entry and 18 to the adult one. Silver sulfadiazine refuses 0.16 and covers 0.167. Newborns are refused on every new entry. The metronidazole child caps fire at 1500 and 500 mg.
- Name routing: "penicillin" gives no entry. "penicillin v" + wound gives no entry. "penicillin g" + wound asks the caller to choose prophylaxis or treatment. "metronidazole" + "infection" or "wound" asks the caller to choose. "infected wound" gives no entry. Tetanus is unchanged.

## REQUIRED fixes
**B1: The suppression entries are returned when someone asks for kidney-infection treatment.** `cefalexin` or `nitrofurantoin` with "kidney infection", "pyelonephritis" or even "pyelonephritis treatment" returns `*_pyelonephritis_suppression_pregnancy` (100 mg / 250-500 mg "daily"). This happens for a 30-year-old with pregnant=False or None, and for a 14-year-old. No other cefalexin or nitrofurantoin entry has this use, so the suppression dose looks like the treatment answer.
- Fix: set `pregnancy_only: true`. The calculator's message already says "pregnant or has just given birth", which covers the postpartum weeks; say so in a field note.
- Add a `confirm_condition`. Its question: has a kidney infection in this pregnancy already finished its full treatment course, and is this to stop it coming back? Keywords should not be the use text.
- Add `excluded_if_any_word` ["treatment", "treat", "treating"].
- Add tests for the 4 calls above.

**B2: Oxytocin "labour" returns the second-twin infusion.** `oxytocin`, "labour", pregnant=True gives `oxytocin_labour_second_twin`, which raises the rate by 5 drops every 5 minutes. "no second twin" also returns it, because indication matching has no negation guard.
- Fix: add a `confirm_condition` to the twin entry. Use MSF's row wording "No contractions 15 minutes after the birth of first twin" and "Verify that presentation is vertical (not transverse)." as the question. This also brings the negation guard.
- Add `excluded_if_any_word` (for example induction, augmentation, bleeding, haemorrhage).
- Tests: "labour" and "no second twin" must not return a twin dose. "second twin" must still route correctly after confirmation.

**B3: The quotes from the NHS "common questions" page could not be found.** The URL now serves a page marked "Page last reviewed: 14 October 2026" / "Next review due: 14 October 2029". In 2 fetches with different prompts it has no blue or red card, no "3 weeks" and no "40mg". Its only lines are:
- "Depending on your condition and how long you need to take prednisolone for, you may be given a card to carry with you."
- "They're more likely if you're taking a high dose or you've been taking it for more than 2 weeks." (serious side effects)

The NHS index page shows modified_time 9 Oct 2026.

Fix (never delete):
- Mark the steroid-card warning, the blue-card half of the disagreement, and S_NHS_CQ's quote as [unverified: not on the page as re-opened 2026-12-24 (reviewed 14 Oct 2026)].
- The field-note claim "The 3-week threshold now has two publishers (MSF, NHS)" fails. The "how and when" page says "more than a few weeks", not 3 weeks. Reword it.
- Add the current NHS lines above as a new source dated today.
- Add a disagreement covering 3 different uses: NHS 2 weeks (serious side effects), MSF 3 weeks (taper), NHS "more than a few weeks" / "more than 40mg daily" (withdrawal).
- The "how and when" quotes WERE confirmed word for word: "more than a few weeks", "or you take more than 40mg daily.", "reduce your dose gradually over several weeks", and the 4 symptoms. Note, though, that the fetch served a stored copy retrieved 2026-10-21 (reviewed 24 Feb 2022), so this page may also have changed.

**B4: Merck's nitrofurantoin limits are incomplete.** The full wording is "contraindicated in pregnant patients at term, during labor and delivery, or when the onset of labor is imminent". The draft leaves out "during labor and delivery". Add that, and also add these sourced lines word for word:
- "Pregnant women with G6PD (glucose-6-phosphate dehydrogenase) deficiency should not take nitrofurantoin."
- "Incidence of neonatal jaundice is increased when pregnant women take nitrofurantoin during the last 30 days of pregnancy."

Add the trigger sentence to both suppression entries: "Women who have pyelonephritis or have had more than one UTI may require suppressive therapy". The "hemolytic anemia in the neonate" clause did not come back in my fetch because quotes were capped; it is not contradicted.

**B5: A field note on the pyelonephritis patches is wrong.** The P4-P6 note says "Merck prints no drug names for the IV/oral course on the quoted lines". The page does name the IV options. My fetch returned them as paraphrase only: ampicillin with gentamicin, ceftriaxone, cefepime, and aztreonam for beta-lactam allergy. Reword the note to say they are named but not yet quoted, and quote them next round. Add no doses.

**B6: Fill two oxytocin gaps from MSF 7.4.**
- Replace the "stop sentence partly paraphrase" warning with the full sentence: "In the event of foetal distress, uterine hyperkinesia (more than 5 contractions in 10 minutes) or uterine hypertony (absence of uterine relaxation): stop the oxytocin."
- Replace the high-risk GAP with the 7.4.4 list: "Prior single low transverse caesarean section." "Grand multiparity (5 deliveries or more)." "Overdistended uterus." "These factors increase the risk of uterine rupture."
- Whether MSF counts a twin pregnancy as an "overdistended uterus" was not read. Keep that as a GAP: no inference to a rate.
- The full induction line ends "…every 30 minutes, until contractions are effective". Use the full line.

## Sources confirmed word for word (no change needed)
- **MSF Burns ("Last updated: August 2022"):** the 1 + 4 dilution, the 3-5 mm layer except eyelids and lips, "every 48 hours" / "Daily…perineum", "2 months and over" / "Not to be applied to children under 2 months." Pregnancy is not mentioned.
- **MSF Acute diarrhoea:** both zinc lines.
- **Merck:** "…given oral antibiotics to complete a 14-day course.", "for the remainder of pregnancy and continuing until 4 to 6 weeks postpartum", and "Full Review: Jul 2024" / "Last updated: Jul 2026".
- **MSF 7.4:** all 7 contraindications as drafted.

## Completeness and labelling
- Every chosen number is labelled: the age bands 0.083 / 17.99 / 18, the metronidazole child caps, min_age 12, newborn_ok false, not-pregnancy_only (B1 changes this), and 0.167 arithmetic. The "design of experiment would not help" note is present.
- The dropped WHO child penicillin-G treatment line is kept as a GAP, with its quote, in benzylpenicillin_wound_infection_adult field_notes. Nothing sourced is lost there.
- The only missing sourced items are the ones listed in B3, B4 and B6.

## OPTIONAL
- **O1:** The new pregnancy_only entries have no minimum age. pregnant=True at age 5 returns the twin oxytocin entry, and at 0.5 years returns VariZIG; the live oxytocin entries behave the same. The calculator has no sex input, so a male flagged pregnant cannot be caught. That is a tool-level limit, not this round's. If wanted, use the library convention of min_age 12 (from cefalexin_cystitis_pregnancy), labelled as chosen.
- **O2:** At exactly 0.5 years, both 10 mg alternatives (WHO and MSF) show applies=True next to the 20 mg main dose, because the alternatives' max_age 0.5 includes 0.5. The live WHO alternative already does this. Lead decides.
- **O3:** The zinc disagreement says "WHO/UNICEF 10-14 days (main)" and also "neither ranked". Reword "main" to "in the duration field".
- **O4:** benzylpenicillin "wound infection" at 17.995 shows "(person is 18)", from display rounding in the existing `_fmt`. A child penicillin-treatment request gets only the adult entry's refusal. Add a seek_help line on the adult entry: "child: WHO child line not in the table (GAP); see metronidazole_wound_infection_child".
- **O5:** "metronidazole" + "prophylaxis" with no wound named returns the wound 1500 mg IV entry for an adult. The risk is low because the indication names the wound; lead decides whether to require "wound".
- **O6:** Not done, so as not to add names from writer knowledge without approval:
  - Add "betadine" to povidone iodine's alternative names, labelled as writer knowledge.
  - Add the MSF lines "Clean the burn with povidone iodine scrub solution" (this sources the "(scrub)" in strengths) and "Local infection, in the absence of signs of systemic infection, requires topical treatment with silver sulfadiazine."
- **O7:** Merck suppression "daily": my fetch paraphrased it as "once daily", not word for word. The GAP on doses a day stays until someone gets an exact quote.
- **O8:** Silver sulfadiazine min_age 0.167 refuses a baby on the exact day they turn 2 months (0.1667 years). That errs on the safe side; leave it.
