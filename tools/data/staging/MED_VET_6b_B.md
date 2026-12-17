# MED_VET_6b_B: vetter B (second, independent) for round6b
2026-12-17. Backup: `round6b.before_vetB.json`. Edit script: `/home/claude/scratch/vet6bB_scripts/edit.py`; change log `/home/claude/scratch/vet6bB/log.psv` (22 changes). Calculator run: `MED_VET_6b_B_calc_run.txt` (8 profiles incl. 3 y 14 kg).

**Status: 2 Verified / 34 Provisional / 0 Unverified** (unchanged). Verified: vitamin_a_routine_6to11m, _12to59m (WHO NLIS + MSF, both re-opened, agree). Every other entry rests on one publisher (MSF books count as one), one FDA label, one NHS page, or MSF vs FDA disagreeing (lidocaine).

**Fetching.** All 20 source URLs re-opened before reading vetter A's report: 26 fetches (6 follow-ups on the same URLs), 0 WebSearches. Domains grepped in `cards/approved_sites.txt` (medicalguidelines.msf.org, who.int, nhs.uk, dailymed.nlm.nih.gov). Re-reads are fetch-tool output (verbatim fragments + paraphrase; several from stored copies).

**Checks.** Merged temp copy (live 247 + 36) at `/home/claude/scratch/vet6bB/data`: validate() 0 errors, 0 duplicate ids. `pytest -q homestead_tools`: 38 passed on live and on the merged copy. `drug_doses.json` and other staging files not touched.

## Errors fixed (worst first)
1. **ringer_lactate_burns** — the formula was open to a per-hour misreading. Rewritten: RL 2 ml/kg × %BSA is the **total** for 0-8 h, then another 2 ml/kg × %BSA for 8-24 h. Under-12s also get maintenance at an **hourly** rate ("per hour x 8 h" / "x 16 h"). The maintenance clause is quoted exactly, including "(over 20 kg, up to 30 kg)", which is printed (seen twice). Also added: "20 ml/kg during the first hour, even if the patient is stable" and "This formula provides a guide only…".
2. **epinephrine_nebulised_stridor** — fixed_dose said MSF printed "1 mg/ml". The nebulisation line prints no concentration. 0.5 ml/kg is now labelled as arithmetic.
3. **haloperidol_delirium_adult** — "max. 5 mg" now shows all three readings: (a) per 24 h, held in max_daily as an interpretation; (b) per additional dose; (c) course total. The page is truly ambiguous; its older-patient line does print "daily".
4. **ReSoMal** — added Plan B "Assess after 2 hours (clinical evaluation and weight)", "Assess every 2 hours", the step to Plan C ("If no improvement after 2 to 4 hours…"), Plan C "Assess after 1 hour", and NGT route.
5. **Three [unverified] marks resolved:**
   - The paracetamol SAM line is printed verbatim ("classic signs of infection, such as fever, may be absent").
   - Valproate "only if others fail": printed, but **only for women/girls of childbearing age** ("after confirmation that other ASMs are ineffective or poorly tolerated"). Scoped accordingly.
   - Valproate "highest risk of malformations": present as a tool paraphrase and labelled so.
6. **Additions from pages:**
   - BP in pregnancy: the severe pre-eclampsia control range "DBP between 90 and 100 mmHg and SBP between 130 and 150 mmHg" is shown beside the ~140/90 objective, and the line "avoid ketamine".
   - Valproate: the MSF choice-of-medicine table (paraphrase).
   - Lidocaine: the FDA paediatric figures apply "For children over 3 years…"; digital block gets the FDA end-artery warning ("digits, nose, external ear, or penis").
   - Naloxone: the neonate 0.01 mg/kg is printed under opioid-induced depression, and no child repeat interval is printed for overdose.
   - Calcium: "Do not use in prolonged treatment if plasma-calcium levels cannot be monitored."

## Checked and matches
These were checked against the re-read and match:
- Vitamin A ×3: doses, table, drops.
- Hydralazine: bolus and infusion.
- Labetalol IV: 20/20/40/80 mg, 10 min apart, 300 mg total, nothing past 80.
- Oral labetalol: max 2.4 g daily, given in 3 doses if higher.
- Methyldopa: max 3 g daily.
- Calcium: 0.5 ml/kg (max 10 ml), 10 ml slow IV over at least 5 min, never IM/SC.
- Chlorhexidine: 3 g once daily for 7 days; omphalitis 3 times daily.
- All RL shock volumes and age bands. The haemorrhagic and anaphylactic child/adult boundary is not printed. The adult hypovolaemic "up to 70 ml/kg over 2.5 h" is a paraphrase.
- Hydrocortisone: once or twice a day, fingertip unit, 7 days, 10 years and over.
- Naloxone: 0.4-2 mg, 2-3 min, 10 mg; 0.01 then 0.1 mg/kg.
- Valproate: oral doses, max 600 mg twice daily and 2.5 g daily, SE loading.
- Levetiracetam: all bands, max 21 / 30 mg/kg twice daily and 1.5 g twice daily, loading and maintenance.
- Haloperidol: oral and agitation doses, biperiden, decanoate equivalents, fluphenazine.
- Pyridoxine: 5/10 mg; 50 mg / 50 mg 3 times daily.
- Lidocaine caps: FDA 4.5 mg/kg + 300 mg; MSF child 5 mg/kg per injection + adult 200 mg. All four appear; stricter (4.5 mg/kg, 200 mg) labelled, same use.

**Not re-checked by B (vetter A's read stands):**
- Hydrocortisone extra warnings (dressing, flammability, withdrawal, swallowing).
- Calcium mmol/mEq conversion.
- Naloxone 2 mg/2 ml strength and cardiac caution.
- Haloperidol interaction list.
- Shock-page furosemide overload steps.

**Pregnancy.**
- pregnancy_only is set on the 4 BP medicines. A non-pregnant adult is refused; pregnant=True is dosed.
- avoid_in_pregnancy is set on both valproate entries, worded "VPA must not be prescribed in pregnant women and girls.", plus Seizures: "in women and girls who are or may become pregnant". The PREGNANCY WARNING appears in the run.
- No other opened page says avoid.

## Disagreements with vetter A and resolution
| Item | A | B | Resolution |
|---|---|---|---|
| Valproate "only if others fail" | not seen, [unverified] | printed, scoped to women/girls of childbearing age | B (verbatim fragments) |
| Valproate malformation risk | not seen | seen as paraphrase | kept, labelled paraphrase |
| Paracetamol SAM "fever may be absent" | not surfaced | verbatim | resolved |
| Burns "(over 20 kg, up to 30 kg)" | unclear | printed in footnote (2 reads) | kept verbatim; no under-12 rate printed above 30 kg (GAP) |
| Haloperidol 5 mg | per-day interpretation, 2 readings | 3 readings | 3 shown; max_daily 5 kept as labelled interpretation |
| Nebulised epi "1 mg/ml" | matched | not printed in that line | relabelled arithmetic |
| Newborns: calcium <20 kg, pyridoxine | refused | refused | agree. Calcium: newborns are named only on the hypocalcaemia line (a different use). Pyridoxine: no neonate wording; "Child under 5 kg" has no age floor. A page that names newborns (e.g. WHO TB infant guidance) is the next step. |
| Naloxone 18-y split | writer adaptation | no printed split | stays a labelled writer adaptation |

## Ready to merge
**Yes for all 36.**

Caveats for the merger:
- Calculator display says "a day" / "in 24 hours" for per-procedure lidocaine caps and for repeatable single doses (haloperidol agitation "5 mg x 1 doses a day", naloxone, nebulised epinephrine). This is the known display limit, and the text fields state the true meaning.

## New tests that may now be needed
- Burns: assert that fixed_dose contains "TOTAL" and "per hour", so the wording cannot drift back to an ambiguous form.
- Calculator: a frequency of "repeat after N minutes" should not be shown as "x 1 doses a day".
- Pyridoxine and calcium refuse newborns. Pyridoxine doses a 0.1 y 4 kg infant.

## Possible inaccuracies relied on
- Every re-read is a tool summary. "Reduce ReSoMal to 10 ml/kg/hour until the signs of dehydration and/or weight loss [resolve]": the last word is vetter wording, because the fragment was cut.
- "TOTAL for the period" (burns) is a reading of the table layout. It is backed by the same page's "3 ml/kg x % BSA for the first 8 hours".
- Several reads came from stored copies (Sep-Nov 2026).
- These are book-keeping numbers: 4.99 / 0.499 / 0.99 / 0.08 age edges, 17.99/18 naloxone, calcium 50 mg/kg (arithmetic).

No sites need approval. No opioids or controlled substances (naloxone is not controlled).
