# rebuild_A2 — staging notes (redo 2026-12-17, after owner approved the medical sites)

Staging only. Not merged into tools/data/drug_doses.json. Needs two vetters before merge.
Backup of the first draft: staging/rebuild_A2.before_redo.json.
Result: **11 Verified, 6 Provisional** (was 17 Provisional).

## Entries
| id | main dose (sources) | status | note |
|---|---|---|---|
| amoxicillin_mild | 20 mg/kg/day ÷ 8-hourly, >3 mo, <40 kg; adult 250 mg 8-hourly (US label; adult also Medsafe) | P | child per-dose differs: US 20/day÷3 or 25/day÷2, Medsafe 25/day÷3, MSF 25 mg/kg BID |
| amoxicillin_severe | 40 mg/kg/day ÷ 8-hourly, <40 kg; adult 500 mg 8-hourly (US label; adult also Medsafe) | P | Medsafe 50/day, MSF 50/day (high 90), STM 80/day. **Owner question** (lowest may under-treat pneumonia) |
| amoxicillin_ear | 25 mg/kg BID, max 1 g, 5 days (MSF, otitis media) | P | US label only has combined "ear/nose/throat" (25 or 45 mg/kg/day ÷2); STM 40 mg/kg BID. **Owner question**: is label ENT the same use? If yes, label 25/day becomes main |
| amoxicillin_clavulanate_bites | 25 mg/kg BID (amoxicillin), <40 kg, 5–7 days; ≥40 kg 875/125 BID (MSF) | P | only MSF names bites; Medsafe skin dose as alt (max_weight_kg 40) |
| amoxicillin_clavulanate_ear_sinus | 25 mg/kg BID, <40 kg (MSF + STM) | **V** | Medsafe 40–60/day ÷3 as alt |
| cefalexin_skin | 12.5–25 mg/kg BID (25–50/day), 1 mo–<12 y; adult 500 mg 12-hourly (MSF + US label + Medsafe) | **V** | adult: MSF 1 g BID (alt in text); MSF newborn dose as alt |
| doxycycline_general | 4.4 mg/kg day 1 (2 doses) then 2.2 mg/kg daily, ≥8 y, <45 kg, max 100 mg/dose (US label + HSE) | **V** | MSF 2–2.2 BID any age (<8 y ≤21 days) and Medsafe (≥12 y) as alts |
| doxycycline_tickborne | 2.2 mg/kg 12-hourly, any age, <45 kg, max 100 mg; ≥5–7 days (CDC + MSF + US label) | **V** | |
| metronidazole_anaerobic | 7.5 mg/kg 8-hourly (Medsafe) | P | MSF 10 mg/kg TDS (adult 500) as alt |
| metronidazole_giardia | **both, neither ranked** (see below) | P | **flag for owner** |
| azithromycin_pertussis | <6 mo incl. newborns: 10 mg/kg daily × 5 d (MSF + CDC MMWR; AAFP) | **V** | ≥6 mo: 10 then 5 mg/kg (alt); STM alt. Under-1-month GAP closed |
| erythromycin_pertussis | 40–50 mg/kg/day ÷ 6-hourly, max 2 g/day (CDC + Medsafe) | **V** | max 4 g → 2 g (CDC, stricter); durations 14/7/10 days shown |
| albendazole_worms | 400 mg single; >6 mo <10 kg 200 mg; not <6 mo (MSF + STM) | **V** | MSF 3-day course alt |
| folic_acid | ≥1 y and adults 5 mg daily × 4 months; <1 y 0.5 mg/kg (MSF + UK SmPC ×2) | **V** | Medsafe 10–20 mg × 14 d as alt |
| iron_anaemia | 1.5–3 mg/kg elemental BID, 1 mo–<6 y, max 180 mg/day, 3 months (MSF + UK Fersamal SmPC) | **V** | MSF 6–12 y and newborn, STM as alts |
| vitamin_a_measles | <6 mo 50,000; 6–12 mo 100,000; >1 y 200,000 IU, day 1 + day 2; 3rd only with eye signs (MSF + STM; WHO restriction) | **V** | MSF routine-prevention doses deliberately left out |
| misoprostol_pph | 800 mcg sublingual once (rectal if not possible) (MSF + FIGO via review) | **V** | trial-only 600 mcg SL add-on removed; prevention 600 mcg oral alt |

## Giardia — owner's "both and notate" (flag)
(a) 10 mg/kg (max 400 mg) 3×/day × 7 days (Solomon Islands STM): smaller single and daily dose, total ≈210 mg/kg.
(b) once daily × 3 days: MSF 30 mg/kg (adult 2 g) or Medsafe age bands: bigger single dose, total ≈90 mg/kg.
(a) sits in the main slot only because the schema needs one; text says neither is ranked. Totals are writer arithmetic.

## Sources opened 2026-12-17 (fetch tool served stored copies retrieved Oct–Dec 2026)
- MSF Essential Drugs pages (medicalguidelines.msf.org): amoxicillin (Apr 2024), co-amoxiclav, cefalexin (Jan 2024), doxycycline (Sep 2023), metronidazole, azithromycin (Jun 2025), erythromycin (Jan 2024), albendazole, folic acid, ferrous salts, retinol, misoprostol (Dec 2024). Undated pages: © 2026.
- DailyMed: amoxicillin suspension (NuCare, rev. 3/2015); cephalexin suspension (A-S Medication/Lupin, rev. 4/2023).
- CDC: RMSF clinical care (reviewed 18 Nov 2026); pertussis clinical care (reviewed 2 Dec 2025); MMWR 2005;54(RR-14).
- AAFP Am Fam Physician 2006;74:333 (CDC pertussis summary).
- WHO measles fact sheet (27 Nov 2026) — restriction only, no IU amounts.
- medicines.org.uk SmPCs: folic acid 5 mg (Flamingo, rev. 20 May 2026; Wockhardt, rev. 4 Jul 2018); Fersamal syrup (rev. 23 Jul 2026); Galfer syrup (rev. 19 Feb 2026).
- PMC: Int J Women's Health 2016 (FIGO 800 mcg SL); Int J Women's Health 2013;5:737 (WHO 600 mcg oral prevention). Tier 2.
- Kept from first draft: Medsafe NZ, Pfizer Vibramycin, HSE Ireland, Solomon Islands STM, MamaMiso trial.

## Could not read
- WHO PPH recommendation PDFs (iris.who.int client errors); NCBI Bookshelf (reCAPTCHA); CDC giardia pages (no doses); CDC pertussis table (image; used MMWR text).

## Numbers I chose (not sourced)
- Per-dose mg/kg from daily totals (20/3, 40/3, etc.).
- co-amoxiclav bites max_single 1000 mg (= MSF adult 2 × 500 mg).
- metronidazole_anaerobic max_single 400 (Medsafe adult maintenance); MSF alt max 500 (MSF adult dose).
- doxycycline_tickborne newborn_ok false; folic acid <1 y alt min_age 1 month; azithromycin max_age 0.5 (MSF band edge).
- doses_per_day added where frequency says "twice/3 times daily" (see bug below).
None suits a design of experiment.

## Bug found (not fixed — outside this task)
calc_safety._doses_per_day reads "twice daily" / "3 times daily" as 1 dose a day (the bare "daily" rule wins). Worked around with explicit doses_per_day in these entries; other entries in the real table may be affected.

## Possible inaccuracies
- Several MSF/DailyMed quotes came through a summarising fetch tool and are marked [paraphrase]/[summary]; re-check verbatim at vetting.
- Fetch tool served cached copies (some from Oct 2026).
- Verified entries resting on Tier 1 + Tier 2 (STM, PMC reviews): co-amox ear, albendazole, vitamin A, misoprostol.
- Calculator shows "sources disagree on limit" for age-band alternatives (azithromycin ≥6 mo, folic acid <1 y) — wording, not a real disagreement.
- DailyMed amoxicillin label is a 2015 repackager copy.
- Tiers per updated CLAUDE.md: AAFP set to Tier 2 (professional body). UK SmPCs, DailyMed and Medsafe labels kept Tier 1 as regulator-approved labels; vetters may class them Tier 2 (manufacturer). Status unchanged either way (Tier 1/2 both count).
