# Medicine round 20b: drafter (2026-12-24). Steroid thresholds, zinc course, burn dressings, second-twin oxytocin, pyelonephritis in pregnancy, VariZIG, WHO wound antibiotics

STAGING ONLY. Nothing has been merged. The build asserts that the sha256 of drug_doses.json is unchanged. Two independent vetters are needed before merge.

**Files:**
- `round20b_build.py`: writes `round20b_draft.json` and `round20b_final_patch.json` (identical before vetting). It also has `--validate-only` and `--calc-run` (which writes `round20b_calc_run.txt`).
- `round20b_merge.py`: not run. It merges only with `--merge`.
- `test_round20b_build.py`: 9 tests.

**Web:** 10 searches and 12 fetches (the budget was 10 / 12, all used).
- Every domain was grepped in `cards/approved_sites.txt` before fetching: nhs.uk (225), medicalguidelines.msf.org (183), merckmanuals.com (187), cdc.gov (48), who.int (340).
- Every URL was fetched exactly as the search returned it. No query-string PDF, no redirect, no curl.
- **Quote caveat:** the fetch tool returns a model answer. The quotes below are the exact short strings it returned when asked for them. Vetters re-open the pages.

## Sources and verbatim quotes used

| key | page | quotes (as returned) |
|---|---|---|
| NHS-how | nhs.uk prednisolone "how and when to take" (reviewed 24 Feb 2022; review due Feb 2025, overdue) | "taken prednisolone for more than a few weeks"; "you take more than 40mg daily"; "reduce your dose gradually over several weeks"; "severe tiredness," "weakness," "body aches," "joint pain". The first 2 of 3 fetches returned only paraphrase. |
| NHS-cq | nhs.uk prednisolone "common questions" (same review date) | "taking prednisolone for longer than 3 weeks"; "a high dose of more than 40mg daily"; "your doctor or pharmacist will give you a blue steroid treatment card"; "may recommend that you carry an emergency steroid card (red card)"; "your adrenal glands may not make as much of some of the hormones"; "This is known as adrenal insufficiency." |
| MSF-diar | MSF CG Acute diarrhoea (no date shown) | "Children under 6 months: 10 mg (½ tablet) once daily for 10 days"; "Children from 6 months to 5 years: 20 mg (1 tablet) once daily for 10 days" |
| MSF-burn | MSF CG Burns ("Last updated: August 2022") | "1 volume of 7.5% povidone iodine + 4 volumes of 0.9% sodium chloride or sterile water"; "in a uniform layer of 3-5 mm to all burned areas (except eyelids and lips)"; "Routinely: every 48 hours."; "Daily in the event of superinfection or in certain areas (e.g. perineum)."; "to children 2 months and over and adults"; "Not to be applied to children under 2 months." The page does not cover pregnancy (asked directly). |
| MSF-oxy | MSF ONC 7.4 Use of oxytocin during labour (no date; © 2026), 2 fetches | "Dilute 5 IU in 500 ml or 10 IU in 1 litre of Ringer lactate or 0.9% sodium chloride"; "a solution of 10 milliunits per ml"; "Start at 5 drops/minute, then increase by 5 drops/minute every 30 minutes."; "On average, 20 drops/minute results in satisfactory uterine contractions."; "Do not exceed 60 drops/minute." (induction row); "maximum infusion rate of 30 drops/minute for 5 IU in 500 ml (i.e. 15 milli-units per minute)" (7.4.4, high-risk women). Twin row: "No contractions 15 minutes after the birth of ﬁrst twin"; "Verify that presentation is vertical (not transverse)."; "Start or resume oxytocin infusion.As for labour induction, but increase more rapidly: by 5 drops every 5 minutes."; "Resumption or augmentation of contractions, uterine relaxation.Foetal heart rate." The twin row prints no maximum, and no drop factor is printed (both asked directly). "uterine hyperkinesia (more than 5 contractions in 10 minutes)". The 7 contraindications are quoted in full in the entry. PPH row: "Verify that there is no second twin." |
| Merck | Merck Professional UTI in Pregnancy (Full Review Jul 2024, updated Jul 2026) | "treated initially with intravenous antibiotics"; "With clinical improvement, patients may be discharged and given oral antibiotics"; "to complete a 14-day course"; "cephalexin (250 to 500 mg orally) or nitrofurantoin (100 mg orally) daily"; "for the remainder of pregnancy and continuing until 4 to 6 weeks postpartum"; "contraindicated in pregnant patients at term"; "when the onset of labor is imminent because hemolytic anemia in the neonate is possible" |
| CDC | MMWR 62(28):574, 19 Jul 2013, VariZIG | "The recommended dose is 125 IU/10 kg of body weight, up to a maximum of 625 IU (five vials)."; "The minimum dose is 62.5 IU (0.5 vial) for patients weighing ≤2.0 kg."; "should be administered intramuscularly as directed by the manufacturer."; "as soon as possible after exposure to varicella-zoster virus and within 10 days."; "Pregnant women without evidence of immunity." |
| WHO | WHO Prevention and management of wound infection, Protocol 3 p. 3 (undated), 2 fetches | Prophylaxis: "IV 8-12 million IU once." (adult PenG); "IV 200,000 IU/kg once." (child PenG); "IV 1,500 mg once (infused over 30 min)." (adult metronidazole); "IV 20 mg/kg once." (child metronidazole); "given once (more than once if the surgical procedure is > 6 hours)". Treatment: "• Penicillin G ADULT: IV 1 - 5 MIU every 6 hours."; "CHILD: IV 100mg/kg daily divided doses (with higher doses in severe infections),"; "After 2 days it is possible to use oral Penicillin: Penicillin V 2 tablets every 6 hours."; "IV 500 mg every 8 hours (infused over 20 minutes)."; "CHILD: IV 7.5 mg/kg every 8 hours."; "Penicillin G and metronidazole for 5-7 days provide good coverage."; "administer antibiotics via intravenous and not intramuscular route."; "In case of known allergy to penicillin use erythromycin." (no dose); "Antibiotic prophylaxis is indicated in situations or wounds at high risk to become infected such as:" (the list itself came back as paraphrase). |

## Drafted changes
- **Patches (append-only, 27 list items, no live value changed):**
  - prednisolone_allergic_inflammatory (H261): NHS stopping and card thresholds.
  - zinc_oral_diarrhoea_child (H536): MSF 10-day alternatives, and a disagreement note against WHO/UNICEF 10-14 days and STM 14 days. The live field_notes is a string, so the drafter note went into disagreements.
  - ringer_lactate_burns (H063): a note that the urine targets, the 50% extra and the 50% BSA cap are already in this entry.
  - Three pyelonephritis entries (H467): Merck 14-day total course in pregnancy, labelled as a different population.
  - oxytocin_pph_prevention (Verified) and oxytocin_pph_treatment: the "Verify that there is no second twin." warning. Adding a warning does not change the status.
- **New entries (13, all Provisional, single publisher):** povidone_iodine_burn_cleaning, silver_sulfadiazine_burn, oxytocin_labour_second_twin, cefalexin_pyelonephritis_suppression_pregnancy, nitrofurantoin_pyelonephritis_suppression_pregnancy, varicella_zoster_immune_globulin_pregnancy, benzylpenicillin_wound_prophylaxis_adult/_child, metronidazole_wound_prophylaxis_adult/_child, benzylpenicillin_wound_infection_adult, metronidazole_wound_infection_adult/_child.

## Drafter choices (lead/vetters decide; a design of experiment would not help any of them)
- WHO prints only "ADULT" and "CHILD". The age bands (1 month to 17.99, and 18 and over) are copied from benzylpenicillin_leptospirosis.
- Child metronidazole caps (1500 mg prophylaxis, 500 mg treatment) use WHO's printed adult doses.
- The suppression entries are not pregnancy_only, because Merck continues them to 4-6 weeks postpartum. min_age 12 is copied from cefalexin_cystitis_pregnancy.
- newborn_ok is false on povidone iodine because nothing is printed for newborns.
- silver sulfadiazine min_age 0.167 is the printed 2 months.

## Excluded / dropped / not done
- **Excluded (controlled):** all H261 benzodiazepine taper items.
- **Dropped:** WHO child penicillin G treatment "100mg/kg daily divided doses". The unit (mg, where the other lines use IU) and the number of doses are unclear on the page. It is a GAP until a second source settles it.
- **Not done (budget used up):**
  - The lead's mid-round add: rectal diazepam repeat interval (MSF 5 min vs NICE NG217 5-10 min) and the DailyMed limits (5 episodes a month, 1 every 5 days). Re-reading those needs at least 2 searches and 2 fetches.
  - The gap-fill g0/g2/g3 items: H091 uterine inversion and late PPH, TXA window, H046 trimethoprim/folic acid, H063 albuterol.
  - H808 (NIOSH, no doses on the page) and H278 (antifungals).
  - The WHO diarrhoea fact sheet: the search did not return its URL.
- **Already covered:** H061 TIG 250/500 IU (tetanus_immune_globulin_wound already holds the WHO triggers). The H063 RL burn GAP on the card is stale.
