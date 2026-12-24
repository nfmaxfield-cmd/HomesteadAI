# Medicine round 11, vetter B (independent), 2026-12-24

What I vetted: round11.json (17 entries) as of commit 916a334, with round11_build.py and MED_DRAFT_11.md. I did not read MED_VET_11_A.md. I did not edit round11.json or drug_doses.json.
Budget used: 10 of 10 searches and 12 of 14 fetches. I grepped every main domain in cards/approved_sites.txt before fetching it (fda.gov, who.int, cdc.gov, dailymed.nlm.nih.gov, ncbi.nlm.nih.gov, medicines.org.uk). Every URL was fetched exactly as search returned it. One fetch (ncbi.nlm.nih.gov/pmc/articles/PMC11855094, a 2025 summary of the WMS 2024 guideline) redirected to pmc.ncbi.nlm.nih.gov. I did not follow it, a repeat search did not return that URL, and nothing from it is used.
Calculator check: I merged staging into a temp copy (HOMESTEAD_TOOLDATA=/tmp/r11vb/data) and ran 47 spot calls. `python3 -m pytest -q homestead_tools test_lint.py` on that copy gave 50 passed. `round11_build.py --validate-only` gave no errors.
Every read below is a fetch-tool summary, not raw text.

## Sources I opened (none used by the drafter, except where marked)
- **B1 FDA Coartem label** (Novartis; "Revised: 1/2018"; the PDF says it "may not be the latest approved by FDA"), accessdata.fda.gov/drugsatfda_docs/label/2018/022268s019lbl.pdf, Tier 2.
  - Dose: 5 to <15 kg 1 tablet, 15 to <25 kg 2, 25 to <35 kg 3, 35 kg and over 4; 6 doses over 3 days; second dose 8 hours after the first, then morning and evening for 2 days. Adults: "Four tablets as a single initial dose, 4 tablets again after 8 hours".
  - Food: "should be taken with food". Vomiting: "In the event of vomiting within 1 to 2 hours of administration, a repeat dose should be taken"; if the repeat dose is also vomited, use a different antimalarial. Children: tablets "may be crushed and mixed with a small amount of water (1 to 2 teaspoons)".
  - Contraindications: only hypersensitivity, and strong CYP3A4 inducers (rifampin, carbamazepine, phenytoin, St John's wort). QT: avoid in hypokalaemia, hypomagnesaemia and congenital QT prolongation. "should not be used to treat severe malaria or to prevent malaria"; delayed haemolytic anaemia reported, mostly after IV artesunate.
  - Pregnancy: data from about 500 pregnant women, "including a third of patients who were exposed in the first trimester", show no increase in adverse outcomes; animal data "cannot rule out an increased risk"; use only if the benefit justifies the risk. Lactation: "It is not known whether artemether or lumefantrine is excreted in human milk"; caution. Under 5 kg: "The safety and efficacy have not been established in pediatric patients who weigh less than 5 kg." Hormonal contraceptives may fail: add a non-hormonal method.
- **B2 WHO Guidelines for the treatment of malaria, 3rd edition (2015)**, afro.who.int/sites/default/files/2017-06/9789241549127_eng.pdf, Tier 1, first 100k characters (fetch-tool paraphrase).
  - AL twice daily for 3 days, 6 doses: 5 to <15 kg 20 + 120 mg; 15 to <25 kg 40 + 240; 25 to <35 kg 60 + 360; ≥35 kg 80 + 480. First two doses ideally 8 hours apart. Take right after food or a fat-containing drink such as milk, especially on days 2 and 3.
  - Infants: if the drug is regurgitated within 1 hour, give the dose again. Infants under 5 kg: an ACT at the same mg/kg target dose as for children weighing 5 kg (strong recommendation, very low-quality evidence).
  - First trimester: 7 days of quinine plus clindamycin; an ACT is the alternative if that is unavailable or fails. Lactating women: amounts in milk are relatively small.
- **B3 WHO Guidelines for malaria, 16 February 2021**, extranet.who.int/prequal/.../WHO_Guidelines_Malaria_February2021.pdf, Tier 1, characters 0–200k only.
  - ACT courses give 3 days of an artemisinin (strong recommendation, high-certainty evidence). Infants under 5 kg: same mg/kg target dose as for children of 5 kg. The first-trimester recommendation is still quinine + clindamycin for 7 days.
  - The dosing table was not in the part I read. MA091 and CDC, read by the drafter, describe the later WHO policy that allows AL in the first trimester.
- **B4 CDC Yellow Book, current page** (Hackett and Shlim), cdc.gov/yellow-book/hcp/.../high-altitude-travel-and-altitude-illness.html, Tier 1. The drafter used this page; I re-opened it only to settle the drafter's flagged cell.
  - Acetazolamide prevention: "Pediatric: 1.25 mg/kg every 12 hours, up to 125 mg." Treatment: "Pediatric 2.5 mg/kg every 12 hours, up to 250 mg."
  - Dexamethasone: "Pediatric: 0.15 mg/kg/dose every 6 hours up to 4 mg" is in the row labelled "AMS, HACE treatment", so it covers HACE.
  - The page cites WMS for ascent rates and lists the WMS 2024 update among its sources. It says nothing on acetazolamide in pregnancy or breastfeeding and prints no minimum age. Table 3.5.3 lists infants under 6 weeks as "Caution Required".
- **B5 CDC Yellow Book 2024 edition**, same chapter (Hackett and Shlim), wwwnc.cdc.gov/travel/yellowbook/2024/..., Tier 1.
  - Acetazolamide prevention: adult 125 mg twice a day, or 250 mg twice a day if over 100 kg; "Pediatric: 2.5 mg/kg every 12 hours, up to 125 mg". The text says "5 mg/kg/day in divided doses, up to 125 mg, twice a day". Treatment: 250 mg twice a day, with no pediatric row.
  - Dexamethasone: same figures as B4. Nifedipine: "30 mg extended-release every 12 hours, or 20 mg sustained-release every 8 hours" for both prevention and treatment. The reference list includes WMS 2019.
- **B6 CDC Yellow Book, Traveling safely with infants and children**, cdc.gov/yellow-book/hcp/family-travel/..., Tier 1.
  - Acetazolamide is "not approved for use in children aged <12 years for altitude illness". Some providers prescribe it anyway when slow ascent is not feasible: 1.25 mg/kg every 12 hours, maximum 125 mg per dose. There is no liquid form; tablets can be crushed or compounded.
  - Preverbal children show "loss of appetite or irritability, unexplained fussiness" and changes in sleep and activity. "If children demonstrate unexplained symptoms after an ascent, descent could be necessary."
- **B7 Acetazolamide tablets USP, DailyMed label** (PD-Rx repackager; "Rev: 10/2025"), dailymed.nlm.nih.gov setid c525ef20-…, Tier 2.
  - Indication: "prevention or amelioration of symptoms associated with acute mountain sickness in climbers attempting rapid ascent". Dose: "Dosage is 500 mg to 1000 mg daily, in divided doses"; 1000 mg recommended for rapid ascent (rescue or military). Start "24 to 48 hours before ascent" and continue "for 48 hours while at high altitude, or longer as necessary".
  - Contraindications: as the SmPC, without a separate sulfonamide line. "Fatalities have occurred, although rarely, due to severe reactions to sulfonamides including Stevens-Johnson syndrome."
  - Pregnancy: "teratogenic (defects of the limbs)" in animals; use only if the benefit justifies the risk. Nursing: decide whether to stop nursing or the drug. "The safety and effectiveness of acetazolamide in pediatric patients have not been established."
- **B8 StatPearls, Acute Mountain Sickness** (NBK430716, updated 2023-07-10), Tier 2. No doses. Prophylaxis is used going above 9000 ft without acclimatization and continues until "at least one to two days at the highest altitude reached". Nothing from it is used as a dose source.
- **B9 Dexamethasone 1 mg Tablets SmPC** (Zentiva; revised 16/06/2026), medicines.org.uk/emc/product/15864/smpc, Tier 2.
  - 4.3: hypersensitivity only. 4.4: infection risk, masked symptoms, TB and hepatitis B reactivation; avoid live vaccines; adrenal suppression after stopping; psychiatric effects including suicidality; diabetes control may worsen.
  - 4.6: "readily crosses the placenta"; prescribe only when the benefit outweighs the risk. Breastfeeding: no data for dexamethasone; weigh the benefit. Children in the growth phase: the risk-benefit is "carefully weighed".
- **B10 Adalat LA 30 mg prolonged-release tablets SmPC** (Bayer; revised 12 May 2026), medicines.org.uk/emc/product/6180/smpc, Tier 2.
  - Taken once daily, about 24 hours apart; swallow whole and never bite, chew or break; maximum 90 mg once daily; not established under 18; avoid grapefruit juice.
  - 4.3: hypersensitivity to dihydropyridines; cardiogenic shock; clinically significant aortic stenosis; unstable angina; MI within one month; hepatic impairment; GI obstruction or narrowing, Kock pouch, IBD or Crohn's; rifampicin.
  - 4.4: caution with hypotension (care below systolic 90 mm Hg) and with heart failure. 4.6: avoid in pregnancy unless clinically required; acute pulmonary oedema has been reported with tocolytic use. Breastfeeding: small amounts pass into milk; watch the infant for low blood pressure.

## Independence ruling: CDC and AAFP are not independent for altitude doses
- AAFP 2020 is openly a one-page summary of the WMS 2019 guideline.
- The CDC chapter (Hackett and Shlim) follows WMS. Its 2024 edition (B5) printed WMS 2019's 2.5 mg/kg child prevention dose and cited WMS 2019. The current page (B4) prints 1.25 mg/kg and lists the WMS 2024 update. **Inference:** the CDC child dose changed when the WMS guideline changed (resting on B4, B5 and B6; I did not read WMS 2024 itself).
- **Ruling:** CDC and AAFP are one evidence line (WMS). Where they agree, that is one source read twice, not two. Under "status = weakest critical fact", every altitude dose resting only on CDC + AAFP should be **Provisional**.
- The two labels I opened (B7, B9, B10) give no altitude doses that match. B7 gives a different acetazolamide amount (see below).
- If the coordinator reads the rule literally (two opened Tier 1 pages), Verified could stand. My recommendation is Provisional, with this field note on each altitude entry: "Vetter B round 11: CDC Yellow Book and AAFP both derive from the WMS guideline (AAFP = WMS 2019 summary; CDC dose cells moved with WMS 2019→2024), so they count as one evidence line; Provisional until a non-WMS source agrees."

## Verdicts
| id | verdict | one line |
|---|---|---|
| artemether_lumefantrine_malaria_2to4kg | **FIX** | The dose is MSF only, so Provisional is correct. Add the WHO under-5-kg principle, the FDA "not established <5 kg" line, and the vomiting, pregnancy and breastfeeding lines (changes 1–3, 5). newborn_ok goes to the owner as a question. |
| artemether_lumefantrine_malaria_5to14kg | **FIX** | Tablets per dose and the 3-day course are confirmed by B1, B2 and B3. **Status → Verified** (change 4), plus the additions in changes 1–3. |
| artemether_lumefantrine_malaria_15to24kg | **FIX** | As above (B2: 40 + 240 mg = 2 tablets; B1: 2 tablets). |
| artemether_lumefantrine_malaria_25to34kg | **FIX** | As above (B2: 60 + 360; B1: 3). |
| artemether_lumefantrine_malaria_35kg | **FIX** | As above (B2: 80 + 480; B1: 4, adult schedule). |
| acetazolamide_altitude_prevention_adult | **FIX** | Add the FDA label's 500–1000 mg daily as an alternative (change 6). Status → Provisional (ruling). |
| acetazolamide_altitude_prevention_child | **FIX** | CDC 1.25 mg/kg is confirmed (B4, B6). Add CDC 2024's 2.5 mg/kg and the "not approved <12 years" line (change 7). Stays Provisional. |
| acetazolamide_altitude_treatment_adult | **FIX** | Add the FDA label lines (change 8). Status → Provisional (ruling). |
| acetazolamide_altitude_treatment_child | **FIX** | Add the B6/B7/B4 child lines (change 7). Status → Provisional (ruling). |
| dexamethasone_altitude_prevention_adult | **FIX** | Replace the "not read" GAP with the B9 SmPC lines (change 9). Status → Provisional (ruling). |
| dexamethasone_ams_treatment_adult | **FIX** | Change 9. Status → Provisional. |
| dexamethasone_hace_adult | **FIX** | Change 9. Status → Provisional. |
| dexamethasone_ams_treatment_child | **FIX** | Change 9 plus the growth-phase line. Status → Provisional. |
| dexamethasone_hace_child | **FIX** | The CDC cell covers HACE (B4 row "AMS, HACE treatment"; same figure in B5). Update the field note. Change 9. Stays Provisional. |
| nifedipine_hape_treatment_adult | **FIX** | Add the B10 SmPC lines, the once-daily product warning and the pregnancy flag (change 10). Stays Provisional. |
| nifedipine_hape_prevention_adult | **FIX (important)** | **The confirm gate cannot be passed the way its question says** (change 11). Change 10. Status → Provisional (ruling). |
| ibuprofen_altitude_prevention_adult | **FIX** | Copy the live sourced pregnancy lines. Remove the "ibuprofen (child)" alias (change 12). Provisional is correct. |

Counts: **PASS 0, FIX 17, HOLD 0.** Every fix is a sourced addition, a status edit or a gate fix. None needs a number that was not read on an opened page.

Checks that passed with no change:
- AL ids, band edges, doses_per_day [2,2] and the 3-day main / CDC 5-day alternative structure. I agree with not ranking the two courses: same use and the same quantity per dose, but a different number of doses.
- Band edges in the calculator: 4.9 kg goes to 2to4kg, 5 kg to 5to14, 34.9 kg to 25to34, 35 kg to 35kg.
- The calculator refuses under 18 for every adult altitude entry (the "Adult" fixed_dose rule). The dexamethasone child cap works (40 kg gives 4 mg). The acetazolamide >100 kg alternative applies at 100 kg; the boundary is immaterial.
- No controlled substances are included.

## Required changes for the merge script
1. **All 5 AL entries, warnings:** replace the vomiting line with: "Vomits within 1 hour of a dose: repeat the dose (MSF 'repeat the full dose'; WHO 2015 for infants: regurgitated within 1 h, give again; WHO-prequalified label MA091). FDA Coartem label: 'In the event of vomiting within 1 to 2 hours of administration, a repeat dose should be taken'; if the repeat dose is also vomited, use a different antimalarial. Windows differ (1 h vs 1 to 2 h) - both kept." Also add: "Children who cannot swallow tablets: the tablets 'may be crushed and mixed with a small amount of water (1 to 2 teaspoons)', then food or drink if possible (FDA label)." Add: "Not for malaria prevention (FDA label: 'should not be used to treat severe malaria or to prevent malaria'). Delayed haemolytic anaemia has been reported, mostly after IV artesunate for severe malaria (FDA label)."
2. **All 5 AL entries, pregnancy warning:** append: "FDA label: data from about 500 pregnant women, including a third exposed in the first trimester, showed no increase in adverse outcomes; animal data 'cannot rule out an increased risk'; use if benefit justifies risk. Older WHO guidance (Guidelines 2015, 3rd ed.; Guidelines for malaria Feb 2021): first trimester - quinine plus clindamycin for 7 days, ACT only if that is unavailable or fails. Later WHO policy (as reported by MA091 and CDC 2026) recommends AL in the first trimester. All kept; the WHO 2015/2021 wording is the older version." Breastfeeding line: append "FDA label: not known whether excreted in human milk - caution. WHO 2015: antimalarial amounts in milk are relatively small."
3. **All 5 AL entries, contraindications:** append to the QT/CYP2D6 "both kept" line: "FDA label contraindicates only hypersensitivity and strong CYP3A4 inducers; for low potassium, low magnesium or congenital QT it says avoid." Add the sources B1 and B2 (the B2 quote includes the band in mg for each entry). Bands 5–35+ only: add B3 for "3 days' treatment (strong recommendation)".
4. **AL 5to14kg, 15to24kg, 25to34kg, 35kg: status → Verified.** Tablets per dose and the 3-day/6-dose course now agree in MSF, WHO 2015 (B2), the FDA label (B1) and MA091, and WHO 2021 (B3) gives the 3-day course. The CDC 5-day course stays a labelled, unranked alternative. Field note: "Vetter B round 11: main 3-day dose Verified on MSF + WHO 2015 + FDA label + MA091; CDC 5-day course is a single-source alternative, kept unranked."
5. **AL 2to4kg:**
   - Add to disagreements: "WHO Guidelines 2015 and Feb 2021: infants under 5 kg should be treated with an ACT 'at the same mg/kg target dose as for children weighing 5 kg' (strong recommendation, very low-quality evidence) - supports treating, gives no tablet count. FDA label: safety and efficacy 'have not been established' under 5 kg."
   - The status stays Provisional (MSF is the only tablet dose).
   - newborn_ok: keep false for now, but put this to the owner as a policy question. No source addresses newborns. MSF's band has no age floor, WHO says under-5-kg infants should be treated, and CDC/FDA say not recommended or not established. As set, most 2–5 kg babies are refused and sent to get help.
6. **acetazolamide_altitude_prevention_adult:**
   - Add an alternative: {label "US FDA acetazolamide label: 500 to 1000 mg a day", when "adult, prevention or amelioration of AMS in climbers attempting rapid ascent (US label; pediatric not established)", fixed_dose "500 mg to 1000 mg a day in divided doses; 1000 mg for rapid ascent (rescue or military) (US label)", frequency "in divided doses", max_daily_mg 1000, duration "start 24 to 48 hours before ascent; continue for 48 hours at high altitude, or longer as necessary (US label)", min_age_years 18, source_url = the B7 DailyMed URL, quote = the B7 dose lines}.
   - Disagreement: "Daily amount (same use, same quantity): CDC/AAFP-WMS 125 mg every 12 hours vs US label 500 to 1000 mg a day. The CDC/WMS dose is lower (stricter) and stays main; both kept."
   - Duration: add the label's 24–48 h before ascent and 48 h at altitude.
   - Status → Provisional (ruling).
7. **acetazolamide child entries:**
   - Both: warning "CDC Yellow Book (infants and children chapter): 'not approved for use in children aged <12 years for altitude illness'; some providers still prescribe it when slow ascent is not feasible; no liquid form - tablets can be crushed or compounded. US label: safety and effectiveness in pediatric patients not established. CDC Table 3.5.3: infants under 6 weeks - 'Caution Required'. Preverbal children: loss of appetite, irritability, unexplained fussiness, sleep/activity changes; unexplained symptoms after ascent - descent could be necessary (CDC)."
   - Prevention child, disagreement text: replace "Vetters: re-open…" with "CDC 1.25 mg/kg every 12 hours, up to 125 mg, confirmed by vetter B on the current CDC page and the CDC children's chapter. CDC Yellow Book 2024 edition printed 2.5 mg/kg every 12 hours up to 125 mg (its text: '5 mg/kg/day in divided doses, up to 125 mg, twice a day'), matching AAFP/WMS 2019. Inference: the current CDC figure follows the WMS 2024 update (not read)." Add B4, B5 and B6 as sources.
   - Treatment child: status → Provisional (ruling).
8. **acetazolamide_altitude_treatment_adult:** add B7 as a source, and the label pregnancy, nursing and sulfonamide lines (as in change 9b). Add the note: "the label's 500 to 1000 mg a day for 'prevention or amelioration' is consistent with 250 mg every 12 hours (the calculator's 500 mg a day) - context only, not a second dose source." Status → Provisional (ruling).
   - **9b. All four acetazolamide entries:** append to the pregnancy contraindication "US label: 'teratogenic (defects of the limbs)' in animals; use only if benefit justifies risk (the SmPC 'should not be used' is the stricter reading; avoid_in_pregnancy stays true)". Add to breastfeeding "US label: decide whether to stop nursing or the drug". Add to the sulfa line "US label: 'Fatalities have occurred, although rarely, due to severe reactions to sulfonamides including Stevens-Johnson syndrome.'"
9. **All 5 dexamethasone entries:**
   - Replace the "NOT read" contraindication with: "Dexamethasone tablets SmPC (Zentiva) 4.3: hypersensitivity only."
   - Warnings: "SmPC 4.4: raises infection risk and masks signs; TB or hepatitis B can reactivate; avoid live vaccines; adrenal suppression after stopping; psychiatric effects including suicidal thoughts; blood sugar may rise in diabetes."
   - Pregnancy and breastfeeding: "SmPC 4.6: 'readily crosses the placenta' - only when benefit to mother and child outweighs risk; breast-feeding: no data for dexamethasone, weigh benefit." avoid_in_pregnancy stays unset.
   - Child entries: add "SmPC: in children in the growth phase the risk-benefit should be 'carefully weighed'; therapy time-limited."
   - strengths: "1 mg tablet (Zentiva SmPC)". Add B9 as a source.
   - dexamethasone_hace_child field note: "CDC cell 'Pediatric: 0.15 mg/kg/dose every 6 hours up to 4 mg' sits in the row 'AMS, HACE treatment' (vetter B, current page; same figure in the 2024 edition) - covers HACE; still one source line."
   - Status → Provisional for the four that are now Verified (ruling).
10. **Both nifedipine entries:**
    - Replace the "NOT read" contraindication with the B10 4.3 list (hypersensitivity to dihydropyridines; cardiogenic shock; clinically significant aortic stenosis; unstable angina; MI within one month; hepatic impairment; GI obstruction or narrowing, Kock pouch, IBD/Crohn's; rifampicin).
    - Warnings: "SmPC 4.4: caution with low blood pressure (care below systolic 90 mm Hg) and heart failure; avoid grapefruit juice; swallow whole - never bite, chew or break."
    - Product warning: "Adalat LA 30 mg (SmPC) is a once-daily 24-hour tablet (max 90 mg once daily); the altitude sources give 30 mg every 12 hours / 20 mg every 8 hours and do not name the slow-release product - check which kind is in hand (vetter B note; product named in sources: GAP)."
    - Pregnancy: "SmPC 4.6: avoid unless clinically required (animal embryotoxic/teratogenic; acute pulmonary oedema reported with tocolytic use). Breast-feeding: small amounts in milk; watch the infant for low blood pressure."
    - **Set avoid_in_pregnancy true** on both (the SmPC says avoid unless clinically required). The live pregnancy entry is a different use and is not touched.
    - Add B10 as a source. It also supports adult-only ("not established" under 18).
11. **nifedipine_hape_prevention_adult confirm gate (bug):** the question says "call again with 'history of HAPE' in the indication". In the temp copy, `drug_dose('nifedipine',30,70,'history of HAPE')` and `'HAPE prevention, history of HAPE'` both return "No vetted Nifedipine entry". The keyword can only be reached after the indication matches, and "history" is not in the base use. Only the entry id passes. Fix it by changing the question's last sentence to "If yes, call again with indication set to nifedipine_hape_prevention_adult." Alternatively, change the indication to "high altitude pulmonary edema (HAPE) prevention, history of HAPE: adult". Re-run the gate test after either change.
12. **ibuprofen_altitude_prevention_adult:**
    - Copy the live ibuprofen_oral_adult pregnancy lines with their MSF attribution and source: contraindication "third trimester of pregnancy"; warnings "First and second trimester: only if benefit outweighs risk" and "Pregnancy: avoid; do not use from the 6th month (MSF) - use paracetamol".
    - Set avoid_in_pregnancy true. A pregnant=True call now gives no warning.
    - Remove "ibuprofen (child)" from alternative_names on this adult-only entry.
13. **Status changes from the ruling:** acetazolamide_altitude_prevention_adult, acetazolamide_altitude_treatment_adult, acetazolamide_altitude_treatment_child, dexamethasone_altitude_prevention_adult, dexamethasone_ams_treatment_adult, dexamethasone_hace_adult, dexamethasone_ams_treatment_child and nifedipine_hape_prevention_adult go Verified → Provisional, each with the field note in the ruling section.

## Calculator notes (tool side, for the coordinator)
- A. Adding ibuprofen_altitude_prevention_adult makes a plain `drug_dose('ibuprofen', 30, 70)` return "choose" (pain and fever / altitude) instead of the adult pain dose. This is safe and is the same behaviour as other multi-use medicines. Tests still pass.
- B. `dexamethasone ... 'HACE'` and `'HACE treatment'` return "choose", because the prevention entry's indication says "(AMS and HACE)". The same happens with `acetazolamide ... 'altitude treatment'`. This is safe, because the ids are listed. Optionally reword the prevention indications to "altitude sickness prevention (AMS; also prevents HACE)".
- C. `route='IV'` for dexamethasone HACE fails ("Listed routes: oral, oral, IV or IM"). The drafter's choice is understood. An IV query lands on the croup/asthma route entries' error text, not on HACE.

## Sites needing approval
None. wms.org (WMS guideline) and mdpi.com (a 2025 WMS 2024 summary that search returned) are not approved and were not fetched. Approving them would allow a direct read of WMS 2024 for the child acetazolamide change and the HAPE nifedipine wording.

## Next round (from this vet)
- Read WMS 2024 directly to turn the inference about the 1.25 mg/kg change into a sourced fact, and to see whether WMS 2024 changed the nifedipine treatment wording.
- Re-read the WHO Guidelines for malaria (current version) AL dosing table and its first-trimester wording. B3 is Feb 2021 and I read only its first 200k characters.
- Find a non-WMS altitude dose source (MSF does not seem to cover altitude) so the altitude entries can become Verified.
- Copy the ibuprofen pregnancy flag to the live ibuprofen entries if the owner agrees (live patch).

## Sweep: possible inaccuracies this vet relied on
- Every read was a fetch-tool summary. The B2 WHO 2015 and B3 lines are paraphrase. The FDA Coartem label is dated 1/2018 and may not be the latest.
- My CDC-follows-WMS ruling is an inference from two CDC editions and their reference lists, not a statement printed by CDC.
- B7 is a repackager's copy of the US generic label.
- B10 is one nifedipine product (once-daily LA). Twice-daily "retard" products were not read.
