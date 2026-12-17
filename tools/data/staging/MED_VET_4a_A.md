# MED_VET_4a_A — vetter A, round4a
2026-12-17. Backup: `round4a.before_vetA.json`. Vetter A re-opened all 35 source URLs used in the entries: the 34 in the source lists, plus the Ringer lactate page that one alternative uses. 6 of 8 WebSearches used. The fetch tool served stored copies from Sep to Dec 2026, so every quote below is the fetch tool's quote or paraphrase, not raw page text.

Calculator run: merged temp copy `/home/claude/scratch/vet4a/data` (53 + 27 = 80 entries), saved as `MED_VET_4a_A_calc_run.txt`. validate() found 0 errors. `pytest homestead_tools`: 25 passed on the repo data and on the merged copy. `drug_doses.json` was not touched. Every entry now carries a `Vetter A 2026-12-17` field note.

This vet applies the owner rule of 2026-12-17 13:06 (the reader is the offline AI, so all sourced values stay, each with its source and a note). No sourced figure, warning or method was dropped. Only writer notes that no source supports were removed or replaced.

**Status: 10 Verified / 17 Provisional** (draft: 14 / 13). `pregnancy_only` is kept on all 7 pregnancy entries.

## Errors fixed
| # | Entry | Error | Fix |
|---|---|---|---|
| 1 | tranexamic_acid_pph | **MSF prints "Adolescent under 15 years: 15 mg/kg (max. 1 g)" for PPH, but the draft gave 1 g at every age** | The main 1 g now applies from age 15. Under 15 the calculator shows two alternatives side by side, with a note: MSF 15 mg/kg (max 1 g, labelled stricter) and the WHO card's 1 g (the card prints no age). Check: pregnant 13 y 40 kg shows 600 mg (MSF) and 1 g (WHO) |
| 2 | glucose_low_sugar_child | The tissue-damage warning was cited to the 10% page, but it is printed on the 50% page | The 10% line now says only "Do not administer by IM or SC route". The 50% page's necrosis warning is kept, labelled as being about 50%. Added the 10% page's own way of making 10% glucose, which differs from the 50% page's method |
| 3 | ringer_lactate ×2 | "watch urine and for fluid overload" is not printed on the page | Replaced with the Appendix 14 text: "every 15 to 30 minutes until … stable for at least an hour" |
| 4 | ringer_lactate ×2 | "Severe malnutrition: do NOT use" applied to everyone, but the page says "children with malnutrition" | Reworded to the page text |
| 5 | ringer_lactate ×2 | The list of cases where 0.9% saline is preferred was cited to the dehydration page | That list is on the MSF Ringer lactate page, now added as a source |
| 6 | tetanus_immune_globulin_wound | WHO's 500 IU triggers were missing | Added from the WHO wound-infection manual (who.int): 500 units if the wound is older than 12 h, heavily contaminated (or at risk of it), or the person weighs over 90 kg. Alberta Health Services added as a source ("all ages: 250 units") |
| 7 | tetanus_immune_globulin_wound | The subcutaneous (SC) wording was not MSF's, and "separate site" was a writer note | MSF wording now used: SC "only if IM route is contra-indicated". "Separate syringe and injection site" now cited to MSF |
| 8 | tetanus_immune_globulin_treatment | "hospital only" on the IV immune globulin (IGIV) line is not printed | Removed. Added CDC's caveat that antibody content varies by lot |
| 9 | rabies_vaccine_pep | "Same dose for children and adults (MSF)" is not printed | Replaced with MSF's wording, "0.5 or 1 ml depending on the vaccine", plus CDC's "all age groups including infants" |
| 10 | rabies_vaccine_pep | The intradermal (ID) schedule could not be read in the MSF Essential Drugs table | Re-sourced to the MSF clinical guideline table: 2-2-2 on D0/D3/D7, which the fetch tool called its "best reading" of a garbled table |
| 11 | glucose newborn | The Merck quote said "10% to 12.5%" | Corrected to "up to 12.5% D/W" |
| 12 | vitamin_k_newborn_term | The dose text included "outer thigh", a writer note with no source | Removed |
| 13 | iron_folic_acid_pregnancy | The entry said iron "kills children" | Changed to the page wording, "considered toxic". The page prints no lethal dose |
| 14 | prednisolone | Writer-note text: the indication example "severe asthma attack", and seek_help "work slowly (hours)" and "inhalers" | Indication now uses the page wording, and seek_help is now sourced |
| 15 | 7 entries | The writer note "not for anaphylaxis" had no source | Now cited to Australian Prescriber 2018 (PMC5895473): antihistamines "have no role in treating respiratory or cardiovascular symptoms of anaphylaxis"; "Corticosteroids should only be administered after adrenaline and resuscitation" |
| 16 | chlorphenamine_allergy_adult | The drowsiness warning was a writer note | Now cited to UK SmPC section 4.7 |
| 17 | prednisolone, hydrocortisone ×2 | The strengths were writer notes | Now read on the MSF pages and cited to them |
| 18 | ringer ×2, tranexamic_acid_trauma_adult, glucose_low_sugar_newborn | Marked Verified although a critical fact had only one source, or both sources were MSF | Changed to Provisional. TXA adult: only SickKids prints the second 1 g over 8 h. Newborn glucose: the 5 ml/kg by-mouth dose is MSF only. Ringer: both pages are MSF; Appendix 14 is "adapted from" the WHO Pocket book, but no who.int copy was opened |

Added printed safety lines that were missing:
- Oxytocin: MSF contraindication "history of two caesarean sections or more".
- Aspirin: MSF contraindications.
- MgSO4: the full list of overdose signs, signs in the newborn, "deliver as soon as possible", and "5 g in each buttock".
- Chlorphenamine: SmPC 4.4 cautions, the third-trimester warning, and breastfeeding (lactation).
- Prednisolone: the systemic-infection rule and the 10-day dose-reduction rule.
- Hydrocortisone: MSF's caution against prolonged use with peptic ulcer, diabetes or cirrhosis.
- Rabies immune globulin (RIG): MSF's rule for people with a weak immune system, and MSF's rule to give the vaccine alone when no RIG is available on day 0.
- Loratadine: MSF's list of interacting medicines.
- TXA: visual disturbances and allergic reactions.

## Checked, matches (opened)
- **MSF Essential Drugs pages:** oxytocin, TXA, vitamin K, glucose 10% and 50%, MgSO4, aspirin, ferrous salts (with and without folic acid), human tetanus immunoglobulin (HTIG), rabies vaccine, human rabies immunoglobulin (HRIG), loratadine, prednisolone, hydrocortisone, Ringer lactate.
- **Other MSF pages:** clinical guideline chapters on hypoglycaemia, rabies and dehydration; newborn guide section 10.3; Appendix 14.
- **WHO PPH quick card:** "or IM" confirmed. The TXA repeat 30 minutes later is not conditional. The card gives no 3-hour window.
- **WHO eLENA pages:** calcium in pregnancy; iron and folic acid in pregnancy.
- **NICE and CDC:** NICE NG133; CDC tetanus pages (wound guidance and clinical care); CDC rabies post-exposure page.
- **Other pages:** CPS (reaffirmed Nov 24, 2026); NHS GGC (next review date 31/10/2025 has passed); SickKids table (PMC4095612); BJOG 2014 (PMC4282055); Merck; NHS chlorphenamine; emc SmPC 14298.

## Specific checks
- **(a) Tetanus immune globulin (TIG) 250 vs 500 IU.** WHO's own guidance does give 500-unit triggers. *Prevention and management of wound infection* (WHO, Protocol 2, no date printed) says: "250 units by intramuscular injection, increased to 500 units if … wound older than 12 hours; presence, or risk of, heavy contamination; or if patient weights more than 90 kg." It also notes: "national recommendations may vary".
  - MSF's trigger is different: "more than 24 hours".
  - CDC and Alberta give 250 only, with no trigger.
  - The entry records all of these, each with its source, in line with the owner's "both" decision.
- **(b) Chosen age lines.**
  - Newborn line 0.08 y: no source prints an age band. Vitamin K is "on the day of birth" (MSF) or "within the first 6 hours" (CPS), and the MSF newborn guide covers "neonates". So 0.08 y is the calculator's own newborn line.
  - Glucose child/adult line at 12 y: none of the four MSF glucose or hypoglycaemia pages defines the line between children and adults; the fetch tool reported it "does not define a cutoff". MSF's hydrocortisone and TXA pages use "12 years and over and adult", but the glucose pages do not. The 12 stays a writer choice. A design of experiment would not settle it; a source is needed.
- **(c) Sources found for the gaps (no entries added):**
  - **Cetirizine, NHS (nhs.uk):** 12 and over 10 mg once a day; 6–11 y 5 mg twice a day; 2–5 y 2.5 mg twice a day; age 1, the "doctor will use their weight or age".
  - **Cetirizine, emc SmPC 6751 (Zirtek 10 mg tablets):** adults and over 12, 10 mg once a day; 6–12 y 5 mg twice a day; tablets not for under 6. Kidney function (eGFR): 30 to under 60, 5 mg once a day; 15 to under 30, 5 mg every 2 days; under 15, contraindicated.
  - **Diphenhydramine, DailyMed 25 mg tablets (setid 39ce76a3…):** 12 and over 1–2 tablets; 6 to under 12, 1 tablet; under 6 do not use. Every 4–6 h, no more than 6 times in 24 h.
  - **Diphenhydramine, DailyMed oral solution 12.5 mg/5 ml (setid 1b591e27…):** 6–11 y 5–10 ml; 2–5 y only if a doctor directs; under 2 do not use.
  - **Diphenhydramine, MedlinePlus:** "generally … should not be used in older adults, except to manage serious allergic reactions".

## Conflicts recorded in the entries (all values kept, with notes)
- **TIG wound dose:** 250 IU from CDC, MSF, WHO and Alberta. 500 IU on a trigger: MSF more than 24 h; WHO more than 12 h, heavy contamination, or over 90 kg. Newborns are refused: MSF says "child and adult", while Alberta says "all ages: 250 units" (Alberta noted in the sources).
- **Vitamin K at exactly 1.5 kg:** MSF gives 1 mg (1.5 kg or more), CPS gives 0.5 mg (1500 g or less). The calculator gives 1 mg, and a warning names 0.5 mg as the stricter figure.
- **TXA PPH under 15:** MSF 15 mg/kg (max 1 g, stricter) and the WHO card's 1 g are both shown.

## Still open
- The calculator cannot multiply IU/kg or ml/kg doses (RIG, glucose, Ringer lactate). These doses are text only.
- Hydrocortisone child: "up to 3 or 4 times" is entered as 3–4 doses a day, which fits the 6–8 hour interval. The page may instead mean 3–4 doses in total.
- GAPs still open:
  - No adult dose of 10% glucose.
  - Calcium: split doses and spacing from iron not given.
  - No reduced doses for kidney impairment (TXA, MgSO4).
  - Chlorphenamine syrup for ages 1–5 not read.
  - No steroid doses for asthma or croup.
  - No fluid volumes for shock from causes other than dehydration.
  - WHO's own TXA and MgSO4 guidance not opened.
  - MSF prints no amount for the 8-hour TXA trauma drip.
- Vetter B: please re-check the reading of the MSF clinical guideline rabies ID table (2-2-2).

## New tests that may now be needed
- TXA PPH, pregnant 14 y: both under-15 alternatives shown. Pregnant 15 y: 1 g. Not pregnant: refusal.
- TIG wound, adult: both the MSF and WHO 500 IU alternatives listed.

## Possible inaccuracies relied on
- All quotes came through the fetch tool. The fetch tool reported the MSF rabies tables as garbled.
- The WHO wound-infection manual prints no date.
- Australian Prescriber is used for warnings only, not for doses.
