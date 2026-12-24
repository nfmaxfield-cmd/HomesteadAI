# Medicine round 11 — drafter notes (2026-12-24)

This round is staging only. `round11.json` holds 17 new entries built by `round11_build.py`. Nothing has been merged or vetted, and `drug_doses.json` was not touched (md5 7b0aabcc… is the same before and after). Two independent vetters must check these entries before any merge.

Validation: `python3 round11_build.py --validate-only` runs `validate()` on a temporary copy (465 live entries + 17 new) and finds no errors and no id clashes. It then runs 22 calculator smoke calls on that copy. No controlled substances are included.

Budget used: 6 of 10 WebSearches and 10 of 14 fetches. One fetch was wasted on a CDC treatment-tables HTML page that came back empty. Before each fetch the domain was grepped in `cards/approved_sites.txt`: medicalguidelines.msf.org, cdc.gov, who.int (extranet.who.int), aafp.org and medicines.org.uk. Each URL was fetched exactly as the search returned it. Every read is a fetch-tool summary, and the CDC Yellow Book, WHO MA091 and acetazolamide SmPC reads are labelled PARAPHRASE.

## Entries
| id | use / band | sources | status |
|---|---|---|---|
| artemether_lumefantrine_malaria_2to4kg | uncomplicated falciparum, 2–<5 kg, 2 × 2.5/30 disp. | MSF (CDC: "not recommended <5 kg") | Provisional, **single source** |
| artemether_lumefantrine_malaria_5to14kg | 5–<15 kg, 1 tab 20/120 | MSF, CDC, WHO MA091 | Provisional (course length conflict) |
| artemether_lumefantrine_malaria_15to24kg | 15–<25 kg, 2 tabs | MSF, CDC, MA091 | Provisional (same) |
| artemether_lumefantrine_malaria_25to34kg | 25–<35 kg, 3 tabs | MSF, CDC, MA091 | Provisional (same) |
| artemether_lumefantrine_malaria_35kg | ≥35 kg incl. adults, 4 tabs (or 1 × 80/480) | MSF, CDC, MA091 | Provisional (same) |
| acetazolamide_altitude_prevention_adult | 125 mg q12h; CDC alt 250 mg BID >100 kg | CDC YB, AAFP/WMS, SmPC (safety only) | Verified (the alt is single source) |
| acetazolamide_altitude_prevention_child | 1.25 mg/kg q12h max 125 (CDC); alt 2.5 mg/kg (AAFP/WMS) | CDC, AAFP | Provisional (conflict) |
| acetazolamide_altitude_treatment_adult | 250 mg q12h | CDC, AAFP | Verified |
| acetazolamide_altitude_treatment_child | 2.5 mg/kg q12h max 250 | CDC, AAFP | Verified |
| dexamethasone_altitude_prevention_adult | 2 mg q6h or 4 mg q12h; children not recommended | CDC, AAFP | Verified |
| dexamethasone_ams_treatment_adult | 4 mg q6h | CDC, AAFP | Verified |
| dexamethasone_hace_adult | 8 mg once then 4 mg q6h (PO/IV/IM) | CDC, AAFP | Verified |
| dexamethasone_ams_treatment_child | 0.15 mg/kg q6h max 4 mg | CDC, AAFP | Verified |
| dexamethasone_hace_child | 0.15 mg/kg q6h max 4 mg | CDC only | Provisional, **single source** |
| nifedipine_hape_treatment_adult | CDC 30 mg SR q12h or 20 mg SR q8h; alt AAFP 10 mg IR then 20 mg ER q6h | CDC, AAFP | Provisional (conflict) |
| nifedipine_hape_prevention_adult | 30 mg ER q12h; CDC alt 20 mg SR q8h | CDC, AAFP | Verified (the alt is single source) |
| ibuprofen_altitude_prevention_adult | 600 mg q8h | CDC (text), AAFP (study finding) | Provisional (neither source words this as a recommendation) |

Pregnancy: all acetazolamide entries have avoid_in_pregnancy set, from the SmPC: "should not be used in pregnancy, especially the first trimester". For AL, CDC says "all trimesters", MSF says "no contra-indication" and MA091 says the first trimester is recommended by WHO. Confirm questions:
- AL: uncomplicated only. The question also covers the rifampicin, carbamazepine, phenytoin and St John's wort contraindications and QT risk.
- Acetazolamide and dexamethasone prevention: the person must be at risk, using the AAFP/WMS risk wording.
- Nifedipine prevention: only for someone with a history of HAPE.

## Conflicts kept (none dropped)
- **AL course length:** MSF and MA091 give 3 days (6 doses). CDC (Aug 2026) gives 5 days (10 doses) and gives its reasons. They are the same use and the same tablets per dose. Neither is ranked as stricter. The main dose uses the 3-day course and CDC's course is an alternative in each band.
- **AL interactions:** MA091 lists QT drugs and CYP2D6 substrates as contraindications. MSF lists them as cautions.
- **AL under 5 kg:** MSF gives a dose. CDC says not recommended ("may be considered if…"). MA091 starts at 5 kg.
- **AL breastfeeding:** MSF and MA091 allow it. CDC does not recommend it if the infant is under 5 kg.
- **AL non-falciparum malaria:** MSF lists it as an indication. MA091 says it is not indicated for vivax, ovale, malariae or knowlesi.
- **Acetazolamide child prevention:** CDC gives 1.25 mg/kg and AAFP/WMS gives 2.5 mg/kg, both with a 125 mg maximum. CDC is the main dose because it is stricter for the same use and quantity. **Vetters: the CDC 1.25 came from one paraphrased read, and the second read gave only the cap.**
- **Acetazolamide prophylaxis length:** CDC says the first two days at altitude. AAFP/WMS says two to four days after arrival.
- **Sulfa allergy:** AAFP/WMS rules acetazolamide out only after anaphylaxis or SJS from a sulfonamide. CDC says take caution. The SmPC lists "sulphonamide hypersensitivity" as a contraindication.
- **Nifedipine HAPE treatment:** CDC gives SR 30 mg q12h or 20 mg q8h. AAFP/WMS gives 10 mg IR, then 20 mg ER q6h, when there is no oxygen or hyperbaric bag. The amounts differ, so neither is ranked.
- **Ibuprofen:** the altitude dose of 600 mg is above the live MSF pain/fever maximum of 400 mg per dose. These are different uses and are labelled that way. This settles the round-11 item from the H643 first vet without changing the live entry.

## Gaps / missing fields
- Dexamethasone and nifedipine at altitude: contraindications, pregnancy and breastfeeding were not read. They are marked missing in each entry.
- No child minimum age is printed for any altitude dose. No age limits are printed for AL, which uses weight bands only. Newborns are refused, which is a drafter choice. Vetters should decide about the 2–<5 kg band.
- No nifedipine or amlodipine dose for children. CDC says amlodipine is preferred under 50 kg.
- No treatment length is printed for acetazolamide, dexamethasone or nifedipine treatment.
- Signs of severe malaria and injectable treatment were not read; card H695 points to them.
- The acetazolamide SmPC does not list altitude as a use. CDC says it is FDA-approved for altitude illness.
- WMS itself was not read because wms.org is not approved. The AAFP 2020 summary of WMS 2019 was used instead.

## Left out (and why)
- **WHO Table 5.7 rows at 35 kg and over, MSF/PIH App. 13 22–29 kg, and a second levofloxacin kidney source:** each of these would change live entries and needs a live-patch file. This task allowed only three staging files, so none were drafted and no fetch budget was spent on them. They are still candidates for round 12.
- **Showing days for infants:** this is a calculator code change, not a table entry.
- **Sildenafil and tadalafil for HAPE prevention:** doses were read (CDC: sildenafil 50 mg q8h, tadalafil 10 mg BID; AAFP: tadalafil 10 mg q12h), but they were not drafted because they were not on the candidate list. The quotes are in the CDC and AAFP source quotes for a later round.

## Chosen numbers (for vetters)
- Child bands end at 17.99 (under 18).
- The acetazolamide alternative uses min_weight 100 for CDC's "over 100 kg", so exactly 100 kg is included.
- AL weight bands are as printed: `max_weight` is exclusive.

A design of experiment would not help with any of these. They are reading boundaries for vetters or a second source to settle.

## Sweep 1: tests that may be needed
- Pin the AL band edges: 4.9 kg goes to the 2–<5 kg entry, 5 kg to 1 tab, 15 kg to 2, 25 kg to 3, 35 kg to 4.
- Pin the dexamethasone child cap (40 kg gives 4 mg) and the adult-only refusal for dexamethasone prevention under 18.
- Pin the nifedipine prevention confirm gate.

## Sweep 2: possible inaccuracies
- All reads are fetch-tool summaries. The CDC Yellow Book table, MA091 and the acetazolamide SmPC are paraphrases.
- The CDC child dexamethasone cell may not cover HACE.
- The ibuprofen "dose" is a study finding, not a guideline recommendation.
- Calculator weak spots: route is stored as "oral" for dexamethasone HACE, and the IV/IM text is in fixed_dose. The confirm keywords ("uncomplicated", "prevent") are part of each entry's own main use, so a precise call passes the gate. The gate only stops vague calls.

## Sites needing approval
None were needed. wms.org (the WMS guideline itself) is not approved. It would allow a direct read of WMS 2024, but the summary through AAFP was enough.
