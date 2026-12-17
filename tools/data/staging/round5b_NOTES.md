# round5b — medicine draft (staging only, writer 2026-12-17)

Not merged. Needs two independent vetters, then all tests. `drug_doses.json` and `calc_safety.py` not touched.
**25 entries: 4 Verified, 21 Provisional.** No duplicate ids (checked against the live table and staging 4a, 4b1, 4b2, 5a, 5c). No controlled substances.
Checks on a merged temp copy (`/home/claude/scratch/m5b/data`, live 139 + 25): validate() 0 errors; `pytest -q homestead_tools` 25 passed (merged and live). Spot calls: `round5b_calc_run.txt` (newborn 3 kg, 1 y 10 kg, 5 y 18 kg, 10 y 30 kg, 15 y 50 kg, adult 70 kg, pregnant adult, plus extra glucagon and prednisolone band-edge checks). Build script: `/home/claude/scratch/m5b_build/build.py` (scratch).
12 WebSearches (budget 12). Every page was fetched from a URL a search returned or a URL already in the repo. All quotes came through the fetch tool. Tags in quotes: "[fetch tool quotes]" means short verbatim pieces; "[paraphrase]" means a summary.

## Entries
| id | main dose (sources) | status |
|---|---|---|
| salbutamol_inhaler_asthma_attack | 100 mcg puffs with a spacer. MSF: 2–10 every 20 min in the 1st hour. NHS and SIGN: 1 puff every 30–60 s, up to 10 | P |
| salbutamol_nebulised_asthma_under5 / _5to11 / _12plus | 2.5 mg / 2.5–5 mg / 5 mg, every 20 min in the 1st hour (MSF); SIGN gives 2.5–5 mg for children | P / **V** / P |
| prednisolone_asthma_attack_under2 / _2to5 | 10 mg / 20 mg (SIGN); alternatives: MSF 1–2 mg/kg (max 50 mg); maintenance-steroid dose 2 mg/kg (max 60 mg) | P / P |
| prednisolone_asthma_attack_6plus | MSF 1–2 mg/kg (max 50 mg) for 5 days; SIGN alternative for children: 30–40 mg for up to 3 days | P |
| dexamethasone_asthma_attack_child | 0.15–0.6 mg/kg (max 16 mg), one dose, only if no prednisolone (MSF) | P |
| dexamethasone_croup | 0.15 mg/kg, may repeat after 6–12 h (NHS Highland); 0.6 mg/kg alternative (BMJ Clinical Evidence) | P |
| prednisolone_croup | 1 mg/kg daily for 2 days (NHS Highland) | P |
| cetirizine_allergy_2to5 / _6to11 / _12plus | 5 mg/day (SmPC) / 5 mg twice a day (NHS + SmPC) / 10 mg once a day (NHS + SmPC) | P / **V** / **V** |
| diphenhydramine_allergy_6to11 / _12plus | 25 mg (or 12.5–25 mg liquid) / 25–50 mg, every 4–6 h, max 6 doses (DailyMed OTC labels) | P / P |
| levonorgestrel_emergency_contraception | 1.5 mg once; 3 mg with enzyme inducers (MSF + WHO PQ). Under-16 alternative | **V** |
| methylergometrine_pph | 0.2 mg IM every 2–4 h (MSF). pregnancy_only | P |
| ergometrine_pph | WHO 200 mcg IV/IM; SmPC 200–500 mcg IM; prevention 500 mcg (alternative). pregnancy_only | P |
| carbetocin_pph_prevention | 100 mcg IM/IV within 1 min of birth (WHO card). pregnancy_only | P |
| honey_button_battery | 10 mL every 10 min, up to 6 doses, age ≥1 y, within 12 h (NCPC + CMAJ) | **V** |
| tetanus_vaccine_wound_under7 / _7plus | DTaP / Tdap or Td 0.5 ml IM, given by the 5/10-year wound rule (CDC + MSF) | P / P |
| glucagon_severe_hypo_under20kg / _20to25kg / _25kg_adult | 0.5 mg / labels disagree (0.5 or 1 mg) / 1 mg; repeat after 15 min (two FDA labels) | P / P / P |

Misoprostol for prevention is **not drafted**. It is already live as an alternative on `misoprostol_pph` (600 mcg by mouth). The WHO card says "Misoprostol 400-600 µg PO". Suggest adding the 400 to that live alternative at the next live edit.

## Conflicts (all values kept in the entries)
- **Salbutamol inhaler.** MSF: 2–10 puffs every 20 min. NHS and SIGN: 1 puff every 30–60 s, up to 10. All three agree on 10 puffs as one round.
- **Prednisolone for asthma.**
  - Children over 5: MSF gives mg/kg, max 50 mg, for 5 days. SIGN gives 30–40 mg for up to 3 days. SIGN is stricter (same use).
  - Under 5: SIGN gives fixed 10 mg or 20 mg. MSF gives only one dose if symptoms recur.
- **Croup dexamethasone.** 0.15 mg/kg (guideline) vs 0.6 mg/kg (trials in the review).
- **Diphenhydramine liquid vs tablet (6–11 y).** 12.5–25 mg vs 25 mg.
- **Levonorgestrel.**
  - Time limit: 72 h (WHO SmPC) vs up to 120 h (MSF).
  - Vomiting window for re-dosing: 2 h (MSF) vs 3 h (WHO).
  - Pregnancy wording differs between the two.
- **Ergometrine.** 200 mcg (WHO) vs 200–500 mcg (SmPC). The WHO card prints no blood-pressure contraindication.
- **Glucagon.** The cut-off between the child and adult dose is 20 kg on the Mylan label and 25 kg on the Fresenius label. Fresenius also gives an age rule when weight is unknown (under 6 vs 6 and over).
- **Tetanus vaccine schedule.** CDC: 5 DTaP doses in childhood, 3 doses for unvaccinated adults. MSF: 6 doses in childhood, 5 for adults.
- **For the existing TIG entries (round 4a):**
  - The CDC Pink Book gives TIG as "500 units", per the fetch summary; this is probably the treatment dose.
  - CDC clinical guidance gives 250 IU for wounds.
  - Vetters should check this against `tetanus_immune_globulin_wound`.
- **For `glucose_low_sugar_child` (round 4a):** the WHO pocket-book chart gives 5 ml/kg of 10% glucose IV, repeat after 30 min. MSF gives 2 ml/kg. This round adds no new entry for it.

## GAPs
- **Methylergometrine maximum.** MSF prints "(max. 1 g)", almost certainly a misprint. No usable maximum, and no second source.
- **Ergometrine.** No repeat interval or maximum.
- **Carbetocin.** Contraindications and strengths were not read.
- **Croup steroids.** No maximum mg, and the MSF croup chapter was not opened. Budesonide and nebulised adrenaline are given as text only.
- **Dexamethasone and salbutamol nebules.** Strengths were not read.
- **Honey.** No source opened gives contraindications beyond age and the 12-hour window.
- **Tetanus vaccine.** Storage was not read. The 0.5 ml dose is from MSF only. The volume for under-2-month-olds was not read.
- **Diphenhydramine in older adults.** The MedlinePlus line was not re-opened.
- **Cetirizine at 1 year.** NHS says the doctor decides the dose. No dose was read.

## Chosen numbers (not read; a design of experiment would not settle any of them — each needs a source)
- **Age lines:**
  - max_age 4.99 / 11.99 / 1.99 / 5.99: the sources' "under 5", "5–11", "under 2" and "2–5".
  - min_age 6 for "older than five" / "over 5". A 5.5-year-old is in the 2–5 band.
- **Dexamethasone for asthma, max_age 11.99.** MSF says only "children". The same page uses 12 as its line.
- **Croup, max_age 12.** Taken from the BMJ CE population and applied to the NHS Highland doses too.
- **SIGN alternative, max_age 17.99.** The page is for children and prints no upper age.
- **Tetanus vaccine.** min_age 0.16 (CDC's first dose at 2 months, rounded down). min_age 7 comes from CDC.
- **Glucagon mcg/kg alternative.** A 0.5 mg cap was added by the writer.
- **Diphenhydramine daily maximums.** 150 mg and 300 mg are label dose × 6 (writer arithmetic).
- **Levonorgestrel for under-16s.** The alternative has no lower age because no source prints one. The calculator therefore shows it at 1 y and 5 y, with "when" text saying it never applies to a young child. Vetters or the owner may prefer a sourced lower age (age at first period). That needs a source.

## Note for card H081 — confused or drowsy diabetic, no glucose meter
Rules found (verbatim pieces through the fetch tool):
1. **MSF Clinical guidelines, Hypoglycaemia** (https://medicalguidelines.msf.org/en/viewport/CG/english/hypoglycaemia-16689019.html, Tier 1):
   - "If hypoglycaemia is suspected but blood glucose measurement is not available, … glucose (or another available sugar) should be given empirically." The middle of the sentence was cut by the fetch tool.
   - "If blood glucose measurement is not available, … diagnosis is confirmed when symptoms resolve after the administration of sugar or glucose."
   - Amounts for a conscious patient. Adults: "15 to 20 g of sugar (3 or 4 cubes) or sugar water, fruit juice, soda, etc." Child: "a teaspoon of powdered sugar in a few ml of water or 50 ml of fruit juice". Improvement in about 15 minutes.
2. **WHO chart, "Giving glucose"** (likely from the WHO Pocket Book of Hospital Care for Children; the page shows no title; NCBI Bookshelf NBK154450, https://https.ncbi.nlm.nih.gov/books/NBK154450/bin/ch1-fs10.pdf, Tier 1):
   - "if blood glucose cannot be measured as no stick test is available, treat as for hypoglycaemia".
   - When IV access is impossible or delayed: "Place one level teaspoonful of sugar moistened with water under the tongue every 10–20 min."
3. **Bulletin of the WHO 2021, "Improving management of hypoglycaemia in children"** (PMC8640691, Tier 1):
   - "presumptive hypoglycaemia treatment in case of inability to test the blood glucose concentration".
   - Sublingual sugar is "the currently recommended treatment of potential hypoglycaemia in the absence of intravenous access" (no amount given).
4. **American Red Cross, Diabetic emergencies** (https://redcross.org/take-a-class/resources/learn-first-aid/diabetic-emergencies; approved 13:23; Tier 2):
   - "If you can't tell whether the person's sugar is low or high, it is good to give some sugar." Sugar "will not have a major negative impact if the person's blood glucose is high."
   - 20 g sources: orange juice 7 oz, milk 14 oz, 20–25 Skittles, 10–20 jellybeans.
   - Child who may not swallow well: "a slurry of sugar and water under their tongue".
5. **Limits on giving by mouth:**
   - St John Ambulance UK (sja.org.uk, approved 13:23): "If they are not fully alert, don't try to give them something to eat or drink as they may choke." If they do not improve quickly, call emergency help.
   - NHS hypos page, for someone unconscious: "Do not give them any food or drink", recovery position, glucagon if available. NHS gives no rule for when there is no meter.
   - CDC gives no rule for when there is no meter.

**Combined rule for H081 (writer synthesis, two or more Tier 1 sources agree):**
- No meter and suspected low: give sugar.
- Awake and able to swallow: by mouth.
- Drowsy, not fully alert or unable to swallow: sugar paste under the tongue (WHO, Red Cross for children) or glucagon. Nothing to drink (SJA, NHS).
- Recovers with sugar: it was a low.
- No recovery in about 15 min: think of other causes, including high sugar or DKA, and get help.
- ADA and Diabetes Canada were not opened: diabetes.org and diabetes.ca are not approved; they are logged in needs_approval.

## New tests that may now be needed
- Prednisolone with no indication returns a choose list across three uses (asthma, croup, allergic/inflammatory from round 4a).
- Glucagon band edges: 19.9 / 20 / 24.9 / 25 kg should give the under20, 20to25, 20to25 and 25+ entries.
- Salbutamol needs a route to choose between inhaler and nebuliser. Without a route, test that a choose list comes back.
- The levonorgestrel pregnant=True warning fires. Under 16, the main dose is withheld and the alternative is shown.
- The tetanus vaccine is refused under 2 months, with a pointer to the TIG entry. The pointer is not automatic today.
- Honey is refused under 1 year.

## Possible inaccuracies relied on
- **Fetch-tool output.** All quotes are fetch-tool output, and several are summaries:
  - NHS asthma attack
  - MSF tetanus
  - CDC Pink Book
  - CDC hypoglycaemia
  - the second ergometrine SmPC
- **Stored copies.** The MSF asthma page used was a stored copy from Oct 2026 (page "last updated June 2023").
- **Same-publisher sources.** The two emc ergometrine pages are the same manufacturer. The three diphenhydramine labels and the two glucagon labels are all FDA label text.
- **WHO chart.** Neither the title nor the WHO authorship of the pocket-book chart is printed on the page.
- **NCPC guideline date.** The page says "Revised 9/2016; 6/2018". A 2024 print version exists but was not opened (the 2021 PDF URL returned the home page).
- **NHS Highland croup guideline.** This is a local (regional) NHS guideline.
- **Methylergometrine "max. 1 g".** May be a fetch-tool misreading of "1 mg".
