# Medicine round 20a: drafter (2026-12-24). Cards H472, H464, H084 dose items moved off cards

STAGING ONLY. Nothing merged; drug_doses.json untouched (build asserts sha256 unchanged). Two independent vetters needed before merge.

**Files:** `round20a_build.py` (writes `round20a_draft.json` = `round20a_final_patch.json`; `--validate-only`; `--calc-run` → `round20a_calc_run.txt`; `ROUND20A_BASE`), `round20a_merge.py` (not run; validate-only default passes), `test_round20a_build.py` (10 tests).

**Web:** 6 searches, 12 fetches (budget 10 / 12). Domains grepped in `cards/approved_sites.txt` before each fetch: unhcr.org (317), msf.org (640), cdc.gov (48), nih.gov (558; dailymed and ncbi), nhs.uk (225). URLs fetched exactly as search returned. One same-domain redirect (cms.emergency.unhcr.org → emergency.unhcr.org, 302) was followed; no off-domain redirect, no query-string PDF, no curl.
**Quote caveat:** all quotes are fetch-tool output given in answer to "short exact quotes" prompts; the tool refused full tables. Vetters re-open.

## Sources opened
| key | URL | what |
|---|---|---|
| CMR | https://emergency.unhcr.org/sites/default/files/2024-01/CMR-IPV-protocols%20(humanitarian).pdf | WHO/UNFPA/UNHCR CMR 2020 (UNHCR copy, credited to WHO under the document-library rule). 4 fetches (offsets 0, 100000, 200000 ×2) |
| MSF14 | https://anesthesiologist.msf.org/sites/default/files/imce/GAS/Gynecologue/164211%20En_Med%20Protocol%20Sex%20Violence_2014.pdf | MSF Medical protocol for sexual violence care 2014. 1 fetch |
| CDC | https://www.cdc.gov/hivnexus/hcp/pep/index.html | CDC HIV Nexus Clinical Guidance for PEP. 1 fetch (no mg doses printed) |
| ENG | https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2ec65f7e-4aa2-4b41-b578-885ea59d6e9d | Engerix-B label, "Revised: 5/2026". 1 fetch |
| UHS | https://www.uhs.nhs.uk/Media/UHS-website-2019/Patientinformation/Medicinestherapiesandanaesthetics/Your-steroid-medication-and-emergency-card-3997-PIL.pdf | UHS NHS steroid leaflet, "Version 1. Published October 2025". 2 fetches |
| MSFP | https://medicalguidelines.msf.org/viewport/CG/english/pneumonia-in-children-under-5-years-of-age-16689531.html | MSF Pneumonia in children under 5, "Content updated: April 2026". 1 fetch |
| (failed) | https://ncbi.nlm.nih.gov/books/NBK264159 | reCAPTCHA page only; nothing used |

## Verbatim quotes used
| item | quote | src |
|---|---|---|
| EC vomit | "If she vomits within 2 hours after taking EC pills, she should return for another dose as soon as possible." | CMR Part 3 Step 5 |
| EC vomit | "if the woman vomits within 2 hours after taking ECP, she should take another dose" | MSF14 |
| EC inducers | "If the patient had been taking one of these medications before the rape, she will need to take a double dose of EC pills." (bullet names "enzyme-inducing medications (e.g. rifampicin or efavirenz)") | CMR |
| EC inducers | "A double dose of EC is recommended (3 mg levonorgestrel)"; "ARVs like efavirenz (EFZ) or rifampicin" | MSF14 |
| EC dose | "Single-dose 1.5 mg LNG (or 2 x 0.75 mg LNG tablets)"; "within 120 hours after the incident" | CMR annex |
| PEP window | "should be started as soon as possible and up to 72 hours after possible exposure to HIV" | CMR |
| PEP window | "PEP should be started at the earliest opportunity within the first 72 hours" | MSF14 |
| PEP window | "Start PEP as soon as possible, ideally within 24 hours and no later than 72 hours after exposure." | CDC |
| PEP length | "The medication needs to be taken for 28 days, either once or twice daily depending on the regimen used." | CMR |
| PEP length | "PEP for 28 days" | MSF14 |
| PEP length | "Prescribe a 28-day course of a three-drug antiretroviral regimen for all people starting PEP." | CDC |
| PEP adult | "PEP for adults and adolescents over 10 years (over 30 kg)"; cells "300 mg/300 mg 1 tablet once daily 28 days" (row named lamivudine + tenofovir by the tool's summary) | CMR Annex 9 |
| PEP adult | "TDF*/3TC", "300 mg/300 mg 1 tablet x 1/day", "atazanavir/ritonavir", "300 mg/100 mg 1 tablet x 1/day" | MSF14 |
| PEP DTG | "Dolutegravir 50 mg can be used once daily from 20 kg." | CMR Annex 9 |
| PEP child | "Duration for PEP for children: 28 days" | CMR Annex 9 |
| PEP pregnancy | "Pregnancy is not a contraindication to PEP." | CMR Annex 9 |
| PEP pregnancy | "The preferred PEP regimens remain the same during pregnancy." | CDC |
| PEP regimens | "bictegravir (BIC)/emtricitabine (FTC)/tenofovir alafenamide (TAF)"; "dolutegravir (DTG)" | CDC |
| HIV tests | "facilitates follow-up HIV testing at 4–6 weeks and 12 weeks."; MSF14 "patients should ideally be re-tested after 3 months" | CDC, MSF14 |
| HBV schedule | "1st dose of vaccine: at first visit"; "2nd dose: 1–2 months after the first dose (or at the 3-month follow-up visit* if not done earlier)"; "3rd dose: 4–6 months after the first dose"; "Complete the series as scheduled"; "No need to re-vaccinate" | CMR Table 3.3 |
| HBV route | "Give the vaccine intramuscularly in the deltoid region of the arm."; "A vaccine without hepatitis B immunoglobulin (HBIG) can be used." | CMR |
| HBV MSF | "HBs1 Day 0", "HBs2 7 days after HBs1", "HBs3 4 weeks after HBs2", "HBs4 12 months after HBs3" | MSF14 |
| HBV dose <20 | "A series of 3 doses (0.5 mL each) on a 0-, 1-, 6-month schedule."; "0.5 mL (10 mcg) prefilled TIP-LOK syringes" | ENG |
| HBV dose 20+ | "A series of 3 doses (1 mL each) on a 0-, 1-, 6-month schedule."; "1 mL (20 mcg) single-dose vials and prefilled TIP-LOK syringes" | ENG |
| HBV other | "0, 1, 2, 12 months"; "0, 12, 24 months"; "Administer ENGERIX-B intramuscularly."; "ENGERIX-B should not be administered in the gluteal region."; contraindication "Severe allergic reaction (e.g., anaphylaxis)" … "including yeast"; pregnancy "Available data do not suggest an increased risk of major birth defects and miscarriage."; "Store refrigerated between 2° and 8°C (36° and 46°F)."; "Do not freeze; discard if product has been frozen." | ENG |
| Tetanus | "second dose at 4 weeks, third dose at 6 months to 1 year"; "If she has not been fully vaccinated, vaccinate immediately, no matter how long it has been since the incident."; table 3.2 cells "3 or more doses No, unless last dose > 10 years ago", "No, unless last dose > 5 years ago"; "For persons 7 years and older, Td is preferred to tetanus toxoid alone." | CMR |
| Tetanus | "TV1 Day 0", "TV2 4 weeks after TV1", "TV3 6 months after TV2", "TV4 1 year after TV3", "TV5 1 year after TV4" | MSF14 |
| Sick day | "Increase your steroid dose as per the steroid dosage guidance in the table below until you feel better."; row (prednisolone under 10mg, label given by the tool) "Take 5mg twice daily (morning and evening)." | UHS |
| Sick day | "If you vomit or have diarrhoea within 30 minutes of taking your steroid medication" … "You will need to take another dose of your steroids straight away." | UHS |
| Sick day | "If you continue to experience mild vomiting or diarrhoea, you should seek medical advice from NHS 111."; "If the vomiting or diarrhoea is severe, you should call 999 or go to your nearest emergency department."; "You can return to your usual steroid dose once you have recovered from your illness" | UHS |
| Sick day | dental "take an additional 5mg prednisolone or 20mg hydrocortisone one hour before your procedure."; card threshold "40mg prednisolone or more" ("120mg hydrocortisone or more", "4mg dexamethasone or more"); crisis "dizziness or light-headedness", "confusion or drowsiness", "low blood pressure" | UHS |
| Pneumonia | "amoxicillin PO: 40 to 45 mg/kg (max. 1 g) 2 times daily for 5 days"; "complete a total of 5 to 7 days of treatment"; "switch to amoxicillin/clavulanic acid (co-amoxiclav) PO"; "Reassess all children if there is no clinical improvement after 48-72 hours of treatment" | MSFP |

## What the draft does
**4 append-only patches** (only `id`/`append`; 17 list items; 0 live values changed; statuses unchanged):
- `levonorgestrel_emergency_contraception`: CMR + MSF14 sources; a 0.75 mg × 2 strength line; a warning for after rape; a field note. They agree with the live 2 h re-dose and the doubling.
- `tetanus_vaccine_wound_7plus` (Verified): CMR + MSF14 sources; a warning for after rape; an interval disagreement. Live MSF CG has TV4 at 1–5 y and TV5 at 1–10 y; MSF14 has 1 y and 1 y; CMR has dose 3 at 6 mo–1 y. All are shown and none is ranked.
- `amoxicillin_severe`: MSFP source; a course-length warning; a **text-only** alternative for the new MSF dose; a disagreement. **Finding:** the MSF under-5 page (updated April 2026) now prints 40–45 mg/kg twice daily for 5 days. The live MSF alternative (read 2026-12-17) prints 30 mg/kg three times daily. Both are kept and the lead decides. I made the new alternative text-only because the fetch did not tie that line to an age group.
- `amoxicillin_severe_adult` (Verified): a course-length warning taken from the live MSF quote only.

**How course lengths and schedules are carried:** in the existing fields `duration`, `fixed_dose` and `warnings`, as on the `tetanus_vaccine_*` and `rabies_vaccine_pep` entries. Schedules differ by source, and the table has no structured schedule field; these vaccines also carry no mg. On the patched amoxicillin entries `duration` is null and cannot be set in an append-only round, so course length goes in a warning. The lead may set `duration` at merge.

**5 new entries** (all Provisional, `newborn_ok` false, no mg/kg, no computed amounts):
- `tenofovir_lamivudine_hiv_pep`: TDF/3TC 300/300 mg once daily for 28 days, for over 10 y and over 30 kg (CMR) — CMR and MSF14 agree. Gated: a confirm question on the 72 h window; refused for "treatment", "positive" and "PrEP"; the negation guard is tested.
- `dolutegravir_hiv_pep`: 50 mg once daily for 28 days, from 20 kg (CMR only). Same gate.
- `hepatitis_b_vaccine_under20` (0.5 mL/10 mcg) and `hepatitis_b_vaccine_20plus` (1 mL/20 mcg): from the Engerix-B label. CMR and MSF14 schedules are shown as disagreements. Newborns are refused (drafter choice).
- `prednisolone_sick_day_under10mg`: 5 mg twice daily until better, plus the 30-minute vomit re-dose (UHS). Gated on "usual dose under 10 mg". `min_age` 18 is **chosen**.

**Calculator** (`round20a_calc_run.txt`): every gate gives a confirm question before any dose. "not within 72 h" and "not under 10 mg" go back to the confirm question. "HIV treatment" is refused. Under 30 kg, under 20 kg, under 18 and newborn are refused. The hep B age boundary at 19.99/20 is correct. Existing EC, tetanus and amoxicillin calls return identical results. Side effect: the bare prednisolone "choose" list now puts sick-day first, because its use text contains "emergency" (from "steroid emergency card").

## Dropped or not drafted
- **Epinephrine repeat timing (H464):** already live on both epinephrine entries (MSF 5 min up to 3, FDA 5–10 min, DBL 10 min, EpiPen second dose). No patch: their `field_notes` are strings, so an append would need a `set`.
- **Child PEP weight bands (CMR Annex 9):** the tool refused them verbatim. GAP, on seek_help.
- **UHS rows for prednisolone ≥10 mg, hydrocortisone, dexamethasone** and the table's illness list (fever 38 °C etc.): paraphrase only. Not used; GAP.
- **Engerix-B alternate-schedule age groups** and adolescent 1 mL use: paraphrase only. Not used.
- **Atazanavir/ritonavir** (MSF14 third drug): kept as warning text only, no entry.
- **WHO pocket book 3 vs 5 days, MedlinePlus adult 3–5 days, CDC sexual-assault page (HBIG if assailant HBsAg+):** not re-opened (budget, and an NCBI captcha). GAP.
- **MEDICINE_NEEDS gap-fill/verify lines for these cards** (EC under 16, ulipristal, Yuzpe, presumptive STI treatment, steroid sprays, long-term immune medicines, steroid card threshold): outside this brief. The card threshold numbers were read and are carried as a warning only.

## Possible inaccuracies
- All quotes are fetch-tool output. The CMR row drug names (lamivudine + tenofovir) and the UHS row label "under 10mg" came from the tool's framing beside verbatim cells.
- CMR "over 10 years (over 30 kg)" is coded as min 10 / min 30, which includes exactly 10 y / 30 kg. That boundary is unresolved.
- The tetanus table 3.2 rows for "uncertain/fewer than 3 doses" were reconstructed from garbled cells; only the verbatim cells are relied on.
- The MSF pneumonia page may have been restructured (age groups up to 15 years), so the live MSF quotes from 2026-12-17 may now be out of date.

## New tests that may now be needed
- After merge, re-run the PEP/sick-day gate grid against the live table.
- A test that the prednisolone "choose" ordering is acceptable (emergency sort).
