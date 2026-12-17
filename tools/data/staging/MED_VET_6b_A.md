# MED_VET_6b_A: vetter A (first of two) for round6b
2026-12-17. Backup: `round6b.before_vetA.json`. Edit script: `/home/claude/scratch/vet6b/edit.py` (scratch; per-change log `/home/claude/scratch/vet6b/log.psv`, 47 lines). Calculator run: `MED_VET_6b_A_calc_run.txt`.

**Status: 2 Verified / 34 Provisional / 0 Unverified** (unchanged from the writer). Verified: vitamin_a_routine_6to11m and _12to59m (WHO NLIS + MSF, both re-opened, figures agree).

**Fetching.** All 20 source URLs re-opened (23 fetches incl. 3 follow-ups on the same URLs); 0 WebSearches used. Every domain grepped in `cards/approved_sites.txt` (medicalguidelines.msf.org, who.int, nhs.uk, dailymed.nlm.nih.gov). URLs fetched as held in the entries (originally returned by the writer's searches). The pyridoxine URL question from the writer: same approved domain, page opened; left in. Re-reads are fetch-tool output (quoted fragments + paraphrase, several from stored copies), not raw page text; quotes are tagged that way.

**Checks.** Merged temp copy (live 247 + 36) at `/home/claude/scratch/vet6b/data`: validate() 0 errors, 0 duplicate ids. `pytest -q homestead_tools`: 38 passed on live and on the merged copy. `drug_doses.json` and other staging files not touched.

**Pregnancy flags.** `pregnancy_only` on the 4 BP medicines (confirmed refused at pregnant=None, dosed at pregnant=True). `avoid_in_pregnancy` on both valproate entries with MSF wording "VPA must not be prescribed in pregnant women and girls." (PREGNANCY WARNING shown in run). No other opened page says avoid: haloperidol = lowest effective dose; hydrocortisone = check with pharmacist; calcium, pyridoxine, lidocaine, hydralazine (breastfeeding) = "no contra-indication".

## Errors fixed (worst first)
1. **SAM entries had no age range** (adult got 700 mg paracetamol). MSF prints "children 6 to 59 months only": paracetamol/ORS/ReSoMal now 0.5-4.99 y, albendazole 1-4.99 y (4.99 = vetter arithmetic for 59 months).
2. **Lidocaine (owner rule).** FDA 300 mg / 4.5 mg/kg and MSF child 5 mg/kg + adult 200 mg added as alternative records; main keeps stricter 4.5 mg/kg + 200 mg, labelled stricter, same use. FDA label **re-opened** (drafter had carried it unopened). Added: MSF caps are "per injection", FDA figures are for plain lidocaine, FDA dental table 2% 1-5 mL = 20-100 mg, amide-class hypersensitivity.
3. **haloperidol_delirium:** "maximum 5 mg a day" not printed; MSF says "every 4 hours (max. 5 mg) for 7 days max." Exact text now; max_daily 5 kept as a labelled interpretation, with both readings stated.
4. **labetalol IV escalation:** printed sequence is 20, another 20, then 40, then 80 mg (10 min apart), nothing beyond 80, 300 mg total.
5. **ReSoMal:** unprinted "if tolerated" removed; "reassess after 2 h" and Plan C *with* circulatory impairment (ceftriaxone 80 mg/kg + G5%-RL 10 ml/kg/h × 2 h; transfuse) added as a different use.
6. **Own-knowledge text removed or replaced with sourced wording:** naloxone "rescue breaths"; hydrocortisone "0.5% and 1%" strengths and "looks infected"; danger-sign lists in hydralazine, stridor, chlorhexidine, valproate (liver), haloperidol (NMS symptoms), haemorrhagic shock (tourniquet).
7. **Valproate:** pregnancy lines set to MSF exact quotes. The drafter's "use only if other medicines fail" and "highest risk of malformations" were not seen on re-read and are marked [unverified]. SE loading max rate 6 mg/kg/min added.
8. **Burns:** confirmed 2 ml/kg × %BSA in EACH of 0-8 h and 8-24 h. Added initial RL 20 ml/kg in the first hour, maintenance 4/2/1 ml/kg/h, full severe-burn and catheter criteria, and the electrical BP target.
9. **Levetiracetam:** titration steps added (drafter GAP closed). **Labetalol oral / methyldopa:** step sizes added. **Naloxone:** hypersensitivity contraindication, cardiac caution, opioid-dependent-mother caution. **Calcium:** adverse effects; "digoxin" labelled as writer example. **Pyridoxine:** MSF remark (under 5 y and HIV-infected children on isoniazid). **Hydrocortisone:** pregnancy/breastfeeding, swallowing. **BP-in-pregnancy:** two MSF wordings for RL in hypotension (≥90 vs 90-100 mmHg), both shown.

Figures that matched the re-read without change: vitamin A ×3, hydralazine bolus/infusion, calcium doses, chlorhexidine, all RL shock volumes, nebulised epinephrine, naloxone doses, valproate oral doses, haloperidol oral/agitation, pyridoxine.

## Not re-opened
None.

## Open issues for vetter B / owner
- Newborns are refused on **pyridoxine prevention** ("child under 5 kg") and on **calcium under 20 kg** (the hypocalcaemia line covers neonates at the same 0.5 ml/kg, but that is a different use). Left refused.
- **Burns maintenance:** the tool summary added "(over 20 kg, up to 30 kg)". Re-read this.
- **Haloperidol delirium:** is 5 mg per day or a course total? The page does not say.
- **[unverified] marks on valproate (2) and paracetamol SAM** ("classic signs of infection... may be absent"): resolve either way.
- **Naloxone 18-year split** is a writer adaptation (the label defines no paediatric age).
- **GAPs:** pre-eclampsia danger signs, NMS symptoms, digital-block volume, dental cartridge and with-epinephrine maximum.
- Dangers vetter B should add: pre-eclampsia warning signs (MSF obstetric guide), lidocaine toxicity signs (from an approved label), NMS symptoms.

## New tests that may now be needed
- SAM entries refuse at 5 y and under 6 months (albendazole under 12 months).
- Lidocaine alternatives with no dose_mg_per_kg show "None-None mg". The display should show the maximum instead.
- An entry whose frequency is "every 4 hours" with a 5 mg daily cap (haloperidol) produces the over-limit note. Assert this.

## Possible inaccuracies relied on
- All re-reads are fetch-tool summaries, often of stored copies (Oct-Nov 2026). Exact punctuation was not checked.
- The MSF dosing image on the lidocaine page was not readable.
- The vitamin A 0.99/1.0 boundary and the 0.499/0.5 boundary are book-keeping numbers.

No sites need approval. No opioids or controlled substances (naloxone is not controlled; diazepam is mentioned only as excluded).
