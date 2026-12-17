# Round 6b medicine draft — writer notes (2026-12-17)

Files:
- `round6b.json` (36 entries, all new IDs, appended to nothing live)
- `round6b_calc_run.txt` (calculator run on a merged temp copy)
- Build script, kept in scratch: `/home/claude/scratch/m6b/build6b.py`

`drug_doses.json` was not touched.

**Status: 2 Verified / 34 Provisional / 0 Unverified.** The two Verified entries are vitamin A routine 6-11 months and 12-59 months: WHO NLIS and MSF agree.

**Pages and searches.** 25 pages were opened (one more failed to load: the WHO iris PDF) and 10 WebSearches were used. All domains are in `cards/approved_sites.txt`:
- medicalguidelines.msf.org
- dailymed.nlm.nih.gov
- nhs.uk
- who.int
- ncbi.nlm.nih.gov

The pyridoxine MSF URL came from the link in the fetch result for the MSF "VITAMIN B6 oral" redirect page, not from a search result. The vetter should decide whether that counts under the fetch rule.

**Quotes.** Every quote came through the fetch tool. Most are tool summaries that include quoted fragments, and every source quote is tagged that way. The vetters must re-read the pages for verbatim wording.

**Checks.** Merged temp copy (live 247 + 36): `validate()` returned 0 errors and there are no duplicate IDs. `pytest -q homestead_tools` gave 38 passed, both on the live table and on the merged copy (HOMESTEAD_TOOLDATA).

There are no ID clashes with `round6a.json`, which is untracked work by someone else and was left alone.

## Entries
| Area | IDs | Source |
|---|---|---|
| Severe acute malnutrition (SAM) | paracetamol_oral_sam, albendazole_worms_sam, ors_plan_a_sam, resomal_sam | MSF CG SAM |
| Vitamin A routine | vitamin_a_routine_under6m (MSF only), _6to11m (V), _12to59m (V) | WHO NLIS + MSF EssDr |
| BP in pregnancy (all pregnancy_only) | hydralazine_severe_hypertension_pregnancy, labetalol_iv_severe_hypertension_pregnancy, labetalol_oral_hypertension_pregnancy, methyldopa_oral_hypertension_pregnancy | MSF EssDr + MSF obstetric guide (one publisher) |
| Magnesium antidote | calcium_gluconate_magnesium_toxicity_under20kg, _20kg | MSF EssDr calcium gluconate, magnesium sulfate, obstetric guide |
| Cord | chlorhexidine_cord_gel (omphalitis course as an alternative) | MSF EssDr |
| Ringer lactate | ringer_lactate_haemorrhagic_shock, _anaphylactic_shock, _septic_shock, _hypovolaemic_shock (bonus), _burns | MSF CG Shock, Burns |
| Stridor | epinephrine_nebulised_stridor | MSF CG Shock |
| Skin | hydrocortisone_cream_skin | NHS |
| Opioid overdose | naloxone_opioid_overdose_child (from birth, with a 0.1 mg/kg second-dose alternative), _adult | DailyMed (Eugia) |
| Epilepsy | valproate_epilepsy_2to11, _12plus (avoid_in_pregnancy); levetiracetam_epilepsy_1to5m, _child, _50kg, _adult | MSF CG Epilepsy + Seizures |
| Psychosis/agitation | haloperidol_agitation_psychosis_adult, haloperidol_psychosis_oral_adult, haloperidol_delirium_adult | MSF CG Chronic psychoses, Agitation; MSF EssDr haloperidol inj |
| B6 | pyridoxine_isoniazid_prevention, pyridoxine_isoniazid_neuropathy | MSF EssDr |
| Lidocaine | lidocaine_digital_block, lidocaine_dental | MSF EssDr; FDA label quote carried from live lidocaine_local_infiltration (not re-opened) |

## Gaps (nothing drafted; no number on an opened page)
- **ORS for heat illness and for sepsis.** No page opened. The NHS heat exhaustion page and the CDC/NIOSH heat page are already in the repo and are the next pages to read.
- **IMCI Plan A age bands amendment** to `ors_plan_a_no_dehydration`. The IMCI chart and WHO Pocket Book were not reachable: the NCBI Pocket Book PDF fetch returned only chapter 1. The live entry already carries MSF CG age bands as an alternative:
  - under 2 years: 50-100 ml
  - 2-10 years: 100-200 ml
  - over 10 years: at least 250 ml

  **No amendment was drafted.** The next step is the Pocket Book Chart 15 (p.138), via NCBI with an offset, or the afro.who.int booklet.
- **Nifedipine** for hypertension in pregnancy: not on the MSF obstetric page. NICE NG133 doses were not opened.
- **Vitamin K1 for anticoagulant rodenticide poisoning.** Neither source gives a dose:
  - MSF phytomenadione: newborn doses only, plus a "10 mg/ml adult ampoule for haemorrhage from antivitamin K agents".
  - PMC6892705 (Chong & Mak 2019): "no obvious consensus on the optimal dose"; every 6-8 h; weeks to months; AAPCC advises against vitamin K before lab tests in asymptomatic exposure; IV anaphylactoid risk.

  The next step is the DailyMed phytonadione label or a toxicology guideline.
- **B12 and riboflavin:** not opened. **Pyridoxine** was drafted for isoniazid only; the MSF page has no deficiency indication.
- **mhGAP:** not opened. The haloperidol entries are MSF only.
- **Nasal naloxone:** no label opened.
- **Lidocaine:**
  - volume per digit for a digital block
  - dental cartridge size
  - the with-epinephrine maximum
  - the heart-disease cartridge limit
- **Subcutaneous fluid rates:** not found.
- **Burns:** the IV-start BSA threshold and maintenance rates were not printed in what was read.
- **Septic shock, children under 15:** the MSF Appendix 1 maintenance rates were not opened.
- **WHO chlorhexidine cord-care recommendation:** not opened.

## Conflicts (all shown in the entries)
- **SAM paracetamol vs ordinary child paracetamol.** SAM: 10 mg/kg at most 3 times a day. Live entry: 15 mg/kg up to 4 times a day. These are labelled as different uses.
- **SAM albendazole vs live albendazole_worms.** SAM uses age bands from 12 months; the live entry uses weight bands from 6 months. Different uses.
- **Lidocaine (same use, maximum per procedure).**
  - Per kg: MSF child 5 mg/kg vs FDA 4.5 mg/kg. The stricter 4.5 mg/kg is in max_daily_mg_per_kg.
  - Total: MSF 200 mg vs FDA 300 mg. The stricter 200 mg is in max_daily_mg.
- **Hypovolaemic shock adults (MSF Shock: 250-500 ml boluses) vs WHO Plan C (30 ml/kg).** Different uses.
- **Vitamin A under 6 months.** Only MSF gives a dose. The WHO page read covers 6-59 months only.

## Chosen numbers (writer adaptations; design of experiment not applicable)
These are book-keeping choices, not doses.
- **Calcium gluconate under 20 kg:** 50 mg/kg with a 1000 mg cap. This is arithmetic from 0.5 ml/kg (max 10 ml) of 100 mg/ml.
- **Chlorhexidine:** max_age 0.08 years, to keep the entry to newborns.
- **Naloxone:** child/adult split at 18 years. The label's paediatric age was not captured.
- **Levetiracetam:** split into a "50 kg" entry (min_weight 50) and an "adult" entry (min_age 18). This lets the calculator express "child 50 kg and over OR adult".
- **doses_per_day = 1** on nebulised epinephrine and on naloxone child. This stops the calculator from inventing daily totals.
- **Daily maximums.** These are read from printed "maximum per day" or "x twice daily" wording:
  - haloperidol delirium 5 mg (MSF wording "maximum 5 mg": vetter to confirm it is per day)
  - haloperidol oral 15 mg
  - levetiracetam 3000 mg (= 1.5 g twice daily)
  - valproate 2500 mg
- **Labetalol IV 300 mg:** kept in the text only, because it is a total for the course, not a 24-hour limit.

## Amendments to live entries (proposed, not made)
- **ors_plan_a_no_dehydration:** there is no IMCI amendment, because the source was not opened (see Gaps).
- **vitamin_a_measles\*:** their disagreement note says the "MSF also lists routine prevention doses - deliberately left out". That note should now point to vitamin_a_routine_\*.
- **MSF postpartum vitamin A** ("after delivery only, 200 000 IU single dose"): this is printed, but no entry was drafted for it. It needs an owner or brief decision on scope, not on a source conflict.

## Sweep 1: new tests that may now be needed
- A test that every `pregnancy_only` entry refuses when `pregnant` is not True. This covers 4 new entries.
- A test that `avoid_in_pregnancy` on valproate returns `pregnancy_warning` together with the MSF wording.
- A test for split entries like levetiracetam (weight OR age): a 45 kg adult and a 55 kg 15-year-old both get a dose, and a 30 kg child is refused by the 50 kg entry.
- A test that entries dosed in mL or IU (Ringer lactate, ORS, ReSoMal, vitamin A, chlorhexidine) return no mg arithmetic.
- A lint check that no `indication` main-use text contains a stray comma inside brackets. This happened here and broke the "choose" list.

## Sweep 2: possible inaccuracies relied on
- **Fetch-tool summaries, not raw text.** Numbers could be paraphrased wrongly. Highest risk:
  - the burns formula (is 2 ml/kg x %BSA given in EACH period?)
  - the labetalol escalation after 80 mg
  - the haloperidol "maximum 5 mg"
  - the RL child/adult boundary in haemorrhagic and anaphylactic shock
- **WHO NLIS vitamin A line is a paraphrase.** The WHO guideline PDF did not load.
- **The FDA lidocaine quote is reused from the live entry** and was not re-opened.
- **SAM paracetamol has no age range or cap captured.** The calculator gives an adult a 700 mg dose under this entry.
- **Pyridoxine prevention:** "child under 5 kg" may include newborns, but the calculator refuses them. Calcium gluconate under 20 kg likewise refuses newborns. The vetter should decide both.
- **Naloxone** has one label only (one manufacturer). The paediatric repeat interval was not captured.
