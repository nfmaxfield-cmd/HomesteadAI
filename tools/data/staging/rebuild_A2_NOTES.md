# rebuild_A2 — staging notes (2026-12-17)

Staging only. Not merged into tools/data/drug_doses.json. All 17 entries are **Provisional**: none of the main medical sites (MSF, WHO, CDC, FDA/DailyMed, NHS, NICE, MedlinePlus) are approved yet, so no entry has two agreeing Tier 1 sources for its main dose. Needs two vetters before merge.

## Entries
| id | main dose (source) | status | note |
|---|---|---|---|
| amoxicillin_mild | 25 mg/kg/day ÷ 8-hourly, ≤20 kg; adult 250 mg 8-hourly; max 6 g/day (Medsafe) | P | single source |
| amoxicillin_severe | 50 mg/kg/day ÷ 8-hourly; adult 500 mg 8-hourly (Medsafe) | P | alt STM 40 mg/kg 12-hourly, max 1 g/dose |
| amoxicillin_ear | 40 mg/kg 12-hourly, max 1 g, 5 days (STM) | P | FDA vs MSF not possible |
| amoxicillin_clavulanate_bites | GAP; alt = label skin/soft-tissue 20–40 mg/kg/day, <40 kg | P | bites not named on any source |
| amoxicillin_clavulanate_ear_sinus | 40–60 mg/kg/day ÷ 3, <40 kg (Medsafe) | P | alt STM 25 mg/kg 12-hourly |
| cefalexin_skin | 25–50 mg/kg/day, 12-hourly OK for skin; adult 500 mg 12-hourly (Medsafe) | P | HSE max 17 mg/kg/dose TDS |
| doxycycline_general | 4 then 2 mg/kg/day, age ≥12, <50 kg (Medsafe) | P | alt US label/HSE 4.4 then 2.2, age ≥8, <45 kg |
| doxycycline_tickborne | 2.2 mg/kg 12-hourly, any age, <45 kg (Pfizer US label) | P | CDC not approved |
| metronidazole_anaerobic | 7.5 mg/kg 8-hourly; adult 800 then 400 mg (Medsafe) | P | |
| metronidazole_giardia | 10 mg/kg (max 400) 8-hourly × 7 d (STM) | P | alt Medsafe once daily by age × 3 d |
| azithromycin_pertussis | 10 mg/kg (max 500) daily × 5 d (STM) | P | <1 month = GAP |
| erythromycin_pertussis | 40–50 mg/kg/day ÷ 6-hourly (Medsafe + STM) | P | |
| albendazole_worms | single 200 mg <10 kg / 400 mg >10 kg, not <6 months (STM) | P | MSF comparison not possible |
| folic_acid | adult 10–20 mg/day × 14 d; child 5–15 mg/day (Medsafe) | P | |
| iron_anaemia | 2–6 mg/kg/day elemental, max 200 mg, 3 months (STM) | P | |
| vitamin_a_measles | <6 mo 50,000 IU; 6–12 mo 100,000; >1 y 200,000; daily × 2 (+3rd if eye signs) (STM) | P | IU only; measles/eye signs only |
| misoprostol_pph | 600 mcg sublingual add-on treatment (trial); alt 600 mcg oral prevention (trial) | P | research trials only |

## Sources opened (all 2026-12-17)
- Medsafe NZ data sheets (Tier 1): Alphamox susp (rev. 12 Aug 2024); Augmentin (rev. 19 Nov 2025); cefalexin susp (rev. 19 Jul 2024); Flagyl (rev. 27 Oct 2025); Doxine (rev. 5 May 2026); Zithromax (rev. 4 Nov 2025); E-Mycin (rev. 13 Aug 2025); Folic Acid Mylan (rev. 22 Nov 2023).
- Pfizer US Vibramycin label (Tier 1, rev. 12/2024).
- HSE Ireland: Doxycycline paediatric table v3.0 (Jun 2026); cefalexin table (no date); pneumonia guideline v2.0 (Jun 2026, red flags only).
- Solomon Islands MoHMS Standard Treatment Manual for Children, 4th ed. 2017, hosted on unicef.org (Tier 2).
- BMC Pregnancy & Childbirth 2008;8:40 and 2015;15:219 (Tier 2 research trials).

## Could not read
- Not approved (logged in cards/needs_approval.txt): MSF, WHO, CDC, FDA/DailyMed, NHS, NICE, MedlinePlus, NCBI/PMC, AAFP, medicines.org.uk.
- Failed: AAP vitamin A/measles PDF (site error); BMC 8-40 PDF (redirect to login); Medsafe Ferodan iron data sheet (404); HSE prescribing-for-children page and the otitis/pneumonia guidelines hold no doses (point to tables not found).

## Disagreements
- Amoxicillin pneumonia: Medsafe 50 vs STM 80 mg/kg/day (main = Medsafe, lower).
- Amox-clav ear: Medsafe 40–60 mg/kg/day ÷3 vs STM 50 mg/kg/day ÷2.
- Doxycycline: minimum age 12 (Medsafe) vs 8 (US label, HSE); 4/2 vs 4.4/2.2 mg/kg.
- Doxycycline under 8: Medsafe contraindicates under 12; US label allows it for RMSF.
- Metronidazole giardia: STM 7-day weight-based vs Medsafe 3-day once-daily age bands — **owner question** (like the doxycycline Lyme case).
- Cefalexin limits: HSE 17 mg/kg/dose TDS; Medsafe adult 4 g/day.
- Erythromycin pertussis duration: 10 days (STM) vs 5–14 days (label).

## Numbers I chose (not sourced)
- amoxicillin max_weight_kg 20 (label band edge; switch to adult dose above).
- metronidazole_anaerobic max_single 400 mg (= adult maintenance dose).
- azithromycin/erythromycin min_age 1 month (keeps newborns out until a source is read).
- doxycycline_tickborne min_age 0, newborn_ok false.
- per-dose mg/kg values derived by dividing label daily totals (e.g. 25/3).
- amox-clav max_single 500 mg amoxicillin, from label "625 mg three times a day".
None of these suit a design of experiment; each should be replaced by a sourced number once MSF/WHO/CDC are approved.

## Possible inaccuracies
- Several quotes come through a summarising fetch tool and are marked [paraphrase]; re-check against the PDFs before merge.
- Tier 2 sole support (STM, trials) breaks the "Tier 3 never sole" spirit only loosely, but these entries need a Tier 1 source before merge.
- STM is a 2017 Solomon Islands manual; doses may be out of date.
