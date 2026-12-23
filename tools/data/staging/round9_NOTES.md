# Round 9 medicine writer notes (2026-12-23)

Files: `round9.json` (18 entries, NOT merged), built by `round9_build.py`. `round9_live_patch.json` (iron_anaemia_adult spacing warning, NOT applied). Calculator: `round9_calc_run.txt` (temp copy 432 live + 18 = 450; validate() no errors; no duplicate ids; 15 test people per entry plus 50 routing checks). `python3 -m pytest -q homestead_tools test_lint.py`: **49 passed**. drug_doses.json not touched. No controlled substances (loperamide is not on the controlled list and is not scheduled; diphenoxylate, which is, is not drafted).

Budget: 10 of 10 WebSearches, 18 of 18 page fetches (one, CKS PPI page, failed at the site; one, Fersamal SmPC, had to be re-run after a session restart). Every domain was grepped in cards/approved_sites.txt before fetching (nhs.uk, medicines.org.uk, nice.org.uk, cdc.gov, who.int, medicalguidelines.msf.org). URLs were fetched exactly as search returned them, or as already recorded in live entries (CDC chlamydia, MSF ferrous salts, Fersamal SmPC). All reads are fetch-tool excerpts. Several were served as stored copies, and the date of each copy is in its source label. The omeprazole SmPC and the Rennie SmPC reads were paraphrases and are labelled PARAPHRASE. Vetters re-open both.

## Entries (6 Verified, 12 Provisional)
| id | status | sources | flags |
|---|---|---|---|
| loperamide_diarrhoea_12plus | Verified | NHS how/when, NHS who-can, Flamingo GSL SmPC | avoid_in_pregnancy; confirm_condition (id only) |
| loperamide_chronic_diarrhoea_adult | Provisional | NHS ×2 | avoid_in_pregnancy; confirm_condition (keywords long-lasting/chronic/recurring/persistent) |
| calcium_carbonate_antacid_12plus | Provisional | Rennie SmPC, NICE CG184 recs (no dose) | none (SmPC: usable in pregnancy ≤2 weeks) |
| omeprazole_heartburn_reflux_adult | Verified (20 mg; 10 mg low) | Zentiva SmPC, NICE App. A, NHS, NICE recs | child alternatives (SmPC) |
| omeprazole_peptic_ulcer_adult | Verified (20 mg) | SmPC, NICE App. A + recs | — |
| omeprazole_h_pylori_adult | Verified (20 mg twice a day, 7 days) | SmPC, NICE App. A + recs | confirm_condition (test positive; id only) |
| amoxicillin_h_pylori_adult | Provisional | SmPC (NICE names, no dose) | confirm_condition; child bands (alt) |
| clarithromycin_h_pylori_adult | Provisional | SmPC | confirm_condition; child bands (alt) |
| metronidazole_h_pylori_adult | Provisional | SmPC | confirm_condition |
| erythromycin_chlamydia_newborn_infant | Provisional | CDC 2021, MSF neonatal conjunctivitis | newborn_ok |
| azithromycin_chlamydia_newborn_infant | Provisional | CDC 2021 (pneumonia), MSF (eye) | newborn_ok |
| ceftriaxone_neonatal_conjunctivitis | Provisional | MSF | newborn_ok, 0–28 days, max 125 mg |
| azithromycin_trachoma | Verified | WHO Q&A, MSF CG | — |
| tetracycline_eye_trachoma | Verified | WHO Q&A, MSF CG | — |
| erythromycin_trachoma | Provisional | MSF CG (last resort) | — |
| ceftriaxone_epididymitis_adult | Provisional | CDC 2021 | confirm_condition (torsion; id only); ≥150 kg 1 g alternative |
| doxycycline_epididymitis_adult | Provisional | CDC 2021 | confirm_condition |
| levofloxacin_epididymitis_adult | Provisional | CDC 2021 | confirm_condition |

## Conflicts kept (none dropped)
- Loperamide daily maximum: NHS 6 (12 mg) when bought, 8 (16 mg) with a prescription; SmPC 12 mg. The main is 12 mg, and 16 mg is kept as a "prescription" alternative.
- Omeprazole duration: NHS self-treatment 2 weeks; SmPC investigate after 4 weeks, oesophagitis 4–8 weeks; NICE NSAID ulcer 8 weeks against SmPC 4+4.
- Severe oesophagitis: NICE 40 mg once a day (high dose 40 mg twice a day) against SmPC 40 mg once a day up to 8 weeks. Kept as an alternative, labelled as a different use.
- H. pylori PPI: NICE 20–40 mg against SmPC 20 mg twice a day or 40 mg once a day. Antibiotic doses: SmPC prints 3 regimens, with clarithromycin 250 or 500 mg and metronidazole 400 or 500 mg. All are kept.
- Newborn chlamydia: CDC puts erythromycin first for the eye and for pneumonia (azithromycin is the pneumonia alternative). MSF puts azithromycin first for the eye at 8–28 days, with ceftriaxone, and uses erythromycin if azithromycin is unavailable. The doses agree.
- Iron spacing (live patch): MSF says at least 2 h from antacids and others. Fersamal names calcium and magnesium salts and gives a 2 h gap only for levothyroxine. Both are kept.

## Gaps
- Child loperamide (under 12, doctor only); loperamide 12–17 for long-lasting diarrhoea or IBS (no dose printed).
- Other antacids (aluminium or magnesium hydroxide, alginates such as Gaviscon); H2 blockers; child omeprazole for H. pylori (not drafted as its own band); bismuth regimens (NICE 1.9.6, no doses read).
- Clarithromycin, metronidazole and levofloxacin own-SmPC cautions (interactions, pregnancy, tendons/QT) were not read this round. Doxycycline cautions are on the live entries.
- Epididymitis under 18 (CDC says "men"); NHS or other second source for epididymitis (single source).
- Newborn chlamydia: no mg cap printed; age band "under 1 year" is a writer choice. MSF max 125 mg ceftriaxone read in the 0–7 day row only.
- Trachoma: no age, infant or pregnancy wording on WHO or MSF.
- TSS: no opened source prints a field regimen (not drafted, no fetch spent).
- Chlorphenamine and cetirizine: live entries already exist (adult/child, 2–5, 6–11, 12+); no gap found that needed a fetch.

## Design choices for vetters
- confirm_condition keywords only pass when the words also match the entry's main use (calculator rule). For that reason the H. pylori, epididymitis and short-term loperamide gates have keywords [] (id only), like misoprostol in 8b. Picking the id from a choose list skips the question. This is the known limitation.
- Omeprazole child bands: SmPC prints "10–20 kg" and "over 20 kg", and the writer gives exactly 20.0 kg to the upper band. Amoxicillin and clarithromycin child bands 15–30 / 31–40 / >40 kg: the writer closes the gaps at 30–31 and 40–41 kg.
- The name "Calcium carbonate (antacid)" with the alternative name "antacid" was chosen so that "antacid" requests route here.

## Sweep 1: tests that may be needed
- Pin the loperamide 12 mg maximum and its under-12 refusal; pin the ceftriaxone newborn 125 mg cap at 3.5 kg; pin the ceftriaxone epididymitis 150 kg switch to 1 g.
- A routing test: "antacid" + "heartburn" reaches calcium_carbonate_antacid_12plus; "omeprazole" + "stomach ulcer" returns a choose list (ulcer vs H. pylori).

## Sweep 2: possible inaccuracies relied on
- The omeprazole and Rennie SmPCs were read as paraphrase; the loperamide SmPC as excerpts.
- 12.5 mg/kg (erythromycin newborn) is arithmetic from CDC's 50 mg/kg/day; MSF prints 12.5 directly. Loperamide mg figures from NHS are arithmetic from "2mg" × capsules. The 1360 mg antacid dose is 2 × 680 mg.
- Chosen numbers that are not derived: max_age 0.99 (newborn/infant chlamydia), 0.08 (neonatal conjunctivitis, from "28 days"), min_age 18 for epididymitis, and the band boundaries above. A design of experiment would not help; these are source-reading boundaries that a vetter or a second source must settle.
