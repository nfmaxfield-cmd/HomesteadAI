# round4b — staging notes (writer, 2026-12-17)

Staging only, not merged. 59 entries; needs vetter A + vetter B before merge. 15 WebSearches used. Every page was fetched from a URL that a search returned, or from a link on a page fetched that way (the MSF "Oral drugs" index, the CDC Lyme page). The fetch tool gives back a model summary, not the raw page text, so quotes are marked "[fetch-tool excerpt]". **Vetters: re-open every quote.**
Validation on a merged temp copy (`/home/claude/scratch/m4b/data`, 53 + 59 = 112 entries): validate() 0 errors; test_calc_safety 20 passed; test_structure 3 passed. Spot calls (1 y, 7 y, 10 y/30 kg, adult, pregnant adult): `round4b_calc_run.txt`. drug_doses.json was not touched.
Status: **13 Verified, 46 Provisional.** Most entries are Provisional because the dose comes from a single source (search budget).

## Entries
| Group | ids | Status | Sources |
|---|---|---|---|
| Doxycycline Lyme | doxycycline_lyme (<45 kg), _adult | P / V | CDC erythema migrans page, NICE NG95, AAFP-IDSA |
| Doxycycline tick-bite prophylaxis | doxycycline_lyme_prophylaxis (<45 kg, 4.4 mg/kg, max 200 mg), _adult (200 mg) | V / V | CDC PEP flowchart and AAFP agree |
| Amoxicillin Lyme | amoxicillin_lyme (child), _adult (incl. pregnancy) | P / V | CDC, AAFP, NICE |
| Penicillin V strep throat | 4 age bands | V ×4 | MSF and NICE agree on the amounts |
| Nitrofurantoin cystitis | child (NICE 0.75 mg/kg ×4), 12–15, 16+ | P | NICE; MSF (adult only) |
| Fosfomycin | 3 g single dose, women 16+ | V | MSF, NICE |
| Clindamycin skin (penicillin allergy) | <45 kg, ≥45 kg | P | MSF only |
| Ceftriaxone (MSF uses) | severe infection ×3 bands, gonorrhoea ×2 | P | MSF only |
| Pelvic infection (3 drugs) | ceftriaxone_pelvic, doxycycline_pelvic, metronidazole_pelvic, erythromycin_pelvic (pregnancy) | V, V, P, P | MSF UGTI, MSD (CDC 2021), HSE, AAFP |
| Clotrimazole | vaginal (16+), skin cream | V / P | MSF, NHS |
| Brucellosis | doxycycline ×2, rifampicin ×2, co-trimoxazole <8 y | P | MSF CG (doses); CDC and MSD (drugs and duration only) |
| Q fever | doxycycline child/adult; co-trimoxazole in pregnancy | P | CDC |
| Vitamin C | scurvy child, 12+, prevention 50 mg | P | MSF (MSF itself gives 2 options; both shown) |
| Vitamin D | rickets ×4 bands; infant prevention; pregnancy | P | MSF colecalciferol |
| Thiamine | beriberi (MSF); alcohol withdrawal 100 mg ×5 d; Wernicke 100–500 mg IM/IV | P | MSF, WHO mhGAP 2.0 |
| Nicotinamide | pellagra | P | MSF |
| Iodized oil | <1, 1–5, 6–15, women 16–45 | P | MSF (kept apart from potassium iodide) |
| Iron 6–11 y | iron_anaemia_6to11 | P | MSF (quote copied from the live entry) |
| Amitriptyline | depression, nerve pain (adults only) | P | MSF, mhGAP |
| Carbamazepine | epilepsy child / 12+, bipolar, nerve pain | P, P, V, P | MSF, mhGAP |

## Owner questions
**Substantive**
1. **Doxycycline for Lyme under 8–9 years.** The CDC table gives no age limit. NICE uses amoxicillin under 9. MSF allows courses up to 21 days under 8. Right now the CDC dose is shown at any age from 1 month. Should a minimum age of 8 or 9 be set, so that amoxicillin is the only answer for younger children?
2. **Amoxicillin for Lyme in children, both for the same use.** CDC gives 50 mg/kg/day for 14 days; NICE gives 90 mg/kg/day for 21 days. The writer made CDC (the lower dose) the main dose, following the pneumonia rule. Confirm this, or switch to "both and notate".
3. **Metronidazole for pelvic infection.** HSE gives 400 mg twice daily; MSF and CDC give 500 mg. The rule says the stricter dose is main, which would be HSE (a single source). The writer made the two agreeing sources (500 mg) main instead. Confirm, or swap.
4. Owner decision 2026-11-19 applied: for children 9–12, CDC 2.2 mg/kg twice daily and NICE 5 → 2.5 mg/kg are both shown, neither ranked. CDC sits in the main slot only because the calculator needs one.

**Other**
- Iodized oil: MSF gives no dose for men, or for anyone over 45. The "women 16–45" entry also matches men, so its text says "women". Is a refusal for men needed? The calculator cannot check sex.
- Pregnancy-only entries (Q-fever co-trimoxazole, vitamin D in pregnancy) refuse anyone under 18 so that children never see them. As a result, pregnant teenagers get a "get help" message.

## Gaps (not entered)
- Daily iodine (iodised salt or tablets): no source was opened.
- Routine vitamin D prevention after 6 months: none found. Only maintenance after treatment is covered.
- MSF clinical-guideline Lyme pages and the MSF alcohol/thiamine dose: not found within the budget.
- Ceftriaxone for newborn eye infection (MSF 50 mg/kg, max 125 mg): read, but not entered.
- Clarithromycin and erythromycin for strep throat with penicillin allergy (NICE gives the doses): not entered.
- Cefixime 400 mg (MSF oral alternative for pelvic infection): mentioned in the text only.
- SSRIs, which MSF prefers for depression: not in the table.

## New tests that may now be needed
- Pregnancy-only entries refuse anyone under 18.
- amoxicillin_lyme at 10 kg: the daily total must stay at or under 50 mg/kg (16.666 was rounded down for this).
- Lyme lookup returns a choose list (treatment vs prophylaxis); "tick bite" returns prophylaxis only.
- Band edges: 0.2499/0.25 (vitamin D), 15.99/16 (iodized oil, nitrofurantoin), 45 kg (doxycycline, clindamycin), 50 kg (ceftriaxone).

## Possible inaccuracies relied on
- All quotes come from fetch-tool summaries; several pages show no update date.
- Chosen or derived numbers (any of them could be set by a design of experiment or a source instead): max_age 17.99 ("children"); 0.083 / 0.2499 / 0.499 / 0.99 / 5.99 / 11.99 / 15.99 band edges; NICE 33.01 kg; 16.666 mg/kg; mhGAP alternative 1.67 mg/kg; women's iodized-oil band starting at 16; min_weight 45 for the adult Lyme entry.
- Writer knowledge that was NOT read on any opened page (marked in field_notes; a vetter should source or delete each): the 30-day bite-watch warning; rifampicin orange urine and contraceptive interaction; amitriptyline overdose warning; metronidazole alcohol warning; iron strength "200 mg = 65 mg".
- iron_anaemia_6to11 and the MSF doxycycline quotes were copied from live entries, not re-opened this round.
