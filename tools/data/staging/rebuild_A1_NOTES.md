# rebuild_A1 — dose-table draft (staging only, not merged)
Drafted 2026-12-17. File: `tools/data/staging/rebuild_A1.json` (15 entries, loads as JSON). `drug_doses.json` not touched. Needs two independent vetters before merge.

## Entries
| id | Main dose / limit | Status |
|---|---|---|
| paracetamol_oral_child | 15 mg/kg every 4-6 h, max 1 g/dose, 4 doses, 60 mg/kg/day; from 1 month | Verified (STM, MSF) |
| paracetamol_oral_adult | 1 g, max 4 g/day; 12+ | Verified (Pacimol, MSF) |
| ibuprofen_oral_child | 5-10 mg/kg; main max 20 mg/kg/day (Brufen), alt 30 mg/kg/day (MSF/NZ label); <30 kg max 500 mg/day; from 3 months | Provisional |
| ibuprofen_oral_adult | 200-400 mg 3-4×/day, main max 1200 mg (MSF), alt 2400 (NZ) | Provisional |
| aspirin_oral_heart_attack | 300 mg chewed (HSE); alt 162-325 mg (StatPearls); 16+ | Provisional |
| aspirin_oral_pain_adult | 300-900 mg ≥4 h apart, max 4 doses; 16+ | Verified (NHS, UK SmPC) |
| epinephrine_im_anaphylaxis | 0.01 mg/kg, max 0.5 mg; MSF age bands; repeat 5 min ×3 | Provisional |
| lidocaine_local_infiltration | max 4.5 mg/kg AND 200 mg (strictest); alts FDA 300 mg, MSF child 5 mg/kg, NZ 400 mg | Provisional |
| activated_charcoal_oral | MSF: <1 y 1 g/kg; 1-12 y 25 g; 12+ 50 g (grams) | Provisional |
| potassium_iodide_adult / _child / _baby | 130 / 65 / 32 and 16 mg | Verified (FDA, NC DHHS, Illinois) |
| ors_plan_b_some_dehydration | 75 mL/kg over 4 h + weight table | Verified (MSF, STM) |
| ors_plan_a_no_dehydration | 50/100/200/300 mL per loose stool | Provisional |
| zinc_oral_diarrhoea_child | 20 mg/day 10-14 days; <6 months 10 mg | Verified (WHO/UNICEF, STM) |

**Left out: rectal diazepam.** CLAUDE.md says "No opioids or other controlled substances in the dose table". Diazepam is a controlled substance (US Schedule IV). Sources I read: the Medsafe Stesolid CMI and the STM. The owner needs to decide whether to make an exception.

## Sources (Tier 1 = regulator label, national health service/ministry, WHO/UNICEF, MSF, FDA, state health dept; Tier 2 = secondary/professional). The tier scale is my own, because the repo does not define one.
- MSF Essential Drugs: paracetamol (2024-10), ibuprofen, epinephrine (2025-06), lidocaine, activated charcoal; MSF Appendix 14 WHO rehydration plan. T1
- DailyMed: lidocaine label (rev 2026-04); Actidose (rev 2026-07). T1
- FDA KI FAQ (2022-03-24). T1
- NHS aspirin for pain (2026-07-03); emc Aspirin 300 SmPC (2025-03). T1
- HSE: heart attack (2026-10-20), low-dose aspirin (2024-06-16), child paracetamol (2024-07-19). T1
- Medsafe data sheets: Junior Parapaed (2025-08), Pacimol (2025-10), Brufen (2025-10-13), ibuprofen susp (2024-07), DBL adrenaline (2024-12), Aspen adrenaline (2019-05), EpiPen (2025-04), Xylocaine (2024-08); Prescriber Update aspirin (2015-12). T1
- Solomon Is. MoH Standard Treatment Manual for Children 2017 (unicef.org). T1
- WHO/UNICEF joint statement on diarrhoea (2004). T1
- NC DHHS KI sheet (2009); Ready Illinois KI sheet (undated). T1
- Medsafe MARC report 181 (2020); poison.org charcoal; IFRC ORS (2023-08-04); StatPearls AMI (2023-09-03). T2
All opened 2026-12-17.

## Could not read
- pfizermedicalinformation.com: it redirects to pfizermedical.com, which is not approved. Logged in needs_approval.txt.
- The FDA aspirin heart-attack page was not found. fda.gov/media/102479 has no dose on it.
- AAP publications: the site returned an error.
- NHS 111 Wales aspirin page: 404.
- IFRC ORS volumes are only in images.

## Main disagreements (all shown in entries)
- Ibuprofen daily limit. Child: 20 vs 30 mg/kg/day. Adult: 1200 vs 2400 mg.
- Lidocaine total: 200 / 300 / 400 mg.
- Charcoal, child 1-12: MSF 25 g vs STM about 1-6.5 g/dose ×3. Adult: 20-30 / 50 / 50-100 g.
- Adrenaline in young children: 0.05 / 0.1 / 0.1-0.15 / 0.15 mg. STM prints "0.1mg/kg", which looks like a misprint and is not used.
- Aspirin for heart attack: 300 mg vs 162-325 mg.
- KI: teen cut-over at 70 kg vs 150 lb. Newborn repeat dose: NC says never; FDA says only if no other protection.

## Chosen / derived numbers (also listed in each entry's field_notes)
- Ages converted to years: 1 month = 0.08, 2 months = 0.17, 3 months = 0.25.
- 150 lb converted to 68 kg.
- Tablet strength 500 mg, worked out from "8 tablets = 4000 mg".
- Aspirin max 3600 mg/day = 900 mg × 4.
- STM charcoal grams per dose, worked out from 5 g/100 mL.
- Ibuprofen child max_weight 30 kg; min_weight 6 kg.
- Lidocaine MSF child max_age 12.
- ORS over 30 kg: 75 mL/kg formula only.
- newborn_ok=false for adrenaline and lidocaine.
- Schema note: lidocaine's per-procedure mg/kg cap is stored in `max_daily_mg_per_kg`.
- Design of experiment: not applicable. These are clinical limits taken from sources.

## Vetter A (2026-12-17) — see MED_VET_A1r.md
Now 18 entries (ibuprofen 30 kg+ child, epinephrine split by 30 kg, KI newborn split). Rectal diazepam: `rebuild_A1b.json` (6 entries).

### Owner "both and notate" candidates
- **Ibuprofen adult daily max 1200 vs 2400 mg.** Same use (pain/fever; the NZ labels list pain and fever as well as inflammation). So the lower 1200 (MSF) is main now; 2400 (Brufen + NZ suspension label) is the alternative. The main is single-source, so the entry is Provisional.
- **Ibuprofen child 20 vs 30 mg/kg/day.** Same use (pain/fever). The lower 20 (Brufen) is main and 30 (MSF + NZ suspension label) is the alternative. The main is single-source, and the Brufen tablets it comes from are "not recommended under 12".
- **Activated charcoal, child 1-12 (MSF 25 g once vs STM 3-19.5 g in 3 split doses) and adult (MSF 50 g vs FDA OTC 20-30 g).** Same use. MSF is kept as main because a lower charcoal dose is not clearly the stricter or safer one.
