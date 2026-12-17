# round4a — medicine draft (staging only, writer 2026-12-17)

Not merged. Needs two independent vetters, then all tests. `drug_doses.json` and `calc_safety.py` not touched.
27 entries: **14 Verified, 13 Provisional**. No duplicate ids. No controlled substances.
Checks on merged temp copy `/home/claude/scratch/m4a/` (53 + 27 entries): validate() 0 errors; test_calc_safety 18 passed; pytest test_calc_safety + test_structure 23 passed. Spot calls (newborn 3 kg, 1 y, 5 y, 9 y 30 kg, adult, pregnant adult): `round4a_calc_run.txt`. Build script: `/home/claude/scratch/m4a_build/build.py` (scratch, not committed).
15 WebSearches. Every page fetched from a URL returned by a search, or by an MSF index page that a search returned. One redirect (PMC4282055) followed as the tool reported it. Quotes marked "[fetched excerpt]" are summaries from the fetch tool (stored copies from Sep–Dec 2026), not raw page text.

## Entries
| id | main dose (sources) | status | who is refused |
|---|---|---|---|
| oxytocin_pph_prevention | 5–10 IU IM/slow IV once (MSF); WHO 10 IU IM/IV | V | newborn |
| oxytocin_pph_treatment | WHO 10 IU IV/IM + 20 IU/1 L over 4 h; MSF 5–10 IU slow IV + 20 IU/1 L over 2 h, max 60 IU | P | newborn |
| tranexamic_acid_pph | 1 g IV (MSF over 15 min, ≤3 h, repeat if bleeding, max 2 g; WHO over 10 min, repeat at 30 min) | P | newborn |
| tranexamic_acid_trauma_child | 15 mg/kg (max 1 g) IV over 10 min ≤3 h, then 2 mg/kg/h (MSF, NHS GGC, SickKids/RCPCH) | V | newborn (no source line) |
| tranexamic_acid_trauma_adult | ≥12 y: 1 g over 10 min, then 1 g over 8 h; MSF 15 mg/kg alt for 12–17 | V | under 12 → child entry |
| vitamin_k_newborn_term / _preterm | 1 mg IM (≥1.5 kg) / 0.5 mg IM (<1.5 kg) at birth (MSF + CPS) | V / V | over 1 month |
| glucose_low_sugar_newborn | 10% 2 ml/kg IV; 5 ml/kg oral/tube; 50% 1 ml/kg sublingual last resort (MSF ONC + Merck) | V | — |
| glucose_low_sugar_child | sugar/juice or 10% 10 ml/kg oral; 10% 2 ml/kg IV (MSF ×3 pages) | P | — |
| glucose_low_sugar_adult | 15–20 g sugar; 50% 1 ml/kg IV (MSF ×2). Adult 10% IV dose: **GAP** | P | — |
| magnesium_sulfate_eclampsia | 4 g IV over 15–20 min, 1 g/h for 24 h (MSF + NICE); IV+IM alt (MSF) | V | newborn |
| aspirin_preeclampsia_prevention | 75–150 mg daily from 12 wk (MSF to 36 wk / NICE to birth) | V | newborn |
| calcium_preeclampsia_prevention | 1.5–2.0 g elemental daily (WHO; BJOG restates WHO) | P | newborn |
| iron_folic_acid_pregnancy | 30–60 mg iron + 400 mcg folic acid daily (WHO); MSF 65 mg alt | P | newborn |
| tetanus_immune_globulin_wound | **owner: both, neither ranked** — 250 IU (CDC, MSF) / 500 IU if >24 h (MSF) | P | newborn |
| tetanus_immune_globulin_treatment | 500 IU IM once, 2 sites (MSF + CDC) | V | — |
| rabies_vaccine_pep | IM days 0, 3, 7, 14 (CDC + MSF); previously vaccinated / weak immunity / Zagreb / ID as alts | V | — |
| rabies_immune_globulin | HRIG 20 IU/kg day 0–7 into wounds (CDC + MSF); equine 40 IU/kg alt | V | — |
| chlorphenamine_allergy_adult | ≥12 y 4 mg every 4–6 h, max 24 mg (NHS + UK SmPC) | V | under 6 |
| chlorphenamine_allergy_child | 6–11 y 2 mg every 4–6 h, max 12 mg (SmPC only) | P | under 6 |
| loratadine_allergy_child / _30kg | >2 y <30 kg 5 mg daily / ≥30 kg & adult 10 mg (MSF only) | P / P | under 2 |
| prednisolone_allergic_inflammatory | 0.5–2 mg/kg/day, max 80 mg (MSF only) | P | newborn |
| hydrocortisone_severe_allergic_child / _adult | 4 mg/kg max 100 mg / 100–200 mg, repeat 6–8-hourly up to 3–4× (MSF only) | P / P | newborn |
| ringer_lactate_severe_dehydration(_infant) | <12 mo 30 ml/kg 1 h + 70 ml/kg 5 h; ≥12 mo 30/30 min + 70/2.5 h (MSF CG + WHO Plan C via MSF) | V / V | — |

Every age in the spot run gets a dose or an explicit refusal. Cetirizine and diphenhydramine not drafted: no page opened (**GAP**). Steroid doses for asthma and croup (MSF CG chapters not opened): **GAP**. Shock fluid boluses (non-dehydration): **GAP**.

## For the vetters and coordinator
1. **Calculator limit (not fixed, not my file):** the pregnancy and postpartum-only entries (oxytocin, TXA PPH, MgSO4, aspirin, calcium, iron+folic) give a dose to a 1-year-old or a 5-year-old. They refuse newborns only (same as misoprostol_pph). No source gives an age limit, so no number was invented; a contraindication line says so. Suggested calculator feature: `pregnancy_only: true`, which would refuse anyone not flagged pregnant or postpartum.
2. **Units:** IU, IU/kg and ml/kg doses are text only, because `dose_mg_per_kg` is mg. The calculator does not multiply them. Suggested feature: a `dose_unit` field.
3. **TIG owner decision:** the 500 IU trigger was read on **MSF's** page, not a WHO document. The decision names "WHO's 500 IU triggers"; any other WHO triggers are a GAP.
4. **Rabies:** for previously vaccinated people, the MSF rule on immunoglobulin was unclear in the fetch summary. Also re-check CDC "≤40 IU/kg if re-infiltrating".
5. **Status rule used:** two MSF pages (ED + CG) count as one organisation, so Provisional (glucose child/adult). Ringer lactate counts as Verified because Appendix 14 is WHO's Plan C. Vetters may judge this differently.
6. **Not opened:** WHO TXA guideline and NCBI Bookshelf (browser check), WHO MgSO4 guidance, UK chlorphenamine syrup SmPC (1–5 y).

## Chosen numbers (not read)
- max_age 0.08 (vitamin K, newborn glucose) = the calculator's newborn line. The sources dose at birth / in neonates only. A design of experiment would not apply.
- Glucose child/adult line at 12 y. The MSF glucose pages say only "children"/"adults"; 12 is MSF's line on its other pages. A DOE would not apply; a source is needed.
- 11.99 / 0.99 = "under 12" / "under 12 months". prednisolone max_single 80 = the MSF daily max applied to a once-daily dose.

## New tests that may now be needed
- Vitamin K at exactly 1.5 kg (term entry chosen; warning says CPS would give 0.5 mg).
- TXA child 70 kg 11 y is capped at 1000 mg; TXA adult 12–17 shows the MSF alternative.
- Alias lookups: "iron", "folic acid", "TXA" and "oxytocin" return a choose list.
- Pregnancy-only refusal, once the calculator supports it.

## Possible inaccuracies relied on
- The fetch tool returns summaries, not raw text. MSF TXA trauma "second dose over 8 hours" has no amount read.
- The WHO PPH quick card shows no organisation name. It is dated "July 2026" and hosted on cdn.who.int.
- NHS GGC TXA page is past its review date (next review 31/10/2025).
- CPS "reaffirmed 2026-11-24" was flagged by the fetch tool as needing a check.
- Calcium's second source restates WHO. The 20-week start comes from trials, not from a WHO instruction.
- Strength notes marked "writer note" (75/81 mg aspirin, 5 mg prednisolone, 100 mg hydrocortisone vial, newborn thigh site) are not from the opened pages.
